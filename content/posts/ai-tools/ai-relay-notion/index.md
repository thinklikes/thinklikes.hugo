+++
date = '2026-12-04'
draft = false
title = 'AI 省時小工具（8） - 免費額度用完也不中斷：讓三個 AI 輪流幫你排好一趟旅行'
description = '用一頁 Notion 當交接本，讓 Claude、ChatGPT、Gemini 的免費版輪流接手同一份旅遊行程，一個額度用完就換下一個，進度不會斷。'
tags = ['Notion', 'ChatGPT', 'Gemini', 'Claude']
topics = ['AI 省時小工具']
+++

![ai-relay-notion-demo.gif](ai-relay-notion-demo.gif "三個 AI 輪流在同一頁 Notion 上接手行程")
<!-- 錄影：同一頁 Notion「台南三天兩夜」的交接本，先看到 Claude 寫好的行程初稿，接著 Gemini 透過 Gmail 回信補上交通時間（可帶到收件匣一眼），最後 ChatGPT 整理成出發前清單。可以加速播放，30 秒內為佳 -->

## 前言

上面這段畫面是一份台南三天兩夜的家庭行程，從空白到排好，中間換了三個 AI：Claude 先排出初稿，Gemini 補上景點之間的交通時間，最後 ChatGPT 把整份行程整理成出發前的待辦清單。三個 AI 用的都是免費版，資料全部寫在同一頁 Notion 上。

免費版的 AI 都有使用量的上限，聊到一半跳出「已達上限」，就要等一段時間才能繼續。這時候如果換一個 AI，通常要把前面聊過的內容重新講一次。這篇的做法是準備一頁 Notion 當「交接本」：每個 AI 做完自己的部分，就把結果寫回這一頁；下一個 AI 接手時，先讀這一頁就知道做到哪裡。

【作者補：自己為什麼開始這樣用，例如哪一次聊到一半額度用完】

這篇用旅遊行程當範例，換成活動企劃、搬家清單、讀書計畫也是一樣的做法。第一次設定大約需要 20 分鐘，之後每次換手只要一句話。

---

## 動手前

要準備的東西：

- 一台電腦（第一次連接 Notion 的設定在電腦網頁上操作較為順暢）
- Notion 帳號（免費方案即可）
- ChatGPT、Gemini、Claude 三個帳號（都用免費版）
- 一個 Gmail 信箱（Gemini 接手時用來收交接本）

三個 AI 和 Notion 的連接方式不一樣：

| AI | 怎麼讀寫 Notion | 免費版可用 |
| --- | --- | --- |
| Claude | 連接器（Connectors）直接讀寫 | 可以 |
| ChatGPT | 外掛（Plugins）直接讀寫 | 可以 |
| Gemini | 沒有 Notion 連接，改用 Gmail 收發交接本 | 可以 |

Gemini 目前沒有可以連接 Notion 的功能，但它讀得到你的 Gmail。所以輪到 Gemini 的時候，改成用信件交接：Claude 把交接本寄到你的信箱，Gemini 從信箱讀出來接手，做完再回信；最後由 Claude 把回信內容寫回 Notion。全程不用複製貼上，你只要在 Gmail 按幾次「傳送」。

---

## 步驟一：在 Notion 建立交接本

