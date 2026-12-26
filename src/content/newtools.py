# -*- coding: utf-8 -*-
"""Copy for the two live tools added on 2026-12-08.

Taxi card + fare estimate (`taxi-card`) and live exchange rate / shopping
prices / weather (`live-korea`), plus the home and index copy and the footer
wording that changed with them. Merged into CONTENT at build time.
"""
from __future__ import annotations

NT = {
# =====================================================================  EN
"en": {
 "common": {
  "footer_note": "K-TripKit is a free, independent tool kit for visitors to Korea. No account needed; calculators and cards run in your browser. A few ads keep it free."
 },
 "home": {
  "lede": "Ten working tools and six straight guides for K-pop concerts, tax refunds, taxi rides and the weather — in English, 日本語, 繁體中文, 简体中文 and 한국어.",
  "cta_secondary": "See all ten tools",
  "stat1": "10 tools",
  "tools_title": "Ten tools in five plain groups",
  "tools_sub": "Concert logistics, money back, a taxi card, live rates and weather, and how to eat safely. Every tool works offline once the page is open.",
  "categories_summary": ["Ten tools in five groups: money, transit, daily, K-pop, food and safety.", "Each group keeps its guides next to the tool that does the work.", "Everything runs in the browser, in all seven languages."],
  "quick_sub": "Ten tools, one tap each. The things you need at the airport, the venue, the taxi and the counter.",
  "start_4_title": "The driver does not speak English",
  "start_4_body": "Show a full-screen Korean address card and the expected fare."
 },
 "tools_index": {
  "title": "Korea travel tools — K-TripKit",
  "desc": "All ten K-TripKit tools: tax refund, Korean numbers and prices, transit cards, airport transfer, taxi card and fare, live rates and weather, ticket countdown, venues, a Korean diet card and an emergency card.",
  "h1": "All ten tools",
  "lede": "Each one answers a single question in under a minute. They work in all seven languages and keep your inputs on your device."
 },
 "root": {
  "lede": "Choose your language. Ten tools and six guides for K-pop concerts, tax refunds, taxis and the weather."
 },
 "categories": {
  "money": {"name": "Money & Shopping", "desc": "Refunds, prices and paying — before you reach the counter."},
  "transit": {"name": "Transit & Arrival", "desc": "Airport to city, and which transit card actually pays."},
  "daily": {"name": "Daily Korea", "desc": "Live rates, today's weather, and the Korean words a taxi driver understands."},
  "kpop": {"name": "K-Pop & Concerts", "desc": "Ticket drops, venues and the last train home."},
  "food": {"name": "Food & Survival", "desc": "Eating safely, and who to call when something goes wrong."}
 },
 "tools": {
  "taxi-card": {
   "name": "Taxi card & fare",
   "oneline": "A full-screen Korean address card for the driver, and the expected meter fare.",
   "title": "Korean taxi address card + fare estimate (2026) | K-TripKit",
   "desc": "Hand a taxi driver a full-screen Korean name and road address for 50 places in Seoul, Busan, Jeju and Incheon, and see the expected 2026 meter fare by distance and time of night.",
   "summary": [
    "Pick the place and turn the phone around: the Korean name and road address fill the screen, readable from the front seat.",
    "Seoul's meter starts at ₩4,800 for 1.6 km, then ₩100 per 131 m; the night surcharge is 20% from 22:00 to 23:00 and from 02:00 to 04:00, and 40% from 23:00 to 02:00.",
    "Fares here are distance estimates without tolls or waiting time — the meter in the car decides the price."
   ],
   "h1": "The card you hand to the driver",
   "lede": "Pick where you are going, show the Korean name and road address, and know what the meter should read.",
   "ui": {
    "from": "Pick-up point",
    "to": "Destination",
    "choose": "Choose a place",
    "time": "Pick-up time",
    "now": "Now",
    "estimate": "Estimate fare",
    "card_kicker": "Show this to the driver",
    "card_take": "Take me here",
    "card_stop": "Stop here, please",
    "card_take_ko": "기사님, 여기로 가주세요",
    "card_stop_ko": "여기서 세워 주세요",
    "card_close": "Close",
    "copy_addr": "Copy address",
    "copied": "Copied",
    "open_naver": "Naver Map",
    "open_kakao": "Kakao Map",
    "custom_label": "Or type a Korean place or address",
    "custom_ph": "e.g. 서울 중구 명동길 53",
    "custom_hint": "Whatever you type appears on the card exactly as written.",
    "fare_title": "What the meter should read",
    "distance": "Distance (estimate)",
    "range": "Expected fare",
    "base_line": "Base {base} for {km} km, then {per} per {m} m",
    "night_line": "Night surcharge {pct}",
    "night_off": "Day rate",
    "city_tariff": "{city} meter",
    "note": "Distance is straight-line × 1.3. No tolls, call-out fee or waiting time; the meter is final.",
    "same": "Choose two different places.",
    "custom_no_fare": "A typed address has no coordinates, so no fare estimate — use the map buttons instead.",
    "hint": "50 places: Seoul, Incheon, Busan and Jeju.",
    "cities": {"seoul": "Seoul", "incheon": "Incheon", "busan": "Busan", "jeju": "Jeju"},
    "night_note": "Night bands: Seoul & Incheon 20% 22:00–23:00 and 02:00–04:00, 40% 23:00–02:00; Busan 20% 23:00–00:00, 30% 00:00–02:00, 20% 02:00–04:00; Jeju 20% 23:00–04:00. Seoul switches to its own night meter (40%: ₩6,700 base, ₩140 per 131 m)."
   },
   "how": [
    ("Pick the destination", "Stations, palaces, markets, malls, beaches and concert venues across Seoul, Incheon, Busan and Jeju. If your place is missing, type the Korean address."),
    ("Turn the phone around", "The card fills the screen in Korean with Take me here or Stop here. The driver reads it from the front seat; there is nothing to pronounce."),
    ("Check the expected fare", "Choose your pick-up point and time. The range uses the published meter rate of that city, with the night surcharge applied.")
   ],
   "faq": [
    ("Is there a foreigner surcharge?", "No. The meters in these four cities have no foreigner surcharge. A 20–30% out-of-zone surcharge applies only when the trip leaves the city's business area, and combined surcharges are capped."),
    ("Why is the fare a range, not one number?", "Distance is a straight-line estimate × 1.3, and traffic changes the meter. The low end is a free-flowing run; the high end adds 15% more distance charge for lights and queues."),
    ("Can I pay by card?", "Most taxis in these cities take cards, but keep ₩20,000–30,000 in cash for older cars and late nights."),
    ("Should I take a taxi to Incheon Airport?", "Only for two or more people with luggage. Tolls are extra and not included here; AREX is ₩4,750–5,350 and the airport bus about ₩17,000 per person.")
   ],
   "related": ["google-maps-korea", "airport-transfer"],
   "sources": [
    ("Seoul Metropolitan Government — taxi fares", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200023"),
    ("Busan taxi association — fares", "https://www.bstaxi.co.kr/?mid=fee"),
    ("Incheon City — taxi fares", "https://www.incheon.go.kr/traffic/TR010201"),
    ("Jeju Province — taxi fare table", "http://www.jeju.go.kr/traffic/bus/taxifee.htm"),
    ("OpenStreetMap — place coordinates (ODbL)", "https://www.openstreetmap.org/copyright")
   ]
  },
  "live-korea": {
   "name": "Live rates & weather",
   "oneline": "Today's exchange rate for shopping, plus weather and fine dust in four cities.",
   "title": "Korea live exchange rate, shopping prices & weather | K-TripKit",
   "desc": "Convert KRW to USD, JPY, TWD, CNY, EUR, THB and VND at today's reference rate, see what everyday items cost, and check weather and PM2.5 in Seoul, Busan, Jeju and Incheon.",
   "summary": [
    "The rate card shows the reference rate from open.er-api.com and the exact time it was updated.",
    "Weather and PM2.5 come from Open-Meteo; when a request fails the card says so and leaves the number blank instead of guessing.",
    "Korea grades PM2.5 above 36 ㎍/m³ as bad — that is the level where a mask helps outdoors."
   ],
   "h1": "Today's rate, today's weather",
   "lede": "Today's won rate, everyday prices, and the sky over four cities.",
   "ui": {
    "amount": "Amount",
    "convert": "Convert",
    "from": "From",
    "to": "To",
    "swap": "Swap",
    "quick": "Quick amounts",
    "rate": "1 {cur} = ₩{krw}",
    "updated": "Rate updated {time}",
    "source": "Source",
    "loading": "Loading today's data…",
    "error": "Live data could not be loaded. Nothing is filled in with made-up numbers — check your connection and try again.",
    "retry": "Try again",
    "shop_title": "What things cost here",
    "shop_note": "Typical Seoul prices, checked 8 Dec 2026, tax included.",
    "items": {"coffee": "Americano", "mask": "Sheet mask", "taxi_base": "Taxi base fare", "convenience_lunch": "Convenience-store lunch"},
    "weather_title": "Today in Korea",
    "weather_sub": "Right now: temperature, rain and fine dust",
    "feels": "Feels like",
    "rain": "Rain now",
    "rain_chance": "Rain chance",
    "high_low": "High / low",
    "dust": "PM2.5",
    "dust_unit": "㎍/m³",
    "grade": {"good": "Good", "moderate": "Moderate", "bad": "Bad", "very_bad": "Very bad"},
    "outfit": "Wear",
    "a_very_hot": "Light clothes and water",
    "a_hot": "T-shirt weather",
    "a_mild": "A light jacket",
    "a_cool": "Jacket or coat",
    "a_cold": "Warm coat and gloves",
    "a_umbrella": "Take an umbrella",
    "a_mask": "Wear a mask outdoors",
    "cities": {"seoul": "Seoul", "busan": "Busan", "jeju": "Jeju", "incheon": "Incheon"},
    "wcode": {"0": "Clear", "1": "Mostly clear", "2": "Partly cloudy", "3": "Cloudy", "45": "Fog", "48": "Fog", "51": "Drizzle", "53": "Drizzle", "55": "Drizzle", "61": "Rain", "63": "Rain", "65": "Heavy rain", "66": "Freezing rain", "67": "Freezing rain", "71": "Snow", "73": "Snow", "75": "Heavy snow", "77": "Snow grains", "80": "Showers", "81": "Showers", "82": "Heavy showers", "85": "Snow showers", "86": "Snow showers", "95": "Thunderstorm", "96": "Thunderstorm", "99": "Thunderstorm"},
    "asof": "as of {time}",
    "obs_note": "Weather and air quality from Open-Meteo (KMA and CAMS data). Times are KST."
   },
   "how": [
    ("Convert while you shop", "Type the price, pick your currency, and the won amount turns into yours. The quick chips cover a snack, a small purchase and a bigger one."),
    ("Check the everyday prices", "Americano, sheet mask, taxi base fare and a convenience-store lunch, converted at the same rate, so you can tell whether a price is normal."),
    ("Look before you dress", "Four cities with today's temperature, rain chance and PM2.5, and a one-line answer: jacket, umbrella or mask.")
   ],
   "faq": [
    ("Where does the rate come from?", "open.er-api.com publishes one reference rate a day for KRW. The card shows the update time. It is not a bank or card rate, so your card may differ by 1–3%."),
    ("Is the weather a forecast?", "The top line is the current observation, plus today's high, low and rain chance. It is not an hourly forecast."),
    ("What does PM2.5 bad mean?", "Korea's grades: good up to 15 ㎍/m³, moderate to 35, bad to 75, very bad above. At bad or worse a mask helps outdoors."),
    ("Does this use my location?", "No. The four cities are fixed, and nothing you type leaves the page.")
   ],
   "related": ["money-payments-korea", "google-maps-korea"],
   "sources": [
    ("ExchangeRate-API — daily reference rate", "https://www.exchangerate-api.com/docs/free"),
    ("Open-Meteo — weather API", "https://open-meteo.com/"),
    ("Open-Meteo — air quality API", "https://open-meteo.com/en/docs/air-quality-api"),
    ("AirKorea — PM2.5 grades", "https://www.airkorea.or.kr/")
   ]
  }
 }
},

# =====================================================================  JA
"ja": {
 "common": {
  "footer_note": "K-TripKit は訪韓者向けの無料ツール集です。アカウント不要、計算とカードはブラウザ内で動きます。無料で続けるため、一部の画面に広告が出ます。"
 },
 "home": {
  "lede": "K-POPのチケット、免税還付、タクシー、天気まで。使えるツール10個と、遠回りしないガイド6本。英語・日本語・繁體中文・简体中文・한국어で。",
  "cta_secondary": "10個のツールを見る",
  "stat1": "ツール10個",
  "tools_title": "10個のツール、5つのグループ",
  "tools_sub": "コンサートの動線、戻ってくるお金、タクシーカード、為替と天気、安全に食べる方法。ページを開けばオフラインでも動きます。",
  "categories_summary": ["ツール10個を5グループに：お金、交通、毎日、K-POP、食事。", "各グループに、その道具と関連ガイドを並べています。", "すべてブラウザで動き、7言語に対応。"],
  "quick_sub": "10個のツール、ワンタップ。空港・会場・タクシー・レジで必要なもの。",
  "start_4_title": "運転手と英語が通じない",
  "start_4_body": "韓国語の住所カードと運賃の目安を全画面で。"
 },
 "tools_index": {
  "title": "韓国旅行ツール一覧 — K-TripKit",
  "desc": "K-TripKitの10個のツール：免税還付、韓国語の数字と価格、交通カード、空港移動、タクシー住所カードと運賃、為替と天気、チケット時計、会場と終電、韓国語アレルギーカード、救急カード。",
  "h1": "10個のツール",
  "lede": "どれも1分以内に1つの問いに答えます。7言語で動き、入力内容は端末内に残ります。"
 },
 "root": {
  "lede": "言語を選んでください。K-POPコンサート、免税還付、タクシー、天気のツール10個とガイド6本。"
 },
 "categories": {
  "money": {"name": "お金・買い物", "desc": "還付、価格、支払い。レジに着く前に。"},
  "transit": {"name": "交通・到着", "desc": "空港から市内へ。どの交通カードが得か。"},
  "daily": {"name": "毎日の韓国", "desc": "今日の為替と天気、運転手に伝わる韓国語。"},
  "kpop": {"name": "K-POP・公演", "desc": "チケット販売、会場、帰りの終電。"},
  "food": {"name": "食事・万一の備え", "desc": "安全に食べる。困ったときに誰へ連絡するか。"}
 },
 "tools": {
  "taxi-card": {
   "name": "タクシーカード・運賃",
   "oneline": "運転手に見せる韓国語住所カードと、予想メーター運賃。",
   "title": "タクシー用 韓国語住所カード＋運賃目安（2026） | K-TripKit",
   "desc": "ソウル・仁川・釜山・済州の50か所を、韓国語の名前と道路名住所で全画面表示。距離と時間帯から2026年のメーター運賃の目安も確認できます。",
   "summary": [
    "場所を選んで画面を向けるだけ。韓国語の名前と住所が、前の席から読める大きさで出ます。",
    "ソウルのメーターは1.6kmまで4,800ウォン、以降131mごとに100ウォン。深夜割増は22:00〜23:00と02:00〜04:00が20%、23:00〜02:00が40%です。",
    "ここでの運賃は距離からの目安で、通行料や待ち時間は入りません。実際は車内のメーターで決まります。"
   ],
   "h1": "運転手に渡せるカード",
   "lede": "行き先を選び、韓国語の名前と住所を見せて、メーターの目安を先に知る。",
   "ui": {
    "from": "乗車地",
    "to": "行き先",
    "choose": "場所を選ぶ",
    "time": "乗車時刻",
    "now": "現在",
    "estimate": "運賃を計算",
    "card_kicker": "運転手に見せてください",
    "card_take": "ここへ行ってください",
    "card_stop": "ここで止めてください",
    "card_take_ko": "기사님, 여기로 가주세요",
    "card_stop_ko": "여기서 세워 주세요",
    "card_close": "閉じる",
    "copy_addr": "住所をコピー",
    "copied": "コピーしました",
    "open_naver": "Naver地図",
    "open_kakao": "Kakao地図",
    "custom_label": "韓国語の場所・住所を直接入力",
    "custom_ph": "例：서울 중구 명동길 53",
    "custom_hint": "入力した文字がそのままカードに出ます。",
    "fare_title": "メーターの目安",
    "distance": "距離（目安）",
    "range": "予想運賃",
    "base_line": "基本 {base}（{km}km）＋ {per}／{m}m",
    "night_line": "深夜割増 {pct}",
    "night_off": "昼間料金",
    "city_tariff": "{city}のメーター",
    "note": "距離は直線×1.3。通行料・迎車料金・待ち時間は含みません。実際はメーターが優先です。",
    "same": "別の2地点を選んでください。",
    "custom_no_fare": "直接入力した住所は座標がないため運賃を出せません。地図ボタンをお使いください。",
    "hint": "50か所：ソウル・仁川・釜山・済州。",
    "cities": {"seoul": "ソウル", "incheon": "仁川", "busan": "釜山", "jeju": "済州"},
    "night_note": "深夜割増：ソウル・仁川は22:00〜23:00と02:00〜04:00が20%、23:00〜02:00が40%。釜山は23:00〜00:00が20%、00:00〜02:00が30%、02:00〜04:00が20%。済州は23:00〜04:00が20%。ソウルは深夜専用のメーター料金（40%帯は基本6,700ウォン・131mごと140ウォン）に切り替わります。"
   },
   "how": [
    ("行き先を選ぶ", "駅、宮殿、市場、モール、ビーチ、コンサート会場をソウル・仁川・釜山・済州から。一覧になければ韓国語の住所を入力してください。"),
    ("画面を向ける", "韓国語のカードが全画面で出ます。「ここへ行ってください」「ここで止めてください」を選べます。発音はいりません。"),
    ("運賃の目安を見る", "乗車地と時刻を選ぶと、その都市の公開メーター料金と深夜割増で範囲を出します。")
   ],
   "faq": [
    ("外国人割増はありますか？", "ありません。この4都市のメーターに外国人割増はありません。20〜30%の市外割増は事業区域の外に出る場合だけで、割増の合計には上限があります。"),
    ("なぜ1つの金額ではなく範囲なのですか？", "距離は直線×1.3の目安で、渋滞でメーターが動きます。下限は流れている場合、上限は信号待ちなどを距離の15%として足した金額です。"),
    ("カードで払えますか？", "この4都市のほとんどのタクシーはカード対応ですが、古い車と深夜のために2〜3万ウォンの現金を持っておきましょう。"),
    ("仁川空港までタクシーで行くべきですか？", "荷物のある2人以上なら選択肢になります。通行料は別でここには含みません。AREXは4,750〜5,350ウォン、空港バスは1人約17,000ウォンです。")
   ],
   "related": ["google-maps-korea", "airport-transfer"],
   "sources": [
    ("ソウル市 物価情報 — タクシー運賃", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200023"),
    ("釜山タクシー運送事業組合 — 運賃", "https://www.bstaxi.co.kr/?mid=fee"),
    ("仁川広域市 — タクシー運賃", "https://www.incheon.go.kr/traffic/TR010201"),
    ("済州特別自治道 — タクシー運賃表", "http://www.jeju.go.kr/traffic/bus/taxifee.htm"),
    ("OpenStreetMap — 地点座標（ODbL）", "https://www.openstreetmap.org/copyright")
   ]
  },
  "live-korea": {
   "name": "為替・天気",
   "oneline": "買い物のための今日の為替と、4都市の天気・微細粉塵。",
   "title": "韓国 今日の為替・物価・天気 | K-TripKit",
   "desc": "今日の基準レートでウォンをUSD・JPY・TWD・CNY・EUR・THB・VNDに換算。コンビニやコスメの相場、ソウル・釜山・済州・仁川の天気とPM2.5も確認できます。",
   "summary": [
    "レートは open.er-api.com の基準レートで、更新時刻をそのまま表示します。",
    "天気とPM2.5は Open-Meteo から取得し、失敗したときは数字を埋めずにその旨を出します。",
    "韓国のPM2.5基準では36㎍/m³を超えると「悪い」。屋外でマスクが役立つ水準です。"
   ],
   "h1": "今日のレート、今日の天気",
   "lede": "今日のウォンのレート、日常品の相場、4都市の空。",
   "ui": {
    "amount": "金額",
    "convert": "換算",
    "from": "から",
    "to": "へ",
    "swap": "入れ替え",
    "quick": "よく使う金額",
    "rate": "1 {cur} = ₩{krw}",
    "updated": "レート更新 {time}",
    "source": "出典",
    "loading": "今日のデータを読み込んでいます…",
    "error": "リアルタイムデータを取得できませんでした。数字を推測で埋めることはしません。通信を確認して、もう一度お試しください。",
    "retry": "再試行",
    "shop_title": "ここの物価",
    "shop_note": "ソウルの一般的な価格（2026年12月8日確認、税込）。",
    "items": {"coffee": "アメリカーノ", "mask": "シートマスク", "taxi_base": "タクシー基本料金", "convenience_lunch": "コンビニ弁当"},
    "weather_title": "今日の韓国",
    "weather_sub": "いまの気温・雨・微細粉塵",
    "feels": "体感",
    "rain": "現在の雨",
    "rain_chance": "降水確率",
    "high_low": "最高／最低",
    "dust": "PM2.5",
    "dust_unit": "㎍/m³",
    "grade": {"good": "良い", "moderate": "普通", "bad": "悪い", "very_bad": "非常に悪い"},
    "outfit": "服装",
    "a_very_hot": "薄着と水分を",
    "a_hot": "半袖で十分",
    "a_mild": "羽織りもの",
    "a_cool": "ジャケットかコート",
    "a_cold": "厚手のコートと手袋",
    "a_umbrella": "傘を持って",
    "a_mask": "屋外ではマスクを",
    "cities": {"seoul": "ソウル", "busan": "釜山", "jeju": "済州", "incheon": "仁川"},
    "wcode": {"0": "快晴", "1": "晴れ", "2": "晴れ時々曇り", "3": "曇り", "45": "霧", "48": "霧", "51": "霧雨", "53": "霧雨", "55": "霧雨", "61": "雨", "63": "雨", "65": "強い雨", "66": "着氷性の雨", "67": "着氷性の雨", "71": "雪", "73": "雪", "75": "大雪", "77": "霧雪", "80": "にわか雨", "81": "にわか雨", "82": "強いにわか雨", "85": "にわか雪", "86": "にわか雪", "95": "雷雨", "96": "雷雨", "99": "雷雨"},
    "asof": "{time} 時点",
    "obs_note": "天気と大気質は Open-Meteo（気象庁・CAMS データ）。時刻は韓国時間です。"
   },
   "how": [
    ("買い物しながら換算", "値段を入れて通貨を選ぶだけ。おやつ、小さな買い物、まとめ買いの3つのチップも用意しています。"),
    ("日常品の相場を見る", "アメリカーノ、シートマスク、タクシー基本料金、コンビニ弁当を同じレートで換算。その値段が普通かどうか判断できます。"),
    ("着る前に空を見る", "4都市の気温・降水確率・PM2.5を、コート・傘・マスクの一言と一緒に。")
   ],
   "faq": [
    ("レートの出典は？", "open.er-api.com が1日1回発表するウォンの基準レートです。更新時刻を表示しています。銀行・カードのレートではないため、1〜3%ほど違うことがあります。"),
    ("天気は予報ですか？", "上の段は現在の観測値で、今日の最高・最低・降水確率を添えています。1時間ごとの予報ではありません。"),
    ("PM2.5の「悪い」とは？", "韓国の基準は15㎍/m³までが良い、35まで普通、75まで悪い、それ以上が非常に悪いです。悪い以上で屋外のマスクが役立ちます。"),
    ("位置情報を使いますか？", "いいえ。4都市は固定で、入力した内容はページの外に出ません。")
   ],
   "related": ["money-payments-korea", "google-maps-korea"],
   "sources": [
    ("ExchangeRate-API — 日次基準レート", "https://www.exchangerate-api.com/docs/free"),
    ("Open-Meteo — 天気API", "https://open-meteo.com/"),
    ("Open-Meteo — 大気質API", "https://open-meteo.com/en/docs/air-quality-api"),
    ("エアコリア — PM2.5 基準", "https://www.airkorea.or.kr/")
   ]
  }
 }
},

# =====================================================================  ZH-TW
"zh-tw": {
 "common": {
  "footer_note": "K-TripKit 是給訪韓旅客的免費工具組。不需帳號，計算與卡片都在瀏覽器內執行。為了維持免費，部分畫面會顯示廣告。"
 },
 "home": {
  "lede": "K-POP 搶票、退稅、計程車、天氣——10 個實用工具與 6 篇不繞路的指南，提供英文、日文、繁體中文、簡體中文與韓文。",
  "cta_secondary": "看 10 個工具",
  "stat1": "10 個工具",
  "tools_title": "10 個工具、5 組分類",
  "tools_sub": "演唱會動線、能拿回的錢、計程車卡、即時匯率與天氣，還有怎麼吃得安全。頁面開啟後即可離線使用。",
  "categories_summary": ["十個工具分成五組：金錢、交通、日常、K-POP、飲食。", "每組都把相關指南放在工具旁邊。", "全部在瀏覽器執行，七種語言。"],
  "quick_sub": "10 個工具，一鍵直達。機場、場館、計程車、櫃檯真正用得到的東西。",
  "start_4_title": "司機聽不懂英文",
  "start_4_body": "全螢幕韓文地址卡與預估車資。"
 },
 "tools_index": {
  "title": "韓國旅遊工具 — K-TripKit",
  "desc": "K-TripKit 全部 10 個工具：退稅、韓文數字與價格、交通卡、機場接送、計程車地址卡與車資、即時匯率與天氣、售票時鐘、場館與末班車、韓文過敏卡與緊急電話卡。",
  "h1": "10 個工具",
  "lede": "每一個都在一分鐘內回答一個問題。七種語言皆可用，輸入內容留在你的裝置。"
 },
 "root": {
  "lede": "選擇語言。K-POP 演唱會、退稅、計程車與天氣的 10 個工具、6 篇指南。"
 },
 "categories": {
  "money": {"name": "金錢與購物", "desc": "退稅、價格與付款——在走到櫃檯之前。"},
  "transit": {"name": "交通與抵達", "desc": "從機場到市區，以及哪張交通卡真的划算。"},
  "daily": {"name": "韓國日常", "desc": "即時匯率、今天天氣，還有計程車司機聽得懂的韓文。"},
  "kpop": {"name": "K-POP 與演唱會", "desc": "售票、場館，還有回家的末班車。"},
  "food": {"name": "飲食與應急", "desc": "吃得安全，出事時該打給誰。"}
 },
 "tools": {
  "taxi-card": {
   "name": "計程車卡與車資",
   "oneline": "給司機看的全螢幕韓文地址卡，加上預估跳表車資。",
   "title": "計程車韓文地址卡＋車資估算（2026） | K-TripKit",
   "desc": "首爾、仁川、釜山、濟州 50 個地點的全螢幕韓文店名與道路名地址，並依距離與深夜時段估算 2026 年跳表車資。",
   "summary": [
    "選好地點、把手機轉過去：韓文名稱與道路名地址會佔滿螢幕，前座也讀得到。",
    "首爾跳表 1.6 公里內 4,800 韓元，之後每 131 公尺 100 韓元；深夜加成 22:00–23:00 與 02:00–04:00 為 20%，23:00–02:00 為 40%。",
    "這裡的車資是距離估算，不含通行費與等待時間，實際以車內跳表為準。"
   ],
   "h1": "可以直接遞給司機的卡",
   "lede": "選好目的地，秀出韓文名稱與地址，先知道跳表大約多少。",
   "ui": {
    "from": "上車地點",
    "to": "目的地",
    "choose": "選擇地點",
    "time": "上車時間",
    "now": "現在",
    "estimate": "估算車資",
    "card_kicker": "請給司機看",
    "card_take": "請載我到這裡",
    "card_stop": "請在這裡停車",
    "card_take_ko": "기사님, 여기로 가주세요",
    "card_stop_ko": "여기서 세워 주세요",
    "card_close": "關閉",
    "copy_addr": "複製地址",
    "copied": "已複製",
    "open_naver": "Naver 地圖",
    "open_kakao": "Kakao 地圖",
    "custom_label": "或直接輸入韓文地點／地址",
    "custom_ph": "例：서울 중구 명동길 53",
    "custom_hint": "輸入什麼，卡片就照原樣顯示。",
    "fare_title": "跳表大約多少",
    "distance": "距離（估算）",
    "range": "預估車資",
    "base_line": "基本 {base}（{km} 公里），之後每 {m} 公尺 {per}",
    "night_line": "深夜加成 {pct}",
    "night_off": "日間費率",
    "city_tariff": "{city}跳表",
    "note": "距離為直線 ×1.3，不含通行費、叫車費與等待時間，實際以跳表為準。",
    "same": "請選擇兩個不同的地點。",
    "custom_no_fare": "自行輸入的地址沒有座標，無法估算車資，請改用地圖按鈕。",
    "hint": "50 個地點：首爾、仁川、釜山、濟州。",
    "cities": {"seoul": "首爾", "incheon": "仁川", "busan": "釜山", "jeju": "濟州"},
    "night_note": "深夜加成：首爾、仁川 22:00–23:00 與 02:00–04:00 為 20%，23:00–02:00 為 40%；釜山 23:00–00:00 為 20%，00:00–02:00 為 30%，02:00–04:00 為 20%；濟州 23:00–04:00 為 20%。首爾會切換成深夜專用跳表（40% 時段：起跳 ₩6,700、每 131 公尺 ₩140）。"
   },
   "how": [
    ("選目的地", "車站、宮殿、市場、百貨、海灘與演唱會場館，涵蓋首爾、仁川、釜山、濟州。找不到就輸入韓文地址。"),
    ("把手機轉向司機", "韓文卡片佔滿螢幕，可選「請載我到這裡」或「請在這裡停車」。不必唸，司機自己讀。"),
    ("確認預估車資", "選上車地點與時間，依該城市公告的跳表費率加上深夜加成算出範圍。")
   ],
   "faq": [
    ("會加收外國人費用嗎？", "不會。這四個城市的跳表沒有外國人加成。20–30% 的市外加成只在離開營業區域時適用，各項加成合計有上限。"),
    ("為什麼是範圍而不是一個數字？", "距離是直線 ×1.3 的估算，路況會讓跳表變動。下限是順暢行駛，上限則把號誌與塞車以距離的 15% 計入。"),
    ("可以刷卡嗎？", "這四個城市多數計程車可刷卡，但請準備 2～3 萬韓元現金，以備舊車與深夜時段。"),
    ("要去仁川機場該搭計程車嗎？", "兩人以上帶行李才划算。通行費另計，不含在這裡；AREX 為 4,750–5,350 韓元，機場巴士每人約 17,000 韓元。")
   ],
   "related": ["google-maps-korea", "airport-transfer"],
   "sources": [
    ("首爾市 物價資訊 — 計程車運費", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200023"),
    ("釜山計程車運送事業組合 — 運費", "https://www.bstaxi.co.kr/?mid=fee"),
    ("仁川廣域市 — 計程車運費", "https://www.incheon.go.kr/traffic/TR010201"),
    ("濟州特別自治道 — 計程車運費表", "http://www.jeju.go.kr/traffic/bus/taxifee.htm"),
    ("OpenStreetMap — 地點座標（ODbL）", "https://www.openstreetmap.org/copyright")
   ]
  },
  "live-korea": {
   "name": "即時匯率與天氣",
   "oneline": "購物用的今日匯率，加上四個城市的天气與細懸浮微粒。",
   "title": "韓國即時匯率、物價與天氣 | K-TripKit",
   "desc": "用今日基準匯率把韓元換成 USD、JPY、TWD、CNY、EUR、THB、VND，看日常用品行情，並確認首爾、釜山、濟州、仁川的天氣與 PM2.5。",
   "summary": [
    "匯率卡顯示 open.er-api.com 的基準匯率，以及實際更新時間。",
    "天氣與 PM2.5 來自 Open-Meteo；抓取失敗時會直接說明，不會填上假數字。",
    "韓國把 PM2.5 超過 36㎍/m³ 列為「差」，這個程度在戶外戴口罩才有幫助。"
   ],
   "h1": "今天的匯率，今天的天氣",
   "lede": "今天的韓元匯率、日常物價，還有四個城市的天空。",
   "ui": {
    "amount": "金額",
    "convert": "換算",
    "from": "從",
    "to": "換成",
    "swap": "互換",
    "quick": "常用金額",
    "rate": "1 {cur} = ₩{krw}",
    "updated": "匯率更新 {time}",
    "source": "來源",
    "loading": "正在載入今日資料…",
    "error": "目前無法取得即時資料。我們不會用猜測的數字填補，請確認網路後再試一次。",
    "retry": "重試",
    "shop_title": "這裡的物價",
    "shop_note": "首爾常見價格，2026 年 12 月 8 日確認，含稅。",
    "items": {"coffee": "美式咖啡", "mask": "面膜", "taxi_base": "計程車基本費", "convenience_lunch": "便利商店午餐"},
    "weather_title": "今日韓國",
    "weather_sub": "現在的氣溫、降雨與細懸浮微粒",
    "feels": "體感",
    "rain": "目前降雨",
    "rain_chance": "降雨機率",
    "high_low": "最高／最低",
    "dust": "PM2.5",
    "dust_unit": "㎍/m³",
    "grade": {"good": "良好", "moderate": "普通", "bad": "差", "very_bad": "非常差"},
    "outfit": "穿著",
    "a_very_hot": "輕薄衣物與水分",
    "a_hot": "短袖就夠",
    "a_mild": "薄外套",
    "a_cool": "夾克或大衣",
    "a_cold": "厚外套與手套",
    "a_umbrella": "記得帶傘",
    "a_mask": "戶外請戴口罩",
    "cities": {"seoul": "首爾", "busan": "釜山", "jeju": "濟州", "incheon": "仁川"},
    "wcode": {"0": "晴", "1": "晴時多雲", "2": "多雲時晴", "3": "陰", "45": "霧", "48": "霧", "51": "毛毛雨", "53": "毛毛雨", "55": "毛毛雨", "61": "雨", "63": "雨", "65": "大雨", "66": "凍雨", "67": "凍雨", "71": "雪", "73": "雪", "75": "大雪", "77": "霰", "80": "陣雨", "81": "陣雨", "82": "強陣雨", "85": "陣雪", "86": "陣雪", "95": "雷雨", "96": "雷雨", "99": "雷雨"},
    "asof": "{time} 為止",
    "obs_note": "天氣與空氣品質來自 Open-Meteo（氣象廳與 CAMS 資料），時間為韓國時間。"
   },
   "how": [
    ("購物時直接換算", "輸入價格、選好幣別就換算完成。三個快速按鈕分別對應小點心、小額購物與較大的消費。"),
    ("看日常用品行情", "美式咖啡、面膜、計程車基本費、便利商店午餐，用同一個匯率換算，判斷價格是否合理。"),
    ("出門前先看天氣", "四個城市的氣溫、降雨機率與 PM2.5，加一句結論：外套、雨傘或口罩。")
   ],
   "faq": [
    ("匯率從哪裡來？", "open.er-api.com 每天公布一次韓元基準匯率，卡片上會顯示更新時間。這不是銀行或信用卡匯率，刷卡可能相差 1–3%。"),
    ("天氣是天氣預報嗎？", "最上面是目前的觀測值，加上今日最高、最低與降雨機率，不是逐小時預報。"),
    ("PM2.5「差」是什麼意思？", "韓國標準：15㎍/m³ 以下良好、35 以下普通、75 以下差、超過為非常差。達到差以上，戶外戴口罩才有幫助。"),
    ("會使用我的位置嗎？", "不會。四個城市是固定的，你輸入的內容不會離開這個頁面。")
   ],
   "related": ["money-payments-korea", "google-maps-korea"],
   "sources": [
    ("ExchangeRate-API — 每日基準匯率", "https://www.exchangerate-api.com/docs/free"),
    ("Open-Meteo — 天氣 API", "https://open-meteo.com/"),
    ("Open-Meteo — 空氣品質 API", "https://open-meteo.com/en/docs/air-quality-api"),
    ("AirKorea — PM2.5 等級", "https://www.airkorea.or.kr/")
   ]
  }
 }
},

# =====================================================================  ZH-CN
"zh-cn": {
 "common": {
  "footer_note": "K-TripKit 是面向访韩游客的免费工具集。无需账号，计算与卡片都在浏览器内运行。为维持免费，部分页面会有广告。"
 },
 "home": {
  "lede": "K-POP 抢票、退税、出租车、天气——10 个实用工具和 6 篇不绕路的指南，提供英语、日语、繁体中文、简体中文和韩语。",
  "cta_secondary": "看 10 个工具",
  "stat1": "10 个工具",
  "tools_title": "10 个工具、5 组分类",
  "tools_sub": "演唱会的路线、能拿回的钱、出租车卡、实时汇率与天气，还有怎么吃得安全。页面打开后可离线使用。",
  "categories_summary": ["十个工具分成五组：金钱、交通、日常、K-POP、饮食。", "每组都把相关指南放在工具旁边。", "全部在浏览器运行，七种语言。"],
  "quick_sub": "10 个工具，一键直达。机场、场馆、出租车、柜台真正用得到的东西。",
  "start_4_title": "司机听不懂英文",
  "start_4_body": "全屏韩文地址卡与预估车费。"
 },
 "tools_index": {
  "title": "韩国旅行工具 — K-TripKit",
  "desc": "K-TripKit 全部 10 个工具：退税、韩语数字与价格、交通卡、机场接送、出租车地址卡与车费、实时汇率与天气、售票时钟、场馆与末班车、韩语过敏卡与紧急电话卡。",
  "h1": "10 个工具",
  "lede": "每一个都在一分钟内回答一个问题。七种语言都能用，输入内容留在你的设备上。"
 },
 "root": {
  "lede": "选择语言。K-POP 演唱会、退税、出租车和天气的 10 个工具、6 篇指南。"
 },
 "categories": {
  "money": {"name": "金钱与购物", "desc": "退税、价格与付款——在走到柜台之前。"},
  "transit": {"name": "交通与抵达", "desc": "从机场到市区，以及哪张交通卡真的划算。"},
  "daily": {"name": "韩国日常", "desc": "实时汇率、今天天气，还有出租车司机听得懂的韩文。"},
  "kpop": {"name": "K-POP 与演唱会", "desc": "售票、场馆，还有回家的末班车。"},
  "food": {"name": "饮食与应急", "desc": "吃得安全，出事时该打给谁。"}
 },
 "tools": {
  "taxi-card": {
   "name": "出租车卡与车费",
   "oneline": "给司机看的全屏韩文地址卡，加上预估计价器车费。",
   "title": "出租车韩文地址卡＋车费估算（2026） | K-TripKit",
   "desc": "首尔、仁川、釜山、济州 50 个地点的全屏韩文店名与道路名地址，并按距离和深夜时段估算 2026 年计价器车费。",
   "summary": [
    "选好地点、把手机转过去：韩文名称与道路名地址占满屏幕，前座也能读清。",
    "首尔计价器 1.6 公里内 4,800 韩元，之后每 131 米 100 韩元；深夜加成 22:00–23:00 与 02:00–04:00 为 20%，23:00–02:00 为 40%。",
    "这里的车费是按距离估算，不含通行费和等待时间，实际以车内计价器为准。"
   ],
   "h1": "可以直接递给司机的卡",
   "lede": "选好目的地，出示韩文名称与地址，先知道计价器大约多少。",
   "ui": {
    "from": "上车地点",
    "to": "目的地",
    "choose": "选择地点",
    "time": "上车时间",
    "now": "现在",
    "estimate": "估算车费",
    "card_kicker": "请给司机看",
    "card_take": "请带我去这里",
    "card_stop": "请在这里停车",
    "card_take_ko": "기사님, 여기로 가주세요",
    "card_stop_ko": "여기서 세워 주세요",
    "card_close": "关闭",
    "copy_addr": "复制地址",
    "copied": "已复制",
    "open_naver": "Naver 地图",
    "open_kakao": "Kakao 地图",
    "custom_label": "或直接输入韩文地点／地址",
    "custom_ph": "例：서울 중구 명동길 53",
    "custom_hint": "输入什么，卡片就照原样显示。",
    "fare_title": "计价器大约多少",
    "distance": "距离（估算）",
    "range": "预估车费",
    "base_line": "基本 {base}（{km} 公里），之后每 {m} 米 {per}",
    "night_line": "深夜加成 {pct}",
    "night_off": "日间费率",
    "city_tariff": "{city}计价器",
    "note": "距离为直线 ×1.3，不含通行费、叫车费和等待时间，实际以计价器为准。",
    "same": "请选择两个不同的地点。",
    "custom_no_fare": "自行输入的地址没有坐标，无法估算车费，请改用地图按钮。",
    "hint": "50 个地点：首尔、仁川、釜山、济州。",
    "cities": {"seoul": "首尔", "incheon": "仁川", "busan": "釜山", "jeju": "济州"},
    "night_note": "深夜加成：首尔、仁川 22:00–23:00 与 02:00–04:00 为 20%，23:00–02:00 为 40%；釜山 23:00–00:00 为 20%，00:00–02:00 为 30%，02:00–04:00 为 20%；济州 23:00–04:00 为 20%。首尔会切换成深夜专用计价表（40% 时段：起步 ₩6,700、每 131 米 ₩140）。"
   },
   "how": [
    ("选目的地", "车站、宫殿、市场、百货、海滩和演唱会场地，覆盖首尔、仁川、釜山、济州。找不到就输入韩文地址。"),
    ("把手机转向司机", "韩文卡片占满屏幕，可选「请带我去这里」或「请在这里停车」。不用念，司机自己看。"),
    ("确认预估车费", "选上车地点和时间，按该城市公告的计价器费率加深夜加成算出范围。")
   ],
   "faq": [
    ("会加收外国人费用吗？", "不会。这四个城市的计价器没有外国人加成。20–30% 的市外加成只在离开营业区域时适用，各项加成合计有上限。"),
    ("为什么是范围而不是一个数字？", "距离是直线 ×1.3 的估算，路况会让计价器变动。下限是顺畅行驶，上限把信号灯和堵车按距离的 15% 计入。"),
    ("可以刷卡吗？", "这四个城市多数出租车可以刷卡，但请准备 2～3 万韩元现金，以备旧车和深夜时段。"),
    ("去仁川机场该坐出租车吗？", "两人以上带行李才划算。通行费另计，不含在这里；AREX 为 4,750–5,350 韩元，机场巴士每人约 17,000 韩元。")
   ],
   "related": ["google-maps-korea", "airport-transfer"],
   "sources": [
    ("首尔市 物价信息 — 出租车运费", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200023"),
    ("釜山出租车运输事业组合 — 运费", "https://www.bstaxi.co.kr/?mid=fee"),
    ("仁川广域市 — 出租车运费", "https://www.incheon.go.kr/traffic/TR010201"),
    ("济州特别自治道 — 出租车运费表", "http://www.jeju.go.kr/traffic/bus/taxifee.htm"),
    ("OpenStreetMap — 地点坐标（ODbL）", "https://www.openstreetmap.org/copyright")
   ]
  },
  "live-korea": {
   "name": "实时汇率与天气",
   "oneline": "购物用的今日汇率，加上四个城市的天气和细颗粒物。",
   "title": "韩国实时汇率、物价与天气 | K-TripKit",
   "desc": "用今日基准汇率把韩元换成 USD、JPY、TWD、CNY、EUR、THB、VND，看日常用品行情，并确认首尔、釜山、济州、仁川的天气与 PM2.5。",
   "summary": [
    "汇率卡显示 open.er-api.com 的基准汇率，以及实际更新时间。",
    "天气与 PM2.5 来自 Open-Meteo；获取失败时会直接说明，不会填上假数字。",
    "韩国把 PM2.5 超过 36㎍/m³ 列为「差」，这个程度在户外戴口罩才有帮助。"
   ],
   "h1": "今天的汇率，今天的天气",
   "lede": "今天的韩元汇率、日常物价，还有四个城市的天空。",
   "ui": {
    "amount": "金额",
    "convert": "换算",
    "from": "从",
    "to": "换成",
    "swap": "互换",
    "quick": "常用金额",
    "rate": "1 {cur} = ₩{krw}",
    "updated": "汇率更新 {time}",
    "source": "来源",
    "loading": "正在加载今日数据…",
    "error": "暂时无法获取实时数据。我们不会用猜测的数字填补，请检查网络后重试。",
    "retry": "重试",
    "shop_title": "这里的物价",
    "shop_note": "首尔常见价格，2026 年 12 月 8 日确认，含税。",
    "items": {"coffee": "美式咖啡", "mask": "面膜", "taxi_base": "出租车基本费", "convenience_lunch": "便利店午餐"},
    "weather_title": "今日韩国",
    "weather_sub": "现在的气温、降雨和细颗粒物",
    "feels": "体感",
    "rain": "目前降雨",
    "rain_chance": "降雨概率",
    "high_low": "最高／最低",
    "dust": "PM2.5",
    "dust_unit": "㎍/m³",
    "grade": {"good": "良好", "moderate": "普通", "bad": "差", "very_bad": "非常差"},
    "outfit": "穿着",
    "a_very_hot": "轻薄衣物与水分",
    "a_hot": "短袖就够",
    "a_mild": "薄外套",
    "a_cool": "夹克或大衣",
    "a_cold": "厚外套和手套",
    "a_umbrella": "记得带伞",
    "a_mask": "户外请戴口罩",
    "cities": {"seoul": "首尔", "busan": "釜山", "jeju": "济州", "incheon": "仁川"},
    "wcode": {"0": "晴", "1": "晴间多云", "2": "多云转晴", "3": "阴", "45": "雾", "48": "雾", "51": "毛毛雨", "53": "毛毛雨", "55": "毛毛雨", "61": "雨", "63": "雨", "65": "大雨", "66": "冻雨", "67": "冻雨", "71": "雪", "73": "雪", "75": "大雪", "77": "霰", "80": "阵雨", "81": "阵雨", "82": "强阵雨", "85": "阵雪", "86": "阵雪", "95": "雷雨", "96": "雷雨", "99": "雷雨"},
    "asof": "{time} 为止",
    "obs_note": "天气与空气质量来自 Open-Meteo（气象厅与 CAMS 数据），时间为韩国时间。"
   },
   "how": [
    ("购物时直接换算", "输入价格、选好币种就换算完成。三个快速按钮分别对应小零食、小额购物和较大的消费。"),
    ("看日常用品行情", "美式咖啡、面膜、出租车基本费、便利店午餐，用同一个汇率换算，判断价格是否合理。"),
    ("出门前先看天气", "四个城市的气温、降雨概率与 PM2.5，加一句结论：外套、雨伞或口罩。")
   ],
   "faq": [
    ("汇率从哪里来？", "open.er-api.com 每天公布一次韩元基准汇率，卡片上会显示更新时间。这不是银行或信用卡汇率，刷卡可能相差 1–3%。"),
    ("天气是天气预报吗？", "最上面是目前的观测值，加上今日最高、最低和降雨概率，不是逐小时预报。"),
    ("PM2.5「差」是什么意思？", "韩国标准：15㎍/m³ 以下良好、35 以下普通、75 以下差、超过为非常差。达到差以上，户外戴口罩才有帮助。"),
    ("会使用我的位置吗？", "不会。四个城市是固定的，你输入的内容不会离开这个页面。")
   ],
   "related": ["money-payments-korea", "google-maps-korea"],
   "sources": [
    ("ExchangeRate-API — 每日基准汇率", "https://www.exchangerate-api.com/docs/free"),
    ("Open-Meteo — 天气 API", "https://open-meteo.com/"),
    ("Open-Meteo — 空气质量 API", "https://open-meteo.com/en/docs/air-quality-api"),
    ("AirKorea — PM2.5 等级", "https://www.airkorea.or.kr/")
   ]
  }
 }
},

# =====================================================================  KO
"ko": {
 "common": {
  "footer_note": "K-TripKit은 방한 여행자를 위한 무료 도구 모음입니다. 계정 없이 계산과 카드가 브라우저에서 돌아가고, 무료 운영을 위해 일부 화면에 광고가 나옵니다."
 },
 "home": {
  "lede": "K-POP 티켓, 부가세 환급, 택시, 오늘 날씨까지. 바로 쓰는 도구 10개와 곁길 없는 가이드 6편을 영어·일본어·번체중국어·간체중국어·한국어로.",
  "cta_secondary": "도구 10개 보기",
  "stat1": "도구 10개",
  "tools_title": "도구 10개, 5개 묶음",
  "tools_sub": "공연 동선, 돌려받을 돈, 택시 카드, 실시간 환율과 날씨, 안전하게 먹는 법. 페이지를 열면 오프라인에서도 작동합니다.",
  "categories_summary": ["도구 10개를 5묶음으로: 돈, 교통, 매일, K-POP, 식사·안전.", "각 묶음에 그 도구와 맞는 가이드를 함께 두었습니다.", "모두 브라우저에서 돌고 7개 언어로 됩니다."],
  "quick_sub": "도구 10개, 한 번의 탭. 공항·공연장·택시·계산대에서 실제로 쓰는 것.",
  "start_4_title": "기사님과 영어가 안 통해요",
  "start_4_body": "한글 주소 카드와 예상 요금을 한 화면에."
 },
 "tools_index": {
  "title": "한국 여행 도구 — K-TripKit",
  "desc": "K-TripKit 도구 10개: 부가세 환급, 한국어 숫자·금액, 교통카드, 공항 이동, 택시 한글 주소 카드와 요금, 실시간 환율·날씨, 티켓 시계, 공연장·막차, 한글 알레르기 카드, 긴급 연락 카드.",
  "h1": "도구 10개",
  "lede": "하나씩 1분 안에 한 가지 질문에 답합니다. 7개 언어로 작동하고 입력값은 기기에 남습니다."
 },
 "root": {
  "lede": "언어를 선택하세요. K-POP 공연, 부가세 환급, 택시, 날씨의 도구 10개와 가이드 6편."
 },
 "categories": {
  "money": {"name": "돈과 쇼핑", "desc": "환급, 가격, 결제 — 계산대에 가기 전에."},
  "transit": {"name": "교통과 도착", "desc": "공항에서 시내로, 어떤 교통카드가 실제로 이득인지."},
  "daily": {"name": "매일의 한국", "desc": "실시간 환율과 오늘 날씨, 기사님께 통하는 한글 주소."},
  "kpop": {"name": "K-POP과 공연", "desc": "티켓팅, 공연장, 그리고 집에 가는 막차."},
  "food": {"name": "식사와 비상 상황", "desc": "안전하게 먹고, 문제가 생겼을 때 누구에게 연락할지."}
 },
 "tools": {
  "taxi-card": {
   "name": "택시 카드·요금",
   "oneline": "기사님께 보여줄 한글 주소 카드와 예상 미터 요금.",
   "title": "택시 한글 주소 카드 + 예상 요금 (2026) | K-TripKit",
   "desc": "서울·인천·부산·제주 50곳의 한글 상호와 도로명 주소를 전체 화면으로 보여주고, 거리와 시간대에 따른 2026년 미터 요금을 계산합니다.",
   "summary": [
    "장소를 고르고 화면을 돌려 주면 한글 상호와 도로명 주소가 앞좌석에서도 읽히는 크기로 뜹니다.",
    "서울 미터는 1.6km까지 4,800원, 이후 131m마다 100원. 심야 할증은 22:00~23:00·02:00~04:00이 20%, 23:00~02:00이 40%입니다.",
    "여기 요금은 거리로 계산한 범위이고 통행료·대기시간은 빠져 있습니다. 실제 요금은 차 안 미터가 정합니다."
   ],
   "h1": "기사님께 건네는 카드",
   "lede": "갈 곳을 고르고 한글 이름과 주소를 보여준 뒤, 미터가 얼마쯤 오를지 먼저 확인하세요.",
   "ui": {
    "from": "출발지",
    "to": "도착지",
    "choose": "장소 선택",
    "time": "탑승 시각",
    "now": "지금",
    "estimate": "요금 계산",
    "card_kicker": "기사님께 보여주세요",
    "card_take": "여기로 가주세요",
    "card_stop": "여기서 세워 주세요",
    "card_take_ko": "기사님, 여기로 가주세요",
    "card_stop_ko": "여기서 세워 주세요",
    "card_close": "닫기",
    "copy_addr": "주소 복사",
    "copied": "복사했습니다",
    "open_naver": "네이버지도",
    "open_kakao": "카카오맵",
    "custom_label": "한글 장소·주소 직접 입력",
    "custom_ph": "예: 서울 중구 명동길 53",
    "custom_hint": "입력한 글자가 그대로 카드에 나옵니다.",
    "fare_title": "미터 예상 금액",
    "distance": "거리(추정)",
    "range": "예상 요금",
    "base_line": "기본 {base}({km}km) + {m}m마다 {per}",
    "night_line": "심야 할증 {pct}",
    "night_off": "주간 요율",
    "city_tariff": "{city} 미터",
    "note": "거리는 직선거리 × 1.3입니다. 통행료·호출료·대기시간은 빠져 있고, 실제 요금은 미터가 우선입니다.",
    "same": "서로 다른 두 곳을 골라 주세요.",
    "custom_no_fare": "직접 입력한 주소는 좌표가 없어 요금을 계산할 수 없습니다. 지도 버튼을 이용해 주세요.",
    "hint": "50곳: 서울·인천·부산·제주.",
    "cities": {"seoul": "서울", "incheon": "인천", "busan": "부산", "jeju": "제주"},
    "night_note": "심야 할증: 서울·인천은 22:00~23:00·02:00~04:00 20%, 23:00~02:00 40%, 부산은 23:00~00:00 20%·00:00~02:00 30%·02:00~04:00 20%, 제주는 23:00~04:00 20%입니다. 서울은 심야 전용 미터 요율(40% 구간 기본 6,700원·131m당 140원)로 바뀝니다."
   },
   "how": [
    ("도착지를 고릅니다", "역, 궁궐, 시장, 쇼핑몰, 해변, 공연장을 서울·인천·부산·제주에서 고릅니다. 없는 곳은 한글 주소를 직접 입력하세요."),
    ("화면을 돌려 보여줍니다", "한글 카드가 전체 화면으로 뜨고 '여기로 가주세요' 또는 '여기서 세워 주세요'를 고를 수 있습니다. 발음할 필요가 없습니다."),
    ("예상 요금을 확인합니다", "출발지와 시각을 고르면 그 도시의 공개 미터 요율과 심야 할증으로 범위를 계산합니다.")
   ],
   "faq": [
    ("외국인 할증이 있나요?", "없습니다. 이 네 도시 미터에는 외국인 할증이 없습니다. 20~30% 시계외 할증은 사업구역 밖으로 나갈 때만 붙고, 할증 합계에는 상한이 있습니다."),
    ("왜 한 금액이 아니라 범위인가요?", "거리는 직선거리 × 1.3의 추정이고, 정체에 따라 미터가 달라집니다. 아래 값은 막히지 않았을 때, 위 값은 신호 대기와 정체를 거리의 15%로 더한 금액입니다."),
    ("카드로 낼 수 있나요?", "이 네 도시 대부분의 택시가 카드를 받지만, 오래된 차와 심야를 위해 현금 2~3만 원을 준비하세요."),
    ("인천공항까지 택시가 나을까요?", "짐이 있는 2인 이상이면 선택지가 됩니다. 통행료는 별도이고 여기에는 빠져 있습니다. 공항철도는 4,750~5,350원, 공항버스는 1인 약 17,000원입니다.")
   ],
   "related": ["google-maps-korea", "airport-transfer"],
   "sources": [
    ("서울시 물가정보 — 택시 요금", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200023"),
    ("부산광역시 택시운송사업조합 — 요금", "https://www.bstaxi.co.kr/?mid=fee"),
    ("인천광역시 — 택시 요금", "https://www.incheon.go.kr/traffic/TR010201"),
    ("제주특별자치도 — 택시요금표", "http://www.jeju.go.kr/traffic/bus/taxifee.htm"),
    ("OpenStreetMap — 장소 좌표(ODbL)", "https://www.openstreetmap.org/copyright")
   ]
  },
  "live-korea": {
   "name": "실시간 환율·날씨",
   "oneline": "쇼핑할 때 쓰는 오늘의 환율과 네 도시의 날씨·미세먼지.",
   "title": "한국 실시간 환율·물가·날씨 | K-TripKit",
   "desc": "오늘의 기준 환율로 원화를 USD·JPY·TWD·CNY·EUR·THB·VND로 바꾸고, 생활용품 시세와 서울·부산·제주·인천의 날씨·PM2.5를 확인합니다.",
   "summary": [
    "환율 카드는 open.er-api.com의 기준 환율과 실제 갱신 시각을 그대로 보여줍니다.",
    "날씨와 PM2.5는 Open-Meteo에서 받아오고, 실패하면 숫자를 채우지 않고 그 사실을 표시합니다.",
    "한국 기준으로 PM2.5가 36㎍/m³을 넘으면 '나쁨'. 야외에서 마스크가 도움이 되는 수준입니다."
   ],
   "h1": "오늘의 환율, 오늘의 날씨",
   "lede": "오늘의 원화 환율, 생활용품 시세, 네 도시의 하늘.",
   "ui": {
    "amount": "금액",
    "convert": "환산",
    "from": "기준",
    "to": "변환",
    "swap": "서로 바꾸기",
    "quick": "빠른 금액",
    "rate": "1 {cur} = ₩{krw}",
    "updated": "환율 갱신 {time}",
    "source": "출처",
    "loading": "오늘 데이터를 불러오는 중…",
    "error": "실시간 데이터를 불러오지 못했습니다. 추측한 숫자로 채우지 않습니다. 연결을 확인하고 다시 시도해 주세요.",
    "retry": "다시 시도",
    "shop_title": "여기 물가는",
    "shop_note": "서울 기준 일반 가격, 2026년 12월 8일 확인, 세금 포함.",
    "items": {"coffee": "아메리카노", "mask": "시트 마스크", "taxi_base": "택시 기본요금", "convenience_lunch": "편의점 도시락"},
    "weather_title": "오늘의 한국",
    "weather_sub": "지금 기온·비·미세먼지",
    "feels": "체감",
    "rain": "지금 비",
    "rain_chance": "강수확률",
    "high_low": "최고／최저",
    "dust": "PM2.5",
    "dust_unit": "㎍/m³",
    "grade": {"good": "좋음", "moderate": "보통", "bad": "나쁨", "very_bad": "매우 나쁨"},
    "outfit": "옷차림",
    "a_very_hot": "얇은 옷과 물",
    "a_hot": "반팔이면 충분",
    "a_mild": "얇은 겉옷",
    "a_cool": "재킷이나 코트",
    "a_cold": "두꺼운 코트와 장갑",
    "a_umbrella": "우산을 챙기세요",
    "a_mask": "야외에서는 마스크",
    "cities": {"seoul": "서울", "busan": "부산", "jeju": "제주", "incheon": "인천"},
    "wcode": {"0": "맑음", "1": "대체로 맑음", "2": "구름 조금", "3": "흐림", "45": "안개", "48": "안개", "51": "이슬비", "53": "이슬비", "55": "이슬비", "61": "비", "63": "비", "65": "강한 비", "66": "어는 비", "67": "어는 비", "71": "눈", "73": "눈", "75": "많은 눈", "77": "싸락눈", "80": "소나기", "81": "소나기", "82": "강한 소나기", "85": "소낙눈", "86": "소낙눈", "95": "천둥번개", "96": "천둥번개", "99": "천둥번개"},
    "asof": "{time} 기준",
    "obs_note": "날씨와 대기질은 Open-Meteo(기상청·CAMS 자료)에서 받습니다. 시각은 한국 시간입니다."
   },
   "how": [
    ("쇼핑하면서 바로 환산", "가격을 넣고 통화를 고르면 끝. 간식, 작은 구매, 큰 구매에 맞춘 빠른 금액 버튼도 있습니다."),
    ("생활용품 시세를 봅니다", "아메리카노, 시트 마스크, 택시 기본요금, 편의점 도시락을 같은 환율로 바꿔 그 가격이 정상인지 판단합니다."),
    ("옷을 고르기 전에 하늘을 봅니다", "네 도시의 기온·강수확률·PM2.5를 겉옷·우산·마스크 한 줄과 함께 보여줍니다.")
   ],
   "faq": [
    ("환율은 어디서 오나요?", "open.er-api.com이 하루 한 번 발표하는 원화 기준 환율입니다. 갱신 시각을 표시합니다. 은행·카드 환율이 아니므로 실제 결제는 1~3% 차이가 날 수 있습니다."),
    ("날씨는 예보인가요?", "맨 위는 현재 관측값이고 오늘 최고·최저·강수확률을 덧붙였습니다. 시간별 예보는 아닙니다."),
    ("PM2.5 '나쁨'은 무슨 뜻인가요?", "한국 기준은 15㎍/m³까지 좋음, 35까지 보통, 75까지 나쁨, 그 위는 매우 나쁨입니다. 나쁨 이상이면 야외에서 마스크가 도움이 됩니다."),
    ("제 위치를 쓰나요?", "아니요. 네 도시는 고정이고, 입력한 내용은 페이지 밖으로 나가지 않습니다.")
   ],
   "related": ["money-payments-korea", "google-maps-korea"],
   "sources": [
    ("ExchangeRate-API — 일일 기준 환율", "https://www.exchangerate-api.com/docs/free"),
    ("Open-Meteo — 날씨 API", "https://open-meteo.com/"),
    ("Open-Meteo — 대기질 API", "https://open-meteo.com/en/docs/air-quality-api"),
    ("에어코리아 — PM2.5 등급", "https://www.airkorea.or.kr/")
   ]
  }
 }
}
}
