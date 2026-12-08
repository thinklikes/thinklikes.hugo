+++
date = '2026-12-05'
draft = false
title = 'AI 省時小工具（8） - 不用寫程式：讓 LINE Bot 看關鍵字回不同的話'
description = '接續上一篇的 LINE Bot，用 Make 的 Router 分岔：客人問營業時間就回營業時間、問地址就回地址，其他訊息回一份提示選單。'
tags = ['LINE 官方帳號', 'LINE Bot', 'Make']
topics = ['AI 省時小工具']
+++

![樹林裡一條路分成兩條](two-roads-unsplash.jpg "Photo by [Jens Lelie](https://unsplash.com/@madebyjens) on [Unsplash](https://unsplash.com/photos/two-roads-between-trees-u0vgcIOQG08)")

## 前言

[上一篇](/posts/ai-tools/line-reply-bot/)我們用 Make 做了一個會自動回話的 LINE Bot，不過它不管收到什麼，都只會把客人的話重複一次。這一篇要讓它看懂客人在問什麼：訊息裡有「營業時間」就回營業時間，有「地址」就回地址，都沒有的話，回一份提示選單告訴客人可以問什麼。

做法是在上一篇的兩個方塊中間，加一個 Make 的 Router（分岔），每個關鍵字開一條路線，各自回覆不同的內容。

{{< mermaid >}}
flowchart LR
    A[客人在 LINE 傳訊息] --> B[Make 收到訊息]
    B --> C{訊息裡有哪個關鍵字}
    C -- 營業時間 --> D[回覆營業時間]
    C -- 地址 --> E[回覆地址]
    C -- 價格 --> F[回覆價格]
    C -- 都沒有 --> G[回覆提示選單]
{{< /mermaid >}}

---

## 先確認：LINE 內建的關鍵字回應夠不夠用

LINE 官方帳號的後台本身就有「自動回應訊息」，可以設定關鍵字，客人傳的訊息符合關鍵字時自動回覆。動手之前，先看看哪一種適合你：

| | LINE 內建的自動回應訊息 | 這篇的 Make Router |
| --- | --- | --- |
| 要不要串接 | 不用，在官方帳號後台設定就好 | 要先照上一篇串好 Make |
| 關鍵字怎麼比對 | 客人傳的訊息要和關鍵字完全一樣才會回，例如設「營業時間」，客人打「請問營業時間」就不會回 | 可以設成「訊息裡有這個詞就回」，客人怎麼問都接得到 |
| 回覆內容 | 固定的文字、圖片、貼圖 | 一開始是固定的文字，之後可以改成從 Google 試算表查資料、依時段回不同的話，或交給 AI 回答 |
| 費用 | 免費 | Make 免費方案每月 1,000 點，每則訊息大約用 2 點 |

如果你的客人通常是按圖文選單送出固定的一句話，或是你只需要回幾句固定的內容，用內建的自動回應訊息就夠了，不用另外串 Make。如果客人習慣自己打字發問，或是你打算之後讓 Bot 查資料、做報名，再用這篇的方式。

{{< alert >}}
兩種方式選一種就好。上一篇已經把官方帳號的「自動回應訊息」關掉；如果兩邊同時開著，客人傳一則訊息會收到兩次回覆。
{{< /alert >}}

---

## 名詞解釋

上一篇出現過的名詞（Messaging API、Webhook、情境、模組、Reply Token 等）這裡不再重複，忘記的話可以回[上一篇](/posts/ai-tools/line-reply-bot/)查。這篇新用到的是下面這些：

| 名稱 | 品牌 | 說明 |
| --- | --- | --- |
| Router | Make | Make 裡負責分岔的方塊，讓一條流程依照不同情況走不同的路 |
| 篩選條件（Filter） | Make | 設在每條路線上的條件，例如「訊息裡有『營業時間』才走這條」 |
| 備用路線（Fallback route） | Make | 其他路線的條件都不符合時才會走的那條路，這篇用來回覆提示選單 |
| Contains | Make | 篩選條件的一種比較方式，意思是「包含」：訊息裡只要有這個詞就算符合 |

---

## 動手前

請先準備好：

- 照[上一篇](/posts/ai-tools/line-reply-bot/)做好、可以自動回覆的 LINE Bot（Make 情境裡有 Watch Events 和 Send a Reply Message 兩個方塊）
- 一台電腦，所有設定都建議使用電腦操作較為順暢
- 想好要設哪些關鍵字，以及每個關鍵字要回什麼