1. 登入 [Notion](https://www.notion.so/)，在左側欄點 **新增頁面**（New page）
2. 頁面標題輸入「交接本：【台南三天兩夜】」
3. 把下面這段複製貼到頁面內文，再把【】裡的內容換成自己的需求

```text
## 交接規則（每個 AI 接手前請先讀）
1. 先讀完整頁，再開始工作
2. 只做「下一步」寫的事情，做完把結果寫在「工作紀錄」最下面，標上自己的名字
3. 更新「目前進度」和「下一步」，讓下一個 AI 知道要接什麼

## 目標
【規劃台南三天兩夜的家庭旅行，兩大一小（小孩 6 歲），開車自駕，預算每人 5,000 元，不要太趕】

## 目前進度
還沒開始

## 下一步
排出三天的行程初稿，每天上午、下午、晚上各一個安排

## 工作紀錄
```

![notion-relay-page.png](notion-relay-page.png "建好的交接本")
<!-- 截圖：Notion 裡建好的「交接本：台南三天兩夜」頁面，看得到交接規則、目標、目前進度、下一步、工作紀錄五個區塊 -->

{{< alert icon="triangle-exclamation" >}}
連接之後，AI 讀得到你在這個 Notion 工作區裡看得到的所有頁面，不只交接本。重要的私人資料建議放在另一個工作區，交接本裡也不要寫身分證字號、密碼、信用卡號這類資料。
{{< /alert >}}

---

## 步驟二：Claude 連接 Notion，排出初稿

先在 Claude 打開 Notion 連接器：

1. 登入 [Claude](https://claude.ai/)，點左側欄的 **Customize**，進入 **Connectors**
2. 搜尋「Notion」，點 **Connect**
3. 跳到 Notion 的授權頁面，選擇自己的工作區，按 **允許存取**（Allow access）

![claude-connectors-notion.png](claude-connectors-notion.png "在 Claude 的 Connectors 找到 Notion")
<!-- 截圖：Claude 的 Customize > Connectors 頁面，搜尋 Notion 的結果，紅框標出 Connect 按鈕 -->

連接好之後，開一個新對話，輸入：

```text
請用 Notion 打開「交接本：【台南三天兩夜】」這一頁，照頁面上的交接規則，完成「下一步」寫的事情，把結果寫回這一頁。
```

Claude 要寫入 Notion 之前，會跳出確認視窗，按 **允許** 就好。寫完之後回到 Notion，就會看到工作紀錄多了一段行程初稿，「目前進度」和「下一步」也更新了。

![claude-notion-allow.png](claude-notion-allow.png "Claude 寫入 Notion 前的確認視窗")
<!-- 截圖：Claude 對話中要寫入 Notion 時跳出的確認視窗，紅框標出允許的按鈕 -->

如果對話框沒有用到 Notion，可以點輸入框左邊的 **+**，在 **Connectors** 裡確認 Notion 的開關是打開的。

---

## 步驟三：Gemini 用信件接手，補交通時間

這一步分成三段：Claude 寄出交接本、Gemini 讀信接手並回信、Claude 把回信寫回 Notion。

### 3-1：請 Claude 把交接本寄到你的信箱

1. 在 Claude 的 **Customize** > **Connectors** 找到 **Gmail**，按 **Connect**，用自己的 Google 帳號登入並允許存取
2. 回到步驟二的對話，輸入：

```text
請把「交接本：【台南三天兩夜】」整頁的內容，用 Gmail 寫成一封信寄給我自己，主旨是「【交接本】台南三天兩夜」。
```

3. Claude 寄信前會跳出確認視窗，按 **Allow once**（允許一次）就會直接寄出。如果你的帳號只能建草稿，到 Gmail 的 **草稿** 打開那封信，按 **傳送**

![claude-gmail-handoff.png](claude-gmail-handoff.png "Claude 建好的交接本信件")
<!-- 截圖：Gmail 收件匣裡主旨「【交接本】台南三天兩夜」的信件，內容是交接本全文（Email 請打馬賽克） -->

### 3-2：Gemini 讀信接手，做完回信

1. 打開 [Gemini](https://gemini.google.com/)，第一次使用時到 **設定** > **連結的應用程式**（Connected Apps），確認 **Google Workspace** 是開啟的
2. 在輸入框輸入：

```text
@Gmail 找到主旨是「【交接本】台南三天兩夜」的最新一封信，照信裡的交接規則接手。這次的工作是：用 Google 地圖查每天景點之間的開車時間，標在行程裡，太趕的地方請調整。
做完之後，請用 Gmail 回覆這封信，回信內容只寫要新增到「工作紀錄」的部分，以及更新後的「目前進度」和「下一步」，署名 Gemini。
```

3. Gemini 會先顯示回信的內容，確認沒問題後按 **傳送**。如果它只建了草稿，同樣到 Gmail 的草稿匣打開再傳送

![gemini-gmail-reply.png](gemini-gmail-reply.png "Gemini 讀完交接本後準備回信")
<!-- 截圖：Gemini 對話中，讀取 Gmail 交接本後顯示的回信內容，紅框標出傳送按鈕（Email 請打馬賽克） -->

### 3-3：請 Claude 把 Gemini 的回信寫回 Notion

回到 Claude，輸入：

```text
請用 Gmail 找到主旨「【交接本】台南三天兩夜」裡 Gemini 的最新回信，把內容寫回 Notion 的交接本：新增到「工作紀錄」最下面，並更新「目前進度」和「下一步」。
```

寫完之後打開 Notion，就會看到工作紀錄多了 Gemini 的那一段。

---

## 步驟四：ChatGPT 連接 Notion，整理成清單

先在 ChatGPT 打開 Notion 外掛：

1. 登入 [ChatGPT](https://chatgpt.com/)，點左下角的帳號名稱，進入 **設定**（Settings）
2. 點 **外掛**（Plugins），找到 Notion，按 **連接**（Connect）
3. 跳到 Notion 的授權頁面，選擇自己的工作區並允許存取

![chatgpt-plugins-notion.png](chatgpt-plugins-notion.png "在 ChatGPT 設定的外掛找到 Notion")
<!-- 截圖：ChatGPT 設定裡的外掛（Plugins）頁面，紅框標出 Notion 與連接按鈕 -->

連接好之後，開一個新對話，輸入：

```text
請用 Notion 打開「交接本：【台南三天兩夜】」這一頁，照頁面上的交接規則接手。這次的工作是：把整份行程整理成出發前的待辦清單（要訂的住宿、要買的門票、要帶的東西），寫回這一頁。
```

ChatGPT 要寫入 Notion 時，同樣會先請你確認。

![chatgpt-notion-result.png](chatgpt-notion-result.png "ChatGPT 把待辦清單寫回 Notion")
<!-- 截圖：ChatGPT 對話中顯示已讀取並更新 Notion 頁面的回覆，或 Notion 工作紀錄裡 ChatGPT 寫入的待辦清單 -->

如果 ChatGPT 回覆說沒辦法寫入，就請它把結果直接回覆在對話裡，再請 Claude 寫回 Notion，或自己複製貼到「工作紀錄」最下面。

---

## 之後換手只要一句話

設定完成之後，任何一個 AI 額度用完，就換下一個，丟給它同一句話：

```text
請用 Notion 打開「交接本：【頁面名稱】」，照交接規則接手。
```

輪到 Gemini 時，照步驟三的三句話走一次：Claude 寄信、Gemini 讀信回信、Claude 寫回 Notion。

| 狀況 | 怎麼處理 |
| --- | --- |
| AI 說找不到頁面 | 把 Notion 頁面的網址貼給它：請打開這一頁【網址】 |
| AI 沒有照交接規則，直接蓋掉前面的內容 | 請只在「工作紀錄」最下面新增內容，不要修改或刪除別人寫的部分。 |
| 工作紀錄太長，AI 讀得很慢 | 請把工作紀錄整理成一段摘要，放在「目前進度」，舊的紀錄移到頁面最下面的「封存」區塊。 |
| Gemini 說找不到信 | 確認信已經寄出（不是停在草稿匣），並在 Gemini 的連結的應用程式裡開啟 Google Workspace |
| 不知道該換哪一個 | 哪一個還有額度就用哪一個，交接本會告訴它做到哪裡 |

---

## 小結

【作者補：實際用下來的心得，例如三個 AI 各自擅長什麼、哪個最先用完額度】

---

### 參考資料

- [Notion app and setup in ChatGPT（OpenAI 說明中心）](https://help.openai.com/en/articles/12532955-notion-app-and-setup-in-chatgpt)
- [Use Notion pages in ChatGPT（Notion 說明中心）](https://www.notion.com/help/use-notion-pages-in-chatgpt)
- [Use connectors to extend Claude's capabilities（Claude 說明中心）](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)
- [Connect AI tools with Notion MCP（Notion 說明中心）](https://www.notion.com/help/notion-mcp)

*本文由 AI 輔助潤稿*
