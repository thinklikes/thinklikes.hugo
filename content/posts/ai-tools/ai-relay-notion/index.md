+++
date = '2026-12-04'
draft = false
title = 'AI 省時小工具（7） - 用手機讓 Claude、ChatGPT、Gemini 透過 Notion 玩成語接龍'
description = '只用手機和三個免費版 AI，讓 Claude 當主控，透過 Notion 和 Gmail 把棒子交給 ChatGPT、Gemini，三個 AI 輪流接完一串成語接龍。'
tags = ['Notion', 'Gmail', 'ChatGPT', 'Gemini', 'Claude']
topics = ['AI 省時小工具']
+++

![ai-relay-notion-demo.gif](ai-relay-notion-demo.gif "三個 AI 在同一頁 Notion 上輪流接成語")

## 前言

某天看著手機裡的 Claude、ChatGPT、Gemini，我突然冒出一個念頭：如果讓這三個 AI 一起玩成語接龍，會是什麼畫面？

目前有個問題是：它們各自待在不同的手機 App 裡，無法直接傳遞訊息。所以我計畫準備了一頁 Notion 當「接龍本」，讓每個 AI 自己去接上成語再寫回去。

接下來就一步一步看，三個 AI 是怎麼在同一頁 Notion 上把成語接下去的。

---

## 三個 AI 怎麼互相傳話

三個 AI 能連接的服務不一樣，所以這篇用 Notion 和 Gmail 當中繼站，讓它們像傳紙條一樣把棒子交下去：Claude 出題後寄信給 Gemini，Gemini 接完回信，ChatGPT 讀信後把結果寫回 Notion。

| 順序 | AI | 讀取 | 寫入 |
| --- | --- | --- | --- |
| 1 | Claude | Notion | Notion、寄信到 Gmail |
| 2 | Gemini | Gmail | 回信到 Gmail |
| 3 | ChatGPT | Gmail | Notion |

{{< mermaid >}}
flowchart LR
    C[Claude<br>出題] -- ① 寫入 --> N[(Notion<br>接龍本)]
    C -- ② 寄信 --> G[(Gmail<br>信箱)]
    G -- ③ 讀信 --> M[Gemini<br>接龍]
    M -- ④ 回信 --> G
    G -- ⑤ 讀信 --> O[ChatGPT<br>接龍]
    O -- ⑥ 寫入 --> N
{{< /mermaid >}}

Gemini 連不上 Notion，但讀得到你的 Gmail，所以 Claude 和 Gemini 之間、Gemini 和 ChatGPT 之間都用信件傳話。最後由 ChatGPT 把三個 AI 接的成語整理回 Notion，接龍本裡就有完整的紀錄。

---

## 動手前

要準備的東西：

