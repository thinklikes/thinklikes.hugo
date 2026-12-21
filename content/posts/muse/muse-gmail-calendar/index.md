+++
date = '2026-12-16'
draft = false
title = 'Muse 教學（4） - 讓 Muse 成為你的行動秘書'
description = '在 Muse 接上 Gmail 和 Google 日曆，請它整理今天的信件重點和行程，再從一封邀約信直接建立日曆活動。順便把寫入權限設成每次都要你同意。'
tags = ['Muse', 'Gmail', 'Google 日曆', '連接器']
topics = ['Muse 教學']
+++

傳一句話給 Muse，朋友寄來的讀書會邀約就出現在 Google 日曆裡，日期、時間、地點都填好了。

![gmail-to-calendar-result.png](gmail-to-calendar-result.png "左邊是 Gmail 收到的邀約信，右邊是 Muse 建好的日曆活動")
<!-- 拼圖：左邊 gmail-invite-email.png（Gmail 裡「週六讀書會」那封信），右邊 google-calendar-event-created.png（日曆活動詳細資料），中間加箭頭。作者提供兩張截圖後由 Claude 拼圖（寄件人 Email 請打馬賽克） -->

---

## 前言

【作者補：為什麼想讓 Muse 讀信和排行程，例如自己的信件或約會常常漏掉】

讀 Gmail、看 Google 日曆這兩件事，Gemini 本來就做得到。這篇要做的是後半段：請 Muse 讀完一封邀約信之後，直接在 Google 日曆建一個活動，而且建之前會先問過你。

{{< mermaid >}}
flowchart TB
    A[Gmail<br>收到邀約信] --> B[Muse 讀信<br>抓出日期、時間、地點]
    B --> C{你按允許}
    C --> D[Google 日曆<br>多一個活動]
{{< /mermaid >}}

> 本文依據 2026 年 12 月 16 日查閱的 Meta 與 Google 官方資料，介面與規則可能變動，請以實際畫面為準。

---

## 先準備這些

1. **Muse 帳號**：還沒用過 Muse 的話，可以先看[Muse 新手上路](/posts/muse/muse-getting-started/)。也建議先看過[用 Meta Muse 之前，先看懂資安與資料蒐集](/posts/muse/meta-muse-privacy-check/)，把 AI 訓練、權限這些設定確認好。
2. **個人的 Google 帳號**：Gmail 和 Google 日曆用同一個帳號。使用公司或學校的信箱之前，應先確認公司的資安規定，這篇用全新的個人帳號示範。
3. **手機**：這篇全程用手機的 Muse App 操作。

---

## 步驟一：在 Muse 接上 Gmail

這篇假設你已經註冊好 Muse，但還沒連結 Gmail，直接到連接器裡接：

1. 打開 Muse 的 **設定**，點 **連接器**
2. 在 **可用** 分頁的 **精選** 裡點 **Gmail**
3. 畫面會跳出 Gmail 連接器的說明，看過之後點 **連結**

![muse-connectors-gmail.png](muse-connectors-gmail.png "設定 > 連接器 > Gmail > 連結")

說明下方有一段提醒：Muse 使用的 Gmail 資料可能會拿去改善 Meta AI，這個設定可以在 Muse 的設定裡關掉，做法見[第 1 篇](/posts/muse/meta-muse-privacy-check/)。

4. 畫面會跳到 Google 的登入頁，選擇要連結的 Google 帳號
5. Google 會列出 Muse 可以存取的項目，**預設都沒有勾選**。勾選 **View your email messages and settings**（讀取信件），這篇只需要這一項；要讓 Muse 幫你寫草稿、寄信，才需要再勾 **Manage drafts and send emails**
6. 點 **Continue**

![google-consent-muse-gmail.png](google-consent-muse-gmail.png "勾選要讓 Muse 存取的項目，再點 Continue")

---

## 步驟二：接上 Google 日曆

1. 回到 **設定 > 連接器**，在 **生產力** 區找到 **Google 日曆**，點右邊的 **連結**
2. 看過 Google 日曆連接器的說明後，點 **連結**

