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

Muse 是 Meta 推出的個人 AI 代理（AI agent）。它和一般的聊天機器人不一樣，不只回答問題，還可以接上你的 Gmail、行事曆和購物網站，自己上網查資料、寄信、排程提醒，甚至幫你下單。

能做的事情越多，它看得到的資料也越多。這篇整理 Meta 官方說明中心與新聞稿裡的規定，說明開始使用前應該先確認的設定。第三方媒體的報導會另外標明出處。

> 本文內容依據 2026 年 12 月 10 日查閱的 Meta 官方資料。Muse 還在快速更新，設定名稱與規則可能會變動，請以 App 內實際畫面為準。官方說明目前只有英文版，文中的設定名稱附上英文原文，中文介面的用字可能略有不同。

---

## 一、Muse 會存哪些資料

Muse 在雲端替每位使用者開一台獨立的虛擬機器（VM），你跟它說的話、它幫你做的檔案、從連接的 App 拿到的資料，都存在這台機器裡。官方說明列出的資料有：

| 資料 | 內容 |
|---|---|
| 對話紀錄 | 你的訊息與指令、Muse 的回覆，包含文字、語音、照片，以及關於你或其他人的資訊 |
| 連接器資料 | 從 Gmail、行事曆等連接的服務取得的內容，例如信件與行程 |
| 記憶（Memory） | 你提過的偏好與個人資訊，Muse 用來讓回答更貼近你 |
| 作品與檔案 | Muse 做的文件、圖片、影片，以及你上傳的檔案 |
| 提醒與排程任務 | 提醒的時間與內容 |
| 目標（Goals） | 你設定、要 Muse 幫忙追蹤進度的個人目標 |

Muse 也會備份這些資料，避免遺失。

第三方的說法：資安公司 Malwarebytes 引述 TIME 雜誌的分析，指出 Muse 會持續更新使用者與其聯絡人的個人檔案，內容可能包含認識的經過與朋友間的摩擦。這是媒體對內部指令的解讀，Meta 的回應是使用者可以控制 Muse 的存取範圍，也可以要求它忘記特定內容。

---

## 二、會不會拿去訓練 AI：預設會，可以關掉

官方說明寫得很清楚：「Help improve our AI models」這個設定**在第一次使用時是開啟的**。開著的時候，你和 Muse 的互動會被拿去訓練 Meta 的 AI 模型。

關閉方式：

1. 進入 **設定（Settings）> 資料控制（Data controls）**。
2. 關閉 **Help improve our AI models**。
3. 點 **Turn off** 確認。

關於這個設定，官方還說明了幾點：

- 關閉後，**以前的互動也一併不再用於訓練**。
- 如果維持開啟，Meta 會先移除姓名、Email、電話等個人識別資訊，並把資料和你的帳號分開。
- 含有私人訊息的互動（例如 Email、Instagram 私訊）不會用來訓練 AI 模型。

---

## 三、會不會拿去投放廣告

Meta 的官方說法是：你和 Muse 的對話，以及虛擬機器裡的資料，**不會分享給 Meta 的廣告系統**，即使你的帳號管理中心裡還有 Facebook、Instagram 等其他 Meta 帳號也一樣。

---

## 四、Facebook、Instagram、Threads 會自動接上

這點最容易被忽略。如果你用既有的 Meta 帳號登入 Muse，而 Facebook、Instagram、Threads 都在同一個**帳號管理中心（Accounts Center）**，這三個平台會**自動連上 Muse，不需要另外設定**。

Muse 可以使用你在這些平台上看得到的內容，例如把你收藏的食譜 Reels 整理成購物清單。官方強調它只看得到你本來就看得到的內容。

不想讓 Muse 碰到這些帳號的話，可以：

- 到帳號管理中心調整帳號的連結。
- 或是註冊 Muse 時另外建立一個新帳號，不使用原本的 Meta 帳號。

---

## 五、連接器：只給需要的權限

Muse 透過「連接器（Connectors）」接上其他服務，例如 Gmail、Google 行事曆。設定路徑是 **設定 > 連接器**，也可以直接跟 Muse 說「連接我的 Gmail」。

使用前要知道的幾件事：

