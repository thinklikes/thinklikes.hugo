# CLAUDE.md

本檔案供 Claude Code 在此 repo 工作時載入的專案記憶。進度或決策有變動時，請一併更新本檔的「目前進度」。

## 專案概觀

- Hugo 部落格「中年碼農的職場奇妙冒險」，主題 Congo，正體中文。
- 部署：merge 進 `master` 即由 Cloudflare Pages 自動建置發布（`hugo --gc --minify`，`HUGO_VERSION=0.145.0`）。
- 敘事主軸：**作者在公司內從零建立各種 AI 應用**的第一人稱紀錄。RAG 知識庫是第一個應用，不是全部；主題隨 side project 實際做到哪裡往外長。
- 這些應用同時是 side project——**專案是主，文章是副產品**，有料才寫，不趕進度；章節表當題目池看，不當承諾看。
- 站上另有**職場觀察**類的單篇文章（非系列），與 AI 應用系列並行。
- **不經營外部平台**（FB／IG／Threads／Substack 等），內容就放在自己的站上，不主動推廣——除非作者另外開口，不要再提平台策略。

## 教學文

寫給非工程師的操作教學（AI 省時小工具、基礎教學）時，依 `.claude/skills/tutorial-draft/SKILL.md` 的流程：題目抗性思辨 → 查官方文件 → 預留截圖位置 → PR 附截圖清單。從截圖處理、審稿、封面、合併到粉絲團貼文與成效紀錄的整條發佈流程，見 `docs/tutorial-publish-workflow.md`。

## 單一事實來源

系列規劃、章節狀態、各篇大綱、寫作原則與排版風格偏好，全部以 `docs/rag-series-plan.md` 為準（內部文件，不會被 Hugo 發布）。動筆或 review 前先讀它。

## 工作流程重點

1. 大綱與作者討論定稿 → 作者執筆（`draft = true`，開發於 feature branch）→ 交叉 review（Claude + ChatGPT）→ 作者定稿後 `draft = false` 開 PR。
2. **PR 一律由作者確認後才合併，不自動合併。**
3. 文章內不放系列規劃；**下集預告有條件允許**：僅在該篇內容寫不完、有未收尾的內容要留到下一篇時，才可在文中輕量帶過（只講未寫完的內容，不承諾題目與時程）。規劃文件的章節表不必照著做；文末固定加註「*本文由 AI 輔助潤稿*」。
4. 每篇檢查 `docs/rag-series-plan.md` 的「寫作原則」與「排版與風格偏好」清單。

## 目前進度（2026-12-30 更新）

