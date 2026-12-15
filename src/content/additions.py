# -*- coding: utf-8 -*-
"""Content added with the Courses / category / airport / essentials expansion.

Kept separate so the original per-language modules stay manageable.
Merged into CONTENT at build time (deep merge).
"""
from __future__ import annotations

ADD = {
"en": {
 "feedback": {
  "title": "Request a feature or report an error — private feedback | K-TripKit",
  "desc": "Need a feature, or found an error? Report it and we check it and update the site quickly. Private 1:1 inbox, nothing posted publicly, email optional.",
  "h1": "Request a feature, or report an error",
  "lede": "If a tool is missing something or you hit an error, tell us here. Every report is checked and the fix goes into the site quickly. This is a private 1:1 inbox — nothing you write is published.",
  "promise_h": "What happens to your report",
  "promise": "Feature requests and error reports are all read and checked, and what can be fixed goes live in the next update. The page you were on and what you were doing make it much faster to reproduce.",
  "types": {
   "tool": "Feature request",
   "course": "Travel course",
   "correction": "Bug report",
   "other": "Other"
  },
  "type": "What is it?",
  "message": "Your message",
  "message_ph": "Which feature do you need? Which page, city or venue had the error?",
  "email": "Email (optional)",
  "email_hint": "Only if you want a reply.",
  "submit": "Send",
  "sending": "Sending…",
  "success": "Thank you — received. We will check it and update the site.",
  "fallback": "The form could not send right now. Email us directly instead:",
  "mail": "Open email app",
  "error": "Please add a little more detail (at least 10 characters).",
  "error_email": "That email address looks incomplete. Fix it, or leave the field empty.",
  "privacy": "We use your message only to reply or improve the site. Your email is never shown publicly.",
  "email_alt": "Prefer email?",
  "lang_note": "Your language ({lang}) is included automatically.",
  "cta_home": "Request a feature or report an error"
 },

 "airport_areas": {"myeongdong": "Myeongdong", "hongdae": "Hongdae", "gangnam": "Gangnam", "jamsil": "Jamsil", "seoul-station": "Seoul Station"},
 "nav": {"courses": "Courses"},
 "categories": {
   "money": {"name": "Money & Shopping", "desc": "Refunds, prices and paying — before you reach the counter."},
   "transit": {"name": "Transit & Arrival", "desc": "Airport to city, and which transit card actually pays."},
   "kpop": {"name": "K-Pop & Concerts", "desc": "Ticket drops, venues and the last train home."},
   "food": {"name": "Food & Survival", "desc": "Eating safely, and who to call when something goes wrong."},
 },
 "common": {"feedback": "Feedback", "sponsor": {"badge": "Partner Pick", "sponsored": "Sponsored", "note": "Paid placement, marked as sponsored."}},
 "home": {"fact_refund_label": "Tax refund floor per receipt", "meta_line": "No sign-up · Official sources · Works offline once loaded", "cta_courses": "Browse courses", "courses_title": "Ready-made routes, by length and taste", "courses_sub": "Half a day or four, K-pop or palaces — each route is a station-by-station plan with times and map names.", "courses_cta": "Find a course", "categories_summary": ["Ten tools in five groups: money, transit, daily, K-pop, food.", "Each group keeps its guides next to the tool that does the work.", "Everything runs in the browser, in all seven languages."], "quick_title": "Jump straight in", "quick_sub": "Ten tools, one tap each. The things you need at the airport, the venue and the counter."},
 "courses": {
   "title": "Korea travel courses by length, region and theme | K-TripKit",
   "desc": "Find a Korea itinerary that fits: half-day to 4+ days, Seoul, Busan, Jeju or Gyeongju, K-pop, food, palaces or shopping. Each route lists stations, times and map tips.",
   "h1": "Find a course that fits your trip",
   "lede": "Filter by how long you have, where you are and what you came for. Every route is a real sequence of stations, with walking times and the Korean name to paste into Naver Map.",
   "filters": {"duration": "Trip length", "region": "Region", "theme": "Theme", "search": "Search", "search_ph": "palace, café, concert, market…", "reset": "Reset", "all": "All"},
   "duration": {"half": "Half day", "1d": "1 day", "2-3d": "2–3 days", "4d": "4+ days"},
   "region": {"seoul": "Seoul", "busan": "Busan", "jeju": "Jeju", "gyeongju": "Gyeongju"},
   "theme": {"kpop": "K-POP", "food": "Food & cafés", "palace": "Palaces & tradition", "shopping": "Shopping & K-beauty"},
   "results": "{n} courses", "no_results": "No course matches those filters. Try clearing one.",
   "stops": "{n} stops", "total": "≈ {h} hours", "view": "View route", "hide": "Hide route",
   "station": "Station", "line": "Line {n}", "min": "min", "map_tip": "Paste the Korean name into Naver Map — English names often land on another branch.",
   "search_tip": "Tip: the search box also matches station names.",
   "saved": "Your filters are in the URL — share it to send this exact list.",
   "items": {
     "seoul-kpop-day": {"title": "Seoul K-POP day: HYBE to Hongdae to Jamsil", "summary": "Agency HQ, COEX, busking streets, merch and a concert venue at the end — one day across Seoul's K-pop geography."},
     "seoul-palace-half": {"title": "Half-day palaces: Gyeongbokgung to Cheonggyecheon", "summary": "Four hours, one hanok village and a stream walk — the classic first-morning route, no backtracking."},
     "seoul-food-day": {"title": "Seoul food day: markets, alleys and Seongsu", "summary": "Gwangjang for breakfast, Ikseon-dong for lunch, Seongsu cafés, Noryangjin for dinner."},
     "seoul-beauty-day": {"title": "Seoul beauty day: Myeongdong to Seongsu", "summary": "Skincare haul, DDP design, concept stores and a mall finish — with a tax-refund stop built in."},
     "seoul-night-half": {"title": "Seoul after dark: Hongdae, Mangwon, Hangang", "summary": "Street food, a local market and a river park — four hours without palace crowds."},
     "busan-food-2d": {"title": "Busan in two days: villages, markets and beaches", "summary": "Gamcheon, Jagalchi, Gwangalli and Haeundae, with the sky capsule as the finish."},
     "jeju-3d": {"title": "Jeju in three days: beaches, peaks and seafood", "summary": "Hamdeok, Seongsan, Seogwipo market and a tea field — a car or bus loop around the island."},
     "gyeongju-palace-day": {"title": "Gyeongju day trip: temples, tombs and Hwangnidan", "summary": "KTX from Seoul, Bulguksa in the morning, the old capital's tombs at sunset."},
     "seoul-4day-first": {"title": "Seoul in four days: the first-timer route", "summary": "Palaces, K-pop, shopping and the river — one city, four days, no wasted transfers."},
   },
 },
 "tools": {"airport-transfer": {
   "name": "Airport transfer",
   "oneline": "Incheon or Gimpo to five Seoul bases: AREX, bus or taxi, with real times and the last-train cutoff.",
   "title": "Incheon Airport to Seoul: transfer finder (2026) | K-TripKit",
   "desc": "Compare AREX train, airport limousine and taxi from Incheon T1/T2 or Gimpo to Myeongdong, Hongdae, Gangnam, Jamsil or Seoul Station — cost, time and last train.",
   "summary": ["AREX all-stop to Seoul Station is ₩4,750 from T1 and ₩5,350 from T2, 59–66 minutes — the cheapest reliable option.",
               "The last all-stop train leaves T1 at 23:38 and T2 at 23:32; after that it is a taxi or night bus.",
               "A taxi to Gangnam is ₩75,000–90,000 and 75 minutes; the airport bus is ≈₩17,000 and slower but easier with bags."],
   "h1": "Airport to Seoul, without the guesswork",
   "lede": "Three ways in, five places to stay, one cutoff that decides everything: the last train. Pick your airport, base and arrival time.",
   "ui": {"airport": "Arrival airport", "area": "Where you are staying", "party": "Travellers", "arrival": "Planned arrival time (KST)",
          "compare": "Compare options", "arex": "AREX + subway", "bus": "Airport bus", "taxi": "Taxi", "fare": "Fare", "time": "Door to door",
          "recommend": "Best for you", "last": "Last train", "late": "Arrival after the last train — taxi or night bus only.",
          "per_person": "per person", "for_party": "for {n}", "note": "Estimates, checked 8 Dec 2026. Taxi fares include tolls and vary with traffic.",
          "bus_note": "Limousine buses run roughly 05:30–22:00 depending on route.", "arex_note": "All-stop train; the express is ₩13,000 and 43 minutes but stops only at Seoul Station.",
          "gmp": "Gimpo is already in Seoul: subway Line 5/9 or AREX, ₩1,550–1,750, 30–40 minutes.", "share": "Copy share link",
          "walk": "walk", "best": "Recommended"},
   "how": [("Pick the airport and base", "Incheon has two terminals; the train and bus stops differ. Gimpo is inside Seoul and much closer."),
           ("Check the arrival time against the last train", "The all-stop train toward Seoul leaves T1 at 23:38 and T2 at 23:32. A late landing means taxi or night bus."),
           ("Match the option to your luggage", "AREX is fastest and cheapest; the limousine drops you nearer the hotel; a taxi is the only door-to-door option.")],
   "faq": [("Is the airport express worth it?", "Only if you are going to Seoul Station and value 16 minutes: ₩13,000 versus ₩4,750. It does not stop at Hongdae or Gimpo Airport."),
           ("Can I use a Climate Card from the airport?", "No. You can only exit at Incheon Airport T1/T2 with it, not board. Pay the AREX fare separately."),
           ("How late do airport buses run?", "Most limousine routes stop around 22:00. After that, use the train if it is still running, then a taxi."),
           ("How much is a taxi to Seoul?", "₩55,000–95,000 depending on the area, including tolls; a jumbo taxi for 5+ people costs more.")],
   "related": ["climate-card-vs-tmoney", "google-maps-korea"],
   "sources": [("AREX — fares and timetable", "https://www.airportrailroad.com/train/normal/fare"),
               ("Incheon Airport — ground transport", "https://www.airport.kr/"),
               ("Seoul Metropolitan Government — transit fares", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021")],
 }},
 "guides": {
   "money-payments-korea": {
     "name": "Money, tipping & paying",
     "oneline": "Cards, cash, tipping and the currency traps — in five minutes.",
     "title": "Money in Korea: cards, cash, tipping & payments (2026) | K-TripKit",
     "desc": "How money works in Korea: cards accepted almost everywhere, no tipping, cash for markets, ATM fees, Kakao Pay limits and the tax-refund difference.",
     "summary": ["Cards work almost everywhere; carry ₩50,000–100,000 in cash for markets and small restaurants.",
                 "Tipping is not expected. Some restaurants add a 10% service charge — check the bill.",
                 "Always pay in KRW when a terminal offers a choice; refuse dynamic currency conversion."],
     "h1": "Money in Korea: the five-minute version",
     "lede": "Korea is close to cashless, but not quite. Here is what to carry, when a card fails, why nobody expects a tip, and the one currency choice that costs you 3–5%.",
     "body": """
<div class="keybox">
  <p class="keybox-title">The short answer</p>
  <ul>
    <li><strong>Cards:</strong> foreign Visa and Mastercard work almost everywhere. Amex is less reliable.</li>
    <li><strong>Cash:</strong> keep ₩50,000–100,000 for markets, small restaurants and some taxis.</li>
    <li><strong>Tipping:</strong> not expected. A 10% service charge may already be on the bill.</li>
    <li><strong>Pay in KRW</strong> — never accept "pay in your home currency" at a terminal.</li>
  </ul>
</div>

<h2>Cards, cash and where each fails</h2>
<p>Seoul runs on cards: convenience stores, cafés, subway ticket machines and most taxis accept them. The exceptions are the places you most want cash: Gwangjang Market stalls, tiny noodle shops, some village buses and the odd taxi with a broken reader.</p>
<p>Foreign-issued cards sometimes fail on Korean online checkout pages, not in shops. If a ticket site rejects your card, try another card or PayPal; do not assume your bank blocked it.</p>

<h2>Tipping and service charges</h2>
<p>Nobody expects a tip in Korea. Restaurants, taxis and hotels do not add one. A few upscale restaurants add a <strong>10% service charge</strong> to the bill, and some tourist-area places include it quietly — read the receipt. Rounding up a taxi fare is optional and unusual.</p>

<h2>The currency trap at the terminal</h2>
<p>Some card terminals offer to charge you in your home currency ("EUR 62.10" instead of "₩92,000"). That is dynamic currency conversion, and the rate is usually 3–5% worse. Choose <strong>KRW</strong> every time. The same applies at ATMs.</p>

<h2>Getting cash and what it costs</h2>
<p>ATMs at Incheon Airport and in convenience stores accept foreign cards; look for the "Global" or "Foreign card" label. Korean banks charge roughly ₩3,000–4,000 per withdrawal plus your own bank's fee, so take larger amounts less often. Money changers in Myeongdong and at the airport are competitive for USD, JPY and CNY; exchanging at your hotel is convenient but usually worse.</p>

<h2>Payment apps</h2>
<p>Kakao Pay and Naver Pay generally need a Korean bank account or Korean card, so most visitors cannot use them. Apple Pay works where the terminal supports it, but many small shops still swipe. Your physical card is the reliable option.</p>

<h2>What things cost (2026)</h2>
<table class="tbl">
  <thead><tr><th>Item</th><th>Typical price</th></tr></thead>
  <tbody>
    <tr><td>Subway ride</td><td>₩1,550</td></tr>
    <tr><td>City bus</td><td>₩1,500</td></tr>
    <tr><td>Coffee</td><td>₩4,500–6,500</td></tr>
    <tr><td>Simple meal</td><td>₩9,000–15,000</td></tr>
    <tr><td>Convenience-store lunch</td><td>₩5,000–8,000</td></tr>
    <tr><td>Taxi base fare (Seoul)</td><td>₩4,800</td></tr>
    <tr><td>Airport train to Seoul Station</td><td>₩4,750</td></tr>
  </tbody>
</table>

<h2>Tax refund is not tax-free</h2>
<p>Duty-free shops sell without the tax up front. Tax-refund shops charge the tax and give 5–8% back at the counter or airport, with a ₩15,000 minimum per receipt. They are different systems — do not expect both on the same purchase.</p>

<h2>Three habits that save money</h2>
<ul>
  <li><strong>Use T-money or a Climate Card</strong> instead of single-ride tickets: ₩100 cheaper per ride and transfers are free.</li>
  <li><strong>Pay once per store</strong> when shopping for a tax refund: the ₩15,000 minimum is per receipt.</li>
  <li><strong>Check the taxi meter</strong> at the start. Night surcharge applies roughly 22:00–04:00.</li>
</ul>

<p class="note">Prices and card acceptance checked 8 December 2026 against operator and VisitKorea guidance. Bank fees vary — check your own card terms.</p>
""",
     "sources": [("VisitKorea — money and payments", "https://english.visitkorea.or.kr/"),
                 ("Korea Customs Service — tax refund", "https://www.customs.go.kr/"),
                 ("Seoul fare information", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021")],
   },
   "korea-essentials-1330": {
     "name": "1330 & emergency",
     "oneline": "Who to call, which app to open, and what to do when a day goes wrong.",
     "title": "Korea emergency numbers, 1330 hotline & essential apps (2026) | K-TripKit",
     "desc": "Korea travel emergencies: 1330 travel hotline, 112 police, 119 ambulance, 1345 immigration, lost items, pharmacies and the five apps to install before you fly.",
     "summary": ["1330 is the 24-hour Korea Travel Hotline — free interpretation and travel help in English, Japanese and Chinese.",
                 "112 for police, 119 for fire and ambulance; both work from any phone, including foreign SIMs.",
                 "Install Naver Map, Kakao T, Papago and KakaoTalk before you land; they cover 90% of daily problems."],
     "h1": "When something goes wrong in Korea",
     "lede": "Most trips go fine. The ones that do not usually need one phone number and one app. Save these before you fly.",
     "body": """
<div class="keybox">
  <p class="keybox-title">The short answer</p>
  <ul>
    <li><strong>1330</strong> — Korea Travel Hotline, 24 hours, free interpretation and travel help.</li>
    <li><strong>112</strong> police · <strong>119</strong> fire and ambulance · <strong>1345</strong> immigration.</li>
    <li><strong>Lost something?</strong> Police lost-property portal lost112.go.kr, or the station office for subway items.</li>
    <li><strong>Pharmacies</strong> are marked 약국 and close around 19:00; convenience stores sell basics all night.</li>
  </ul>
</div>

<h2>The numbers to save now</h2>
<table class="tbl">
  <thead><tr><th>Number</th><th>What it is</th><th>Languages</th></tr></thead>
  <tbody>
    <tr><td>1330</td><td>Korea Travel Hotline — interpretation, transport, complaints</td><td>EN, JA, ZH, RU, VI, TH</td></tr>
    <tr><td>112</td><td>Police</td><td>Interpretation on request</td></tr>
    <tr><td>119</td><td>Fire, ambulance, rescue</td><td>Interpretation on request</td></tr>
    <tr><td>1345</td><td>Immigration Contact Center</td><td>EN, JA, ZH and more</td></tr>
    <tr><td>1339</td><td>Emergency medical information (Korean-led)</td><td>Mostly Korean</td></tr>
  </tbody>
</table>
<p>From a foreign phone, dial <strong>+82-2-1330</strong> for the hotline. 112 and 119 work directly; if you cannot speak Korean, say "English" and wait — interpretation is available.</p>

<h2>1330 is the one people forget</h2>
<p>The Korea Travel Hotline is run by the Korea Tourism Organization and answers 24 hours a day. They interpret for taxi drivers, call a restaurant for you, explain a bus route and take complaints about overcharging. It is free from most phones and is the fastest way to solve a language problem without a translation app.</p>

<h2>Medical care</h2>
<p>For a serious emergency call 119. For a walk-in clinic, look for a university hospital's "international clinic" — Seoul has several with English-speaking staff. Pharmacies (약국) handle minor problems; show the pharmacist a translated note or a photo of the medicine you need. Travel insurance that pays upfront and reimburses later is the norm; keep every receipt.</p>

<h2>Lost passports, phones and bags</h2>
<ul>
  <li><strong>Passport:</strong> report to police, then your embassy or consulate for an emergency travel document.</li>
  <li><strong>Phone:</strong> report to police and your carrier; a police report is usually required for insurance.</li>
  <li><strong>Bag on the subway:</strong> contact the station office first; items are kept at the line's lost-property office.</li>
  <li><strong>Taxi:</strong> keep the receipt — it carries the car number. Paying by card makes the trip traceable.</li>
</ul>

<h2>Five apps to install before you fly</h2>
<ol class="steps">
  <li><strong>Naver Map</strong> — the only map with walking directions and English, Japanese and Chinese.</li>
  <li><strong>Kakao T</strong> — taxis; sign-up needs a text code, so do it before you rely on it.</li>
  <li><strong>Papago</strong> — camera translation of menus and signs; better than generic translators for Korean.</li>
  <li><strong>KakaoTalk</strong> — everyone uses it; also the login route for Kakao T.</li>
  <li><strong>T-money or Mobile T-money</strong> — check your balance and top up without a machine.</li>
</ol>

<h2>Small safety notes</h2>
<p>Seoul is safe at night, but taxi fares are the most common dispute: insist on the meter, and use Kakao T so the route is recorded. Emergency alerts are sent by text in Korean — ignore the text, but check Naver Map for closures if a crowd is moving. Tipping is not expected, and nobody legitimate will ask for your card by phone.</p>

<p class="note">Numbers and services checked 8 December 2026 against VisitKorea and Korean government guidance. Hours change; call 1330 to confirm.</p>
""",
     "sources": [("VisitKorea — 1330 Korea Travel Hotline", "https://english.visitkorea.or.kr/"),
                 ("Korea National Police Agency — lost112", "https://www.lost112.go.kr/"),
                 ("Korea Tourism Organization", "https://kto.visitkorea.or.kr/")],
   },
 },
},
"ja": {
 "feedback": {
  "title": "機能リクエスト・エラー報告（非公開） | K-TripKit",
  "desc": "ほしい機能やエラーの報告をお送りください。内容を確認し、速やかにサイトへ反映します。1対1の非公開受信箱、メールは任意。",
  "h1": "ほしい機能や、エラーを教えてください",
  "lede": "ほしい機能がある、エラーを見つけた——そんなときはここから送ってください。一件ずつ確認し、サイトに速やかに反映します。非公開の1対1受信箱なので、書いた内容が公開されることはありません。",
  "promise_h": "送っていただいた内容の扱い",
  "promise": "機能リクエストもエラー報告もすべて確認し、直せるものは次の更新でサイトに入れます。どのページで何をしていたかを書いていただくと、より早く特定できます。",
  "types": {
   "tool": "機能リクエスト",
   "course": "旅行コース",
   "correction": "エラー報告",
   "other": "その他"
  },
  "type": "種類",
  "message": "内容",
  "message_ph": "どんな機能が必要ですか？どのページ、都市、会場でエラーが出ましたか？",
  "email": "メール（任意）",
  "email_hint": "返信が必要な場合のみ。",
  "submit": "送信",
  "sending": "送信中…",
  "success": "ありがとうございます。受け付けました。確認して反映します。",
  "fallback": "現在フォームから送信できません。メールでご連絡ください：",
  "mail": "メールを開く",
  "error": "もう少し詳しく書いてください（10文字以上）。",
  "error_email": "メールアドレスの形式が正しくありません。修正するか、空欄にしてください。",
  "privacy": "内容は返信とサイト改善にのみ使います。メールが公開されることはありません。",
  "email_alt": "メールで送る",
  "lang_note": "表示言語（{lang}）は自動で添付されます。",
  "cta_home": "機能リクエスト・エラー報告"
 },

 "airport_areas": {"myeongdong": "明洞", "hongdae": "弘大", "gangnam": "江南", "jamsil": "蚕室", "seoul-station": "ソウル駅"},
 "nav": {"courses": "コース"},
 "categories": {
   "money": {"name": "お金・買い物", "desc": "還付、価格、支払い。レジに着く前に。"},
   "transit": {"name": "交通・到着", "desc": "空港から市内へ。どの交通カードが得か。"},
   "kpop": {"name": "K-POP・公演", "desc": "チケット販売、会場、帰りの終電。"},
   "food": {"name": "食事・万一の備え", "desc": "安全に食べる。困ったときに誰へ連絡するか。"},
 },
 "common": {"feedback": "ご意見", "sponsor": {"badge": "Partner Pick", "sponsored": "広告", "note": "広告枠であることを明示しています。"}},
 "home": {"fact_refund_label": "1レシートの還付下限", "meta_line": "登録不要・公式出典・開けばオフラインでも", "cta_courses": "コースを見る", "courses_title": "日数と目的から選べるモデルコース", "courses_sub": "半日でも4日でも、K-POPでも宮殿でも。駅ごとの時間と地図用の韓国語名付き。", "courses_cta": "コースを探す", "categories_summary": ["ツール10個を5グループに：お金、交通、毎日、K-POP、食事。", "各グループに、その道具と関連ガイドを並べています。", "すべてブラウザで動き、7言語に対応。"], "quick_title": "すぐ使う", "quick_sub": "10個のツール、ワンタップ。空港・会場・レジで必要なもの。"},
 "courses": {
   "title": "韓国旅行コース — 日数・地域・テーマで探す | K-TripKit",
   "desc": "半日から4日以上、ソウル・釜山・済州・慶州、K-POP・グルメ・宮殿・ショッピング。駅・所要時間・地図のコツ付きのモデルコース。",
   "h1": "旅に合うコースを探す",
   "lede": "日数、地域、目的で絞り込み。どのコースも実際の駅の順番で、徒歩時間とNaver Mapに貼る韓国語名が付いています。",
   "filters": {"duration": "日数", "region": "地域", "theme": "テーマ", "search": "検索", "search_ph": "宮殿、カフェ、公演、市場…", "reset": "リセット", "all": "すべて"},
   "duration": {"half": "半日", "1d": "1日", "2-3d": "2〜3日", "4d": "4日以上"},
   "region": {"seoul": "ソウル", "busan": "釜山", "jeju": "済州", "gyeongju": "慶州"},
   "theme": {"kpop": "K-POP", "food": "グルメ・カフェ", "palace": "宮殿・伝統", "shopping": "ショッピング・Kビューティー"},
   "results": "{n}件", "no_results": "条件に合うコースがありません。絞り込みを減らしてください。",
   "stops": "{n}か所", "total": "約{h}時間", "view": "ルートを見る", "hide": "閉じる",
   "station": "駅", "line": "{n}号線", "min": "分", "map_tip": "韓国語名をNaver Mapに貼ってください。英語名は別店舗に着くことがあります。",
   "search_tip": "検索は駅名にも一致します。",
   "saved": "条件はURLに入っています。共有すれば同じ一覧を送れます。",
   "items": {
     "seoul-kpop-day": {"title": "ソウルK-POP一日：HYBEから弘大、蚕室へ", "summary": "事務所の社屋、COEX、路上ライブ、グッズ、最後に公演場。ソウルのK-POP地理を一日で。"},
     "seoul-palace-half": {"title": "半日宮殿：景福宮から清渓川へ", "summary": "4時間、韓屋村、川沿いの散歩。定番の初日の午前コース。"},
     "seoul-food-day": {"title": "ソウルグルメ一日：市場、路地、聖水", "summary": "広蔵市場で朝、益善洞で昼、聖水のカフェ、夜は鷺梁津。"},
     "seoul-beauty-day": {"title": "ソウル美容一日：明洞から聖水へ", "summary": "コスメ買い、DDP、セレクトショップ、モール。免税還付も組み込み。"},
     "seoul-night-half": {"title": "ソウルの夜：弘大、望遠、漢江", "summary": "屋台、地元市場、川辺の公園。宮殿の混雑なしで4時間。"},
     "busan-food-2d": {"title": "釜山2日：村、市場、ビーチ", "summary": "甘川、札嘎其、広安里、海雲台。最後にスカイカプセル。"},
     "jeju-3d": {"title": "済州3日：ビーチ、山、海の幸", "summary": "咸徳、城山、西帰浦市場、茶畑。車かバスで島を一周。"},
     "gyeongju-palace-day": {"title": "慶州日帰り：寺、古墳、皇理団通り", "summary": "ソウルからKTX、午前に仏国寺、夕方に古都の古墳。"},
     "seoul-4day-first": {"title": "ソウル4日：初めての人の定番", "summary": "宮殿、K-POP、買い物、漢江。一都市、4日、無駄な移動なし。"},
   },
 },
 "tools": {"airport-transfer": {
   "name": "空港アクセス",
   "oneline": "仁川・金浦からソウル5拠点へ。AREX・リムジン・タクシーを実時間と終電で比較。",
   "title": "仁川空港からソウル：アクセス比較（2026） | K-TripKit",
   "desc": "仁川T1/T2・金浦から明洞、弘大、江南、蚕室、ソウル駅へ。AREX、空港バス、タクシーの料金・時間・終電を比較。",
   "summary": ["AREX一般列車はT1から4,750₩、T2から5,350₩、59〜66分。最も安く確実。",
               "最終の一般列車はT1 23:38、T2 23:32。その後はタクシーか夜行バス。",
               "江南までタクシーは75,000〜90,000₩・75分。空港バスは約17,000₩で荷物が多い人向け。"],
   "h1": "空港からソウルへ、迷わずに",
   "lede": "3つの手段、5つの宿泊地、そしてすべてを決める数字が1つ——終電です。空港・拠点・到着時刻を選んでください。",
   "ui": {"airport": "到着空港", "area": "宿泊エリア", "party": "人数", "arrival": "到着予定時刻（KST）",
          "compare": "比較する", "arex": "AREX＋地下鉄", "bus": "空港バス", "taxi": "タクシー", "fare": "料金", "time": "ドアtoドア",
          "recommend": "おすすめ", "last": "終電", "late": "終電後の到着です。タクシーか夜行バスのみ。",
          "per_person": "1人あたり", "for_party": "{n}人で", "note": "2026年12月8日確認の目安。タクシーは通行料込み、交通状況で変動。",
          "bus_note": "リムジンバスは路線により05:30〜22:00頃。", "arex_note": "一般列車。直通は13,000₩・43分だがソウル駅のみ。",
          "gmp": "金浦はすでにソウル市内。5・9号線かAREXで1,550〜1,750₩、30〜40分。", "share": "共有リンクをコピー",
          "walk": "徒歩", "best": "おすすめ"},
   "how": [("空港と拠点を選ぶ", "仁川はターミナルが2つあり、電車とバスの停車場所が違います。金浦はソウル市内で近いです。"),
           ("到着時刻を終電と照らす", "ソウル方面の一般列車はT1 23:38、T2 23:32発。深夜着ならタクシーか夜行バス。"),
           ("荷物で選ぶ", "AREXは最速・最安。リムジンはホテル近くに停車。タクシーは唯一のドアtoドア。")],
   "faq": [("直通列車は得？", "ソウル駅へ行き、16分を惜しむなら。13,000₩対4,750₩。弘大や金浦空港には停まりません。"),
           ("空港から気候同行カードは使える？", "使えません。仁川空港T1/T2では降車のみ。AREX運賃は別払いです。"),
           ("空港バスは何時まで？", "多くの路線が22:00頃まで。その後は電車が動いていれば電車、なければタクシー。"),
           ("ソウルまでタクシーはいくら？", "エリアにより55,000〜95,000₩（通行料込み）。5人以上はジャンボタクシーで高くなります。")],
   "related": ["climate-card-vs-tmoney", "google-maps-korea"],
   "sources": [("AREX — 運賃と時刻", "https://www.airportrailroad.com/train/normal/fare"),
               ("仁川空港 — 市内交通", "https://www.airport.kr/"),
               ("ソウル市 — 交通運賃", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021")],
 }},
 "guides": {
   "money-payments-korea": {
     "name": "お金・チップ・支払い",
     "oneline": "カード、現金、チップ、両替の落とし穴を5分で。",
     "title": "韓国のお金：カード・現金・チップ・支払い（2026） | K-TripKit",
     "desc": "韓国のお金の仕組み：ほぼどこでもカード、チップ不要、市場は現金、ATM手数料、Kakao Payの制限、免税と還付の違い。",
     "summary": ["カードはほぼどこでも使える。市場と小さな食堂用に5万〜10万₩の現金を。",
                 "チップは不要。一部の食堂は10%のサービス料を請求するので明細を確認。",
                 "端末で選択肢が出たら必ずKRW。自国通貨決済は3〜5%損。"],
     "h1": "韓国のお金：5分でわかる版",
     "lede": "韓国はほぼキャッシュレスですが、完全ではありません。何を持つか、カードが通らない時、チップが不要な理由、そして3〜5%損する1つの選択を。",
     "body": """
<div class="keybox">
  <p class="keybox-title">結論から</p>
  <ul>
    <li><strong>カード：</strong>海外発行のVisa・MastercardはほぼOK。Amexは不安定。</li>
    <li><strong>現金：</strong>市場、小さな食堂、一部タクシー用に5万〜10万₩。</li>
    <li><strong>チップ：</strong>不要。10%のサービス料が既に付く店もあります。</li>
    <li><strong>KRWで支払う</strong>——端末の「自国通貨で支払い」は断る。</li>
  </ul>
</div>

<h2>カードと現金、それぞれの弱点</h2>
<p>ソウルはカード社会です。コンビニ、カフェ、券売機、ほとんどのタクシーで使えます。現金が欲しくなるのは、まさに現金が必要な場所：広蔵市場の屋台、小さな麺屋、一部の村バス、故障した読取機のタクシーです。</p>
<p>海外カードが失敗するのは店頭より韓国のネット決済です。チケットサイトで弾かれたら別のカードかPayPalを。銀行が止めたとは限りません。</p>

<h2>チップとサービス料</h2>
<p>韓国にチップの習慣はありません。食堂もタクシーもホテルも不要。高級店の一部は<strong>10%のサービス料</strong>を加算し、観光地では静かに含まれることも。レシートを見てください。タクシーの端数切り上げは任意で、一般的でもありません。</p>

<h2>端末の両替トラップ</h2>
<p>カード端末が自国通貨での請求を提案することがあります（₩92,000の代わりに「EUR 62.10」）。動的通貨換算で、レートは通常3〜5%不利です。必ず<strong>KRW</strong>を選んでください。ATMも同じです。</p>

<h2>現金の入手と手数料</h2>
<p>仁川空港やコンビニのATMは海外カードに対応します。「Global」「Foreign card」の表示を探してください。韓国の銀行は1回3,000〜4,000₩程度の手数料に加え、自分の銀行の手数料がかかるので、少ない回数でまとめて引き出します。明洞や空港の両替所はUSD・JPY・CNYに強いです。ホテルは便利ですがレートは劣ります。</p>

<h2>決済アプリ</h2>
<p>Kakao PayとNaver Payは韓国の口座かカードが必要で、旅行者はほぼ使えません。Apple Payは対応端末なら使えますが、小さな店はまだスワイプです。物理カードが確実です。</p>

<h2>物価の目安（2026）</h2>
<table class="tbl">
  <thead><tr><th>項目</th><th>相場</th></tr></thead>
  <tbody>
    <tr><td>地下鉄</td><td>1,550₩</td></tr>
    <tr><td>市内バス</td><td>1,500₩</td></tr>
    <tr><td>コーヒー</td><td>4,500〜6,500₩</td></tr>
    <tr><td>簡単な食事</td><td>9,000〜15,000₩</td></tr>
    <tr><td>コンビニ弁当</td><td>5,000〜8,000₩</td></tr>
    <tr><td>タクシー初乗り（ソウル）</td><td>4,800₩</td></tr>
    <tr><td>空港鉄道（ソウル駅）</td><td>4,750₩</td></tr>
  </tbody>
</table>

<h2>免税と還付は別物</h2>
<p>免税店は最初から税抜きです。還付店は税込で請求し、レジか空港で5〜8%を戻します（1レシート15,000₩以上）。同じ買い物で両方は期待できません。</p>

<h2>節約の習慣3つ</h2>
<ul>
  <li><strong>T-moneyか気候同行カード</strong>を。1回券より100₩安く、乗換も無料。</li>
  <li><strong>還付するなら1会計にまとめる。</strong>15,000₩の下限はレシートごと。</li>
  <li><strong>タクシーのメーターを確認。</strong>深夜割増は22:00〜04:00頃。</li>
</ul>

<p class="note">価格とカード事情は2026年12月8日時点で運営者・VisitKoreaの案内を確認。銀行手数料は各自のカード規定によります。</p>
""",
     "sources": [("VisitKorea — お金と支払い", "https://english.visitkorea.or.kr/"),
                 ("韓国関税庁 — 免税還付", "https://www.customs.go.kr/"),
                 ("ソウル市 物価情報", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021")],
   },
   "korea-essentials-1330": {
     "name": "1330・緊急時",
     "oneline": "誰に電話し、どのアプリを開くか。旅が崩れた日のために。",
     "title": "韓国の緊急番号・1330・必須アプリ（2026） | K-TripKit",
     "desc": "韓国旅行の緊急時：1330観光ホットライン、112警察、119救急、1345出入国、忘れ物、薬局、出発前にいれる5つのアプリ。",
     "summary": ["1330は24時間の韓国観光ホットライン。英語・日本語・中国語で無料通訳。",
                 "112は警察、119は消防・救急。海外SIMでもつながります。",
                 "Naver Map、Kakao T、Papago、KakaoTalkを着前に。日常の困りごとの9割はこれで解決。"],
     "h1": "韓国で困ったとき",
     "lede": "ほとんどの旅は問題なく終わります。問題が起きた日に必要なのは、1つの電話番号と1つのアプリ。出発前に保存を。",
     "body": """
<div class="keybox">
  <p class="keybox-title">結論から</p>
  <ul>
    <li><strong>1330</strong> — 韓国観光ホットライン。24時間、無料通訳と旅の相談。</li>
    <li><strong>112</strong>警察 · <strong>119</strong>消防・救急 · <strong>1345</strong>出入国。</li>
    <li><strong>忘れ物</strong>は lost112.go.kr、地下鉄なら駅事務所へ。</li>
    <li><strong>薬局</strong>は약국の表示、19時頃に閉店。コンビニは終夜営業。</li>
  </ul>
</div>

<h2>今すぐ保存する番号</h2>
<table class="tbl">
  <thead><tr><th>番号</th><th>内容</th><th>言語</th></tr></thead>
  <tbody>
    <tr><td>1330</td><td>韓国観光ホットライン — 通訳、交通、苦情</td><td>英・日・中・露・越・タイ</td></tr>
    <tr><td>112</td><td>警察</td><td>通訳あり</td></tr>
    <tr><td>119</td><td>消防・救急・救助</td><td>通訳あり</td></tr>
    <tr><td>1345</td><td>出入国総合案内</td><td>英・日・中など</td></tr>
    <tr><td>1339</td><td>応急医療情報（韓国語中心）</td><td>主に韓国語</td></tr>
  </tbody>
</table>
<p>海外の電話からは<strong>+82-2-1330</strong>。112と119は直接つながります。韓国語が話せない時は「English」と言って待つと通訳につながります。</p>

<h2>忘れられがちな1330</h2>
<p>韓国観光公社が運営する24時間の窓口です。タクシーの運転手との通訳、店への電話、バス路線の説明、ぼったくりの相談まで対応します。多くの電話から無料で、翻訳アプリより速く言葉の問題を解決できます。</p>

<h2>医療</h2>
<p>重い救急は119。軽い外来は大学病院の「国際診療科」を。ソウルには英語対応のところが複数あります。薬局（약국）は軽い症状に。翻訳メモや欲しい薬の写真を見せてください。旅行保険は立替払い・後日精算が普通なので、領収書はすべて保管を。</p>

<h2>パスポート・スマホ・荷物をなくしたら</h2>
<ul>
  <li><strong>パスポート：</strong>警察に届け、大使館・領事館で緊急渡航書を。</li>
  <li><strong>スマホ：</strong>警察と通信会社へ。保険には警察の受理票が必要なことが多いです。</li>
  <li><strong>地下鉄の荷物：</strong>まず駅事務所へ。路線の遺失物センターに保管されます。</li>
  <li><strong>タクシー：</strong>領収書を。車番が載っています。カード払いなら記録が残ります。</li>
</ul>

<h2>出発前にいれる5つのアプリ</h2>
<ol class="steps">
  <li><strong>Naver Map</strong> — 徒歩ルートと英・日・中表示がある唯一の地図。</li>
  <li><strong>Kakao T</strong> — タクシー。登録にSMSコードが必要なので先に。</li>
  <li><strong>Papago</strong> — メニューや看板のカメラ翻訳。韓国語に強い。</li>
  <li><strong>KakaoTalk</strong> — 誰もが使う。Kakao Tのログインにも。</li>
  <li><strong>T-money / モバイルT-money</strong> — 残高確認とチャージ。</li>
</ol>

<h2>安全の小さな注意</h2>
<p>ソウルは夜も安全ですが、最も多いトラブルはタクシー運賃です。メーターを確認し、Kakao Tで記録を残してください。緊急災害メッセージは韓国語のSMSで届きます。文面は無視してよく、人の流れが変ならNaver Mapで規制を確認します。チップは不要で、電話でカード番号を聞く正規の相手はいません。</p>

<p class="note">番号とサービスは2026年12月8日時点でVisitKoreaと政府案内を確認。時間は変わるため1330で確認を。</p>
""",
     "sources": [("VisitKorea — 1330観光ホットライン", "https://english.visitkorea.or.kr/"),
                 ("韓国警察庁 — lost112", "https://www.lost112.go.kr/"),
                 ("韓国観光公社", "https://kto.visitkorea.or.kr/")],
   },
 },
},
}