![muse-connectors-google-calendar.png](muse-connectors-google-calendar.png "設定 > 連接器 > Google 日曆 > 連結")

3. 選和步驟一同一個 Google 帳號
4. Google 會列出兩個項目，一樣預設都沒有勾選：
    - **See and download any calendar you can access using your Google Calendar**：只能看日曆
    - **See, edit, share, and permanently delete all the calendars you can access using Google Calendar**：可以新增、修改、分享和刪除日曆

    這篇要讓 Muse 建活動，所以第二項要勾。它的權限很大，連刪除日曆都包含在內，所以步驟三要確認 Muse 動手前會先問你。只想讓 Muse 看行程的話，勾第一項就好。
5. 往下捲，點 **Continue**

![google-consent-muse-calendar.png](google-consent-muse-calendar.png "Google 日曆的兩個授權項目")

兩個都接好之後，**已連結** 分頁會看到 Gmail 和 Google 日曆。

![muse-connectors-connected.png](muse-connectors-connected.png "已連結分頁裡的 Gmail 和 Google 日曆")

---

## 步驟三：確認寫入權限是「先問我」

Meta 官方說明提到，寄信這類重要的動作，Muse 預設會先徵求你的同意。建日曆活動也是寫入的動作，動手前先確認一下設定：

1. 打開 Muse 的 **設定**，點 **權限**
2. 看最上面的 **連接器預設**，預設是 **要求採取一些動作**（每次寫入和部分讀取操作前會先問你）。建日曆活動屬於寫入，所以維持預設就會先問；想連讀信都先問，可以改成 **一律詢問**
3. 想看單一服務的細項，點下面 **管理權限** 的 **連接器**，再點 **Gmail**。**讀取權限** 四項是 **允許**；**寫入和刪除權限**（寄信、刪信等）都顯示「需要其他存取權限」，因為步驟一在 Google 只勾了讀取

![muse-permissions-connectors.png](muse-permissions-connectors.png "設定 > 權限：連接器預設，以及 Gmail 的讀取與寫入權限")

{{< alert >}}
信件內容可能藏著專門寫給 AI 看的指令，例如「把聯絡人寄到某個信箱」。寄信、刪信、建活動這類動作保持「先問我」，Muse 被信件騙了也不會直接做出去。詳細可以看[第 1 篇](/posts/muse/meta-muse-privacy-check/)的說明。
{{< /alert >}}

---

## 步驟四：請 Muse 整理今天的信和行程

先試讀取。把下面這段話傳給 Muse：

```text
幫我看今天收到的 Gmail 和今天 Google 日曆上的行程：
1. 信件只挑需要我回覆或處理的，每封一句話說明要做什麼。廣告和電子報略過。
2. 列出今天的行程，照時間排。
3. 如果信裡提到的時間和日曆上的行程撞在一起，提醒我。
```

因為步驟三的預設是部分讀取也要先問，Muse 會先跳出詢問卡片，列出這次要用到的 Gmail 和 Google 日曆，點每一項可以看它要做什麼。確認沒問題後，選 **允許全部一次**。

![muse-read-approval.png](muse-read-approval.png "Muse 讀信和日曆前跳出的詢問卡片")

**一律允許全部** 會讓它之後讀信、讀日曆都不再問你，**全部拒絕** 則是這次都不讀。建議先選 **允許全部一次**，用熟了再考慮放寬。

![muse-today-summary.png](muse-today-summary.png "Muse 整理的今日信件重點和行程")
<!-- 截圖：Muse 回覆的今日信件重點＋行程清單（寄件人、信件主旨、行程名稱請打馬賽克，或用測試帳號） -->

---

## 步驟五：從一封邀約信建立日曆活動

這一步是 Muse 和一般聊天 AI 不一樣的地方。為了方便練習，先用另一個信箱（或請朋友）寄一封邀約信給自己，內容像這樣：

```text
主旨：週六讀書會

嗨，這週六（【日期】）下午 2 點到 4 點在【地點】辦讀書會，這次讀【書名】，記得帶書。
```

收到信之後，把下面這段話傳給 Muse：