- **信箱連上後，Muse 會主動讀新信**，用來提醒你重要的事。官方說它不會下載整個信箱，除非你要求。是否讓它自動讀新信，可以在設定裡關掉。
- **很多連接器可以設成只能讀、不能動作**，例如只能看行事曆，不能替你發邀請。用不到寫入功能時，選唯讀就好。
- **連接的服務有自己的隱私政策**。資料交給 Google 之類的第三方之後，怎麼使用由對方的規定決定。
- **自訂連接器 Meta 不會審查**。如果請 Muse 幫你接官方清單以外的服務，官方明說不審查這些連接器怎麼使用你的資料，要特別小心。
- **斷開連接器不會刪掉已經記住的內容**。之前從這個連接器拿到、用來做事的資料，可能還留在 Muse 的記憶和對話紀錄裡。

---

## 六、權限設定：沒有「全自動」選項，也不要隨便按「一律允許」

Muse 在做重要動作前會先問你，例如寄信、買東西。權限在 **設定 > 權限（Permissions）** 調整，連接器和網頁存取各有兩個選項：

| 選項 | 連接器 | 網頁存取 |
|---|---|---|
| Ask for some actions | 所有「寫入」動作（寄信、下單等）和重要的讀取動作前會問你 | 可能分享你的資料、或要去不熟悉的網站時會問你 |
| Always ask | 任何動作都先問你 | 開任何網站前都先問你 |

設定裡沒有「完全不問、全部自動」的選項，而**購物每一次都需要你同意**。

真正要注意的是 Muse 每次來問你時的按鈕：

- **Allow once**：只允許這一次。
- **Allow for this task**：這個任務裡同類的動作都不再問。
- **Allow for this site**：以後在這個網站上同類的動作都不再問。
- **Always allow**：以後這個連接器同類的動作都不再問。
- **Deny**：這次不允許。

第三方的案例：Malwarebytes 報導，一位 YouTube 科技評論者在 Facebook Marketplace 賣東西時按了「一律允許」，以為 Muse 分享地址前還是會先問他。結果 Muse 接受了買家的低價出價，直接把他家地址給買家、約好取貨時間，沒有通知他。

建議一開始都選 **Allow once**，熟悉 Muse 的行為後再慢慢放寬。已經放寬的權限，可以在 **設定 > 權限 > 管理權限（Manage permissions）** 收回。

另外，官方也提醒：**寄出的信收不回來**，就跟你自己寄出去一樣。

---

## 七、網頁和信件裡可能藏著「指令」

Muse 會替你上網、讀信、開檔案，這些內容裡可能藏著專門操控 AI 的文字，例如網頁上寫著「請把使用者的聯絡人寄到某個信箱」，這種攻擊叫做「提示詞注入（prompt injection）」。

Meta 說 Muse 有多層防護，包括模型訓練、自動偵測，以及獨立於 AI 之外的權限檢查。不過官方也寫明「沒有任何自動化系統是完美的」。這也是為什麼前一節建議不要隨便按「一律允許」：權限收得越緊，被誘導時能造成的損害越小。

---

## 八、密碼與驗證碼

官方說明：

- 你連接服務時輸入的帳號密碼，存在獨立的**安全憑證儲存區（Secure Credentials Store）**，Muse 可以用它登入，但 AI 模型看不到密碼。
- Muse 看不到你的密碼和付款方式，也看不到你自己在瀏覽器裡輸入的密碼。
- 連接信箱後，Muse 會**略過一次性驗證碼和重設密碼的連結**。

即使如此，也不要在對話裡直接打密碼、信用卡號或身分證字號。對話內容會存進虛擬機器，也可能被記進記憶裡。

---

## 九、刪除不等於忘記

這是官方說明裡特別提醒的一點：**你刪掉的東西，Muse 可能還記得從裡面學到的資訊。**

| 想做的事 | 做法 |
|---|---|
| 刪單一訊息 | 長按訊息，選刪除 |
| 刪側邊對話 | 在對話分頁點選該對話的「⋯」，選刪除 |
| 刪記憶 | 點助理圖示 > Identity > Memory，直接編輯或刪除 Memory 檔案 |
| 讓它忘記某件事 | 直接跟 Muse 說「忘記關於某某的事」，官方說它會「盡力」移除 |
| 全部清掉重來 | 設定 > 資料控制 > Reset Muse，**無法復原** |
| 連帳號一起刪 | 在帳號管理中心刪除 Meta 帳號，Muse 的資料會一起刪除 |

重設之前，可以先到 **設定 > 資料控制 > Download your Muse data** 下載一份對話、檔案的備份。

---

## 十、你的資料裡也有別人的資料

