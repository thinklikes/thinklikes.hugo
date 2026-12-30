+++
date = '2026-12-30T00:00:00+08:00'
draft = false
title = 'DB 踩坑日記（1） - 只是讀資料的統計排程，為什麼會卡住寫入？'
description = 'REPEATABLE READ 下，INSERT … SELECT 會對來源表掃到的列加共享鎖，持有到交易提交。看似只讀的統計排程，就這樣擋住了 API 的寫入。'
tags = ['MySQL', 'InnoDB', '交易隔離等級', '鎖']
topics = ['DB 踩坑日記']
+++

## 一句話結論

在 REPEATABLE READ 下，`INSERT … SELECT` 會對來源表掃到的列加共享鎖，一直持有到交易提交。所以一支看起來「只是讀資料」的統計排程，也會擋住別人對同一張表的寫入。

---

## 現象

我碰到的狀況是這樣：

- 有一支外部服務會呼叫我們的 API，規定要在幾秒內回應。有時候我們這邊花了好幾秒，甚至十幾二十秒才回，對方判定逾時，但我們這邊其實已經處理完了。
- 卡住的時間集中在固定的時段。
- 同一瞬間，其他會寫交易紀錄的請求也一起卡住，然後又同時放行。
- 資料庫的 CPU 跟磁碟寫入都很正常。

---

## 一開始怎麼想

【作者補：一開始懷疑的方向、排除了哪些可能】

---

## 真正的原因

系統裡有一支統計排程，每小時重算最近幾小時的統計，每天凌晨再重算最近幾天。其中一段是在一個交易裡，從交易紀錄表撈資料、彙總後寫進統計表。

而 API 處理請求時，要先用 `SELECT … FOR UPDATE` 鎖住使用者最後一筆交易紀錄。只要這一列剛好落在排程重算的時間範圍內，API 就得等排程提交。

用虛構的表重現一下：

```sql
-- 連線 A：統計排程（REPEATABLE READ）
START TRANSACTION;
DELETE FROM hourly_stats WHERE stat_hour >= '2026-01-01 00:00:00';
INSERT INTO hourly_stats (user_id, stat_hour, amount)
SELECT user_id, DATE_FORMAT(created_at, '%Y-%m-%d %H:00:00'), SUM(amount)
FROM ledger
WHERE created_at >= '2026-01-01 00:00:00'
GROUP BY user_id, DATE_FORMAT(created_at, '%Y-%m-%d %H:00:00');
-- 還沒 COMMIT：ledger 掃到的列都被加上共享 next-key 鎖
```

```sql
-- 連線 B：API
START TRANSACTION;
SELECT * FROM ledger WHERE user_id = 42 ORDER BY id DESC LIMIT 1 FOR UPDATE;
-- 這一列在 A 掃過的範圍內，要等到 A 提交，或是等鎖逾時
```

MySQL 官方文件寫得很清楚：`INSERT INTO T SELECT … FROM S` 在 READ COMMITTED 下，對 S 是一致性讀取（consistent read），不加鎖；其他隔離等級則會對 S 的列加共享 next-key 鎖。之所以要鎖，是為了讓 statement-based binlog 在重放時，每一句都能得到跟原本一樣的結果。

共享鎖跟共享鎖彼此不衝突，所以平常的 `SELECT` 不會被擋。但 `FOR UPDATE` 要的是排他鎖，跟共享鎖衝突，就只能排隊。

{{< alert "circle-info" >}}
**next-key 鎖**：InnoDB 在 REPEATABLE READ 下常用的鎖，等於「索引紀錄本身的鎖」加上「這筆紀錄前面那段間隙的鎖」。鎖住間隙是為了避免幻讀（phantom read），代價是連「還沒存在的資料」都可能被擋在外面。
{{< /alert >}}

---

## 怎麼查到的

1. **看 log**：卡住的位置都在更新餘額與交易紀錄的那一段，不是在呼叫外部服務或算資料的地方。
2. **對時間**：卡住的時段，跟排程的執行時段重疊。
3. **看鎖等待**：那一分鐘的列鎖等待時間，比前後幾分鐘高出非常多。
4. **對照組**：比對每位使用者「最後一筆交易紀錄」的建立時間。最後一筆落在重算範圍內的使用者被卡住；不在範圍內的使用者，同一時間的請求都正常回應。

