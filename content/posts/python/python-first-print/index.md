+++
date = '2026-12-30T00:00:00+08:00'
draft = false
title = '用 AI 學 Python（1） - 打開 Colab，寫出第一行程式'
description = '完全沒寫過程式也能開始：用瀏覽器打開 Google Colab，不用安裝任何東西，寫出第一行 Python，並請 Colab 裡的 Gemini 當家教，最後印出一張文字生日卡。'
tags = ['Python', 'Google Colab', 'Gemini', '入門']
topics = ['用 AI 學 Python']
+++

看完這篇，你會在瀏覽器裡寫出五行 Python，讓畫面印出一張生日卡。

![colab-birthday-card-demo.png](colab-birthday-card-demo.png "五行 print 印出的文字生日卡")
<!-- 截圖：Colab 筆記本畫面，上方儲存格是步驟五的生日卡程式，下方是執行後印出的生日卡 -->

---

## 前言

這是「用 AI 學 Python」系列的第一個動手篇。為什麼要在 AI 時代學 Python、整個系列怎麼安排，寫在[第 0 篇](/posts/python/python-why-learn/)。

這篇從打開 Colab 開始，寫出第一行程式，並請 Gemini 當家教。

> 本文依據 2026 年 12 月 30 日查閱的 Google 官方資料，介面可能變動，請以實際畫面為準。

---

## 動手前

1. **電腦**：Colab 在手機上很難操作，請用電腦的瀏覽器（Chrome、Edge、Safari 都可以）。
2. **Google 帳號**：有 Gmail 就有 Google 帳號。寫好的程式會自動存在這個帳號的雲端硬碟。
3. **不用安裝任何東西**：Python 在 Google 的電腦上執行，你的電腦只負責顯示畫面。

這篇會出現的名詞只有五個：

| 名詞 | 意思 |
| --- | --- |
| Colab | Google 提供的免費網頁服務，可以在瀏覽器裡寫 Python 並執行 |
| 筆記本 | Colab 的檔案，一個筆記本裡可以放很多段程式 |
| 儲存格 | 筆記本裡的一個框框，程式寫在框框裡，一次執行一格 |
| print | Python 的指令，把括號裡的內容顯示在畫面上 |
| Gemini | Google 的 AI，Colab 裡面就有，可以直接問它問題 |

---

## 步驟一：打開 Colab，建立新的筆記本

1. 用電腦瀏覽器打開 [colab.research.google.com](https://colab.research.google.com)
2. 如果還沒登入，先用 Google 帳號登入
3. 在 Colab 首頁點 **新增筆記本**

![colab-new-notebook.png](colab-new-notebook.png "在 Colab 新增筆記本")

新的筆記本打開後，畫面上會有一個寫著「開始使用 AI 編寫或生成程式碼。」的框框，這就是儲存格。框框左邊的圓形播放按鈕是執行鍵。其他按鈕先不用管。

![colab-empty-cell.png](colab-empty-cell.png "空白的儲存格與左邊的執行鍵")

---

## 步驟二：寫第一行程式

1. 點一下空白的儲存格
2. 輸入下面這一行：

```python
print("你好")
```

3. 點儲存格左邊的執行鍵，或按鍵盤的 **Ctrl + Enter**（Mac 是 **Command + Enter**）

第一次執行要等幾秒，Colab 會先幫你連上 Google 的電腦。執行完，儲存格下方會出現「你好」。

![colab-first-print.png](colab-first-print.png "執行後下方出現「你好」")
<!-- 截圖：儲存格內是 print("你好")，下方輸出「你好」 -->

這一行裡有兩件事要記得：

- 要顯示的文字前後要加上引號 `"`，Python 才知道這是一段文字。
- 括號和引號都要用半形（英文輸入法打出來的）。如果打成全形的 `（` 或 `「`，執行時會出現紅色的錯誤訊息，這時先檢查括號和引號是不是半形。

打字時如果儲存格裡出現灰色的建議文字，那是 Colab 的 AI 在猜你要寫什麼。剛開始學的時候，建議自己把字打完，不要直接按 Tab 接受建議。

---

## 步驟三：多寫幾行，看程式怎麼跑

1. 把儲存格裡的內容改成下面三行：

```python
print("早安")
print("午安")
print("晚安")
```

2. 執行，下方會依序出現「早安」「午安」「晚安」
3. 把第一行和第三行對調，再執行一次，看看輸出的順序有沒有跟著變

![colab-three-lines.png](colab-three-lines.png "三行 print 依序輸出")
<!-- 截圖：左右拼成一張：左邊是早安午安晚安的程式與輸出，右邊是對調後的程式與輸出 -->

從這裡可以看出程式最基本的規則：**由上往下，一行一行執行**。你寫的順序，就是電腦做事的順序。

---

## 步驟四：請 Gemini 當你的家教

1. 點畫面下方的藍色星星圖示，打開 Gemini 的對話面板
2. 先貼上下面這段「家教開場白」，告訴 Gemini 你希望它怎麼教你。之後每次開新的對話，都可以先貼這一段

```text
我是完全沒學過程式的初學者，正在用 Colab 學 Python。
請用簡單的中文解釋，一次只講一個重點。
我問問題的時候，不要直接給我完整的程式，先給提示，等我自己試過，再告訴我哪裡不對。
```

3. 接著問它這一題：

```text
print("你好") 裡面，print 是什麼意思？為什麼「你好」前後要加引號？
```

![colab-gemini-tutor.png](colab-gemini-tutor.png "在 Gemini 面板貼上家教開場白")
<!-- 截圖：Colab 右側的 Gemini 面板，已貼上家教開場白並得到回覆；紅框標出打開 Gemini 面板的圖示（圖示位置與名稱請對照實際畫面） -->

Gemini 的回答如果有看不懂的詞，直接追問「○○是什麼意思」就好。問題沒有太簡單這回事。

Gemini 有時候會直接幫你在筆記本裡新增程式。如果它這樣做了，可以回它一句「請先不要幫我寫，給我提示就好」。

---

## 步驟五：小練習，做一張文字生日卡

用 `print` 印出一張生日卡給家人或朋友。下面是一個例子，你可以照著打，再把內容改成你自己的：

```python
print("🎂🎂🎂🎂🎂🎂🎂🎂")
print("祝你生日快樂！")
print("年年有今日，歲歲有今朝")
print("—— 【你的名字】")
print("🎂🎂🎂🎂🎂🎂🎂🎂")
```

改好之後執行，下方就會印出這張卡片。截圖傳給壽星，就是一張你自己「寫程式」做出來的卡片。

如果想加點變化，可以試試看：

- 把蛋糕換成其他符號，例如 `*`、`❤`、`🎉`
- 在中間多加一行空白：`print("")` 會印出一個空行

卡住的時候，用剛才的家教開場白問 Gemini，例如「我想在卡片中間空一行，要怎麼做？請先給我提示」。

---

## 這篇學到什麼

- **儲存格**：程式寫在儲存格裡，按執行鍵就會跑。
- **print**：把括號裡的內容顯示在畫面上，文字要用半形引號包起來。
- **由上往下執行**：程式一行一行照順序做事。

---

## 小結

【作者補】

---

### 參考資料

- [Colab 常見問題（Google）](https://research.google.com/colaboratory/faq.html)
- [Chat about your notebook with Gemini（Google Cloud 說明文件）](https://docs.cloud.google.com/colab/docs/chat)

*本文由 AI 輔助潤稿*
