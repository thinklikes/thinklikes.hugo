+++
date = '2026-12-04'
draft = false
title = 'AI 省時小工具（7） - 不用寫程式：把 LINE Bot 改造成報名小幫手'
description = '接續上一篇做好的 LINE Bot，用 Make 加上分岔和篩選條件：客人按「我要報名」、回一句話，報名資料就自動存進 Google 試算表，官方帳號也會馬上回覆確認。'
tags = ['LINE 官方帳號', 'Make', 'Google 試算表', 'ChatGPT', '圖文選單']
topics = ['AI 省時小工具']
+++

![line-bot-signup-demo.gif](line-bot-signup-demo.gif "做好之後，客人在 LINE 上報名的樣子")
<!-- GIF：手機打開官方帳號聊天室 → 圖文選單跳出 → 點「我要報名」→ 官方帳號回覆報名格式 → 輸入「報名 王小明 0912345678 2位」→ 官方帳號回覆報名成功 →（切到 Google 試算表）看到新的一列（錄影腳本見 PR 說明） -->

## 前言

[上一篇](/posts/ai-tools/line-reply-bot/)我們用 Make 做了一個會自動回訊息的 LINE Bot。這一篇要把它改造成報名小幫手：客人在官方帳號的聊天室按下「我要報名」、照格式回一句話，報名資料就會自動存進 Google 試算表，官方帳號也會馬上回覆「報名成功」。

這一篇會在上一篇的架構後面，多接一個存放資料的地方：

1. **LINE 官方帳號**：客人互動的地方
2. **Webhook API（Make）**：接收訊息、判斷要做什麼，再回覆客人
3. **儲存體（Google 試算表）**：存放報名資料，這是這篇新加的部分

{{< mermaid >}}
flowchart LR
    U([客人]) -- 傳訊息 --> A[LINE 官方帳號]
    A -- Webhook --> B[Make]
    B -- 寫入資料 --> C[(Google 試算表)]
    B -- 回覆訊息 --> A
{{< /mermaid >}}

上一篇的 Bot 不管收到什麼，都回「收到你的訊息：」加上原句。這一篇要讓 Make 先看客人傳了什麼，再決定要回報名格式、寫進試算表，還是照原本的方式回覆。

做完上一篇的話，這篇大約需要 40 分鐘。

---

## 名詞解釋

上一篇出現過的名詞（Messaging API、Webhook、情境、模組、Reply Token 等）這裡不再重複，忘記的話可以回[上一篇](/posts/ai-tools/line-reply-bot/)查。這篇新用到的是下面這些：

### 服務

| 名稱 | 品牌 | 說明 |
| --- | --- | --- |
| Google 試算表 | Google | Google 的線上表格（Google Sheets），這篇用來存放報名名單 |
| ChatGPT | OpenAI | 這篇只用來畫圖文選單的圖片 |

### 功能

| 名稱 | 品牌 | 說明 |
| --- | --- | --- |
| Router | Make | Make 裡負責分岔的方塊，讓一條流程依照不同情況走不同的路 |
| 篩選條件（Filter） | Make | 設在每條岔路上的條件，例如「訊息等於『我要報名』才走這條」 |
| 備用路線（Fallback route） | Make | 其他路線的條件都不符合時才會走的那條路，這篇用來保留上一篇的自動回覆 |
| Add a Row | Make | Google 試算表模組的一種，在試算表最下面新增一列資料 |
| 圖文選單 | LINE | 官方帳號聊天室下方的一排按鈕，客人按下去可以開網頁或送出一句話 |

---

## 動手前

請先準備好：

- 照[上一篇](/posts/ai-tools/line-reply-bot/)做好、可以自動回覆的 LINE Bot（Make 情境裡有 Watch Events 和 Send a Reply Message 兩個方塊）
- 一個 Google 帳號，用來建立試算表
- 一個 ChatGPT 帳號，最後一步畫選單圖片時會用到
- 一台電腦，所有設定都建議使用電腦操作較為順暢

這篇新用到的工具：