- 第 1 篇已發布（2026-08-07）。
- **第 2 篇已發布（2026-11-12，`draft = false`，PR #8 已合併）**（故事篇「沒有珍珠的奶茶不是珍珠奶茶，沒有資料的知識庫不是知識庫」）：兩個惡夢（寫入被拒、搜不到）加小結已成稿；top-k 漏資訊與調降重複判斷門檻移出，留給下一篇。小結由作者改寫（結論：建立 RAG 需要公司上下齊心協力，末尾預告服務啟用前的其他障礙，屬「寫不完」條件下的預告），不加「學到一課」、不收加薪哏。
- **大綱一律視為待定**：章節表、各篇結構都可能在執筆時改掉，規劃文件只記素材與已完成段落，不預先規範走法。文章實際內容以 `content/posts/` 底下的檔案為準。
- 系列命名已統一為 `中年碼農的 AI 職場冒險記`：文章大標題前綴為 `中年碼農的 AI 職場冒險記（N）`，三篇文章的 `topics` 也已一併改為同名（blog 尚未公開，網址變動無影響）。站台 description 同步改為新的敘事定位。
- 原「先搞懂 RAG 是怎麼運作的」草稿（`content/posts/rag/rag-2-how-rag-works/`）已刪除；內容可從 git 歷史取回，素材（開書考試比喻、五步驟流程圖、技術選型）改記在規劃文件。
- PR #7（第 2 篇草稿、系列命名統一、規劃文件與 CLAUDE.md）已於 2026-11-09 合併；之後分支 `claude/new-session-syho52` 新增的 commit（刪除素材草稿、第 3 篇構想、本檔進度）由 PR #9 合併進 master，待作者確認合併。
- **下一篇構想（暫列第 3 篇，未動筆）**：無意中發現 SBE，整理出知識庫指引（A 篇）；QA 工作流（TARS）另開 B 篇。大綱草案與待補素材見規劃文件「第 3 篇（暫，構想中）」。第 2 篇小結的預告句與此篇的落差，作者決定先不處理。
- **新系列「AI 省時小工具」**（給不懂技術的讀者，`content/posts/ai-tools/`）：第 1 篇 LINE 貼圖上架教學已發布（2026-11-16，`draft = false`，PR #10 已合併）。2026-11-25 抗性思辨審查後補上：第一次登錄創作者、「使用 AI」設定與 AI 圖規定、退件常見原因、審查準則連結，步驟五拆成五、六兩步，並預留 9 張截圖位置（固定檔名，見 PR #16）。2026-11-26 作者補齊截圖：範例角色改為卡皮巴拉＋黑頭凱克鸚鵡，切圖到打包在同一個 ChatGPT 對話完成、只下載一次，上架改用電腦網頁（手機版網頁沒有新增功能），按鈕名稱依實際畫面（上傳壓縮檔、送出申請、是否使用AI 在販售資訊）。前言暫用九宮格圖（`line-sticker-sample.png`），貼圖上架後換成貼圖小舖畫面。兩篇封面（`feature.png`）都由 `scripts/make_cover.py` 產生（白底、灰色系列標籤、思源黑體 Bold、圖示用工具品牌色）。第 2 篇 GitHub 註冊與開啟 2FA 教學（`content/posts/ai-tools/github-signup-2fa/`）已發布（2026-11-23，`draft = false`，PR #11 已合併）。粉絲團推廣貼文（中立版）草稿在 `/mnt/project-files/drafts/fb-posts/`，貼文編號 002。第 3 篇「用 ChatGPT 串接 GitHub 做個人網站」（`content/posts/ai-tools/chatgpt-github-pages-website/`）`draft = false` 供 preview 站檢視，流程依作者提供的教學（預設 ChatGPT 可直接推送 commit），Repository 用 `帳號.github.io` 自動上線，文中不提 GitHub Pages 名詞，截圖齊全（作者實測 ChatGPT 可直接推送到 main）；封面新增 `web` 圖示（GitHub 藍 0969da）。
- **AI 省時小工具（4）Gemini Storybook 繪本教學**（`content/posts/ai-tools/gemini-storybook-picture-book/`，PR #21，`draft = false` 供 preview）：2026-11-30 作者決定把原 Portaly 篇拆開，繪本製作獨立成這篇先上。範例主角是作者的黑頭凱克鸚鵡小麥，繁中提示詞，免費帳號可用，右上角原生下載按鈕下載 PDF。開頭用繪本封面圖、作者心得已補，【作者補】已清空，待作者確認合併。封面圖示新增 `book`（4285f4）。
- **AI 省時小工具（5）Portaly 教學**（`content/posts/ai-tools/portaly-digital-product/`，PR #22，`draft = false`，日期 2026-12-02）：2026-12-02 作者決定改為**全程手機操作**（標題、封面強調手機，不放電腦操作說明）。免費方案做個人頁＋上架第 4 篇的繪本，作者不實際開店：不寫賣出心得，金流審核改連官方檢查清單，文末不放聯絡方式；開頭 demo 用個人頁截圖（不做 GIF）。手機實際流程：主頁底部「新增區塊」→ 直接選「數位商品」即建立區塊；開啟商品在區塊編輯→基本設定；商品內容選「雲端連結」。官方費率：基本 12%、頂級 NT$219/月 6%，提款費 NT$150。截圖齊全，待作者確認合併。延後的 Make + LINE（PR #19）順延為 6。
- **AI 省時小工具（6）LINE Bot 自動回話教學**（PR #19，`content/posts/ai-tools/line-reply-bot/`，`draft = false` 供 preview）：2026-12-04 作者決定拆成兩篇，這篇只做「Make 接收訊息 → Send a Reply Message 自動回覆」，不含試算表、Router、圖文選單。截圖由作者陸續提供（敏感資訊打馬賽克、圖放在對應步驟正下方）。Your user ID 步驟已刪除（Make 的 LINE 連線只要 token）。報名收集改為第 7 篇，另一串處理，素材在 `/mnt/project-files/line-signup-bot/part2/`。封面圖示 `chat`（LINE 綠 06c755）。
- **AI 省時小工具（7）三個 AI 透過 Notion 玩成語接龍**（`content/posts/ai-tools/ai-relay-notion/`，PR #26，`draft = false` 供 preview）：2026-12-06 作者決定範例從排旅行改為**成語接龍**（每次每個 AI 只接 1 個，格式「成語 (誰)」，首尾字相同、同音可、不重複），2026-12-06 作者決定編號改為 7；前言改為「突發奇想讓 AI 玩成語接龍」、小結由作者口述潤飾，【作者補】已清空。**全程手機操作**，2026-12-06 作者改為**傳紙條式接力**：Claude 讀寫 Notion 出題並寄信 → Gemini @Gmail 讀信接龍後回信（主旨改「輪到 ChatGPT」）→ ChatGPT 讀 Gmail 接龍並寫回 Notion；文中有 mermaid 通訊架構圖（①～⑥）。前置動作先安裝登入 Notion App，設定三家連接（2026-12-06 改為附拼接截圖：claude-connectors-setup、gemini-workspace-setup、chatgpt-plugins-setup）（Claude：Notion＋Gmail；Gemini：設定 > 個人化智慧服務 > 連結的應用程式 > 連接器加入 Google Workspace；ChatGPT：Gmail＋Notion）。三家連接路徑已依作者畫面確認（Gemini、ChatGPT 都從頭像進入，不寫位置；ChatGPT：頭像 > 自訂 ChatGPT > 外掛程式）。2026-12-06 作者實測整串跑通（Claude 免費版可直接寄 Gmail、Gemini 直接回信、ChatGPT 讀 Gmail 寫 Notion）。截圖已全部補齊；2026-12-06 作者決定 demo GIF 不放文章（動態 GIF 讓 Congo 逐格縮圖，正式建置逾時），只當宣傳素材（`/mnt/project-files/ai-relay-notion/ai-relay-notion-demo.gif`）；站上圖片加了同頁燈箱（layouts/_default/_markup/render-image.html、layouts/partials/extend-head.html），封面圖示 `relay`（藍 1a73e8，作者不要黑色）。
- **AI 省時小工具（8）LINE Bot 依關鍵字回覆**（`content/posts/ai-tools/line-bot-keyword-reply/`，`draft = false` 供 preview）：2026-12-05 作者決定 Router 接在第 6 篇後面；成語接龍篇（PR #26）先合併占了 7，這篇改為 8；報名收集（PR #25）往後延，編號之後要改成 9（PR #25 本身未改動）。做法：Watch Events 與 Send a Reply Message 中間 Add router，每個關鍵字一條路線（篩選條件 Message: Text Contains），原本的回覆改成備用路線回提示選單。文中說明 LINE 內建自動回應訊息只能完全一致比對、回覆固定內容，什麼時候用內建就夠。封面新增 `route` 圖示（LINE 綠 06c755）。截圖與 demo GIF 待作者補。
- **新系列「Muse 教學」**（`content/posts/muse/`，`topics = ['Muse 教學']`）：2026-12-16 作者決定開 Muse 專屬系列，把原 AI 省時小工具（9）（10）搬過來改為 Muse 教學（1）（2），front matter 加 `aliases` 保留舊網址（社群已分享），封面用 `scripts/make_cover.py --series "Muse 教學"` 重產。AI 省時小工具目前到（8），報名收集（PR #25）編號改為 9。以下兩條記錄沿用搬移前的寫法。
- **Muse 教學（1）（原 AI 省時小工具 9）用 Meta Muse 之前先看懂資安與資料蒐集**（`content/posts/muse/meta-muse-privacy-check/`，`draft = false`）：2026-12-10 作者緊急要求，非操作教學而是使用前注意事項，內容以 Meta 官方新聞稿與 Muse 說明中心為準（AI 訓練預設開、FB/IG/Threads 自動連上、權限選項、刪除不等於忘記、假邀請碼網站；Confidential VM 一節作者要求拿掉），第三方只引 Malwarebytes 並標明。不放 demo GIF，宣傳圖改用資料控制項截圖加模糊與標題（/mnt/project-files/meta-muse/meta-muse-promo.png）。封面新增 `shield` 圖示（Meta 藍 0866ff）。報名收集（PR #25）編號順延為 10。
- **Muse 教學（5）（原 AI 省時小工具 10，原 Muse 教學 2；2026-12-22 改為 4，2026-12-23 改為 5、date 2026-12-16 18:00，標題改「Muse 自訂連接器串接 LINE 官方帳號」，date 改 2026-12-16 15:00 讓排序一致，網址不變）Muse 每天整理 AI 新聞推到 LINE**（`content/posts/muse/muse-ai-news-line-push/`，`draft = false` 供 preview）：2026-12-15 作者決定不用 Make，改由 Muse 自訂連接器帶 Channel access token 直接呼叫 LINE push API；作者已實測連接器與測試推播成功。底稿為作者用 Muse 產生的教學檔，依系列規則改寫（不寫所需時間、語氣中性、建官方帳號連回第 6 篇、User ID 從 Basic settings > Your user ID 取得）。2026-12-15 作者補齊截圖，【作者補】已清空（前言動機、小結由 Claude 擬稿作者同意），User ID 請 Muse 存進連接器；demo 改用手機收到推播的截圖，不做 GIF。待作者確認合併。封面新增 `news` 圖示（Meta 藍 0866ff）。報名收集（PR #25）編號順延為 11。
- **Muse 教學（2）（2026-12-22 定為 2，date 2026-12-16 09:00）Muse 新手上路：登入並認識主要功能**（2026-12-17 作者改標題）（`content/posts/muse/muse-getting-started/`，`draft = false` 供 preview）：2026-12-16 作者依 Muse 系列規劃（Claude Doc「Muse 教學系列規劃（兼職訓課綱）」）開寫，（4）Gmail 與行事曆、（5）上網比價、（6）記憶管理另由其他串撰寫。內容：下載登入、第一次設定（推薦連結 App 先跳過）、步驟四「認識 Muse 的主要功能」（主要聊天室為主，副聊天室用 alert 提示框，動態消息、構想、目標、資料庫各一小節）、交代第一個提醒、免費額度與 Power／Maximum 方案。截圖已全部補齊（登入改為手機號碼或 Email、取名後 Muse 會建議連結 Gmail 與 Google 日曆（文中建議先不急著連）、分頁在畫面最下方；取名截圖與動態消息截圖各拼成一張、加取名梗圖），2026-12-17 依作者 PR 審稿逐條修改，小結由作者提供（建議新註冊帳號、避免連主要信箱），【作者補】已清空，待作者確認合併，封面新增 `phone` 圖示（Meta 藍 0866ff）。
- **Muse 教學（4）（2026-12-22 定為 3，2026-12-23 改為 4、date 2026-12-16 15:00）讓 Muse 成為你的行動秘書**（`content/posts/muse/muse-gmail-calendar/`，`draft = false` 供 preview）：2026-12-16 依 Muse 系列規劃撰寫。重點是示範「讀信後建立日曆活動」，假設讀者已註冊 Muse、直接到 設定 > 連接器 連結。2026-12-21 作者補齊截圖並審稿：按鈕名稱依實際畫面（讀取卡片「允許全部一次」、搜尋信件「允許此任務」、建立活動「建立」；取消連結在 設定 > 權限 > 管理權限 > 連接器 > Gmail 最下方，Google 端在 管理你的 Google 帳戶 > 安全性與登入 > 您的連結應用程式 > Muse > 全部刪除）；開頭 demo 區為 Gmail → Muse → 日曆三格拼圖；前言不提 Gemini；「完成的樣子」區塊與結尾「關於我」邀請句拿掉；前言與小結由作者撰寫，【作者補】已清空，PR #36 已於 2026-12-21 合併；編號、封面與梗圖在 PR #38，待作者合併。分享文在 Notion Hugo Analytics 底下。封面新增 `calendar` 圖示（Meta 藍 0866ff）。2026-12-22 作者定案順序：（1）資安、（2）新手上路、（3）行動秘書、（4）LINE 連接器，網址都不改，封面重產；文中加入作者提供的兩張梗圖（前言「Gmail 99+」、取消連結）。
- **Muse 教學（3）（原 6，2026-12-23 作者改為 3，date 2026-12-16 12:00；行動秘書改 4、LINE 連接器改 5、比價順延 6，封面重產）Muse 記憶：查看、修改、刪除**（`content/posts/muse/muse-memory-manage/`，`draft = false` 供 preview）：2026-12-16 依 Muse 系列規劃撰寫（3、4、5 由其他串並行）。內容依 Meta 說明中心「How to manage your Muse data」（路徑依作者 2026-12-23 截圖：Muse 頭像 > 指紋圖示 > 記憶卡片，開啟 MEMORY.md 後點鉛筆圖示編輯；刪聊天紀錄不等於刪記憶；重設連回第 1 篇），打勾圖示儲存，截圖已補齊，前言與小結由作者提供、Claude 潤稿，【作者補】已清空，待作者確認合併（PR #35）。封面新增 `memory` 圖示（Meta 藍 0866ff）。
- **新系列「用 AI 學 Python」**（`content/posts/python/`，`topics = ['用 AI 學 Python']`）：2026-12-30 作者開新系列，讀者是完全沒寫過程式的人，目標是最終學會 Python。環境用 Google Colab、AI 用 Colab 內建 Gemini（可改），AI 當家教不代寫（文中固定「家教開場白」）；每篇一個觀念＋一個小作品，先寫前 3 篇看反應（1 第一行 print、2 變數與計算、3 看懂錯誤訊息）。2026-12-30 作者加第 0 篇觀念篇 `python-why-learn/`（date 12-29，標題「AI 都會寫程式了，自己學還能累積判斷力嗎？」，前言與小結由作者撰寫、Claude 潤稿）。第 1 篇 `python-first-print/` 2026-12-30 作者決定改為「我的練習紀錄」：準備（Colab、家教開場白含五步循環）後依 教學 → 練習 → 批改練習 → 進階練習 → 回顧 分段，內容與截圖待作者實際跑一輪 Gemini 後補，回顧含「判斷力有沒有改變」。封面新增 `code` 圖示（Python 藍 3776ab）。
- **網站 icon 統一用「一個人使用電腦」那張**（`assets/img/avatar.png`）：favicon、apple-touch-icon、作者頭像、og:image、封面左下角頭像（`scripts/cover-avatar.png`）都用它，不用戴耳機的卡通頭像（PR #15）。
- side project 下一個里程碑：手刻 RAG 開工（Ollama + Chroma 跑起來）。
