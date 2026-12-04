+++
date = '2026-12-04'
draft = false
title = 'AI 省時小工具（6） - 不用寫程式：做一個會自動回話的 LINE Bot'
description = '用 Make 串接 LINE 官方帳號，不用寫程式、不用架主機，做出一個收到訊息就會自動回覆的 LINE Bot。'
tags = ['LINE 官方帳號', 'LINE Bot', 'Make']
topics = ['AI 省時小工具']
+++

![line-reply-bot-demo.gif](line-reply-bot-demo.gif "做好之後，官方帳號自動回話的樣子")

## 前言

這一篇的難度會比前面幾篇高一些，我們要自己建置一個 LINE Bot，串接 LINE 官方帳號。做好之後，就是上面這段畫面：客人在官方帳號的聊天室傳一句話，官方帳號會馬上自動回覆。

整個服務的架構分成兩個區塊：

1. **LINE 官方帳號**：客人互動的地方
2. **Webhook API（Make）**：接收訊息，再決定要回覆什麼

{{< mermaid >}}
flowchart LR
    U([客人]) -- 傳訊息 --> A[LINE 官方帳號]
    A -- Webhook --> B[Make]
    B -- 回覆訊息 --> A
{{< /mermaid >}}

當客人在官方帳號上互動，例如傳一則訊息，LINE 就會觸發 Make 提供的 Webhook API，由 Make 依照我們設定好的流程處理，再回覆客人。

