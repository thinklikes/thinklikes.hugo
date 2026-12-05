+++
date = '2026-12-04'
draft = false
title = 'AI 省時小工具（8） - 免費額度用完也不中斷：用手機讓三個 AI 輪流幫你排好一趟旅行'
description = '只用手機，讓 Claude 當主控，透過 Notion 和 Gmail 把工作交給 Gemini、ChatGPT 接手，三個免費版 AI 輪流排好一份旅遊行程，進度不會斷。'
tags = ['Notion', 'Gmail', 'ChatGPT', 'Gemini', 'Claude']
topics = ['AI 省時小工具']
+++

![ai-relay-notion-demo.gif](ai-relay-notion-demo.gif "三個 AI 在手機上輪流接手同一份行程")
<!-- 錄影（手機直式）：Notion App 裡「交接本：台南三天兩夜」從空白到出現 Claude 的行程初稿，切到 Gmail 看到 Gemini 的回信，再回到 Notion 看到交通時間和 ChatGPT 的出發前清單。可以加速播放，30 秒內為佳 -->

## 前言

上面這段畫面是一份台南三天兩夜的家庭行程，從空白到排好，中間換了三個 AI：Claude 先排出初稿，Gemini 補上景點之間的交通時間，最後 ChatGPT 把整份行程整理成出發前的待辦清單。三個 AI 用的都是免費版，全程在手機上操作，資料都寫在同一頁 Notion 上。

免費版的 AI 都有使用量的上限，聊到一半跳出「已達上限」，就要等一段時間才能繼續。這時候如果換一個 AI，通常要把前面聊過的內容重新講一次。這篇的做法是準備一頁 Notion 當「交接本」：每個 AI 做完自己的部分，就把結果寫回這一頁；下一個 AI 接手時，先讀這一頁就知道做到哪裡。

【作者補：自己為什麼開始這樣用，例如哪一次聊到一半額度用完】

這篇用旅遊行程當範例，換成活動企劃、搬家清單、讀書計畫也是一樣的做法。第一次設定大約需要 20 分鐘，之後每次換手只要一句話。

---

## 三個 AI 怎麼互相傳話

三個 AI 能連接的服務不一樣，所以這篇讓其中一個當「主控」，負責在 Notion 和 Gmail 之間搬資料：

| AI | 角色 | Notion | Gmail |
| --- | --- | --- | --- |
| Claude | 主控 | 讀寫 | 讀寫 |
| ChatGPT | 幫手 | 讀寫 | 不需要 |
| Gemini | 幫手 | 連不上 | 讀寫 |

{{< mermaid >}}
flowchart LR
    N[(Notion<br>交接本)]
    G[(Gmail<br>信箱)]
    C[Claude<br>主控]
    O[ChatGPT<br>幫手]
    M[Gemini<br>幫手]
    C <-- 讀寫 --> N
    C <-- 寄信／讀信 --> G
    O <-- 讀寫 --> N
    M <-- 讀信／回信 --> G
{{< /mermaid >}}

Gemini 連不上 Notion，但讀得到你的 Gmail。所以輪到 Gemini 的時候，由 Claude 把交接本寄到你的信箱，Gemini 讀信接手、做完回信，Claude 再把回信寫回 Notion。ChatGPT 可以直接讀寫 Notion，不用經過信箱。

如果主控 Claude 的額度用完了，可以先讓 ChatGPT 接著在 Notion 上工作，等 Claude 的額度恢復再輪到 Gemini。

---

## 動手前

要準備的東西：