| 工具 | 在這篇的用途 | 費用 |
| --- | --- | --- |
| Make | 判斷客人傳了什麼、寫進試算表、回覆客人 | 沿用上一篇的免費方案，每月 1,000 點（credits），大約可以處理三百多筆報名 |
| Google 試算表 | 存放報名名單 | 免費 |
| ChatGPT | 畫圖文選單的圖片 | 免費版即可 |

整個報名流程是這樣：

1. 客人按圖文選單的「我要報名」，聊天室送出「我要報名」這句話
2. LINE 把這句話轉給 Make，Make 回覆報名格式
3. 客人回「報名 姓名 電話 人數」
4. Make 把這句話寫進 Google 試算表，再回覆「報名成功」

{{< mermaid >}}
flowchart LR
    A[客人在 LINE 傳訊息] --> B[Make 收到訊息]
    B --> C{訊息內容}
    C -- 我要報名 --> D[回覆報名格式]
    C -- 報名 開頭 --> E[寫進 Google 試算表]
    E --> F[回覆報名成功]
    C -- 其他 --> G[照上一篇的方式回覆]
{{< /mermaid >}}

---

## 步驟一：建立放報名名單的 Google 試算表

1. 打開 [Google 試算表](https://sheets.google.com/)，建立一個空白試算表，取名為「活動報名」
2. 在第一列依序填入三個欄位名稱：

| A1 | B1 | C1 |
| --- | --- | --- |
| 報名時間 | 報名內容 | LINE 使用者 ID |

「LINE 使用者 ID」是 LINE 給每位客人的一串代碼，不是客人的 LINE 名稱。現在用不到，先留著，之後想個別通知報名的人時會用到。

![google-sheets-signup-header.png](google-sheets-signup-header.png "準備好欄位名稱的試算表")
<!-- 截圖：Google 試算表，第一列已填好「報名時間、報名內容、LINE 使用者 ID」，檔名顯示「活動報名」 -->

---

## 步驟二：在情境裡加入 Router

1. 登入 [Make](https://www.make.com/)，打開上一篇做好的情境，先把左下角的情境開關關掉，改好之後再打開
2. 在 Watch Events 和 Send a Reply Message 之間的連接線上按右鍵，選 **Add a router**

![make-add-router.png](make-add-router.png "在連接線上按右鍵，選 Add a router")
<!-- 截圖：Make 情境編輯畫面，在 Watch Events 和 Send a Reply Message 之間的連接線按右鍵，選單裡標出 Add a router -->

3. 原本的 Send a Reply Message 會變成 Router 的第一條路線。點 Router 和它之間的連接線，**Label** 填「其他訊息」，備用路線（**Fallback route**）選 **Yes**，點 **Save**

這樣客人傳的內容不是報名相關時，Bot 還是照上一篇的方式回覆。備用路線會在其他路線都不符合時才走，Router 上會出現一個特別的箭頭圖示。

---

## 步驟三：設定客人按「我要報名」時的回覆

1. 把滑鼠移到 Router 上，點出現的加號，拉出一條新路線，加入 **LINE** 的 **Send a Reply Message**
2. 填寫以下欄位，要對應的資料從彈出的清單裡點選：

| 欄位 | 填什麼 |
| --- | --- |
| Reply Token | 點選 Watch Events 底下 **Events[]** 裡的 **Reply Token** |
| Messages | 點 **Add item**，類型選 **Text**，貼上下面的文字 |

```text
感謝你報名【週末線上分享會】！
請直接回覆以下格式（中間用空格隔開）：

報名 姓名 電話 人數

例如：報名 王小明 0912345678 2位
```

3. 點 Router 和這個新方塊之間的連接線，設定篩選條件（Filter）：
   - **Label**：我要報名
   - **Condition**：點選 **Events[]** 裡的 **Message: Text**
   - 比較方式選 **Text operators** 裡的 **Equal to**
   - 下方填「我要報名」

![make-router-filter-equal.png](make-router-filter-equal.png "設定「我要報名」的篩選條件")
<!-- 截圖：Make 的 Filter 設定視窗，Condition 為 Message: Text、Equal to、我要報名（欄位名稱請對照實際畫面調整） -->

這樣只有客人傳的內容剛好是「我要報名」時，才會走這條路線。

---

## 步驟四：把報名資料寫進試算表並回覆

1. 在 Router 上再拉出一條新路線，加入 **Google Sheets** 的 **Add a Row**
2. 第一次使用時點 **Add** 連結 Google 帳號，依畫面指示登入並允許存取
3. 選擇步驟一建立的「活動報名」試算表和工作表，**Table contains headers** 選 **Yes**，下方就會出現三個欄位名稱
4. 依照下表填入：

| 欄位 | 填什麼 |
| --- | --- |
| 報名時間 | 貼上 `{{formatDate(now; "YYYY/MM/DD HH:mm")}}` |
| 報名內容 | 點選 **Events[]** 裡的 **Message: Text** |
| LINE 使用者 ID | 點選 **Events[]** 裡的 **Source: User ID** |

報名時間那一行是 Make 內建的「現在時間」，直接整段貼上就可以，Make 會自動轉成一個方塊。時間以 Make 帳號設定的時區為準，若和台灣時間差 8 小時，到 Make 右上角的個人設定把時區改成台北。

![make-google-sheets-add-row.png](make-google-sheets-add-row.png "設定要寫進試算表的內容")
<!-- 截圖：Make 的 Google Sheets Add a Row 設定視窗，三個欄位都已填好（Google 帳號 Email 請打馬賽克） -->

5. 在 Add a Row 右邊再加入一個 LINE 的 **Send a Reply Message**，Reply Token 一樣點選 **Events[]** 裡的 **Reply Token**，Messages 的 Text 填：

```text
報名成功！你填的資料是：
【這裡點選 Events[] 裡的 Message: Text】

有問題直接在這裡留言就可以。
```

6. 點 Router 和 Add a Row 之間的連接線，設定篩選條件：
   - **Label**：報名資料
   - **Condition**：點選 **Events[]** 裡的 **Message: Text**
   - 比較方式選 **Text operators** 裡的 **Starts with**
   - 下方填「報名」

完成後，整個情境會長這樣：

![make-scenario-overview.png](make-scenario-overview.png "完成後的 Make 情境")
<!-- 截圖：Make 情境全貌：Watch Events → Router → 三條路線：我要報名 → Send a Reply Message；報名資料 → Add a Row → Send a Reply Message；其他訊息（備用路線）→ 上一篇的 Send a Reply Message -->

「我要報名」是「我要」開頭，不會被「報名資料」這條路線誤判；客人傳其他聊天內容時，會走備用路線，照上一篇的方式回覆。

---

## 步驟五：開啟情境，用手機測試

1. 在 Make 點左下角的 **Save**，再把情境開關打開
2. 用手機打開官方帳號，依序傳「我要報名」和「報名 王小明 0912345678 2位」
3. 打開 Google 試算表，確認多了一列報名資料
4. 再隨便傳一句別的話，確認 Bot 還是照上一篇的方式回覆

沒有反應時，可以照下表檢查：

| 狀況 | 檢查這裡 |
| --- | --- |
| 傳什麼都沒有回覆 | Make 的情境開關有沒有打開 |
| 傳「我要報名」，回的卻是上一篇的訊息 | 「我要報名」那條路線的篩選條件是不是 Equal to，文字前後有沒有多打空格 |
| 有回覆，但試算表沒有資料 | Add a Row 選的試算表和工作表對不對；第一列有沒有欄位名稱 |
| 傳「報名」開頭的內容沒反應 | 篩選條件是不是 Starts with，「報名」前面有沒有多打空格 |
| 想看哪裡出錯 | Make 情境頁面上方的 **History**，可以看到每一次執行的紀錄 |

---

## 步驟六：做一個有「我要報名」按鈕的圖文選單

最後在聊天室下方放一個按鈕，客人不用自己打字就能開始報名。

1. 打開 ChatGPT，把下面這段貼上，【】的地方換成你自己的內容：

```text
請幫我畫一張 LINE 官方帳號的圖文選單圖片。

- 帳號：【週末線上分享會，風格簡潔、親切】
- 版面：橫式，兩列兩欄，共四個大小相同的格子，格子之間用細線分開
- 每格放一個簡單的圖示，圖示下方放按鈕文字
- 按鈕文字（由左到右、由上到下）：
  【我要報名、活動介紹、常見問題、聯絡我們】
- 文字要大、清楚，使用正體中文，不要放其他文字

畫好之後，請把圖片調整成寬 2500 像素、高 1686 像素，
不要變形，邊緣不夠的地方用背景色補滿，
存成 JPG，檔案大小在 1MB 以內，並給我下載連結。
```

2. 下載前確認每一格的中文字沒有寫錯，下載後確認圖片尺寸是 2500 × 1686
3. 回到 LINE Official Account Manager，在 **主頁** 左側的 **聊天室相關** 點 **圖文選單**，再點 **建立圖文選單**
4. 填好 **標題**（客人看不到）和 **使用期間**
5. **版型** 選大型裡面兩列兩欄的四格版型，**圖片** 上傳剛剛下載的圖
6. 「我要報名」那一格的動作，類型選 **文字**，內容填「我要報名」。這裡的文字要和步驟三篩選條件填的一模一樣
7. 其他三格類型選 **連結**，填入活動介紹頁、常見問題頁的網址，或是你的聯絡方式
8. **選單列顯示文字** 填「點我報名」這類提示，**預設顯示** 選顯示，點 **儲存**

![line-oa-richmenu-signup-action.png](line-oa-richmenu-signup-action.png "「我要報名」按鈕設定成送出文字")
<!-- 截圖：圖文選單建立頁，已上傳選單圖片，「我要報名」那一格的動作類型為「文字」、內容為「我要報名」（類型名稱請對照實際畫面調整） -->

儲存之後用手機打開聊天室，點「我要報名」，官方帳號應該會回覆步驟三設定的報名格式。選單有時候要過幾分鐘才會出現，圖文選單也只會顯示在手機版 LINE，電腦版看不到。

---

## 常見問題

**免費方案夠用嗎？**

Make 免費方案每月有 1,000 點，每個方塊執行一次大約用 1 點。這篇的情境，客人傳一次「我要報名」大約用 2 點，送出一筆報名大約用 3 點，一般小型活動每月幾十到一兩百筆報名都夠用。LINE 這邊，回覆客人的訊息不算在官方帳號的每月訊息則數裡，所以也不會用到免費額度。

**可以把姓名、電話、人數分成不同欄位嗎？**

可以。最簡單的方式是在 Google 試算表選取「報名內容」那一欄，點上方的 **資料** → **將文字分割成欄**，分隔符選空格，就會自動拆成好幾欄。

**客人格式打錯怎麼辦？**

只要是「報名」開頭，內容就會原封不動存進試算表，你看名單時再確認就好。不是「報名」開頭的訊息會走備用路線，照上一篇的方式回覆，你也可以在官方帳號後台手動回覆。

**可以控制名額，額滿就自動回覆嗎？**

可以，在 Make 裡先查試算表目前有幾列，再決定回「報名成功」還是「已額滿」，但步驟比較多，這篇先不寫。

---

## 小結

【作者補：做完報名小幫手的心得，或適合用在哪些活動】

如果你想做名額控管、活動前自動提醒，或是讓官方帳號用 AI 回答客人的問題，又不想自己動手，可以到[關於我]({{< ref "/about" >}})看看我能幫上什麼忙。

---

### 參考資料

- [Router｜Make Help Center](https://help.make.com/router)
- [Google Sheets｜Make Apps Documentation](https://apps.make.com/google-sheets)
- [LINE｜Make Apps Documentation](https://apps.make.com/line)
- [Make Pricing](https://www.make.com/en/pricing)
- [Messaging API pricing｜LINE Developers](https://developers.line.biz/en/docs/messaging-api/pricing/)
- [Rich menus｜LINE Official Account Manager manual](https://linebiz.com/jp-en/manual/OfficialAccountManager/rich-menus)

---

*本文由 AI 輔助潤稿*
