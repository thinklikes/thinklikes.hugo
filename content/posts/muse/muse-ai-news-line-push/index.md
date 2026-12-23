+++
date = '2026-12-16T18:00:00+08:00'
draft = false
title = 'Muse 教學（5） - Muse 自訂連接器串接 LINE 官方帳號'
description = '在 Muse 裡建一個 LINE 自訂連接器，再設一個每天的排程，Muse 就會整理前一天的 AI 新聞，透過你的 LINE 官方帳號推到手機。不用 Make，也不用寫程式。'
tags = ['Muse', 'LINE 官方帳號', 'Messaging API', 'AI 新聞']
topics = ['Muse 教學']
aliases = ['/posts/ai-tools/muse-ai-news-line-push/']
+++

## 前言

上一篇寫完 Muse 的注意事項後，我開始用它整理每天的 AI 新聞，但內容都留在 Muse 裡，一忙就忘了打開來看。我每天一定會開的是 LINE，剛好 Muse 可以自訂連接器、之前在 AI 省時小工具的 LINE Bot 教學也建好了 LINE 官方帳號，就試著讓 Muse 把整理好的新聞直接推到 LINE。

做法是在 Muse 建一個 LINE 自訂連接器，再設每天的排程，把整理好的 AI 新聞推到你的 LINE。全程用對話完成，不用 Make，也不用自己寫程式。

{{< mermaid >}}
flowchart LR
    A[Muse 排程<br>每天整理 AI 新聞] --> B[LINE 自訂連接器]
    B --> C[LINE 官方帳號]
    C --> D[你的手機]
{{< /mermaid >}}

> 本文依據 2026 年 12 月 15 日查閱的 Meta 與 LINE 官方資料，介面與規則可能變動，請以實際畫面為準。

---

## 名詞解釋

| 名詞 | 說明 |
| --- | --- |
| 自訂連接器（Custom Connector） | Muse 內建的連接器清單裡沒有 LINE，可以請 Muse 自己建一個。Meta 官方說明提到，Meta **不審查**自訂連接器，授權時要自己留意 |
| Channel access token | LINE 官方帳號的鑰匙，拿到的人就能用你的官方帳號發訊息，不能外流 |
| User ID | 你在這個官方帳號底下的使用者代號，U 開頭的一長串。推播要知道推給誰，就靠它 |
| 推播（Push message） | 由官方帳號主動傳訊息給使用者。這篇用的就是推播，會算進官方帳號每月的免費訊息則數 |

---

## 動手前

1. **Muse 帳號**：建議先看過[用 Meta Muse 之前，先看懂資安與資料蒐集](/posts/muse/meta-muse-privacy-check/)，把 AI 訓練、權限這些設定確認好。
2. **LINE 官方帳號，並打開 Messaging API**：還沒做過的話，照[不用寫程式：做一個會自動回話的 LINE Bot](/posts/ai-tools/line-reply-bot/) 的步驟一做到發行 Channel access token 為止就好，後面接 Make 的部分這篇用不到。
3. **用手機把你的官方帳號加為好友**：推播只會送到加了好友、沒有封鎖官方帳號的人。

---

## 步驟一：在 LINE Developers 找到你的 User ID