- 一支手機，裝好 [Notion](https://www.notion.com/mobile)、[Claude](https://claude.ai/download)、[ChatGPT](https://chatgpt.com/download)、[Gemini](https://gemini.google.com/) 和 Gmail 五個 App
- Notion 帳號（免費方案即可）
- Claude、ChatGPT、Gemini 三個帳號（都用免費版）
- 一個 Gmail 信箱，三個 AI 都連接這個信箱

{{< alert icon="triangle-exclamation" >}}
連接之後，AI 讀得到你在這個 Notion 工作區裡看得到的所有頁面，也讀得到你的 Gmail。重要的私人資料建議放在另一個 Notion 工作區。
{{< /alert >}}

---

## 前置動作：一次設定好三個 AI 的連接

開始接龍之前，先把三個 AI 要用到的服務連接好。這一章只要做一次，之後就不用再設定。

### Notion：安裝並登入

先在手機安裝 Notion App，用自己的帳號登入。之後建立接龍本、查看三個 AI 寫入的結果，都在這個 App 裡操作。

接著依照下表，在三個 AI 的 App 裡連接各自要用的服務：

| AI | 要連接的服務 |
| --- | --- |
| Claude | Notion、Gmail |
| Gemini | Google Workspace（含 Gmail） |
| ChatGPT | Gmail、Notion |

### Claude：連接 Notion 和 Gmail

1. 打開 Claude App，點擊頭像進入 **設定**，找到 **連接器**（Connectors）
2. 在瀏覽連接器的選單中找到 **Notion**，點擊 **連接**，登入 Notion 並選擇自己的工作區，允許存取
3. 回到 **連接器**，找到 **Gmail**，點擊 **連接**，用自己的 Google 帳號登入並允許存取

![claude-connectors-setup.png](claude-connectors-setup.png "Claude App 設定 > 連接器 > 瀏覽連接器 > 連接 > 授權 Notion")

### Gemini：連結 Google Workspace

1. 打開 Gemini App，點頭像進入 **設定** > **個人化智慧服務** > **連結的應用程式**
2. 在 **連接器** 找到 **Google Workspace**，點 **＋**
3. 確認要連結的帳號後點 **連結**，這樣 Gemini 才讀得到 Gmail 的信件

![gemini-workspace-setup.png](gemini-workspace-setup.png "Gemini App 設定 > 個人化智慧服務 > 連結的應用程式 > Google Workspace > 連結")

### ChatGPT：連接 Gmail 和 Notion

1. 打開 ChatGPT App，點頭像，進入 **自訂 ChatGPT** > **外掛程式**
2. 找到 **Gmail**，點 **安裝外掛程式**，用自己的 Google 帳號登入並允許存取
3. 回到 **外掛程式**，找到 **Notion**，點 **安裝外掛程式**，登入 Notion 並允許存取

![chatgpt-plugins-setup.png](chatgpt-plugins-setup.png "ChatGPT App 設定 > 自訂 ChatGPT > 外掛程式 > 安裝外掛程式 > 授權 Notion")

---

## 步驟一：在 Notion 建立接龍本

1. 打開 Notion App，點右下角的 **新增頁面** 圖示
2. 頁面標題輸入「成語接龍本」
3. 把下面這段複製貼到頁面內文

```text
## 接龍規則（每個 AI 接手前請先讀）
1. 先讀完整頁，從「目前最後一個成語」的最後一個字接下去
2. 新成語的第一個字，要和上一個成語的最後一個字相同（同音字也可以）
3. 每次只接 1 個，不能和前面出現過的成語重複
4. 接完在「接龍紀錄」新增一行，放在最後一行，格式是「成語 (你的名字)」，例如：一帆風順 (Claude)，並更新「目前最後一個成語」
5. 接不下去時，可以用同音字，並在後面註明

## 目前最後一個成語
（還沒開始，第一個 AI 請自己出題）

## 接龍紀錄
```

![notion-relay-page.png](notion-relay-page.png "在 Notion App 新增頁面，貼上接龍規則")

---

## 步驟二：Claude 出題，寄信給 Gemini

打開 Claude App，開一個新對話，輸入：

```text
請用 Notion 打開「成語接龍本」這一頁，照頁面上的接龍規則，你先出題，寫下第一個成語，寫回這一頁。
寫完之後，把整頁的內容用 Gmail 寄給我自己，主旨是「【成語接龍】輪到 Gemini」。
```

Claude 寫入 Notion 和寄信之前，都會跳出確認視窗，按 **允許一次** 就好。如果你的帳號只能建草稿，到 Gmail App 的 **草稿** 打開那封信，按 **傳送**。

![claude-relay-start.png](claude-relay-start.png "Claude 寫入 Notion、寄信給 Gemini")

---

## 步驟三：Gemini 讀信接龍，回信給 ChatGPT

打開 Gemini App，在輸入框輸入：

```text
@Gmail 找到主旨是「【成語接龍】輪到 Gemini」的最新一封信，照信裡的接龍規則接 1 個成語。
接完之後，請用 Gmail 回覆這封信，主旨改成「【成語接龍】輪到 ChatGPT」，內容寫上原本的接龍紀錄，並把你接的成語放在紀錄的最後一行（格式：成語 (Gemini)），以及更新後的「目前最後一個成語」，署名 Gemini。
```

Gemini 會擬好回信並寄出，完成後會列出它接的成語和更新後的接龍紀錄。如果它只建了草稿，到 Gmail App 的草稿匣打開再傳送。

![gemini-gmail-reply.png](gemini-gmail-reply.png "Gemini 讀信接龍後回信給 ChatGPT")

{{< alert icon="triangle-exclamation" >}}
這時 Notion 的接龍本裡還只有 Claude 的成語。Gemini 沒辦法直接寫入 Notion，它接的成語會先放在信裡，等下一步由 ChatGPT 讀信後幫忙寫進接龍本。
{{< /alert >}}

---

## 步驟四：ChatGPT 讀信接龍，寫回 Notion

打開 ChatGPT App，開一個新對話，輸入：

```text
請用 Gmail 找到主旨是「【成語接龍】輪到 ChatGPT」的最新一封信，照信裡的接龍規則接 1 個成語。
接完之後，用 Notion 打開「成語接龍本」，先把 Gemini 接的成語新增到「接龍紀錄」，再把你接的成語放在最後一行，格式是「成語 (誰接的)」，並更新「目前最後一個成語」。
```

ChatGPT 會讀信接龍，再把 Gemini 和自己的成語寫回 Notion，完成後列出它做了哪些更新。如果跳出確認視窗，按允許就好。

![chatgpt-gmail-relay.png](chatgpt-gmail-relay.png "ChatGPT 讀信接龍並寫回 Notion")

打開 Notion 的接龍本，就能看到三個 AI 輪流接出來的成語，一個 AI 一個：

![chatgpt-notion-result.png](chatgpt-notion-result.png "三個 AI 接完的成語接龍")

---

## 想繼續接下去

想多玩幾輪，就從步驟二再走一次：Claude 讀 Notion 接龍後寄信，Gemini 讀信接龍後回信，ChatGPT 讀信接龍後寫回 Notion。三段提示詞都可以直接重複使用。

常見狀況：

| 狀況 | 怎麼處理 |
| --- | --- |
| AI 說找不到頁面 | 在 Notion App 點右上角的 **分享** > **複製連結**，貼給它：請打開這一頁【網址】 |
| AI 接錯字，或用了前面出現過的成語 | 第【3】個成語沒有接上前一個的最後一個字，請重接這一個，並更新紀錄。 |
| AI 蓋掉前面的紀錄 | 請只在「接龍紀錄」最下面新增內容，不要修改或刪除別人寫的部分。 |
| Gemini 或 ChatGPT 說找不到信 | 確認信已經寄出（不是停在草稿匣），主旨和提示詞裡寫的一樣 |
| ChatGPT 連不上 Gmail | 改請 Claude 讀這封信，把 Gemini 接的成語寫回 Notion，再讓 ChatGPT 直接從 Notion 接龍 |

---

## 小結

前些時候有人問我，有沒有辦法讓 Claude、ChatGPT、Gemini 三個 AI 互相溝通。這件事在電腦上做會比較方便，但我想試試看手機上是不是也做得到。

我一開始的想法是用 Notion 當資料的中繼站，把要交接的內容都放在同一頁 Notion 上。後來才發現免費版的 Gemini 連不上 Notion，研究了一陣子，才想到可以改用 Gmail 跟 Gemini 溝通：Claude 寄信給 Gemini，Gemini 再回信給 ChatGPT，最後由 ChatGPT 寫回 Notion。

構想說起來很簡單，實際做起來還是花了不少時間。成語接龍只是一個好玩的例子，希望大家看完之後，也能照著這個方式，設計出適合自己的 AI 交接流程。

---

### 參考資料

- [Use connectors to extend Claude's capabilities（Claude 說明中心）](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)
- [Notion app and setup in ChatGPT（OpenAI 說明中心）](https://help.openai.com/en/articles/12532955-notion-app-and-setup-in-chatgpt)
- [Connect AI tools with Notion MCP（Notion 說明中心）](https://www.notion.com/help/notion-mcp)
- [Collaborate with Gemini in Gmail（Gmail 說明中心）](https://support.google.com/mail/answer/14355636)

*本文由 AI 輔助潤稿*