第 4 點是我覺得最有說服力的證據。同樣的時間、同樣的 API，差別只在那一列有沒有被排程掃到。

不過有兩件事要老實講：

- 隔離等級（REPEATABLE READ）跟 binlog 格式（ROW）是從唯讀副本查到的，主庫沒有直接查。**（未驗證）**
- 「放行的那一刻就是排程提交的那一刻」是**推論**，沒有直接的紀錄可以證明。

另外，也不是每一次逾時都是這個原因。有些是某台應用程式主機變慢，有些到現在還沒查出原因。所以修掉這個，不代表逾時就全部解決了。

---

## 解法與代價

**（建議做法，目前還沒修正）**

最直接的做法，是把這個交易的隔離等級改成 READ COMMITTED。依照官方文件，這時對來源表是一致性讀取，不會加鎖。

同一支排程的其他段落，其實早就這樣做了；或者是先用 `SELECT` 把結果算好，再開一個很短的交易寫進去。只有這一段漏掉。

改成 READ COMMITTED 時，有幾個細節要注意：

- **只在最外層交易設定隔離等級**。交易已經開始後再下 `SET TRANSACTION`，MySQL 會回錯誤 1568。如果程式有巢狀交易（例如框架用 savepoint 模擬），只有最外層開始之前那一次設定有效。
- **`SET TRANSACTION ISOLATION LEVEL` 只對下一個交易有效**。不加 `SESSION` 或 `GLOBAL` 時，它只管接下來那一個交易，之後就回到原本的設定。所以交易失敗要重跑時，要重新設定一次。
- **binlog 格式要是 ROW**。READ COMMITTED 只支援 row-based binlog，設定之前要先確認。
- **遇到錯誤 1205（等鎖逾時）或 1213（死鎖）時，整個交易重跑**，不是只重跑失敗的那一句。

代價是：READ COMMITTED 幾乎不用間隙鎖，所以「先把統計歸零、再覆蓋寫入」的過程中，要另外確認跟其他寫入者的先後順序，不會因為少了鎖而算錯。

---

## 順帶一提：鎖住不存在的列

**（推論，未驗證）**

對一筆還不存在的資料做 `SELECT … FOR UPDATE`，InnoDB 會鎖住索引上那段間隙，讓相鄰的值也寫不進去。

當時有幾筆編號相鄰的請求跟著一起等，看起來很像是這個原因，但我沒有直接看到鎖的等待關係，所以先記在這裡。

---

## 下次怎麼提早發現

- [ ] 排程裡有 `INSERT … SELECT`、`CREATE TABLE … SELECT`，或是在交易裡長時間讀大範圍資料的，先確認它跑在哪個隔離等級。
- [ ] 這類排程能不能改成「先算好、再用短交易寫入」，或是改用 READ COMMITTED。
- [ ] 監控列鎖等待（`Innodb_row_lock_time`、`Innodb_row_lock_waits`），並且把排程的執行時段標在同一張圖上。
- [ ] 遇到「固定時段一起卡、再一起放行」，CPU 和 I/O 又正常的狀況，優先懷疑鎖等待。在卡住的當下查 `sys.innodb_lock_waits`，看是誰擋住誰。
- [ ] 找一組「同一時間、沒被影響」的對照組。能同時解釋「誰被卡、誰沒被卡」的假設，才是真正的原因。

---

## 參考資料

- [MySQL 8.0：Locks Set by Different SQL Statements in InnoDB](https://dev.mysql.com/doc/refman/8.0/en/innodb-locks-set.html)
- [MySQL 8.0：Transaction Isolation Levels](https://dev.mysql.com/doc/refman/8.0/en/innodb-transaction-isolation-levels.html)
- [MySQL 8.0：SET TRANSACTION Statement](https://dev.mysql.com/doc/refman/8.0/en/set-transaction.html)
- [MySQL 8.0：InnoDB Locking](https://dev.mysql.com/doc/refman/8.0/en/innodb-locking.html)
- [MySQL 8.0：The innodb_lock_waits and x$innodb_lock_waits Views](https://dev.mysql.com/doc/refman/8.0/en/sys-innodb-lock-waits.html)
- [MySQL 8.0：Server Status Variables](https://dev.mysql.com/doc/refman/8.0/en/server-status-variables.html)

---

*本文由 AI 輔助潤稿*