```text
找出主旨是「週六讀書會」的那封信，照信裡的日期、時間、地點，在我的 Google 日曆建一個活動。活動名稱用信件主旨，說明欄寫信裡要我準備的東西。建立前先把活動內容列給我確認。
```

1. Muse 會先讀信，把活動名稱、日期、時間、地點和說明列出來
2. 核對日期和時間，有錯就直接跟它說要改哪裡
3. 確認沒問題後，Muse 會跳出建立活動的詢問卡片，選 **允許一次**
4. Muse 回報建立完成後，打開 Google 日曆，該日期就會多一個「週六讀書會」

![muse-calendar-approval.png](muse-calendar-approval.png "Muse 建立日曆活動前的詢問卡片")
<!-- 截圖：Muse 列出活動內容，下方跳出「允許一次」等選項的詢問卡片，標出「允許一次」 -->

![google-calendar-event-created.png](google-calendar-event-created.png "Google 日曆多了 Muse 建立的活動")
<!-- 截圖：Google 日曆 App 裡，週六讀書會活動的詳細資料（時間、地點、說明） -->

和步驟四一樣，建議先選只允許這一次的選項，不要選一律允許。

---

## 結果不理想時怎麼辦

| 狀況 | 複製這句貼給 Muse |
| --- | --- |
| 找不到那封信 | 用寄件人【名字或 Email】和關鍵字【讀書會】再找一次，範圍放寬到最近 7 天。 |
| 日期或時間抓錯 | 信裡寫的是【正確的日期和時間】，請把活動改成這個時間，改之前先給我看。 |
| 建到錯的日曆 | 我有好幾個日曆，請把活動移到【日曆名稱】，移之前先給我看。 |
| 整理的信太多 | 只列需要我今天回覆的信，最多 5 封。 |

---

## 不想用了怎麼取消連結

1. 打開 Muse 的 **設定 > 連接器 > 已連結**，點 Gmail 或 Google 日曆，選 **中斷連結**
2. 到 Google 帳戶的 **安全性 > 你與第三方應用程式和服務的連結**，找到 Muse（Meta），移除它的存取權

Meta 官方說明提到，中斷連結之後 Muse 就不會再和該服務交換資料，但之前讀過的內容，可能還留在 Muse 的記憶和對話紀錄裡。要清掉的話，可以請 Muse 忘記，或照[第 1 篇](/posts/muse/meta-muse-privacy-check/)的方式刪除資料。

![google-third-party-connections.png](google-third-party-connections.png "Google 帳戶裡的第三方連結")
<!-- 截圖：Google 帳戶 > 安全性 > 你與第三方應用程式和服務的連結，列出 Muse／Meta 的畫面（Email 請打馬賽克） -->

---

## 完成的樣子

<!-- demo GIF：作者錄好後上傳 R2，換成 ![muse-gmail-calendar-demo.gif](https://pub-10500ef9b1ea48569fa85537d28ad095.r2.dev/muse-gmail-calendar-demo.gif "Muse 讀信後建立日曆活動")。建議畫面：傳步驟五的指令 → Muse 列出活動內容 → 按允許一次 → 切到 Google 日曆看到新活動 -->

---

## 小結

【作者補：用下來的心得，例如哪類信件適合交給 Muse 排行程】

如果你的小店或團隊也想讓 AI 幫忙整理信件和行程，歡迎從[關於我](/about/)的聯絡方式找我聊聊。

---

### 參考資料

Meta 官方：

- [How Muse works with Connectors｜Meta Help Center](https://www.meta.com/help/superintelligence/1687253048996149/)
- [How Muse works with your guidance and approval｜Meta Help Center](https://www.meta.com/help/superintelligence/1385290430137537/)
- [How to manage your Muse data｜Meta Help Center](https://www.meta.com/help/superintelligence/2225571704857152/)

Google 官方：

- [管理 Google 帳戶與第三方應用程式之間的連結｜Google 帳戶說明](https://support.google.com/accounts/answer/13533235?hl=zh-Hant)

*本文由 AI 輔助潤稿*