這篇用一家小店當例子，設三個關鍵字。你可以先照抄，測試成功之後再換成自己的內容：

| 關鍵字 | 回覆內容 |
| --- | --- |
| 營業時間 | 營業時間：週二到週日 11:00–20:00，週一公休。 |
| 地址 | 地址：【你的店家地址】，附近有【交通方式】。 |
| 價格 | 價格表：【商品 A】NT$【價格】、【商品 B】NT$【價格】。 |
| 都沒有 | 提示選單，告訴客人可以問哪些問題 |

---

## 步驟一：在兩個方塊中間加入 Router

1. 登入 [Make](https://www.make.com/)，打開上一篇做好的情境，先把右上角的情境開關關掉，改好之後再打開
2. 在 Watch Events 和 Send a Reply Message 之間的連接線上按右鍵，選 **Add router**

![make-router-add.png](make-router-add.png "在連接線上按右鍵選 Add router，兩個方塊中間會多出一個 Router")

加好之後，兩個方塊中間會多一個 Router，原本的 Send a Reply Message 變成 Router 的第一條路線。

---

## 步驟二：把原本的回覆改成提示選單

原本這條路線會把客人的話重複一次，我們把它改成「都沒有符合關鍵字時」才走的備用路線，回覆一份提示選單。

1. 點 Router 和 Send a Reply Message 之間的連接線，跳出「Set up a filter」設定視窗
2. **Label** 填「其他訊息」，下方「Set the route as a fallback」（設為備用路線）選 **Yes**，**Condition** 留空，點 **Save**

![make-router-fallback.png](make-router-fallback.png "設成備用路線，Save 之後連接線上會標出 fallback")

存好之後，這條連接線上會標出「fallback｜其他訊息」，代表它是備用路線。

3. 點開這條路線上的 Send a Reply Message，把 **Messages** 裡 **Text** 欄位原本的內容刪掉，換成下面的提示選單，**Reply Token** 不用動

```text
你好！想知道什麼，直接打字問我就可以：

・營業時間
・地址
・價格

例如：請問營業時間
```

![make-router-fallback-text.png](make-router-fallback-text.png "備用路線的回覆改成提示選單")

4. 點 **Save**

---

## 步驟三：新增第一個關鍵字路線

1. 把滑鼠移到 Router 上，中間會出現一個 ＋，點下去就會多拉出一條新路線，末端是一個灰色的空白方塊

![make-router-add-route.png](make-router-add-route.png "點 Router 中間的 ＋，多出一條新路線")

2. 點空白方塊，在清單裡點選 **LINE**，再選 **Send a Reply Message**

![make-router-new-reply-module.png](make-router-new-reply-module.png "選 Send a Reply Message")

3. **Connection** 會自動帶入上一篇建立的連線，不用改
4. 點 **Reply Token** 的輸入框，在跳出的清單展開 **Events[]**，點 **Reply Token**
5. 在 **Messages** 點 **Add item**，**Type** 維持 **Text**，**Text** 欄位貼上營業時間的回覆：

```text
營業時間：週二到週日 11:00–20:00，週一公休。
```

![make-router-keyword-reply.png](make-router-keyword-reply.png "填好 Reply Token 和營業時間的回覆")

6. 點 **Save**
7. 點 Router 和這個新方塊之間的連接線，在「Set up a filter」視窗設定篩選條件：
   - **Label**：營業時間
   - 「Set the route as a fallback」維持 **No**
   - **Condition**：點輸入框，在右邊的清單展開 **Events[]** → **Message**，點 **Text**

     ![make-router-filter-pick-text.png](make-router-filter-pick-text.png "Condition 點選 Message 底下的 Text")

   - 比較方式選 **Text operators** 裡的 **Contains**

     ![make-router-filter-contains.png](make-router-filter-contains.png "比較方式選 Contains")

   - 下方填「營業時間」

     ![make-router-filter-done.png](make-router-filter-done.png "篩選條件填好的樣子")

8. 點 **Save**

比較方式選 Contains，客人打「營業時間」「請問營業時間」「你們營業時間是幾點」都會走這條路線。

---

## 步驟四：照同樣的方式加上其他關鍵字

照步驟三，再新增「地址」和「價格」兩條路線。每一條都要：

- 加一個 **Send a Reply Message**，**Reply Token** 點選 **Events[]** 裡的 **Reply Token**
- **Text** 填這個關鍵字的回覆內容
- 連接線的篩選條件設 **Message: Text**、**Contains**，下方填關鍵字

完成後，整個情境會長這樣：

![make-router-scenario-overview.png](make-router-scenario-overview.png "完成後的 Make 情境")
<!-- 截圖：Make 情境全貌：Watch Events → Router → 四條路線：營業時間、地址、價格各接一個 Send a Reply Message；其他訊息（備用路線，標有 fallback）接原本的 Send a Reply Message -->

{{< alert >}}
關鍵字之間不要互相包含，例如不要同時設「價格」和「價格表」。客人的訊息同時符合兩條路線時，兩條都會執行，但每則訊息只能回覆一次，第二條會失敗。
{{< /alert >}}

---

## 步驟五：開啟情境，用手機測試

1. 點下方工具列的 **Save**，把整個情境存起來，再把右上角的情境開關打開
2. 用手機打開官方帳號，依序傳「你好」「請問營業時間」「地址在哪」「價格多少」
3. 「你好」應該收到提示選單，其他三句各自收到對應的回覆

![line-oa-keyword-reply.png](line-oa-keyword-reply.png "官方帳號依關鍵字回覆")
<!-- 截圖：手機 LINE 聊天室，客人依序傳「你好」「請問營業時間」「地址在哪」，官方帳號各自回覆提示選單、營業時間、地址 -->

沒有反應時，可以照下表檢查：

| 狀況 | 檢查這裡 |
| --- | --- |
| 傳什麼都沒有回覆 | Make 的情境開關有沒有打開 |
| 問營業時間，回的卻是提示選單 | 那條路線的篩選條件是不是 Contains，「營業時間」前後有沒有多打空格 |
| 不管傳什麼，都會收到同一個關鍵字的回覆 | 那條路線的連接線有沒有設篩選條件；沒有設條件的路線，每則訊息都會走 |
| 有回覆，但 History 顯示錯誤 | 客人的訊息是不是同時符合兩個關鍵字，請參考步驟四的提醒調整關鍵字 |
| 想看哪裡出錯 | Make 情境頁面上方的 **History**，可以看到每一次執行的紀錄 |

---

## 常見問題

**免費方案夠用嗎？**

Router 和篩選條件本身不用點數，所以不管開幾條路線，客人每傳一則訊息還是大約用 2 點（Watch Events 一次、Send a Reply Message 一次），和上一篇一樣，每月四、五百則訊息都夠用。

**關鍵字是英文的話，大小寫有差嗎？**

Contains 會分大小寫，設「menu」的話，客人打「Menu」不會符合。比較方式改選 **Contains (case insensitive)** 就不分大小寫。

**想要客人打得一字不差才回，可以嗎？**

可以，比較方式改選 **Equal to**。這適合搭配圖文選單：按鈕送出的文字是固定的，用 Equal to 比較不會誤判。不過如果全部的關鍵字都是這樣，用官方帳號內建的自動回應訊息就夠了。

**一個關鍵字想接受好幾種說法，例如「地址」和「在哪」？**

在篩選條件下方點 **Add OR rule**，再加一個 Condition，設 **Message: Text**、**Contains**、「在哪」。兩個條件符合其中一個，就會走這條路線。

---

## 完成的樣子

![line-bot-keyword-reply-demo.gif](line-bot-keyword-reply-demo.gif "做好之後，官方帳號依關鍵字回覆的樣子")
<!-- GIF：手機打開官方帳號聊天室 → 傳「你好」→ 官方帳號回覆提示選單 → 傳「請問營業時間」→ 回覆營業時間 → 傳「地址在哪」→ 回覆地址。檔案請控制在 1MB 以內 -->

---

## 小結

【作者補：學生想做這個功能的情境，或你自己的使用心得】

如果你想讓官方帳號依關鍵字查試算表、做報名，或是用 AI 回答客人的問題，又不想自己動手，可以到[關於我]({{< ref "/about" >}})看看我能幫上什麼忙。

---

### 參考資料

- [Router｜Make Help Center](https://help.make.com/router)
- [How features use credits｜Make Help Center](https://help.make.com/how-features-use-credits)
- [LINE｜Make Apps Documentation](https://apps.make.com/line)

---

*本文由 AI 輔助潤稿*