- 一支手機，裝好 [Notion](https://www.notion.com/mobile)、[Claude](https://claude.ai/download)、[ChatGPT](https://chatgpt.com/download)、[Gemini](https://gemini.google.com/) 和 Gmail 五個 App
- Notion 帳號（免費方案即可）
- Claude、ChatGPT、Gemini 三個帳號（都用免費版）
- 一個 Gmail 信箱，Gemini 要用同一個 Google 帳號登入

{{< alert icon="triangle-exclamation" >}}
連接之後，AI 讀得到你在這個 Notion 工作區裡看得到的所有頁面，也讀得到你的 Gmail。重要的私人資料建議放在另一個 Notion 工作區，交接本裡也不要寫身分證字號、密碼、信用卡號這類資料。
{{< /alert >}}

---

## 步驟一：在 Notion 建立交接本

1. 打開 Notion App，點右下角的 **新增頁面** 圖示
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

![notion-relay-page.png](notion-relay-page.png "在 Notion App 建好的交接本")
<!-- 截圖（手機）：Notion App 裡建好的「交接本：台南三天兩夜」頁面，看得到交接規則、目標、目前進度、下一步、工作紀錄 -->

---

## 步驟二：設定主控 Claude，排出初稿

先在 Claude 連接 Notion 和 Gmail：

1. 打開 Claude App，點左上角的選單，進入 **設定**，找到 **Connectors**（連接器）
2. 找到 **Notion**，點 **Connect**，登入 Notion 並選擇自己的工作區，按 **允許存取**
3. 回到 Connectors，找到 **Gmail**，點 **Connect**，用自己的 Google 帳號登入並允許存取

![claude-connectors-mobile.png](claude-connectors-mobile.png "在 Claude App 連接 Notion 和 Gmail")
<!-- 截圖（手機）：Claude App 的 Connectors 頁面，Notion 和 Gmail 都顯示已連接，紅框標出這兩個（Email 請打馬賽克） -->

連接好之後，開一個新對話，輸入：

```text
請用 Notion 打開「交接本：【台南三天兩夜】」這一頁，照頁面上的交接規則，完成「下一步」寫的事情，把結果寫回這一頁。
```

Claude 要寫入 Notion 之前，會跳出確認視窗，按 **Allow once**（允許一次）就好。寫完之後打開 Notion App，就會看到工作紀錄多了一段行程初稿，「目前進度」和「下一步」也更新了。

![claude-notion-allow.png](claude-notion-allow.png "Claude 寫入 Notion 前的確認視窗")
<!-- 截圖（手機）：Claude App 對話中要寫入 Notion 時跳出的確認視窗，紅框標出 Allow once -->

---

## 步驟三：Claude 把交接本寄給 Gemini

在同一個 Claude 對話裡接著輸入：

```text
請把「交接本：【台南三天兩夜】」整頁的內容，用 Gmail 寄給我自己，主旨是「【交接本】台南三天兩夜」。下一步請寫：用 Google 地圖查每天景點之間的開車時間，標在行程裡，太趕的地方請調整。
```

Claude 寄信前會跳出確認視窗，按 **Allow once** 就會直接寄出。如果你的帳號只能建草稿，到 Gmail App 的 **草稿** 打開那封信，按 **傳送**。

![claude-gmail-handoff.png](claude-gmail-handoff.png "Gmail 收到的交接本")
<!-- 截圖（手機）：Gmail App 收件匣裡主旨「【交接本】台南三天兩夜」的信（Email 請打馬賽克） -->

---

## 步驟四：Gemini 讀信接手，做完回信

1. 打開 Gemini App，第一次使用時點右上角的頭像，進入 **設定** > **連結的應用程式**，確認 **Google Workspace** 是開啟的
2. 在輸入框輸入：

```text
@Gmail 找到主旨是「【交接本】台南三天兩夜」的最新一封信，照信裡的交接規則接手，完成「下一步」寫的事情。
做完之後，請用 Gmail 回覆這封信，回信內容只寫要新增到「工作紀錄」的部分，以及更新後的「目前進度」和「下一步」，署名 Gemini。
```

3. Gemini 會先顯示回信的內容，確認沒問題後按 **傳送**。如果它只建了草稿，同樣到 Gmail App 的草稿匣打開再傳送

![gemini-gmail-reply.png](gemini-gmail-reply.png "Gemini 讀完交接本後準備回信")
<!-- 截圖（手機）：Gemini App 對話中，讀取 Gmail 交接本後顯示的回信內容，紅框標出傳送按鈕（Email 請打馬賽克） -->

---

## 步驟五：主控 Claude 把回信寫回 Notion

回到 Claude App，輸入：

```text
請用 Gmail 找到主旨「【交接本】台南三天兩夜」裡 Gemini 的最新回信，把內容寫回 Notion 的交接本：新增到「工作紀錄」最下面，並更新「目前進度」和「下一步」。下一步請寫：把整份行程整理成出發前的待辦清單（要訂的住宿、要買的門票、要帶的東西）。
```

寫完之後打開 Notion App，就會看到工作紀錄多了 Gemini 的那一段。

---

## 步驟六：ChatGPT 直接在 Notion 接手

先在 ChatGPT 連接 Notion：

1. 打開 ChatGPT App，點左上角的選單，再點自己的名稱進入 **設定**
2. 點 **外掛**（Plugins），找到 **Notion**，點 **連接**，登入 Notion 並允許存取

![chatgpt-plugins-notion.png](chatgpt-plugins-notion.png "在 ChatGPT App 連接 Notion")
<!-- 截圖（手機）：ChatGPT App 設定裡的外掛（Plugins）頁面，紅框標出 Notion 與連接按鈕 -->

連接好之後，開一個新對話，輸入：

```text
請用 Notion 打開「交接本：【台南三天兩夜】」這一頁，照頁面上的交接規則接手，完成「下一步」寫的事情，寫回這一頁。
```

ChatGPT 要寫入 Notion 時，同樣會先請你確認。完成之後，交接本裡就有一份從初稿、交通時間到出發前清單的完整行程。

![chatgpt-notion-result.png](chatgpt-notion-result.png "ChatGPT 把待辦清單寫回 Notion")
<!-- 截圖（手機）：Notion App 交接本的工作紀錄裡，ChatGPT 寫入的出發前待辦清單 -->

---

## 之後換手只要一句話

設定完成之後，換手時對下一個 AI 說一句話就好：

| 輪到誰 | 說什麼 |
| --- | --- |
| Claude 或 ChatGPT | 請用 Notion 打開「交接本：【頁面名稱】」，照交接規則接手。 |
| Gemini | 先請 Claude 用 Gmail 把交接本寄給你，再對 Gemini 說：@Gmail 找到主旨「【交接本】【頁面名稱】」的最新一封信，照交接規則接手，做完回信。最後請 Claude 把回信寫回 Notion。 |

常見狀況：

| 狀況 | 怎麼處理 |
| --- | --- |
| AI 說找不到頁面 | 在 Notion App 點右上角的 **分享** > **複製連結**，貼給它：請打開這一頁【網址】 |
| AI 沒有照交接規則，直接蓋掉前面的內容 | 請只在「工作紀錄」最下面新增內容，不要修改或刪除別人寫的部分。 |
| Gemini 說找不到信 | 確認信已經寄出（不是停在草稿匣），並在 Gemini 的連結的應用程式裡開啟 Google Workspace |
| ChatGPT 說沒辦法寫入 Notion | 請它把結果回覆在對話裡，再請 Claude 寫回 Notion |
| 工作紀錄太長，AI 讀得很慢 | 請把工作紀錄整理成一段摘要，放在「目前進度」，舊的紀錄移到頁面最下面的「封存」區塊。 |

---

## 小結

【作者補：實際用下來的心得，例如三個 AI 各自擅長什麼、哪個最先用完額度】

---

### 參考資料

- [Use connectors to extend Claude's capabilities（Claude 說明中心）](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)
- [Notion app and setup in ChatGPT（OpenAI 說明中心）](https://help.openai.com/en/articles/12532955-notion-app-and-setup-in-chatgpt)
- [Connect AI tools with Notion MCP（Notion 說明中心）](https://www.notion.com/help/notion-mcp)
- [Collaborate with Gemini in Gmail（Gmail 說明中心）](https://support.google.com/mail/answer/14355636)

*本文由 AI 輔助潤稿*
