+++
date = '2026-12-10'
draft = false
title = 'AI 省時小工具（9） - 用 Meta Muse 之前，先看懂資安與資料蒐集'
description = 'Meta 的個人 AI 代理 Muse 可以接信箱、行事曆，還會替你上網、寄信、買東西。開始用之前，先確認它會存哪些資料、會不會拿去訓練 AI、權限怎麼設，以及資料怎麼刪。'
tags = ['Meta', 'Muse', 'AI 代理', '資安', '隱私']
topics = ['AI 省時小工具']
+++

<!-- 【作者上傳】demo GIF 放 R2 後，把下面這行的註解拿掉，檔名照實際上傳的改：
![meta-muse-demo.gif](https://pub-10500ef9b1ea48569fa85537d28ad095.r2.dev/meta-muse-demo.gif)
-->

## 前言

Muse 是 Meta 推出的 AI 助理。它和 ChatGPT 這類聊天機器人最大的差別是：ChatGPT 主要是回答你的問題，Muse 則會**自己動手替你做事**。你讓它登入 Gmail、行事曆和購物網站之後，它可以自己上網查資料、寄信、設提醒，甚至幫你下單。

能做的事情越多，它看得到的資料也越多。這篇整理 Meta 官方說明中心與新聞稿裡的規定，說明開始使用前應該先確認的設定。

> 本文內容依據 2026 年 12 月 10 日查閱的 Meta 官方資料。Muse 還在快速更新，設定名稱與規則可能會變動，請以 App 內實際畫面為準。

---

## 一、Muse 會存哪些資料

Meta 在網路上替每位使用者準備一台專屬的電腦（官方稱為虛擬機器，VM），你看不到它，但你跟 Muse 說的話、它幫你做的檔案、從 Gmail 等服務拿到的資料，都存在這台電腦裡。官方說明列出的資料有：

| 資料 | 內容 |
|---|---|
| 對話紀錄 | 你的訊息與指令、Muse 的回覆，包含文字、語音、照片，以及關於你或其他人的資訊 |
| 從其他服務拿到的資料 | 從你授權的 Gmail、行事曆等服務取得的內容，例如信件與行程 |
| 記憶（Memory） | 你提過的偏好與個人資訊，Muse 用來讓回答更貼近你 |
| 作品與檔案 | Muse 做的文件、圖片、影片，以及你上傳的檔案 |
| 提醒與排程任務 | 提醒的時間與內容 |
| 目標（Goals） | 你設定、要 Muse 幫忙追蹤進度的個人目標 |

Muse 也會備份這些資料，避免遺失。

據 Malwarebytes 引述 TIME 的報導，Muse 會替你和你的聯絡人各記一份資料並持續更新，連你們怎麼認識、有沒有吵過架都可能記下來。

---

## 二、會不會拿去訓練 AI：預設會，可以關掉

AI 訓練的設定**在第一次使用時是開啟的**。開著的時候，你和 Muse 的互動會被拿去訓練 Meta 的 AI 模型。不想要的話，照下圖關掉：

<!-- 【作者截圖】Muse App：設定 > 資料控制，關閉「協助改善 AI 模型」的畫面（含確認視窗）。檔名固定 muse-ai-training-off.png，放在本資料夾 -->
![關閉 AI 訓練的設定畫面](muse-ai-training-off.png "設定 > 資料控制，關閉 AI 訓練")

---

## 三、會不會拿去投放廣告

Meta 的官方說法是：你和 Muse 的對話，以及存在那台專屬電腦裡的資料，**不會拿去給 Meta 投放廣告用**，即使你同時有在用 Facebook、Instagram 也一樣。

---

## 四、Facebook、Instagram、Threads 會自動接上

如果你用原本的 Facebook 或 Instagram 帳號登入 Muse，而這三個平台已經在 Facebook 的「帳號管理中心」互相綁定，它們會**自動連上 Muse**，Muse 就能使用你在這些平台上看得到的內容。

不想這樣的話，可以到 Facebook 的「設定和隱私 > 帳號管理中心」移除連結，或是另外註冊一個新帳號來用 Muse。

---

## 五、讓 Muse 登入其他服務：只給需要的權限

讓 Muse 登入 Gmail、Google 行事曆等服務，官方叫做「連接器（Connectors）」，在 **設定 > 連接器** 設定。要注意的有幾點：

- 信箱連上後，Muse 會**主動讀新信**，這個功能可以在設定裡關掉。
- 很多服務可以設成**只能看、不能動手**，只要它查資料時選這個就好。
- 官方清單以外的服務，Meta **不會檢查**對方怎麼使用你的資料。
- **取消授權不會刪掉它已經記住的內容**。

---

## 六、權限設定：不要隨便按「一律允許」

Muse 寄信、下單這類會動手的事，做之前會先問你；購物則是每一次都要你同意。設定裡也沒有「全部自動、完全不問」的選項。

真正要小心的是它來問你時的按鈕。除了 **Allow once**（只允許這一次）之外，其他選項都會讓它之後不再問你。Malwarebytes 就報導過一個例子：有人在 Facebook 的二手拍賣（Marketplace）賣東西時按了「一律允許」，結果 Muse 自己接受了低價出價，還把他家地址給了買家。

建議一開始都選 **Allow once**。已經放寬的權限，可以在 **設定 > 權限** 收回。

---

## 七、網頁和信件裡可能藏著騙 AI 的話

網頁或信件裡可能藏著專門寫給 AI 看的壞指令，例如「把使用者的聯絡人寄到某個信箱」，人看了會覺得奇怪，AI 卻可能照做。Meta 表示有好幾層防護，但也承認沒有系統是完美的。權限收得越緊，被騙時的損失就越小。

---

## 八、密碼與驗證碼

Meta 表示，你讓 Muse 登入其他服務的密碼會鎖在獨立的保險箱裡，AI 本身看不到；它也會略過信裡的一次性驗證碼。即使如此，還是不要在對話裡打密碼、信用卡號或身分證字號，因為對話內容會被存下來。

---

## 九、刪除不等於忘記

官方特別提醒：**你刪掉的東西，Muse 可能還記得從裡面學到的資訊。**

想讓它忘記某件事，可以直接跟它說「忘記關於某某的事」，官方說它會盡力移除。想全部清掉，可以到 **設定 > 資料控制 > Reset Muse**，這個動作無法復原，重設前可以在同一頁先下載備份。

---

## 十、別接公司信箱

你的信件和行事曆裡有很多同事、客戶的資料。把公司信箱接上 Muse，這些內容也會被它讀到，接之前先確認公司的資安規定。

---

## 十一、小心假的邀請碼網站

網路上很多發「邀請碼」或「送額度」的網站都不是 Meta 經營的，而官方說明裡也沒有提到需要邀請碼。Muse 握有你的信箱和行事曆，請只從 App Store、Google Play 或官方網站下載和登入，不要在第三方網站輸入 Meta 帳號密碼。

---

## 開始用之前的檢查清單

1. 決定要不要讓 Muse 用來訓練 AI，不要的話到 **設定 > 資料控制** 關掉。
2. 確認 Facebook、Instagram、Threads 有沒有自動接上。
3. 只讓 Muse 登入需要的服務，能選「只能看」就選只能看。
4. Muse 來問你時，先選 **Allow once**。
5. 不在對話裡輸入密碼、卡號、身分證字號。
6. 不接公司信箱，除非公司允許。
7. 定期看一次它記住了什麼，刪掉不想讓它留著的內容。

---

## 小結

Muse 能替人做事，前提是交出信箱、行事曆和社群帳號。AI 訓練預設開啟、Facebook 等帳號自動連上、刪除後可能還記得，這幾點都要自己動手確認。先從不重要的小事開始用，權限一次只放一點，會比較安全。

如果你想導入 AI 工具，又不確定資料會流到哪裡，可以到[關於我]({{< ref "/about" >}})看看我能幫上什麼忙。

---

### 參考資料

Meta 官方：

- [Muse Is Rolling Out to More People Around the World｜Meta Newsroom](https://about.fb.com/news/2026/11/muse-is-rolling-out-to-more-people-around-the-world-muse-does-the-work-you-stay-in-control/)
- [How Muse handles your privacy, safety and security｜Meta Help Center](https://www.meta.com/help/superintelligence/1047255454427887/)
- [How to manage your Muse data｜Meta Help Center](https://www.meta.com/help/superintelligence/2225571704857152/)
- [How Muse works with Connectors｜Meta Help Center](https://www.meta.com/help/superintelligence/1687253048996149/)
- [How Muse works with your guidance and approval｜Meta Help Center](https://www.meta.com/help/superintelligence/1385290430137537/)
- [How to get started with Muse｜Meta Help Center](https://www.meta.com/help/superintelligence/1331373868832401/)

第三方報導：

- [Meta's Muse AI files away your friendships, arguments, and secrets｜Malwarebytes（2026-10-08）](https://www.malwarebytes.com/blog/privacy/2026/10/metas-muse-ai-files-away-your-friendships-arguments-and-secrets)

---

*本文由 AI 輔助潤稿*