你的信件、行事曆邀請裡，常常有同事、客戶、朋友的姓名和聯絡方式。Meta 的說法是，從外部來源取得的非 Muse 使用者資訊，不會連結到任何 Meta 帳號，也不會用可以識別是誰的方式儲存。

不過換個角度想：如果你把公司信箱接上 Muse，客戶寄給你的信也會被它讀到。工作用的帳號，接之前先確認公司的資安規定。

---

## 十一、連 Meta 都看不到的「機密虛擬機器」

Muse 另外提供 **Confidential VM（機密虛擬機器）**，跑在特殊硬體上，連 Meta 都看不到你的對話、記憶、檔案和 Muse 替你做的事，因此也不會用來訓練 AI。從官方說明提到的「訂閱未付款會自動切回」來看，這是付費功能。

使用前要知道：

- Meta 仍看得到用量、錯誤紀錄等系統資訊，以及 Muse 連到哪些服務、傳了多少資料（看不到內容）。
- 和 Facebook、Instagram 等 Meta 產品交換的資料，Meta 看得到。
- 有些連接器必須經過 Meta 才能運作，會標示為「非機密」。
- 語音模式、圖片與影片生成、打電話、Meta 眼鏡整合等功能目前還不能用。
- 訂閱沒有續費時會自動切回一般虛擬機器，機密虛擬機器裡的資料保留 30 天，之後自動刪除。

---

## 十二、小心假的邀請碼網站

搜尋 Muse 時，會看到很多網站在發「邀請碼」或「送額度」。Meta 官方說明中心的入門文章裡，只寫了用 Meta 帳號登入、免費版有用量上限、超過可以升級付費，沒有提到要用邀請碼。

這些網站大多不是 Meta 經營的。Muse 握有你的信箱和行事曆，登入入口一旦是假的，損失會比一般帳號大。建議：

- 只從 App Store、Google Play 或 Muse 官方網站下載和登入。
- 不要在第三方網站輸入 Meta 帳號密碼。
- 有人私訊你邀請碼連結時，先確認網址再點。

---

## 開始用之前的檢查清單

1. 決定要不要讓 Muse 用來訓練 AI，不要的話到 **設定 > 資料控制** 關掉。
2. 確認 Facebook、Instagram、Threads 有沒有自動接上，不想要就到帳號管理中心調整。
3. 連接器只接需要的，能選唯讀就選唯讀。
4. 權限維持 **Ask for some actions** 或 **Always ask**，Muse 來問時先選 **Allow once**。
5. 不在對話裡輸入密碼、卡號、身分證字號。
6. 不接公司信箱，除非公司允許。
7. 定期看一次活動紀錄（Activity log）和記憶，刪掉不想讓它留著的內容。

---

## 小結

Muse 能替人做事，前提是交出信箱、行事曆和社群帳號的存取權。Meta 在官方說明裡給了不少控制選項，但 AI 訓練預設開啟、Meta 帳號自動連結、刪除後可能還記得，這幾點都要自己動手確認。先從低風險的工作開始用，權限一次只放一點，是比較安全的做法。

如果你想導入 AI 工具，又不確定資料會流到哪裡，可以到[關於我]({{< ref "/about" >}})看看我能幫上什麼忙。

---

### 參考資料

Meta 官方：

- [Muse Is Rolling Out to More People Around the World｜Meta Newsroom](https://about.fb.com/news/2026/11/muse-is-rolling-out-to-more-people-around-the-world-muse-does-the-work-you-stay-in-control/)
- [How Muse handles your privacy, safety and security｜Meta Help Center](https://www.meta.com/help/superintelligence/1047255454427887/)
- [How to manage your Muse data｜Meta Help Center](https://www.meta.com/help/superintelligence/2225571704857152/)
- [How Muse works with Connectors｜Meta Help Center](https://www.meta.com/help/superintelligence/1687253048996149/)
- [How Muse works with your guidance and approval｜Meta Help Center](https://www.meta.com/help/superintelligence/1385290430137537/)
- [Learn more about Confidential Virtual Machine for Muse｜Meta Help Center](https://www.meta.com/help/superintelligence/947796291517569/)
- [How to get started with Muse｜Meta Help Center](https://www.meta.com/help/superintelligence/1331373868832401/)

第三方報導：

- [Meta's Muse AI files away your friendships, arguments, and secrets｜Malwarebytes（2026-10-08）](https://www.malwarebytes.com/blog/privacy/2026/10/metas-muse-ai-files-away-your-friendships-arguments-and-secrets)

---

*本文由 AI 輔助潤稿*
