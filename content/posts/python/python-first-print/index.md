+++
date = '2026-12-30T00:00:00+08:00'
draft = false
title = '用 AI 學 Python（1） - 打開 Colab，寫出第一行程式'
description = '我的 Python 練習紀錄第一篇：上半段熟悉 Google Colab 的基本操作，下半段請 Gemini 當家教，練習第一個指令 print 與程式執行的順序。'
tags = ['Python', 'Google Colab', 'Gemini', '入門']
topics = ['用 AI 學 Python']
+++

這一篇練習完，我用三行 `print` 排出了一個星號三角形。

![colab-practice-result.png](colab-practice-result.png "這一篇練習的成品")

---

## 前言

這是我練習 Python 的第一篇紀錄。為什麼要在 AI 時代自己學 Python，以及整個系列的安排，寫在[第 0 篇](/posts/python/python-why-learn/)。

這篇分成兩部分：上半段先熟悉 Colab 的基本操作，下半段請 Gemini 當家教，練習 Python 最基本的指令 `print`，以及程式執行的順序。

> 本文依據 2026 年 12 月 30 日查閱的 Google 官方資料，介面可能變動，請以實際畫面為準。

---

## 第一部分：Colab 基本操作

練習全程在 Google 的 Colab 上進行，用電腦瀏覽器打開就能寫 Python，不用安裝任何東西，只要有 Google 帳號。

### 1. 新增筆記本