1. 用電腦登入 [LINE Developers](https://developers.line.biz/console/)，點進你的 Provider，再點官方帳號的 **Messaging API** channel
2. 切到 **Basic settings** 分頁，往下找到 **Your user ID**，這串 U 開頭的代號就是你自己的 User ID

![line-developers-your-user-id.png](line-developers-your-user-id.png "Basic settings 分頁的 Your user ID")

Channel access token 在同一個 channel 的 **Messaging API** 分頁最下面，下一步會用到。

---

## 步驟二：請 Muse 建立 LINE 自訂連接器

User ID 不是密碼，步驟三可以直接貼給 Muse。Channel access token 就不一樣了，要用 Muse 的安全輸入頁交給它，**不要貼在對話裡**。

1. 打開 Muse，把下面這段話傳給它：

```text
幫我建一個 LINE 自訂連接器，用來透過我的 LINE 官方帳號推播訊息。密鑰欄位名稱訂為 access_token，我會把 Channel Access Token 填在安全輸入頁，請先訂好欄位名稱，再開安全輸入頁給我。
```

![muse-line-connector-request.png](muse-line-connector-request.png "Muse 訂好欄位名稱，並附上 Line 連接器的連結按鈕")

2. Muse 會說明這個連接器只會連到 LINE 的網址，並附上一個 **Line** 連接器卡片，點 **連結**
3. 畫面會跳出 Line 自訂連接器的說明，看過之後點 **繼續**

    「Meta 不會檢閱自訂連接器」是說 Meta 不會幫你檢查它連到哪裡、送出什麼資料。這個連接器只連 LINE 官方 API、用你自己的 token，可以放心繼續；來路不明的連接器就別照樣接上。

![muse-line-connector-consent.png](muse-line-connector-consent.png "Meta 提醒不會檢閱自訂連接器")

4. 在「新增自訂連接器」的 **API 金鑰** 欄位貼上 Channel access token，點 **新增**

![muse-line-connector-api-key.png](muse-line-connector-api-key.png "在 API 金鑰欄位貼上 Channel access token")

5. Muse 第一次連到 LINE 時，會詢問是否允許它和 line.me 分享資訊，這裡我選 **這個網站一律允許**

![muse-line-allow-domain.png](muse-line-allow-domain.png "允許 Muse 與 line.me 分享資訊")

這把鑰匙在 LINE Developers 的 **Basic settings** 分頁可以看到權限（Permissions），只有 PROFILE（讀取加好友的人的顯示名稱、頭像這類公開資料）和 CHAT_MESSAGE（用官方帳號收發訊息）兩項，讀不到你個人 LINE 的聊天紀錄和好友名單，所以我覺得一律允許沒有隱私上的疑慮。要留意的是，一律允許之後 Muse 連到 LINE 就不會再為這件事問你，推出去的內容對不對，要靠步驟四的指令和你自己定期檢查。

6. Muse 會用這把鑰匙查一次官方帳號的基本資料，確認鑰匙有效，並回報官方帳號的名稱。名稱正確，就代表連上了

![muse-line-connector-created.png](muse-line-connector-created.png "Muse 建好 LINE 連接器，並回報官方帳號名稱")

建好之後，Muse 的 **設定 > 連接器** 的 **已連結** 分頁會多一個 **Line（自訂）**，之後要查看或取消連結都在這裡。

![muse-settings-connectors-line.png](muse-settings-connectors-line.png "設定 > 連接器的已連結分頁多了 Line")

{{< alert >}}
Channel access token 等於官方帳號的鑰匙，拿到的人可以用你的官方帳號對所有好友發訊息。只在 Muse 的安全輸入頁填一次，不要貼到對話、群組或截圖裡。懷疑外流的話，回 LINE Developers 重新發行一組，舊的就會失效，再請 Muse 開安全輸入頁換成新的。
{{< /alert >}}

---

## 步驟三：推一則測試訊息給自己

1. 把步驟一的 User ID 貼給 Muse，並請它推一則測試訊息：

```text
這是我的 LINE User ID：【貼上 U 開頭的 User ID】。請用剛建好的 LINE 連接器，推一則測試訊息給我。
```

2. Muse 送出後會回報 LINE 的回應結果，手機的 LINE 收到官方帳號傳來的測試訊息，就代表整條路通了

![muse-line-test-sent.png](muse-line-test-sent.png "Muse 回報測試訊息已送出")

![line-test-message.png](line-test-message.png "手機收到官方帳號推來的測試訊息")

3. Muse 預設不會記住 User ID。請它把 User ID 存進 LINE 連接器，之後推播就不用每次再貼：

```text
請自動記住我的 User ID，存在 LINE 連接器裡。
```

Muse 會把 User ID 存成連接器裡的收件人設定。之後想換收件人或刪掉，直接跟 Muse 說就可以。

![muse-line-save-user-id.png](muse-line-save-user-id.png "Muse 把 User ID 存進 LINE 連接器")

---

## 步驟四：請 Muse 每天整理 AI 新聞並推播

測試成功後，把下面這段話依自己的需求修改，傳給 Muse：

```text
幫我建立一個每天中午 12:00（台北時間）的排程任務：
1. 找前一天的 AI 新聞，挑 3 到 5 則，以【新模型與新工具、台灣或中文圈的 AI 應用】為主。
2. 每則寫一個中文標題和一句摘要，並附原文連結。不收沒有來源的傳聞；當天沒有重要新聞，就少挑幾則，不要硬湊。
3. 組成一則 LINE 訊息：第一行寫日期，接著列出每則標題、摘要和連結，整則控制在 1,000 字以內。
4. 用 LINE 連接器推播給連接器裡存的收件人。
5. 推播成功後在對話裡告訴我推了幾則；推播失敗不要自動重送，先告訴我失敗原因。
```

最後一點是為了避免失敗重送、重複推播，浪費官方帳號的免費訊息則數。

Muse 會把排程內容整理一遍回覆給你，下面附一張「每日 AI 新聞 LINE 推播」排定任務卡片，點 **查看排定任務** 可以看詳細設定。

![muse-schedule-created.png](muse-schedule-created.png "Muse 建好每日 AI 新聞推播的排程任務")

建好之後，Muse 的 **設定 > 權限 > 排定的任務** 裡會多一個「每日 AI 新聞 LINE 推播」，要改時間或取消，直接跟 Muse 說就可以。Meta 官方說明提到，重複的排程任務會一直執行，直到你取消為止。

![muse-settings-scheduled-tasks.png](muse-settings-scheduled-tasks.png "設定 > 權限 > 排定的任務裡的每日 AI 新聞推播")

---

## 推播之前要留意的事

- **新聞內容可能有錯**：AI 整理的新聞可能有誤或過時，所以每則都要附原文連結。建議先只推給自己幾天，確認內容穩定。如果之後要分享給別人，也一樣先推給自己測試幾天，確認沒問題再分享。
- **網頁裡可能藏著騙 AI 的指令**：Muse 會上網讀新聞，網頁裡可能藏著專門寫給 AI 看的指令。這也是先只推給自己的原因之一，詳細可以看[第 1 篇](/posts/muse/meta-muse-privacy-check/)的說明。
- **只推摘要與連結**：不要讓 Muse 把新聞全文轉貼出去，標題、一句自己的摘要加原文連結就好。
- **不要隨便放寬權限**：Muse 寄信、發訊息這類動作，預設會先問你。放寬之前，先想清楚放寬的範圍。

---

## 費用與額度

- **LINE 官方帳號**：輕用量方案月費 0 元，每月 200 則免費訊息，不能加購。推播是推給幾個人就算幾則，例如推給 1 個人算 1 則，推給一個 5 人的群組算 5 則。每天推給自己 1 則，一個月大約 30 則。
- **超過額度**：當月的免費則數用完後，推播會失敗、訊息不會送出，不會自動扣款。
- **Muse**：免費使用，有每週用量上限，排程每天執行也會用到額度。額度不夠時可以等額度重置，或升級付費方案增加用量。

---

## 常見問題

| 狀況 | 怎麼處理 |
| --- | --- |
| 手機沒收到訊息 | 確認你已把官方帳號加為好友、沒有封鎖它，再請 Muse 確認連接器裡存的 User ID 是不是步驟一的 Your user ID |
| Muse 說鑰匙無效 | 回 LINE Developers 重新發行 Channel access token，再請 Muse 開安全輸入頁換成新的 |
| 收到兩則一樣的訊息 | 多半是手動測試和排程撞在一起，或是失敗後重送。步驟四的第 5 點就是為了避免重送 |
| 訊息太長 | LINE 一則文字訊息上限 5,000 字，但手機上不好讀，建議請 Muse 控制在 1,000 字以內 |

---

## 完成的樣子

每天中午，手機的 LINE 會收到官方帳號推來的 AI 新聞，第一行是日期，下面每則都有標題、一句摘要和原文連結：

![line-daily-ai-news.png](line-daily-ai-news.png "LINE 收到 Muse 整理的每日 AI 新聞")

---

## 小結

當 AI 接上 LINE 之後，可以做的事情就變多了。這篇是每天推 AI 新聞，但同一個連接器也能推天氣、匯率、追蹤網站的更新，只要改步驟四的指令就好，不用重建連接器。這篇的教學是單向處理的，由 Muse 整理好內容後推送到 LINE。

---

### 參考資料

Meta 官方：

- [How Muse works with Connectors｜Meta Help Center](https://www.meta.com/help/superintelligence/1687253048996149/)
- [How to manage reminders and scheduled tasks with Muse｜Meta Help Center](https://www.meta.com/help/superintelligence/1484325780075655/)
- [How Muse works with your guidance and approval｜Meta Help Center](https://www.meta.com/help/superintelligence/1385290430137537/)
- [About Muse subscriptions｜Meta Help Center](https://www.meta.com/help/subscriptions/1021145227643680/)

LINE 官方：

- [Messaging API pricing｜LINE Developers](https://developers.line.biz/en/docs/messaging-api/pricing/)
- [Send push message｜LINE Developers](https://developers.line.biz/en/reference/messaging-api/#send-push-message)
- [2026 年 LINE 官方帳號方案價格調整｜LINE Biz-Solutions](https://tw.linebiz.com/column/LINEOA-2026-Price-Plan/)

*本文由 AI 輔助潤稿*
