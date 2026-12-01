+++
date = '2026-11-30'
draft = false
title = 'AI 省時小工具（4） - 用 Gemini Storybook 免費做一本繪本電子書'
description = '用 Google Gemini 的 Storybook，輸入一段描述就能產生一本 10 頁的繪本，有插圖、文字和朗讀，免費帳號就能用，還能直接下載成 PDF。'
tags = ['Gemini', 'Storybook', '繪本', '電子書']
topics = ['AI 省時小工具']
+++

![gemini-storybook-cover.jpg](gemini-storybook-cover.jpg "用 Gemini Storybook 做好的繪本封面")

## 前言

Gemini Storybook 是 Google Gemini 裡的一個功能，輸入一段描述，它會一次產生整本繪本的故事、插圖和朗讀語音，大約 10 頁，每頁一張插圖搭配一兩句文字。免費帳號就能使用，做好之後可以直接下載成 PDF。

這篇用一隻黑頭凱克鸚鵡當主角，示範怎麼做出一本可愛、溫暖的動物繪本。

整個流程是這樣：

1. 用一段話產生繪本
2. 修改不滿意的地方
3. 下載成 PDF

---

## 動手前

請先準備好：

- 一個 Google 帳號，用來登入 Gemini
- 一台電腦，建議使用電腦操作較為順暢

---

## 步驟一：用一段話產生繪本

1. 用電腦打開 [Gemini Storybook](https://gemini.google.com/gem/storybook)，登入 Google 帳號。免費帳號就能使用
2. 在輸入框貼上下面這段提示詞，把【】的地方換成自己的內容

```text
請用繁體中文做一本給【3 到 6 歲小朋友】的繪本。
主角：【一隻愛吃飯的黑頭凱克鸚鵡小麥】
故事：【小鸚鵡每天開心玩耍吃飯睡覺，在太陽下曬太陽，天氣熱時愛玩水，最後羽毛長得很漂亮，讓森林裡的其他動物好羨慕】
畫風：溫暖的水彩繪本風格，柔和的色調，線條圓潤，可愛溫馨。
每頁文字一到兩句，簡單、好念。
```

提示詞裡要寫「請用繁體中文」，沒寫的話，故事預設會用英文產生。

![gemini-storybook-result.png](gemini-storybook-result.png "Gemini Storybook 產生的繪本")

產生好的繪本可以點上方的箭頭一頁一頁翻閱：

![gemini-storybook-flip.gif](gemini-storybook-flip.gif "翻閱 Gemini Storybook 做好的繪本")

---

## 步驟二：修改不滿意的地方

產生之後，可以直接在對話框請 Gemini 修改故事、插圖或文字。

| 狀況 | 複製這句貼給 Gemini |
| --- | --- |
| 出現英文或簡體字 | 請把整本書的文字都改成繁體中文。 |
| 某一頁的圖不滿意 | 請重畫第【3】頁的插圖，【小鸚鵡要在畫面中間，表情是開心的】。 |
| 角色長得前後不一樣 | 請讓每一頁的主角外型保持一致，和第 1 頁相同。 |
| 肢體不自然，例如多一隻腳、翅膀位置奇怪 | 第【4】頁的小鸚鵡多了一隻腳，翅膀位置也不對，請重畫這一頁，鸚鵡只有兩隻腳，翅膀在身體兩側。 |
| 句子太長 | 請把每一頁的文字縮短成一句，適合唸給小朋友聽。 |
| 想讓角色像自己的寵物 | 先按輸入框左邊的 **+** 上傳寵物照片，再輸入：請照這張照片畫出主角，重畫第【5】頁。 |

{{< alert icon="triangle-exclamation" >}}
角色請自己設計，不要要求 AI 畫出現有卡通或品牌的角色，拿來販售可能侵害著作權。
{{< /alert >}}

---

## 步驟三：下載成 PDF

1. 在繪本右上角點 **下載** 圖示，繪本會下載成 PDF 檔
2. 打開 PDF 從頭到尾看一次，確認每一頁的圖和文字都完整

![gemini-storybook-download.png](gemini-storybook-download.png "繪本右上角的下載圖示")

---

## 小結

以免費版的模型來說，產生的品質已經相當好，只是偶爾會有一些小問題，例如鸚鵡多出第三隻腳，或翅膀的位置怪怪的。不過來回修正了幾輪，額度都還夠用，很適合跟小朋友一起創作。

做好的 PDF 可以自己留著唸給小朋友聽，也可以送人；想拿來販售的話，可以上架到 [Portaly](https://portaly.cc/) 這類多連結工具，買家付款後就能自動拿到檔案。對創作者來說，Portaly 是一個不錯的變現管道。

---

### 參考資料

- [Gemini Storybook](https://gemini.google.com/gem/storybook)

*本文由 AI 輔助潤稿*