1. 用電腦瀏覽器打開 [colab.research.google.com](https://colab.research.google.com)
2. 如果還沒登入，先用 Google 帳號登入
3. 在 Colab 首頁點 **新增筆記本**

![colab-new-notebook.png](colab-new-notebook.png "在 Colab 新增筆記本")

### 2. 幫筆記本改名

新的筆記本預設叫 `Untitled0.ipynb` 之類的名字，點左上角的檔名就能改，例如改成「Python 練習 01」。結尾的 `.ipynb` 是筆記本的副檔名，保留不用動。

![colab-rename.png](colab-rename.png "點左上角的檔名改名")

### 3. 在儲存格寫程式、執行

畫面中間寫著「開始使用 AI 編寫或生成程式碼。」的框框叫做「程式碼儲存格」，程式就寫在裡面。框框左邊的圓形播放按鈕是執行鍵，執行結果會顯示在儲存格正下方。

![colab-empty-cell.png](colab-empty-cell.png "空白的儲存格與左邊的執行鍵")

Colab 預設只會用 Python 的規則來讀儲存格裡的內容，貼其他語言的程式碼或直接打中文句子，執行時都會出現錯誤訊息。例如我在儲存格打了一行終端機指令 `echo "123"`，執行後就出現 `SyntaxError: invalid syntax`（語法錯誤），因為這不是 Python 的寫法。

![colab-syntax-error.png](colab-syntax-error.png "輸入不是 Python 的程式碼，執行後出現語法錯誤")

除了按執行鍵，也可以用鍵盤：

- **Ctrl + Enter**（Mac 是 **Command + Enter**）：執行目前的儲存格
- **Shift + Enter**：執行目前的儲存格，並移到下一格；如果已經是最後一格，會自動新增一格

第一次執行時，Colab 要先連上 Google 的雲端主機，需要等幾秒鐘。連上之後，右上角會出現綠色勾勾和 RAM、磁碟的用量。

打字時如果儲存格裡出現灰色的建議文字，那是 Colab 的 AI 在猜你要寫什麼。為了練習，我自己把字打完，不按 Tab 接受建議。

### 4. 新增儲存格

上方工具列有兩個按鈕：

- **+ 程式碼**：新增一格寫程式的儲存格
- **+ 文字**：新增一格寫筆記的儲存格，可以記下這段程式在做什麼

每做一題練習就新增一格，前面寫過的程式都會留著，之後回頭看很方便。

![colab-add-cell.png](colab-add-cell.png "工具列的「+ 程式碼」與「+ 文字」")
<!-- 截圖待補：工具列的 + 程式碼、+ 文字按鈕 -->

### 5. 筆記本存在哪裡

筆記本會自動存到自己 Google 雲端硬碟的「Colab Notebooks」資料夾，關掉瀏覽器也不會不見，下次從 Colab 首頁或雲端硬碟打開就能接著練習。

---

## 第二部分：print 練習

### 準備：請 Gemini 當家教

點畫面下方的藍色星星圖示，右邊會打開 Gemini 的對話面板，在面板下方的輸入框貼上「家教開場白」。進度交給家教自己安排，我只要照它的指示寫程式、回報結果，有問題再發問。每一篇都用同一段，只換最後一行的主題。

```text
我是完全沒學過程式的初學者，正在用 Colab 學 Python。請當我的家教：
- 用中文說明。
- 一次只教一小段。
- 確認我真的弄懂了，再往下教。
今天的主題是：print 與程式執行的順序
```

![colab-gemini-tutor.png](colab-gemini-tutor.png "在 Gemini 面板貼上家教開場白")
<!-- 截圖待更新：改用新的家教開場白 -->

---

### 一、教學

我請它開始教學後，Gemini 只講了一個重點：程式是**從上到下、一行一行執行**的，就像我們讀書一樣，從第一行讀到第二行，不會跳著讀。

它附的範例是三行 `print`：

```python
print("早安！")
print("午安！")
print("晚安！")
```

執行時電腦會先印出「早安！」，接著「午安！」，最後「晚安！」，不會先顯示晚安才顯示早安。這次它只在對話面板裡講解，沒有再自己在筆記本新增程式。

![colab-gemini-lesson.png](colab-gemini-lesson.png "Gemini 講解程式執行的順序")

【作者補：看完講解的想法，有沒有看不懂、追問的地方】

---

### 二、練習

我先把範例的三行程式自己打進儲存格執行，結果依序印出早安、午安、晚安，跟預期的一樣。我跟 Gemini 回報「我已經執行完了，輸出的結果順序跟我預期的一樣」，它就接著出了一道「課堂小測驗」：寫一段程式，依序印出下面五行。

```text
準備開始！
3
2
1
出發！
```

提示是要用好幾次 `print`，並注意文字和數字的先後順序。

![colab-gemini-practice.png](colab-gemini-practice.png "自己執行範例，Gemini 出練習題")

我在新的儲存格寫了五行 `print`，數字也用引號包起來，執行後依序印出準備開始！、3、2、1、出發！。

```python
print("準備開始！")
print("3")
print("2")
print("1")
print("出發！")
```

---

### 三、批改練習

我把程式交給 Gemini，問它「請幫我看看這段程式碼是否正確？」。它回覆「完美！完全正確！」，說明執行順序符合預期：先印出準備開始！，接著倒數 3、2、1，最後印出出發！。它還特別稱讚我把數字用雙引號包起來當作文字輸出，說這是「非常安全且標準的做法」。

最後它問我接下來想進入下一個主題（例如變數、換行），還是再做一題練習。

![colab-gemini-review.png](colab-gemini-review.png "Gemini 批改練習")

【作者補：看到批改結果的想法】

---

### 四、進階練習

我回它「請出一題更進階的練習題給我」，Gemini 出了「文字藝術排版」：用好幾個 `print` 印出一個星號 `*` 組成的正三角形，第一行 1 顆星、第二行 3 顆、第三行 5 顆，提示是每一行裡面的空格數量是關鍵。

我在星號前後補空格，讓三行對齊：

```python
print("  *  ")
print(" *** ")
print("*****")
```

執行後印出了對齊的三角形。

![colab-practice-2.png](colab-practice-2.png "進階練習：用 print 排出星號三角形")

【作者補：寫這題的過程，例如空格怎麼算、有沒有試錯】

---

### 五、回顧

最後 Gemini 整理了重點：程式是由上往下、一行一行依序執行的，不會跳行，也不會倒過來執行。接著出了一道「找錯除錯小挑戰」：下面這段程式原本要印出「倒數開始、3、2、1」，但執行會出現錯誤訊息，要我找出哪裡有問題，提示是仔細觀察第一行跟其他行有什麼不同。

```python
print(倒數開始)
print("3")
print("2")
print("1")
```

![colab-gemini-recap.png](colab-gemini-recap.png "Gemini 整理重點並出找錯題")

【作者補：我怎麼回答這題，Gemini 怎麼回應】

**我的判斷力有沒有改變？**

【作者補：練習前後的差別，例如現在看到 AI 給的程式，能不能看出哪一行在做什麼、哪裡會出錯】

---

## 小結

【作者補】

---

### 參考資料

- [Colab 常見問題（Google）](https://research.google.com/colaboratory/faq.html)
- [Chat about your notebook with Gemini（Google Cloud 說明文件）](https://docs.cloud.google.com/colab/docs/chat)

*本文由 AI 輔助潤稿*