[Make](https://www.make.com/) 是一個線上的自動化工具，可以把不同的服務串在一起。設定方式是在網頁上把一個一個方塊（模組）拉出來，連成一條流程，例如「收到 LINE 訊息 → 回一句話」。過程中不用寫程式，也不用自己準備主機。Make 會替這條流程產生一個專屬的網址，也就是上面說的 Webhook API，我們把它填到 LINE 的後台，客人傳來的每一則訊息就會自動送進 Make。免費方案就夠這篇使用。

第一次做大約需要 30 分鐘。

---

## 名詞解釋

這篇會用到不少服務和功能的名稱，先整理在這裡，看過有印象就好，做到一半忘記了再回來查。

### 服務

| 名稱 | 品牌 | 說明 |
| --- | --- | --- |
| LINE 官方帳號 | LINE | 店家或個人對外的 LINE 帳號，客人加好友之後就能在聊天室互動。平常用 [LINE Official Account Manager](https://manager.line.biz/) 管理 |
| LINE Developers | LINE | LINE 給開發者用的後台，這篇只會在這裡拿通行證（Channel access token）和填 Webhook 網址 |
| LINE Bot | LINE | 會自己回話的官方帳號，也就是這篇要做的東西 |
| Make | Make | 線上的自動化工具，用拖拉方塊的方式把不同服務串成一條流程，這篇用它來接收 LINE 訊息、回覆客人 |

### 功能

| 名稱 | 品牌 | 說明 |
| --- | --- | --- |
| Messaging API | LINE | LINE 官方帳號開放給其他工具串接的功能。打開之後，官方帳號才能把訊息交給 Make |
| Channel access token | LINE | 讓 Make 能用你的官方帳號發訊息的一串通行證，等於官方帳號的鑰匙，不能外流 |
| Webhook | LINE、Make | 一個專屬的收件網址。客人傳訊息時，LINE 會自動把內容送到這個網址，這篇用的是 Make 產生的網址 |
| 情境（Scenario） | Make | Make 裡的一條自動化流程，由好幾個方塊串起來 |
| 模組（Module） | Make | 情境裡的每一個方塊，各做一件事，例如「接收 LINE 訊息」「回覆訊息」 |
| Reply Token | LINE | LINE 每則訊息附帶的回覆憑證，Make 要拿它才能回覆那則訊息 |
| 回應設定 | LINE | 官方帳號後台控制「誰來回覆客人」的地方，例如要不要開啟 Webhook、自動回應訊息 |

---

## 動手前

請先準備好：

- 一個 LINE 官方帳號，而且你是管理員。還沒有的話，可以到 [LINE Official Account Manager](https://manager.line.biz/) 免費申請
- 一個 Make 帳號。到 [Make 官網](https://www.make.com/) 用 Google 帳號註冊就可以，免費方案就夠用
- 一台電腦，所有設定都建議使用電腦操作較為順暢

這篇會用到兩個工具：

| 工具 | 在這篇的用途 | 費用 |
| --- | --- | --- |
| LINE 官方帳號 | 客人傳訊息的地方 | 免費方案即可。回覆客人的訊息不算在每月訊息則數內 |
| Make | 收到 LINE 訊息後，自動回覆客人 | 免費方案每月 1,000 點（credits） |

整個流程是這樣：

1. 客人在官方帳號的聊天室傳一句話
2. LINE 把這句話轉給 Make
3. Make 用這則訊息的 Reply Token 回覆客人

名詞看不懂的話，可以回到上面的「名詞解釋」查。

---

## 步驟一：打開官方帳號的 Messaging API

這一步要讓官方帳號可以跟 Make 串接，會用到兩個後台：平常管理官方帳號的 LINE Official Account Manager，以及給開發者用的 LINE Developers。

1. 用電腦登入 [LINE Official Account Manager](https://manager.line.biz/)，選擇你的官方帳號
2. 點右上角的 **設定**，再點左側的 **Messaging API**
3. 點 **啟用Messaging API**

![line-oa-messaging-api-enable.png](line-oa-messaging-api-enable.png "啟用 Messaging API")

4. 點下去之後會跳出「選擇服務提供者」（Provider）的視窗，第一次使用的話選 **建立服務提供者**，名稱填自己或店家的名字；之前建立過的話，直接選那一個就好。若畫面先請你填開發者的姓名和 Email，照實填寫即可

![line-oa-messaging-api-provider.png](line-oa-messaging-api-provider.png "選擇服務提供者")

5. 閱讀「LINE官方帳號API服務條款」後，點 **同意**

{{< alert >}}
服務提供者選定之後就不能更改，請確認名稱和選擇的是自己的帳號再按同意。
{{< /alert >}}

6. 啟用之後，用同一個 LINE 帳號登入 [LINE Developers](https://developers.line.biz/console/)，點剛剛選的服務提供者，再點你的官方帳號
7. 切到 **Messaging API** 分頁，拉到最下面的 **Channel access token**，點 **Issue**，畫面會出現一長串代碼，這就是串接用的「通行證」

![line-developers-channel-access-token.png](line-developers-channel-access-token.png "發行 Channel access token")

第 7 步的 Channel access token 步驟二會用到，先不要關掉這個頁面。

{{< alert >}}
Channel access token 等於官方帳號的鑰匙，拿到的人就能用你的官方帳號發訊息。不要貼到群組、文章或截圖裡；不小心外流的話，回到同一個地方重新發行一組。
{{< /alert >}}

---

## 步驟二：在 Make 接收 LINE 的訊息

1. 登入 [Make](https://www.make.com/)，點左側的 **Scenarios**，再點右上角的 **Create scenario**

![make-create-scenario.png](make-create-scenario.png "Make 右上角的 Create scenario")

2. 點畫面中間的大加號，搜尋 **LINE**，選 **Watch Events**

![make-add-module.png](make-add-module.png "畫面中間的大加號")

![make-line-watch-events-module.png](make-line-watch-events-module.png "LINE 模組清單裡的 Watch Events")

3. 在 **Webhook** 下方點 **Create a webhook**

![make-create-webhook.png](make-create-webhook.png "在 Watch Events 點 Create a webhook")

4. 跳出「Create a webhook」視窗，**Webhook name** 填一個自己看得懂的名稱，例如「LINE Bot」，再點 **Connection** 下方的 **Create a connection**

![make-create-connection.png](make-create-connection.png "填 Webhook name，再點 Create a connection")

5. 跳出「Create a connection」視窗，**Connection name** 不用改，在 **Channel Access Token** 貼上步驟一第 7 步的通行證，**Team access** 改選 **Locked**（只有自己能拿這個連線做新的情境，比較安全），點 **Save**

![make-line-connection.png](make-line-connection.png "貼上 Channel Access Token")

6. 把所有對話視窗都按 **Save** 存起來，**Webhook URL** 會出現一個網址，點網址右邊的複製按鈕複製起來

![make-line-watch-events.png](make-line-watch-events.png "Make 產生的 Webhook 網址")

7. 別忘了也要點下方工具列的 **Save**，把整個情境存起來

![make-save-scenario.png](make-save-scenario.png "下方工具列的 Save")

8. 回到 LINE Developers 的 **Messaging API** 分頁，找到 **Webhook settings**，在 **Webhook URL** 點 **Edit**，貼上剛剛複製的網址，點 **Update**。可以先按一次 **Verify**，確認這個 Webhook 能夠被使用
9. 把下方的 **Use webhook** 打開

![line-developers-webhook.png](line-developers-webhook.png "貼上 Webhook 網址並開啟 Use webhook")

10. 回到 Make，點左下角的 **Run once**，Make 會開始等待訊息

   如果跳出「Unprocessed data in webhook queue」的視窗，是因為剛剛按 Verify 時 LINE 送了一筆測試資料進來，點 **Wait for new data** 就好

![make-webhook-queue.png](make-webhook-queue.png "跳出這個視窗時點 Wait for new data")

11. 用手機打開自己的官方帳號，隨便傳一句話，例如「Hi」

![line-oa-send-hi.png](line-oa-send-hi.png "用手機傳一句話給官方帳號")

Make 的 Watch Events 方塊右上角出現一個數字泡泡，就代表 LINE 的訊息已經送進 Make 了。點開泡泡，在右邊的 **Output** 依序展開 **Events** → **Message**，**Text** 就是剛剛傳的那句話。

![make-watch-events-output.png](make-watch-events-output.png "Watch Events 收到的訊息內容")

---

## 步驟三：設定自動回覆的內容

接下來在 Watch Events 後面接一個回覆訊息的方塊。

1. 把滑鼠移到 Watch Events 方塊上，點右邊的小加號，再點 **Add module**

![make-add-module-after.png](make-add-module-after.png "點 Watch Events 右邊的小加號")

2. 在跳出的清單搜尋或點選 **LINE**

![make-search-line-app.png](make-search-line-app.png "選擇 LINE")

3. 選 **Send a Reply Message**

![make-send-reply-module.png](make-send-reply-module.png "LINE 模組清單裡的 Send a Reply Message")

4. 跳出 Send a Reply Message 的設定視窗，**Connection** 會自動帶入步驟二建立的連線，不用改

![make-send-reply-settings.png](make-send-reply-settings.png "Send a Reply Message 的設定視窗")

5. 點 **Reply Token** 的輸入框，旁邊會跳出 Watch Events 收到的資料，點 **Events[]** 左邊的三角形展開

![make-mapping-panel.png](make-mapping-panel.png "點輸入框後跳出的資料清單")

6. 點 **Reply Token**，它就會被放進輸入框

![make-pick-reply-token.png](make-pick-reply-token.png "點選 Events[] 裡的 Reply Token")

7. 在 **Messages** 點 **Add item**，**Type** 維持 **Text**，在 **Text** 欄位先打「收到你的訊息：【」

![make-messages-add-item.png](make-messages-add-item.png "Messages 新增一個 Text 項目")

   接著從旁邊的清單展開 **Message**，點 **Text**，最後再打「】」

![make-pick-message-text.png](make-pick-message-text.png "展開 Message，點選 Text")

   填好之後，Text 欄位會長這樣：

![make-send-reply-message.png](make-send-reply-message.png "Text 欄位填好的樣子")

下方的 **LINE Emojis** 和 **Notification Disabled** 維持預設就好。LINE Emojis 是在文字裡插入 LINE 表情貼時才要設定；Notification Disabled 選 Yes 的話，客人收到回覆時手機不會跳通知，一般建議維持 No。

8. 點 **Save**，再點下方工具列的 **Save** 把整個情境存起來

完成後，整個情境會長這樣：

![make-scenario-overview.png](make-scenario-overview.png "完成後的 Make 情境")

這裡用「把客人的話重複一次」當例子，是為了一眼就能確認 Bot 有收到正確的內容。之後可以把文字換成你想回的任何內容，例如營業時間或歡迎詞。

---

## 步驟四：開啟情境，用手機測試

1. 在 Make 情境畫面右上角，**Immediately as data arrives** 旁邊有一個開關，現在顯示 **Inactive**。把它打開，情境才會一直接收 LINE 的訊息

![make-scenario-activate.png](make-scenario-activate.png "打開情境開關")

2. 回到 LINE Developers 的 **Messaging API** 分頁，確認 **Webhook settings** 的 **Use webhook** 是開啟的

![line-developers-use-webhook.png](line-developers-use-webhook.png "確認 Use webhook 已開啟")

3. 到 LINE Official Account Manager 的 **設定** → **回應設定**，把 **自動回應訊息** 關掉，避免官方帳號和 Make 同時回覆。**聊天** 可以保持開啟，需要時你還是能在後台手動回覆

4. 用手機打開官方帳號，傳一句話，例如「Hi」，官方帳號應該會馬上回覆「收到你的訊息：【Hi】」

![line-oa-auto-reply.png](line-oa-auto-reply.png "官方帳號自動回覆")

沒有反應時，可以照下表檢查：

| 狀況 | 檢查這裡 |
| --- | --- |
| 傳什麼都沒有回覆 | Make 的情境開關有沒有打開；LINE Developers 的 Use webhook 有沒有打開 |
| 官方帳號回了兩次 | 回應設定裡的自動回應訊息有沒有關掉 |
| 回覆的內容是空的 | Send a Reply Message 的 Text 有沒有點選 **Message: Text** |
| 想看哪裡出錯 | Make 情境頁面上方的 **History**，可以看到每一次執行的紀錄 |

---

## 常見問題

**免費方案夠用嗎？**

Make 免費方案每月有 1,000 點，每個方塊執行一次大約用 1 點。這篇的情境，客人每傳一則訊息大約用 2 點，每月四、五百則訊息都夠用。LINE 這邊，回覆客人的訊息不算在官方帳號的每月訊息則數裡，所以也不會用到免費額度。

想知道還剩多少點，可以在 Make 首頁（左側 **Org** → **Dashboard**）的 **Credits left** 查看，旁邊的 **Usage reset in** 是點數重置的日期。

![make-credits-left.png](make-credits-left.png "在 Make 首頁查看剩餘點數")

**客人傳貼圖或照片會怎樣？**

Watch Events 一樣會收到，但這時候沒有文字可以重複，回覆的內容會是空的，LINE 可能不會送出。只想回文字訊息的話，可以在兩個方塊之間的連接線加一個篩選條件，限定 **Message: Type** 等於 **text** 才往下走。

---

## 小結

這個 LINE Bot 用到的工具都有免費方案：LINE 負責跟客人對話，Make 負責接收訊息、決定要回什麼。目前它只會把客人的話重複一次，下一步可以讓它依照客人傳的內容回不同的話，或是把客人傳來的資料存進 Google 試算表，例如收集活動報名。

如果你想讓官方帳號做更多事，例如收集報名資料、活動前自動提醒，或是用 AI 回答客人的問題，又不想自己動手，可以到[關於我]({{< ref "/about" >}})看看我能幫上什麼忙。

---

### 參考資料

- [Get started with the Messaging API｜LINE Developers](https://developers.line.biz/en/docs/messaging-api/getting-started/)
- [Messaging API pricing｜LINE Developers](https://developers.line.biz/en/docs/messaging-api/pricing/)
- [LINE｜Make Apps Documentation](https://apps.make.com/line)
- [Make Pricing](https://www.make.com/en/pricing)

---

*本文由 AI 輔助潤稿*
