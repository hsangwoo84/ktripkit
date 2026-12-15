# -*- coding: utf-8 -*-
"""Traditional and Simplified Chinese additions for the Courses expansion."""
from __future__ import annotations

ADD_ZH = {
"zh-tw": {
 "feedback": {
  "title": "功能許願與錯誤回報（私訊） | K-TripKit",
  "desc": "需要什麼功能、發現錯誤，都歡迎回報，我們會確認後盡快更新到網站。一對一私人信箱，不會公開，Email 選填。",
  "h1": "需要什麼功能，或發現了錯誤？",
  "lede": "想要的功能、用起來出錯的地方，都可以從這裡告訴我們。每一則都會確認，並盡快更新到網站。這是一對一的私人信箱，內容不會被公開。",
  "promise_h": "我們如何處理你的回報",
  "promise": "功能許願與錯誤回報都會逐一確認，能修的會盡快更新到網站。寫下在哪一頁、當時在做什麼，我們能更快找到問題。",
  "types": {
   "tool": "功能許願",
   "course": "旅遊行程",
   "correction": "錯誤回報",
   "other": "其他"
  },
  "type": "類型",
  "message": "內容",
  "message_ph": "你需要什麼功能？哪一頁、哪個城市或場館出了錯誤？",
  "email": "Email（選填）",
  "email_hint": "需要回覆再填。",
  "submit": "送出",
  "sending": "送出中…",
  "success": "謝謝，已收到。我們會確認後盡快更新。",
  "fallback": "目前無法從表單送出，請直接寄 Email：",
  "mail": "開啟郵件",
  "error": "請再多寫一點（至少 10 個字）。",
  "error_email": "Email 格式看起來不完整。請修正，或留空。",
  "privacy": "內容只用於回覆與改善網站，Email 不會公開。",
  "email_alt": "改用 Email",
  "lang_note": "會自動附上你的語言（{lang}）。",
  "cta_home": "許願功能或回報錯誤"
 },

 "airport_areas": {"myeongdong": "明洞", "hongdae": "弘大", "gangnam": "江南", "jamsil": "蠶室", "seoul-station": "首爾站"},
 "nav": {"courses": "行程"},
 "categories": {
   "money": {"name": "金錢與購物", "desc": "退稅、價格與付款——在走到櫃檯之前。"},
   "transit": {"name": "交通與抵達", "desc": "從機場到市區，以及哪張交通卡真的划算。"},
   "kpop": {"name": "K-POP 與演唱會", "desc": "售票、場館，還有回家的末班車。"},
   "food": {"name": "飲食與應急", "desc": "吃得安全，出事時該打給誰。"},
 },
 "common": {"feedback": "意見回饋", "sponsor": {"badge": "Partner Pick", "sponsored": "贊助", "note": "此為付費版位，已標示為贊助。"}},
 "home": {"fact_refund_label": "每張收據退稅門檻", "meta_line": "免註冊・官方來源・載入後可離線", "cta_courses": "看行程", "courses_title": "依天數與目的選好的現成路線", "courses_sub": "半日或四天、K-POP 或宮闕。每條路線都有逐站時間與可貼進地圖的韓文名。", "courses_cta": "找行程", "categories_summary": ["十個工具分成五組：金錢、交通、日常、K-POP、飲食。", "每組都把相關指南放在工具旁邊。", "全部在瀏覽器執行，七種語言。"], "quick_title": "直接開始", "quick_sub": "10 個工具，一鍵直達。機場、場館、櫃檯真正用得到的東西。"},
 "courses": {
   "title": "韓國旅遊行程 — 依天數、地區、主題搜尋 | K-TripKit",
   "desc": "半日到 4 天以上，首爾、釜山、濟州、慶州，K-POP、美食、宮闕、購物。每條路線都有車站、時間與地圖技巧。",
   "h1": "找到適合這趟旅行的行程",
   "lede": "依天數、地區與目的篩選。每條路線都是實際的車站順序，附步行時間與可貼進 Naver Map 的韓文名稱。",
   "filters": {"duration": "天數", "region": "地區", "theme": "主題", "search": "搜尋", "search_ph": "宮闕、咖啡、演唱會、市場…", "reset": "重設", "all": "全部"},
   "duration": {"half": "半日", "1d": "1 天", "2-3d": "2–3 天", "4d": "4 天以上"},
   "region": {"seoul": "首爾", "busan": "釜山", "jeju": "濟州", "gyeongju": "慶州"},
   "theme": {"kpop": "K-POP", "food": "美食與咖啡", "palace": "宮闕與傳統", "shopping": "購物與 K-Beauty"},
   "results": "{n} 條行程", "no_results": "沒有符合的行程，試著減少條件。",
   "stops": "{n} 站", "total": "約 {h} 小時", "view": "看路線", "hide": "收起",
   "station": "車站", "line": "{n} 號線", "min": "分", "map_tip": "把韓文名稱貼進 Naver Map——英文名常帶你到另一家分店。",
   "search_tip": "提示：搜尋也會比對車站名稱。",
   "saved": "條件已存在網址中，分享就能送出同一份清單。",
   "items": {
     "seoul-kpop-day": {"title": "首爾 K-POP 一日：從 HYBE 到弘大到蠶室", "summary": "經紀公司總部、COEX、街頭表演、周邊，最後到演唱會場館。"},
     "seoul-palace-half": {"title": "半日宮闕：景福宮到清溪川", "summary": "四小時、一個韓屋村、一段溪邊散步——經典的第一天上午。"},
     "seoul-food-day": {"title": "首爾美食一日：市場、巷弄與聖水", "summary": "廣藏市場吃早餐、益善洞午餐、聖水咖啡、鷺梁津晚餐。"},
     "seoul-beauty-day": {"title": "首爾美妝一日：明洞到聖水", "summary": "保養品採買、DDP 設計、選物店與百貨，還排了退稅點。"},
     "seoul-night-half": {"title": "首爾之夜：弘大、望遠、漢江", "summary": "街頭小吃、在地市場、河濱公園——四小時，不必擠宮闕。"},
     "busan-food-2d": {"title": "釜山兩天：村落、市場與海灘", "summary": "甘川、札嘎其、廣安里、海雲台，最後搭天空艙。"},
     "jeju-3d": {"title": "濟州三天：海灘、山峰與海鮮", "summary": "咸德、城山、西歸浦市場與茶園，開車或搭公車繞島。"},
     "gyeongju-palace-day": {"title": "慶州一日：寺院、古墳與皇理團路", "summary": "從首爾搭 KTX，上午佛國寺，傍晚看古都古墳。"},
     "seoul-4day-first": {"title": "首爾四天：第一次來的標準路線", "summary": "宮闕、K-POP、購物與漢江——一座城市，四天，不浪費轉乘。"},
   },
 },
 "tools": {"airport-transfer": {
   "name": "機場交通",
   "oneline": "仁川或金浦到首爾五個住宿區：AREX、巴士、計程車，含實際時間與末班車。",
   "title": "仁川機場到首爾：交通比較（2026） | K-TripKit",
   "desc": "比較仁川 T1/T2 或金浦到明洞、弘大、江南、蠶室、首爾站的 AREX、機場巴士與計程車：費用、時間、末班車。",
   "summary": ["AREX 一般列車到首爾站：T1 4,750₩、T2 5,350₩，59–66 分鐘，最便宜也最穩。",
               "一般列車末班：T1 23:38、T2 23:32。之後只剩計程車或夜間巴士。",
               "到江南計程車 75,000–90,000₩、75 分鐘；機場巴士約 17,000₩，行李多時較輕鬆。"],
   "h1": "從機場到首爾，不必猜",
   "lede": "三種進城方式、五個住宿區，還有一個決定一切的數字：末班車。選好機場、住宿區與抵達時間。",
   "ui": {"airport": "抵達機場", "area": "住宿地區", "party": "人數", "arrival": "預計抵達時間（KST）",
          "compare": "比較", "arex": "AREX＋地鐵", "bus": "機場巴士", "taxi": "計程車", "fare": "費用", "time": "門到門",
          "recommend": "最適合你", "last": "末班車", "late": "抵達時間已過末班車，只能搭計程車或夜間巴士。",
          "per_person": "每人", "for_party": "{n} 人", "note": "2026 年 12 月 8 日查核的估算。計程車含過路費，依路況變動。",
          "bus_note": "利木津巴士依路線約 05:30–22:00。", "arex_note": "一般列車；直達車 13,000₩、43 分鐘，但只停首爾站。",
          "gmp": "金浦已在首爾市內：5／9 號線或 AREX，1,550–1,750₩，30–40 分鐘。", "share": "複製分享連結",
          "walk": "步行", "best": "推薦"},
   "how": [("選機場與住宿區", "仁川有兩個航廈，火車與巴士站不同。金浦在首爾市內，近得多。"),
           ("用末班車檢查抵達時間", "往首爾的一般列車 T1 23:38、T2 23:32 發車。深夜抵達就只能計程車或夜間巴士。"),
           ("依行李選方式", "AREX 最快最便宜；利木津停靠飯店附近；計程車是唯一門到門。")],
   "faq": [("直達車值得嗎？", "只有要去首爾站、且在意那 16 分鐘時：13,000₩ 對 4,750₩。它不停弘大或金浦機場。"),
           ("可以用氣候同行卡從機場進城嗎？", "不行。只能在仁川機場 T1/T2 下車，不能上車。AREX 票價另付。"),
           ("機場巴士到幾點？", "多數路線約 22:00 收班。之後若列車還在就搭列車，否則計程車。"),
           ("到首爾計程車多少錢？", "依地區 55,000–95,000₩（含過路費）；5 人以上大型計程車更貴。")],
   "related": ["climate-card-vs-tmoney", "google-maps-korea"],
   "sources": [("AREX — 票價與時刻", "https://www.airportrailroad.com/train/normal/fare"),
               ("仁川機場 — 市內交通", "https://www.airport.kr/"),
               ("首爾市 — 交通票價", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021")],
 }},
 "guides": {
   "money-payments-korea": {
     "name": "金錢、小費與付款",
     "oneline": "卡片、現金、小費與匯率陷阱，五分鐘看完。",
     "title": "韓國金錢：卡片、現金、小費與付款（2026） | K-TripKit",
     "desc": "韓國金錢怎麼運作：幾乎到處可刷卡、不用給小費、市場要現金、ATM 手續費、Kakao Pay 限制，以及免稅與退稅的差別。",
     "summary": ["幾乎到處可刷卡；準備 50,000–100,000₩ 現金給市場與小店。",
                 "不用給小費；部分餐廳已加 10% 服務費，看帳單。",
                 "刷卡機問要用哪種幣別時，一律選 KRW，否則多付 3–5%。"],
     "h1": "韓國金錢：五分鐘版",
     "lede": "韓國幾乎無現金，但不是全部。該帶多少現金、卡片什麼時候會失敗、為什麼沒人收小費，以及一個讓你多付 3–5% 的選擇。",
     "body": """
<div class="keybox">
  <p class="keybox-title">結論先說</p>
  <ul>
    <li><strong>卡片：</strong>海外 Visa、Mastercard 幾乎都能用，Amex 較不穩。</li>
    <li><strong>現金：</strong>留 50,000–100,000₩ 給市場、小店與部分計程車。</li>
    <li><strong>小費：</strong>不用。部分餐廳帳單已含 10% 服務費。</li>
    <li><strong>用 KRW 付款</strong>——刷卡機問「用本國幣別嗎」時要拒絕。</li>
  </ul>
</div>

<h2>卡片與現金，各自失效的地方</h2>
<p>首爾靠卡片運作：便利商店、咖啡店、售票機、多數計程車都收。真正需要現金的，正是最需要的地方：廣藏市場攤位、小店麵館、部分社區巴士，以及讀卡機壞掉的計程車。</p>
<p>海外卡失敗多半發生在韓國網站結帳，不是店家。售票網站拒絕時換一張卡或 PayPal，不要先怪銀行。</p>

<h2>小費與服務費</h2>
<p>韓國沒有小費文化。餐廳、計程車、飯店都不加。少數高級餐廳會加 <strong>10% 服務費</strong>，觀光區也可能默默加上——看收據。計程車湊整數是選擇，不是慣例。</p>

<h2>刷卡機的匯率陷阱</h2>
<p>有些刷卡機會問要不要用你的本國幣別結帳（例如 ₩92,000 變成「EUR 62.10」）。這是動態貨幣轉換，匯率通常差 3–5%。每次都選 <strong>KRW</strong>。ATM 也一樣。</p>

<h2>換現金與手續費</h2>
<p>仁川機場與便利商店的 ATM 收海外卡，找「Global」或「Foreign card」標示。韓國銀行每次約收 3,000–4,000₩，加上自己銀行的費用，所以一次領多一點。明洞與機場換匯對 USD、JPY、CNY 較有競爭力；飯店方便但匯率較差。</p>

<h2>支付 App</h2>
<p>Kakao Pay、Naver Pay 通常需要韓國帳戶或韓國卡，多數旅客無法使用。Apple Pay 在支援的刷卡機可用，但小店仍常刷卡。實體卡最可靠。</p>

<h2>物價參考（2026）</h2>
<table class="tbl">
  <thead><tr><th>項目</th><th>常見價格</th></tr></thead>
  <tbody>
    <tr><td>地鐵</td><td>1,550₩</td></tr>
    <tr><td>市區公車</td><td>1,500₩</td></tr>
    <tr><td>咖啡</td><td>4,500–6,500₩</td></tr>
    <tr><td>簡單一餐</td><td>9,000–15,000₩</td></tr>
    <tr><td>便利商店午餐</td><td>5,000–8,000₩</td></tr>
    <tr><td>計程車起跳（首爾）</td><td>4,800₩</td></tr>
    <tr><td>機場鐵道到首爾站</td><td>4,750₩</td></tr>
  </tbody>
</table>

<h2>免稅不等於退稅</h2>
<p>免稅店一開始就不含稅。退稅店先收含稅價，再在櫃檯或機場退 5–8%（每張收據 15,000₩ 以上）。兩者是不同制度，不要期待同一筆消費兩邊都拿。</p>

<h2>三個省錢習慣</h2>
<ul>
  <li><strong>用 T-money 或氣候同行卡</strong>，比單程票便宜 100₩，轉乘免費。</li>
  <li><strong>退稅請一次結帳</strong>：15,000₩ 門檻是每張收據。</li>
  <li><strong>上車看跳表</strong>；夜間加成約 22:00–04:00。</li>
</ul>

<p class="note">價格與刷卡狀況於 2026 年 12 月 8 日依營運方與 VisitKorea 查核。銀行手續費依你的卡片規定。</p>
""",
     "sources": [("VisitKorea — 金錢與付款", "https://english.visitkorea.or.kr/"),
                 ("韓國關稅廳 — 退稅", "https://www.customs.go.kr/"),
                 ("首爾市物價資訊", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021")],
   },
   "korea-essentials-1330": {
     "name": "1330 與緊急電話",
     "oneline": "該打給誰、該開哪個 App，旅程出狀況時。",
     "title": "韓國緊急電話、1330 與必備 App（2026） | K-TripKit",
     "desc": "韓國旅遊急難：1330 觀光熱線、112 警察、119 救護、1345 出入境、遺失物、藥局，以及出發前該裝的五個 App。",
     "summary": ["1330 是 24 小時韓國觀光熱線，提供英日中文免費翻譯。",
                 "112 警察、119 消防與救護；海外 SIM 也能撥通。",
                 "Naver Map、Kakao T、Papago、KakaoTalk 出發前裝好，日常問題解決九成。"],
     "h1": "在韓國出事的時候",
     "lede": "多數旅程都順利。不順利的那天，通常只需要一個電話號碼和一個 App。起飛前先存好。",
     "body": """
<div class="keybox">
  <p class="keybox-title">結論先說</p>
  <ul>
    <li><strong>1330</strong> — 韓國觀光熱線，24 小時，免費翻譯與旅遊協助。</li>
    <li><strong>112</strong> 警察 · <strong>119</strong> 消防與救護 · <strong>1345</strong> 出入境。</li>
    <li><strong>東西掉了？</strong> 警察遺失物網站 lost112.go.kr，地鐵則找站務室。</li>
    <li><strong>藥局</strong>標示 약국，約 19:00 關門；便利商店整夜營業。</li>
  </ul>
</div>

<h2>現在就存的號碼</h2>
<table class="tbl">
  <thead><tr><th>號碼</th><th>用途</th><th>語言</th></tr></thead>
  <tbody>
    <tr><td>1330</td><td>韓國觀光熱線——翻譯、交通、申訴</td><td>英日中文俄越泰</td></tr>
    <tr><td>112</td><td>警察</td><td>可請求翻譯</td></tr>
    <tr><td>119</td><td>消防、救護、救援</td><td>可請求翻譯</td></tr>
    <tr><td>1345</td><td>出入境綜合服務</td><td>英日中等</td></tr>
    <tr><td>1339</td><td>緊急醫療資訊（以韓語為主）</td><td>多為韓語</td></tr>
  </tbody>
</table>
<p>用海外手機撥 <strong>+82-2-1330</strong>。112、119 可直接撥，不會韓語就說「English」等翻譯。</p>

<h2>最常被忘記的 1330</h2>
<p>由韓國觀光公社營運，24 小時接聽。可以幫你跟計程車司機翻譯、打電話給餐廳、說明公車路線、受理超收申訴。多數電話免費，比翻譯 App 更快解決語言問題。</p>

<h2>醫療</h2>
<p>嚴重急症打 119。一般門診找大學醫院的「國際診療中心」，首爾有好幾家英語可通。藥局（약국）處理小病，帶著翻譯好的紙條或想買的藥的照片。旅平險多為先付後理賠，收據全部留著。</p>

<h2>護照、手機、行李遺失</h2>
<ul>
  <li><strong>護照：</strong>先報警，再到使館或領事館辦緊急旅行文件。</li>
  <li><strong>手機：</strong>報警並通知電信商；保險通常需要報案證明。</li>
  <li><strong>地鐵行李：</strong>先找站務室，遺失物會送到該路線的遺失物中心。</li>
  <li><strong>計程車：</strong>留收據，上面有車號；刷卡付款可留下紀錄。</li>
</ul>

<h2>出發前裝好的五個 App</h2>
<ol class="steps">
  <li><strong>Naver Map</strong> — 唯一有步行路線與英日中文的地圖。</li>
  <li><strong>Kakao T</strong> — 計程車；註冊要簡訊碼，先辦好。</li>
  <li><strong>Papago</strong> — 菜單與招牌的相機翻譯，韓語特別強。</li>
  <li><strong>KakaoTalk</strong> — 人人都在用，也是 Kakao T 的登入方式。</li>
  <li><strong>T-money／行動 T-money</strong> — 查餘額與加值。</li>
</ol>

<h2>安全小提醒</h2>
<p>首爾夜間安全，最常見的糾紛是計程車費：堅持跳表，用 Kakao T 留下路線紀錄。緊急警報是韓文簡訊，內容可以忽略，但人潮異常時用 Naver Map 查管制。不用給小費，也沒有正當的人會打電話要你的卡號。</p>

<p class="note">號碼與服務於 2026 年 12 月 8 日依 VisitKorea 與政府資料查核。時間會變，請撥 1330 確認。</p>
""",
     "sources": [("VisitKorea — 1330 觀光熱線", "https://english.visitkorea.or.kr/"),
                 ("韓國警察廳 — lost112", "https://www.lost112.go.kr/"),
                 ("韓國觀光公社", "https://kto.visitkorea.or.kr/")],
   },
 },
},
"zh-cn": {
 "feedback": {
  "title": "功能许愿与错误报告（私信） | K-TripKit",
  "desc": "需要什么功能、发现错误，都欢迎反馈，我们会确认后尽快更新到网站。一对一私人信箱，不会公开，邮箱选填。",
  "h1": "需要什么功能，或发现了错误？",
  "lede": "想要的功能、用起来出错的地方，都可以从这里告诉我们。每一条都会确认，并尽快更新到网站。这是一对一的私人信箱，内容不会被公开。",
  "promise_h": "我们如何处理你的反馈",
  "promise": "功能许愿与错误报告都会逐条确认，能修的会尽快更新到网站。写清在哪一页、当时在做什么，我们能更快找到问题。",
  "types": {
   "tool": "功能许愿",
   "course": "旅游行程",
   "correction": "错误报告",
   "other": "其他"
  },
  "type": "类型",
  "message": "内容",
  "message_ph": "你需要什么功能？哪一页、哪个城市或场馆出了错误？",
  "email": "邮箱（选填）",
  "email_hint": "需要回复再填。",
  "submit": "发送",
  "sending": "发送中…",
  "success": "谢谢，已收到。我们会确认后尽快更新。",
  "fallback": "目前无法从表单发送，请直接发邮件：",
  "mail": "打开邮箱",
  "error": "请再多写一点（至少 10 个字）。",
  "error_email": "邮箱格式看起来不完整。请修改，或留空。",
  "privacy": "内容只用于回复与改进网站，邮箱不会公开。",
  "email_alt": "改用邮箱",
  "lang_note": "会自动附上你的语言（{lang}）。",
  "cta_home": "许愿功能或报告错误"
 },

 "airport_areas": {"myeongdong": "明洞", "hongdae": "弘大", "gangnam": "江南", "jamsil": "蚕室", "seoul-station": "首尔站"},
 "nav": {"courses": "行程"},
 "categories": {
   "money": {"name": "金钱与购物", "desc": "退税、价格与付款——在走到柜台之前。"},
   "transit": {"name": "交通与抵达", "desc": "从机场到市区，以及哪张交通卡真的划算。"},
   "kpop": {"name": "K-POP 与演唱会", "desc": "售票、场馆，还有回家的末班车。"},
   "food": {"name": "饮食与应急", "desc": "吃得安全，出事时该打给谁。"},
 },
 "common": {"feedback": "意见反馈", "sponsor": {"badge": "Partner Pick", "sponsored": "赞助", "note": "此为付费版位，已标注为赞助。"}},
 "home": {"fact_refund_label": "每张收据退税门槛", "meta_line": "免注册・官方来源・加载后可离线", "cta_courses": "看行程", "courses_title": "按天数与目的选好的现成路线", "courses_sub": "半日或四天、K-POP 或宫殿。每条路线都有逐站时间与可粘进地图的韩文名。", "courses_cta": "找行程", "categories_summary": ["十个工具分成五组：金钱、交通、日常、K-POP、饮食。", "每组都把相关指南放在工具旁边。", "全部在浏览器运行，七种语言。"], "quick_title": "直接开始", "quick_sub": "10 个工具，一键直达。机场、场馆、柜台真正用得到的东西。"},
 "courses": {
   "title": "韩国旅游行程 — 按天数、地区、主题搜索 | K-TripKit",
   "desc": "半日到 4 天以上，首尔、釜山、济州、庆州，K-POP、美食、宫殿、购物。每条路线都有车站、时间与地图技巧。",
   "h1": "找到适合这趟旅行的行程",
   "lede": "按天数、地区和目的筛选。每条路线都是实际的车站顺序，附步行时间和可粘进 Naver Map 的韩文名称。",
   "filters": {"duration": "天数", "region": "地区", "theme": "主题", "search": "搜索", "search_ph": "宫殿、咖啡、演唱会、市场…", "reset": "重置", "all": "全部"},
   "duration": {"half": "半日", "1d": "1 天", "2-3d": "2–3 天", "4d": "4 天以上"},
   "region": {"seoul": "首尔", "busan": "釜山", "jeju": "济州", "gyeongju": "庆州"},
   "theme": {"kpop": "K-POP", "food": "美食与咖啡", "palace": "宫殿与传统", "shopping": "购物与 K-Beauty"},
   "results": "{n} 条行程", "no_results": "没有符合条件的行程，试着减少条件。",
   "stops": "{n} 站", "total": "约 {h} 小时", "view": "看路线", "hide": "收起",
   "station": "车站", "line": "{n} 号线", "min": "分", "map_tip": "把韩文名称粘进 Naver Map——英文名常带你去另一家分店。",
   "search_tip": "提示：搜索也会匹配车站名。",
   "saved": "条件已存在网址里，分享就能送出同一份清单。",
   "items": {
     "seoul-kpop-day": {"title": "首尔 K-POP 一日：从 HYBE 到弘大到蚕室", "summary": "经纪公司总部、COEX、街头表演、周边，最后到演唱会场馆。"},
     "seoul-palace-half": {"title": "半日宫殿：景福宫到清溪川", "summary": "四小时、一个韩屋村、一段溪边散步——经典的第一天上午。"},
     "seoul-food-day": {"title": "首尔美食一日：市场、巷弄与圣水", "summary": "广藏市场吃早餐、益善洞午餐、圣水咖啡、鹭梁津晚餐。"},
     "seoul-beauty-day": {"title": "首尔美妆一日：明洞到圣水", "summary": "护肤品采购、DDP 设计、买手店与商场，还排了退税点。"},
     "seoul-night-half": {"title": "首尔之夜：弘大、望远、汉江", "summary": "街头小吃、本地市场、河滨公园——四小时，不用挤宫殿。"},
     "busan-food-2d": {"title": "釜山两天：村落、市场与海滩", "summary": "甘川、札嘎其、广安里、海云台，最后坐天空舱。"},
     "jeju-3d": {"title": "济州三天：海滩、山峰与海鲜", "summary": "咸德、城山、西归浦市场与茶园，开车或坐公交环岛。"},
     "gyeongju-palace-day": {"title": "庆州一日：寺院、古坟与皇理团路", "summary": "从首尔坐 KTX，上午佛国寺，傍晚看古都古坟。"},
     "seoul-4day-first": {"title": "首尔四天：第一次来的标准路线", "summary": "宫殿、K-POP、购物与汉江——一座城市，四天，不浪费换乘。"},
   },
 },
 "tools": {"airport-transfer": {
   "name": "机场交通",
   "oneline": "仁川或金浦到首尔五个住宿区：AREX、巴士、出租车，含实际时间与末班车。",
   "title": "仁川机场到首尔：交通比较（2026） | K-TripKit",
   "desc": "比较仁川 T1/T2 或金浦到明洞、弘大、江南、蚕室、首尔站的 AREX、机场巴士与出租车：费用、时间、末班车。",
   "summary": ["AREX 普通列车到首尔站：T1 4,750₩、T2 5,350₩，59–66 分钟，最便宜也最稳。",
               "普通列车末班：T1 23:38、T2 23:32。之后只剩出租车或夜间巴士。",
               "到江南出租车 75,000–90,000₩、75 分钟；机场巴士约 17,000₩，行李多时更轻松。"],
   "h1": "从机场到首尔，不用猜",
   "lede": "三种进城方式、五个住宿区，还有一个决定一切的数字：末班车。选好机场、住宿区与抵达时间。",
   "ui": {"airport": "抵达机场", "area": "住宿地区", "party": "人数", "arrival": "预计抵达时间（KST）",
          "compare": "比较", "arex": "AREX＋地铁", "bus": "机场巴士", "taxi": "出租车", "fare": "费用", "time": "门到门",
          "recommend": "最适合你", "last": "末班车", "late": "抵达时间已过末班车，只能坐出租车或夜间巴士。",
          "per_person": "每人", "for_party": "{n} 人", "note": "2026 年 12 月 8 日核查的估算。出租车含过路费，依路况变动。",
          "bus_note": "利木津巴士依路线约 05:30–22:00。", "arex_note": "普通列车；直达车 13,000₩、43 分钟，但只停首尔站。",
          "gmp": "金浦已在首尔市内：5／9 号线或 AREX，1,550–1,750₩，30–40 分钟。", "share": "复制分享链接",
          "walk": "步行", "best": "推荐"},
   "how": [("选机场与住宿区", "仁川有两个航站楼，火车与巴士站不同。金浦在首尔市内，近得多。"),
           ("用末班车检查抵达时间", "去首尔的普通列车 T1 23:38、T2 23:32 发车。深夜抵达就只能出租车或夜间巴士。"),
           ("按行李选方式", "AREX 最快最便宜；利木津停在酒店附近；出租车是唯一门到门。")],
   "faq": [("直达车值得吗？", "只有要去首尔站、且在意那 16 分钟时：13,000₩ 对 4,750₩。它不停弘大或金浦机场。"),
           ("可以用气候同行卡从机场进城吗？", "不行。只能在仁川机场 T1/T2 下车，不能上车。AREX 票价另付。"),
           ("机场巴士到几点？", "多数路线约 22:00 收班。之后若列车还在就坐列车，否则出租车。"),
           ("到首尔出租车多少钱？", "按地区 55,000–95,000₩（含过路费）；5 人以上大型出租车更贵。")],
   "related": ["climate-card-vs-tmoney", "google-maps-korea"],
   "sources": [("AREX — 票价与时刻", "https://www.airportrailroad.com/train/normal/fare"),
               ("仁川机场 — 市内交通", "https://www.airport.kr/"),
               ("首尔市 — 交通票价", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021")],
 }},
 "guides": {
   "money-payments-korea": {
     "name": "金钱、小费与付款",
     "oneline": "卡片、现金、小费与汇率陷阱，五分钟看完。",
     "title": "韩国金钱：卡片、现金、小费与付款（2026） | K-TripKit",
     "desc": "韩国金钱怎么运作：几乎到处能刷卡、不用给小费、市场要现金、ATM 手续费、Kakao Pay 限制，以及免税与退税的区别。",
     "summary": ["几乎到处能刷卡；准备 50,000–100,000₩ 现金给市场与小店。",
                 "不用给小费；部分餐厅已加 10% 服务费，看账单。",
                 "刷卡机问用哪种币别时，一律选 KRW，否则多付 3–5%。"],
     "h1": "韩国金钱：五分钟版",
     "lede": "韩国几乎无现金，但不是全部。该带多少现金、卡片什么时候会失败、为什么没人收小费，以及一个让你多付 3–5% 的选择。",
     "body": """
<div class="keybox">
  <p class="keybox-title">先说结论</p>
  <ul>
    <li><strong>卡片：</strong>海外 Visa、Mastercard 几乎都能用，Amex 较不稳。</li>
    <li><strong>现金：</strong>留 50,000–100,000₩ 给市场、小店与部分出租车。</li>
    <li><strong>小费：</strong>不用。部分餐厅账单已含 10% 服务费。</li>
    <li><strong>用 KRW 付款</strong>——刷卡机问“用本国币别吗”时要拒绝。</li>
  </ul>
</div>

<h2>卡片与现金，各自失效的地方</h2>
<p>首尔靠卡片运转：便利店、咖啡店、售票机、多数出租车都收。真正需要现金的，正是最需要的地方：广藏市场摊位、小店面馆、部分社区巴士，以及读卡机坏掉的出租车。</p>
<p>海外卡失败多在韩国网站结账，不是店里。售票网站拒绝时换一张卡或 PayPal，不要先怪银行。</p>

<h2>小费与服务费</h2>
<p>韩国没有小费文化。餐厅、出租车、酒店都不加。少数高档餐厅会加 <strong>10% 服务费</strong>，旅游区也可能默默加上——看收据。出租车凑整是选择，不是惯例。</p>

<h2>刷卡机的汇率陷阱</h2>
<p>有些刷卡机会问要不要用你的本国币别结账（例如 ₩92,000 变成“EUR 62.10”）。这是动态货币转换，汇率通常差 3–5%。每次都选 <strong>KRW</strong>。ATM 也一样。</p>

<h2>换现金与手续费</h2>
<p>仁川机场与便利店的 ATM 收海外卡，找“Global”或“Foreign card”标识。韩国银行每次约收 3,000–4,000₩，加上自己银行的费用，所以一次多取一点。明洞与机场换汇对 USD、JPY、CNY 较有竞争力；酒店方便但汇率较差。</p>

<h2>支付 App</h2>
<p>Kakao Pay、Naver Pay 通常需要韩国账户或韩国卡，多数游客用不了。Apple Pay 在支持的刷卡机可用，但小店仍常刷卡。实体卡最可靠。</p>

<h2>物价参考（2026）</h2>
<table class="tbl">
  <thead><tr><th>项目</th><th>常见价格</th></tr></thead>
  <tbody>
    <tr><td>地铁</td><td>1,550₩</td></tr>
    <tr><td>市区公交</td><td>1,500₩</td></tr>
    <tr><td>咖啡</td><td>4,500–6,500₩</td></tr>
    <tr><td>简单一餐</td><td>9,000–15,000₩</td></tr>
    <tr><td>便利店午餐</td><td>5,000–8,000₩</td></tr>
    <tr><td>出租车起步（首尔）</td><td>4,800₩</td></tr>
    <tr><td>机场铁路到首尔站</td><td>4,750₩</td></tr>
  </tbody>
</table>

<h2>免税不等于退税</h2>
<p>免税店一开始就不含税。退税店先收含税价，再在柜台或机场退 5–8%（每张收据 15,000₩ 以上）。两者是不同制度，不要期待同一笔消费两边都拿。</p>

<h2>三个省钱习惯</h2>
<ul>
  <li><strong>用 T-money 或气候同行卡</strong>，比单程票便宜 100₩，换乘免费。</li>
  <li><strong>退税请一次结账</strong>：15,000₩ 门槛是每张收据。</li>
  <li><strong>上车看计价器</strong>；夜间加成约 22:00–04:00。</li>
</ul>

<p class="note">价格与刷卡情况于 2026 年 12 月 8 日依运营方与 VisitKorea 核查。银行手续费依你的卡片规定。</p>
""",
     "sources": [("VisitKorea — 金钱与付款", "https://english.visitkorea.or.kr/"),
                 ("韩国关税厅 — 退税", "https://www.customs.go.kr/"),
                 ("首尔市物价信息", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021")],
   },
   "korea-essentials-1330": {
     "name": "1330 与紧急电话",
     "oneline": "该打给谁、该开哪个 App，旅程出状况时。",
     "title": "韩国紧急电话、1330 与必备 App（2026） | K-TripKit",
     "desc": "韩国旅游急难：1330 观光热线、112 警察、119 救护、1345 出入境、失物、药店，以及出发前该装的五个 App。",
     "summary": ["1330 是 24 小时韩国观光热线，提供英日中文免费翻译。",
                 "112 警察、119 消防与救护；海外 SIM 也能拨通。",
                 "Naver Map、Kakao T、Papago、KakaoTalk 出发前装好，日常问题解决九成。"],
     "h1": "在韩国出事的时候",
     "lede": "多数旅程都顺利。不顺利的那天，通常只需要一个电话号码和一个 App。起飞前先存好。",
     "body": """
<div class="keybox">
  <p class="keybox-title">先说结论</p>
  <ul>
    <li><strong>1330</strong> — 韩国观光热线，24 小时，免费翻译与旅游协助。</li>
    <li><strong>112</strong> 警察 · <strong>119</strong> 消防与救护 · <strong>1345</strong> 出入境。</li>
    <li><strong>东西丢了？</strong> 警察失物网站 lost112.go.kr，地铁则找站务室。</li>
    <li><strong>药店</strong>标识 약국，约 19:00 关门；便利店整夜营业。</li>
  </ul>
</div>

<h2>现在就存的号码</h2>
<table class="tbl">
  <thead><tr><th>号码</th><th>用途</th><th>语言</th></tr></thead>
  <tbody>
    <tr><td>1330</td><td>韩国观光热线——翻译、交通、投诉</td><td>英日中文俄越泰</td></tr>
    <tr><td>112</td><td>警察</td><td>可请求翻译</td></tr>
    <tr><td>119</td><td>消防、救护、救援</td><td>可请求翻译</td></tr>
    <tr><td>1345</td><td>出入境综合服务</td><td>英日中等</td></tr>
    <tr><td>1339</td><td>紧急医疗信息（以韩语为主）</td><td>多为韩语</td></tr>
  </tbody>
</table>
<p>用海外手机拨 <strong>+82-2-1330</strong>。112、119 可直接拨，不会韩语就说“English”等翻译。</p>

<h2>最常被忘记的 1330</h2>
<p>由韩国观光公社运营，24 小时接听。可以帮你跟出租车司机翻译、打电话给餐厅、说明公交路线、受理多收费投诉。多数电话免费，比翻译 App 更快解决语言问题。</p>

<h2>医疗</h2>
<p>严重急症打 119。一般门诊找大学医院的“国际诊疗中心”，首尔有好几家英语可通。药店（약국）处理小病，带着翻译好的纸条或想买的药的照片。旅平险多为先付后理赔，收据全部留着。</p>

<h2>护照、手机、行李丢失</h2>
<ul>
  <li><strong>护照：</strong>先报警，再到使馆或领事馆办紧急旅行证件。</li>
  <li><strong>手机：</strong>报警并通知运营商；保险通常需要报案证明。</li>
  <li><strong>地铁行李：</strong>先找站务室，失物会送到该线路的失物中心。</li>
  <li><strong>出租车：</strong>留收据，上面有车号；刷卡付款可留下记录。</li>
</ul>

<h2>出发前装好的五个 App</h2>
<ol class="steps">
  <li><strong>Naver Map</strong> — 唯一有步行路线与英日中文的地图。</li>
  <li><strong>Kakao T</strong> — 出租车；注册要短信码，先办好。</li>
  <li><strong>Papago</strong> — 菜单与招牌的相机翻译，韩语特别强。</li>
  <li><strong>KakaoTalk</strong> — 人人都在用，也是 Kakao T 的登录方式。</li>
  <li><strong>T-money／手机 T-money</strong> — 查余额与充值。</li>
</ol>

<h2>安全小提醒</h2>
<p>首尔夜间安全，最常见的纠纷是出租车费：坚持打表，用 Kakao T 留下路线记录。紧急警报是韩文短信，内容可以忽略，但人流异常时用 Naver Map 查管制。不用给小费，也没有正当的人会打电话要你的卡号。</p>

<p class="note">号码与服务于 2026 年 12 月 8 日依 VisitKorea 与政府资料核查。时间会变，请拨 1330 确认。</p>
""",
     "sources": [("VisitKorea — 1330 观光热线", "https://english.visitkorea.or.kr/"),
                 ("韩国警察厅 — lost112", "https://www.lost112.go.kr/"),
                 ("韩国观光公社", "https://kto.visitkorea.or.kr/")],
   },
 },
},
}
