# -*- coding: utf-8 -*-
"""Copy for the `emergency` tool (added 2026-12-12).

Four numbers to call, the nearest open pharmacy or emergency room, and twelve
Korean sentences shown full screen to a pharmacist, a doctor or a police
officer. Hours and language facts are the official ones, checked 2026-12-12:

* 1330 Korea Travel Helpline — 24 h in Korean/English/Japanese/Chinese; Russian,
  Vietnamese, Thai and Malay 08:00-19:00; +82-2-1330 from abroad.
* 1345 Immigration Contact Center — Mon-Fri 09:00-22:00; 20 languages until
  18:00, then Korean/English/Chinese only.
* 119 — fire and ambulance; the call centre connects interpreters, and since
  10 December 2026 the 119 Safety Report Center (www.119.go.kr) takes web/app
  reports written in English, Japanese or Chinese and translates them.
* Seoul public late-night pharmacies — 39 across 25 districts, 22:00-01:00,
  28 of them every day of the year.
* Convenience stores registered with the district office — 13 listed basics
  (fever/pain, cold, digestive, patches), one pack per person, not to under-12s.

The Korean sentences themselves live in src/data.py (EMERGENCY_LINES) so all
seven languages show exactly the same Korean to the person behind the counter.
"""
from __future__ import annotations

EMG = {
# =====================================================================  EN
"en": {
 "tools": {
  "emergency": {
   "name": "Emergency & pharmacy",
   "oneline": "119, 112, 1330 one tap + Korean cards",
   "title": "Emergency numbers and a Korean pharmacy card (2026) | K-TripKit",
   "checked": "Checked 12 December 2026",
   "desc": "Call 119, 112, 1330 or 1345 in one tap, find the nearest open pharmacy or emergency room, and show twelve Korean sentences to a pharmacist, a doctor or a police officer.",
   "summary": [
    "119 is fire and ambulance, 112 is police, and both answer around the clock without Korean.",
    "1330 is the tourist hotline: English, Japanese and Chinese 24 h, and it can connect you to 119 or 1345.",
    "Pharmacies shut around 19:00 and most close on Sundays; late-night pharmacies run 22:00-01:00."
   ],
   "h1": "Who to call, and what to show",
   "lede": "Four numbers, the nearest open pharmacy, and the Korean words for what hurts.",
   "ui": {
    "call_head": "Call now",
    "numbers": {
     "119": {"label": "Ambulance · Fire", "note": "24 h · interpreter on the call"},
     "112": {"label": "Police", "note": "24 h"},
     "1330": {"label": "Travel hotline", "note": "24 h · EN JA ZH · +82-2-1330 abroad"},
     "1345": {"label": "Immigration help", "note": "Mon-Fri 09-22"}
    },
    "call_note": "Any of these works from a Korean phone without an area code. 1330 answers in English, Japanese and Chinese day and night and can pass you to 119 or 1345.",
    "sms_head": "Can't talk? Write it instead",
    "sms_body": "Since 10 December 2026 the 119 website and app take reports written in English, Japanese or Chinese and translate them into Korean.",
    "sms_link": "119 report page",
    "map_head": "Find one that is open",
    "map_pharmacy": "Pharmacy",
    "map_night": "Night pharmacy",
    "map_er": "Emergency room",
    "map_egen": "E-gen · ER status",
    "map_note": "The first three open Naver Map at your location. E-gen is the government page that shows which emergency rooms are free right now.",
    "show_head": "Show it in Korean",
    "show_sub": "Tap the sentence, then turn the phone around.",
    "group_pharmacy": "At a pharmacy",
    "group_help": "In an emergency",
    "lines": {
     "fever": "Fever",
     "stomach": "Stomach",
     "cold": "Cold",
     "rash": "Rash",
     "injury": "Injury",
     "tooth": "Toothache",
     "ambulance": "Ambulance",
     "er": "Emergency room",
     "nokorean": "No Korean",
     "theft": "Theft report",
     "lost": "I'm lost",
     "chest": "Chest pain"
    },
    "hotel_label": "Your hotel (optional)",
    "hotel_ph": "Hotel name or address",
    "hotel_note": "Kept on this phone only, so the next card already carries it.",
    "card_title": "Show this screen",
    "card_sub": "Korean for the counter",
    "close": "Close",
    "copy": "Copy Korean",
    "share": "Share",
    "speak": "Play in Korean",
    "speak_fail": "This browser cannot play Korean audio",
    "copied": "Copied",
    "empty": "Pick a sentence first",
    "note": "This is not medical advice: what you take is the pharmacist's or the doctor's call.",
    "pharm_note": "Weekday hours are roughly 09:00-19:00, most pharmacies close on Sunday, and a 24-hour pharmacy is rare. Public late-night pharmacies stay open 22:00-01:00: Seoul has 39, and 28 of them every day of the year.",
    "conv_note": "Convenience stores registered with the district office sell 13 government-listed basics: fever and pain relief, cold medicine, digestive tablets and patches, one pack per person and not to children under 12."
   },
   "how": [
    ["Tap a number", "All four dial from any Korean phone. 1330 and 1345 also take +82-2- calls from a foreign SIM."],
    ["Find something open", "Naver Map opens at your location for a pharmacy, a late-night pharmacy or an emergency room; E-gen says which emergency rooms are taking patients."],
    ["Pick the sentence", "Fever, stomach, cough, rash, injury, toothache, ambulance, emergency room, theft, lost, chest pain."],
    ["Hand over the phone", "The big Korean line is what the pharmacist, doctor or officer reads. Play it aloud if the counter would rather hear it."]
   ],
   "faq": [
    ["Do they speak English when I call 119?",
     "The 119 call centre brings an interpreter into the call for English and other widely used languages. Since 10 December 2026 its website and app also accept reports written in English, Japanese or Chinese and translate them into Korean."],
    ["Where do I buy medicine at 1 a.m.?",
     "A public late-night pharmacy (simya-yakguk) is open 22:00-01:00; Seoul runs 39 of them. After that a 24-hour pharmacy is rare, so a registered convenience store selling the 13 listed basics is the realistic option."],
    ["Do I need ID or insurance at a pharmacy?",
     "No. Over-the-counter medicine needs no ID, no insurance and no Korean address. A prescription is only needed for prescription-only drugs, and the doctor writes that, not you."],
    ["Can a hospital treat me if I don't speak Korean?",
     "University hospitals run international clinics with English-speaking staff. Elsewhere, show the card on this page and call 1330 for interpretation."]
   ],
   "related": ["diet-card", "korea-essentials-1330"],
   "sources": [
    ["Korea Tourism Organization — 1330 Korea Travel Helpline", "https://english1.visitkorea.or.kr/enu/TRV/TV_ENG_3_1.jsp"],
    ["Ministry of Justice — 1345 Immigration Contact Center", "https://immigration.go.kr/immigration/1530/subview.do"],
    ["National Fire Agency — 119 Safety Report Center", "https://www.119.go.kr/Center119/"],
    ["Ministry of Health and Welfare — safe medicines sold outside pharmacies", "https://www.mohw.go.kr/menu.es?mid=a10702040200"],
    ["Seoul Metropolitan Government — 39 public late-night pharmacies, 22:00-01:00", "https://news.seoul.go.kr/welfare/archives/567003"],
    ["National Emergency Medical Center — E-gen emergency room finder", "https://www.e-gen.or.kr/egen/search_emergency_room.do"]
   ]
  }
 },
 "categories": {
  "food": {"name": "Food & Survival", "desc": "Eating safely, and who to call when something goes wrong."}
 }
},

# =====================================================================  JA
"ja": {
 "tools": {
  "emergency": {
   "name": "救急電話と薬局",
   "oneline": "119・112・1330と韓国語カード",
   "title": "韓国の緊急電話119・112・1330と薬局カード | K-TripKit",
   "checked": "2026年12月12日 確認",
   "desc": "119・112・1330・1345にワンタップで電話。いま開いている薬局と救急外来を探し、薬剤師・医師・警察に見せる韓国語の文12個をそのまま画面に出せます。",
   "summary": [
    "119は救急と火事、112は警察。どちらも24時間対応で、韓国語は要りません。",
    "1330は観光ホットライン。英語・日本語・中国語は24時間で、119や1345につないでもらえます。",
    "薬局は平日19時ごろまで、日曜は休みが多数。公共深夜薬局は22時から翌1時までです。"
   ],
   "h1": "だれに電話し、何を見せるか",
   "lede": "電話4つ、いま開いている薬局、痛いところを伝える韓国語。",
   "ui": {
    "call_head": "いますぐ電話",
    "numbers": {
     "119": {"label": "救急・火事", "note": "24時間・通訳つき"},
     "112": {"label": "警察", "note": "24時間"},
     "1330": {"label": "観光ホットライン", "note": "24時間・英日中／海外は+82-2-1330"},
     "1345": {"label": "入管・在留相談", "note": "平日9〜22時"}
    },
    "call_note": "韓国の電話からは市外局番なしでつながります。1330は昼夜を問わず英語・日本語・中国語で対応し、119や1345につないでもらえます。",
    "sms_head": "話せないときは文字で",
    "sms_body": "119のウェブとアプリは2026年12月10日から、英語・中国語・日本語の通報を受け付けて韓国語に自動翻訳します。",
    "sms_link": "119通報ページ",
    "map_head": "いま開いている場所",
    "map_pharmacy": "薬局",
    "map_night": "深夜薬局",
    "map_er": "救急外来",
    "map_egen": "E-gen・受け入れ状況",
    "map_note": "上の3つは現在地でNaverマップが開きます。E-genは、いま救急外来が受け入れられるかを出す政府のページです。",
    "show_head": "韓国語で見せる",
    "show_sub": "文を選んで、画面を相手に向けてください。",
    "group_pharmacy": "薬局で",
    "group_help": "緊急のとき",
    "lines": {
     "fever": "発熱",
     "stomach": "下痢・腹痛",
     "cold": "咳・風邪",
     "rash": "発疹・アレルギー",
     "injury": "けが",
     "tooth": "歯痛",
     "ambulance": "救急車",
     "er": "救急外来",
     "nokorean": "韓国語が話せない",
     "theft": "盗難の届け",
     "lost": "道に迷った",
     "chest": "胸の痛み"
    },
    "hotel_label": "宿の名前（任意）",
    "hotel_ph": "ホテル名・住所",
    "hotel_note": "この端末にだけ保存され、次に開いたときも入っています。",
    "card_title": "この画面を見せてください",
    "card_sub": "店員・医師・警察に見せる韓国語",
    "close": "閉じる",
    "copy": "韓国語をコピー",
    "share": "共有",
    "speak": "韓国語で再生",
    "speak_fail": "このブラウザでは音声を再生できません",
    "copied": "コピーしました",
    "empty": "先に文を選んでください",
    "note": "医療的な助言ではありません。何を飲むかは薬剤師・医師が決めます。",
    "pharm_note": "薬局は平日9〜19時ごろ、日曜は休みが多く、24時間薬局はまれです。公共深夜薬局は22時〜翌1時（ソウルは39か所、うち28か所は毎日）。",
    "conv_note": "保健所に登録したコンビニでは、国が決めた13品目（解熱鎮痛・風邪薬・消化剤・湿布など）を1人1個まで買えます。12歳未満には売りません。"
   },
   "how": [
    ["番号を押す", "4つとも韓国の電話からそのままかけられます。1330と1345は海外のSIMから+82-2-でもつながります。"],
    ["開いている場所を探す", "Naverマップが現在地で開きます。救急外来の受け入れ状況はE-genで確認します。"],
    ["文を選ぶ", "発熱・腹痛・咳・発疹・けが・歯痛、救急車・救急外来・盗難・道に迷った・胸の痛み。"],
    ["画面を向ける", "大きな韓国語の文を薬剤師・医師・警察が読みます。音声で聞かせたいときは再生を押します。"]
   ],
   "faq": [
    ["119で英語は通じますか？",
     "119の受付は英語など主要な言語を通訳につないで対応します。2026年12月10日からはウェブとアプリで英語・中国語・日本語の通報も受け付け、韓国語に翻訳して受理します。"],
    ["深夜1時に薬はどこで買えますか？",
     "公共深夜薬局（심야약국）が22時〜翌1時まで開いています（ソウル39か所）。それ以降は24時間薬局がほとんどないため、登録コンビニで指定13品目を買うのが現実的です。"],
    ["薬局で身分証や保険は要りますか？",
     "要りません。市販薬に身分証・保険・韓国の住所は不要です。処方箋がいるのは処方薬だけで、それは医師が出します。"],
    ["韓国語が話せなくても診てもらえますか？",
     "大学病院には英語対応の国際診療科があります。それ以外では、このページのカードを見せ、1330で通訳を頼むのが早いです。"]
   ],
   "related": ["diet-card", "korea-essentials-1330"],
   "sources": [
    ["韓国観光公社 — 1330観光ホットライン", "https://english1.visitkorea.or.kr/enu/TRV/TV_ENG_3_1.jsp"],
    ["法務部 — 外国人総合案内センター1345", "https://immigration.go.kr/immigration/1530/subview.do"],
    ["消防庁 — 119安全申告センター", "https://www.119.go.kr/Center119/"],
    ["保健福祉部 — 薬局以外で売る安全上備医薬品", "https://www.mohw.go.kr/menu.es?mid=a10702040200"],
    ["ソウル市 — 公共深夜薬局39か所・22時〜翌1時", "https://news.seoul.go.kr/welfare/archives/567003"],
    ["中央救急医療センター — E-gen 救急外来検索", "https://www.e-gen.or.kr/egen/search_emergency_room.do"]
   ]
  }
 },
 "categories": {
  "food": {"name": "食事と安全", "desc": "安全に食べる、そして困ったときにどこへ電話するか。"}
 }
},

# =====================================================================  ZH-TW
"zh-tw": {
 "tools": {
  "emergency": {
   "name": "緊急電話與藥局",
   "oneline": "119、112、1330一鍵撥號與韓文卡",
   "title": "韓國緊急電話119、112、1330與藥局韓文卡 | K-TripKit",
   "checked": "2026 年 12 月 12 日確認",
   "desc": "一鍵撥打119、112、1330、1345，找出現在營業的藥局與急診室，並把12句韓文直接放大給藥師、醫師或警察看。",
   "summary": [
    "119是救護車與火警，112是警察，兩者24小時都有人接，不必會韓文。",
    "1330是旅遊熱線，英日中文24小時，也可轉接119或1345。",
    "藥局平日約19時關門，週日多數休息；深夜藥局營業到凌晨1時。"
   ],
   "h1": "該打給誰、該給對方看什麼",
   "lede": "四個號碼、現在還開著的藥局，以及說出哪裡不舒服的韓文。",
   "ui": {
    "call_head": "立即撥號",
    "numbers": {
     "119": {"label": "救護車・火警", "note": "24小時・通話有翻譯"},
     "112": {"label": "警察", "note": "24小時"},
     "1330": {"label": "旅遊熱線", "note": "24小時・英日中／海外 +82-2-1330"},
     "1345": {"label": "居留諮詢", "note": "週一至五 9–22時"}
    },
    "call_note": "在韓國境內直撥即可，不必加區碼。1330全天以英語、日語、中文接聽，也能替你轉接119或1345。",
    "sms_head": "說不出口時，用文字",
    "sms_body": "119網站與App自2026年12月10日起接受英文、中文、日文報案，並自動翻成韓文。",
    "sms_link": "119報案頁面",
    "map_head": "找一間還開著的",
    "map_pharmacy": "藥局",
    "map_night": "深夜藥局",
    "map_er": "急診室",
    "map_egen": "E-gen・收治狀況",
    "map_note": "前三項會以你的位置開啟Naver地圖。E-gen是政府頁面，顯示各急診室現在能否收治病患。",
    "show_head": "用韓文給對方看",
    "show_sub": "點一句，再把手機轉向對方。",
    "group_pharmacy": "在藥局",
    "group_help": "緊急時",
    "lines": {
     "fever": "發燒",
     "stomach": "腹瀉・腹痛",
     "cold": "咳嗽・感冒",
     "rash": "皮疹・過敏",
     "injury": "外傷",
     "tooth": "牙痛",
     "ambulance": "叫救護車",
     "er": "急診室",
     "nokorean": "不會韓文",
     "theft": "報案失竊",
     "lost": "我迷路了",
     "chest": "胸痛"
    },
    "hotel_label": "住宿名稱（選填）",
    "hotel_ph": "飯店名稱或地址",
    "hotel_note": "只存在這支手機，下次打開時卡片已帶著它。",
    "card_title": "請看這個畫面",
    "card_sub": "給店員、醫護或警察看的韓文",
    "close": "關閉",
    "copy": "複製韓文",
    "share": "分享",
    "speak": "韓文發音",
    "speak_fail": "此瀏覽器無法播放語音",
    "copied": "已複製",
    "empty": "請先選一句",
    "note": "這不是醫療建議，用哪種藥由藥師或醫師決定。",
    "pharm_note": "藥局平日約9–19時營業，週日多數休息，24小時藥局很少。公共深夜藥局營業22時至翌日1時：首爾有39家，其中28家每天營業。",
    "conv_note": "向區公所登記的便利商店可賣政府指定的13項成藥：退燒止痛、感冒藥、消化劑、貼布等，每人每次1份，未滿12歲不販售。"
   },
   "how": [
    ["按下號碼", "四個號碼在韓國任何電話都可直撥；1330與1345從國外SIM卡可撥+82-2-。"],
    ["找還開著的", "Naver地圖會以你的位置開啟，找藥局、深夜藥局或急診室；急診收治狀況看E-gen。"],
    ["選一句話", "發燒、腹痛、咳嗽、皮疹、外傷、牙痛，以及救護車、急診室、失竊、迷路、胸痛。"],
    ["把手機給對方", "對方讀的是畫面上大大的韓文；想讓對方聽，就按發音播放。"]
   ],
   "faq": [
    ["打119會說英語嗎？",
     "119話務中心會把英語等主要語言的通話接給翻譯。自2026年12月10日起，網站與App也接受英文、中文、日文報案，自動翻成韓文後受理。"],
    ["凌晨1點哪裡買藥？",
     "公共深夜藥局（심야약국）營業到凌晨1時，首爾有39家。之後24小時藥局極少，實際做法是到登記的便利商店買指定的13項成藥。"],
    ["在藥局要身分證或保險嗎？",
     "不用。成藥不需要身分證、保險或韓國地址；只有處方藥需要處方箋，而處方箋由醫師開立。"],
    ["不會韓文也能看診嗎？",
     "大學醫院設有英語國際診療中心。其他醫院可出示本頁卡片，並打1330請翻譯協助。"]
   ],
   "related": ["diet-card", "korea-essentials-1330"],
   "sources": [
    ["韓國觀光公社 — 1330旅遊熱線", "https://english1.visitkorea.or.kr/enu/TRV/TV_ENG_3_1.jsp"],
    ["法務部 — 外國人綜合諮詢中心1345", "https://immigration.go.kr/immigration/1530/subview.do"],
    ["消防廳 — 119安全報案中心", "https://www.119.go.kr/Center119/"],
    ["保健福祉部 — 藥局外販售的安全常備藥品", "https://www.mohw.go.kr/menu.es?mid=a10702040200"],
    ["首爾市 — 公共深夜藥局39處・22時至翌日1時", "https://news.seoul.go.kr/welfare/archives/567003"],
    ["中央應急醫療中心 — E-gen急診室查詢", "https://www.e-gen.or.kr/egen/search_emergency_room.do"]
   ]
  }
 },
 "categories": {
  "food": {"name": "飲食與安全", "desc": "吃得安全，以及出事時該打給誰。"}
 }
},

# =====================================================================  ZH-CN
"zh-cn": {
 "tools": {
  "emergency": {
   "name": "紧急电话与药店",
   "oneline": "119、112、1330一键拨打与韩文卡",
   "title": "韩国紧急电话119、112、1330与药店韩文卡 | K-TripKit",
   "checked": "2026 年 12 月 12 日确认",
   "desc": "一键拨打119、112、1330、1345，找到现在营业的药店和急诊室，并把12句韩文放大给药师、医生或警察看。",
   "summary": [
    "119是救护车和火警，112是警察，两者24小时有人接，不用会韩语。",
    "1330是旅游热线，英日中24小时，也能转接119或1345。",
    "药店平日约19点关门，周日大多休息；深夜药店营业到凌晨1点。"
   ],
   "h1": "该打给谁、该给对方看什么",
   "lede": "四个号码、现在还开着的药店，以及说出哪里不舒服的韩文。",
   "ui": {
    "call_head": "立即拨打",
    "numbers": {
     "119": {"label": "救护车・火警", "note": "24小时・通话有翻译"},
     "112": {"label": "警察", "note": "24小时"},
     "1330": {"label": "旅游热线", "note": "24小时・英日中／海外 +82-2-1330"},
     "1345": {"label": "居留咨询", "note": "周一至五 9–22点"}
    },
    "call_note": "在韩国境内直拨即可，不用加区号。1330全天用英语、日语、中文接听，也能把你转到119或1345。",
    "sms_head": "说不出口时，用文字",
    "sms_body": "119网站和App自2026年12月10日起接受英文、中文、日文报案，并自动翻成韩文。",
    "sms_link": "119报案页面",
    "map_head": "找一家还开着的",
    "map_pharmacy": "药店",
    "map_night": "深夜药店",
    "map_er": "急诊室",
    "map_egen": "E-gen・收治情况",
    "map_note": "前三项会以你的位置打开Naver地图。E-gen是政府页面，显示各急诊室现在能否收治病人。",
    "show_head": "用韩文给对方看",
    "show_sub": "点一句，再把手机转向对方。",
    "group_pharmacy": "在药店",
    "group_help": "紧急时",
    "lines": {
     "fever": "发烧",
     "stomach": "腹泻・腹痛",
     "cold": "咳嗽・感冒",
     "rash": "皮疹・过敏",
     "injury": "外伤",
     "tooth": "牙痛",
     "ambulance": "叫救护车",
     "er": "急诊室",
     "nokorean": "不会韩语",
     "theft": "报案失窃",
     "lost": "我迷路了",
     "chest": "胸痛"
    },
    "hotel_label": "住宿名称（选填）",
    "hotel_ph": "酒店名称或地址",
    "hotel_note": "只存在这台手机上，下次打开时卡片已经带着它。",
    "card_title": "请看这个画面",
    "card_sub": "给店员、医护或警察看的韩文",
    "close": "关闭",
    "copy": "复制韩文",
    "share": "分享",
    "speak": "韩文发音",
    "speak_fail": "此浏览器无法播放语音",
    "copied": "已复制",
    "empty": "请先选一句",
    "note": "这不是医疗建议，用哪种药由药师或医生决定。",
    "pharm_note": "药店平日约9–19点营业，周日大多休息，24小时药店很少。公共深夜药店营业22点至次日1点：首尔有39家，其中28家每天营业。",
    "conv_note": "向区公所登记的便利店可卖政府指定的13项成药：退烧止痛、感冒药、消化剂、贴布等，每人每次1份，未满12岁不售卖。"
   },
   "how": [
    ["按下号码", "四个号码在韩国任何电话都能直拨；1330和1345从国外SIM卡可拨+82-2-。"],
    ["找还开着的", "Naver地图会以你的位置打开，找药店、深夜药店或急诊室；急诊收治情况看E-gen。"],
    ["选一句话", "发烧、腹痛、咳嗽、皮疹、外伤、牙痛，以及救护车、显示急诊室、失窃、迷路、胸痛。"],
    ["把手机给对方", "对方读的是画面上大大的韩文；想让对方听，就按发音播放。"]
   ],
   "faq": [
    ["打119会说英语吗？",
     "119话务中心会把英语等主要语言的通话接给翻译。自2026年12月10日起，网站和App也接受英文、中文、日文报案，自动翻成韩文后受理。"],
    ["凌晨1点去哪里买药？",
     "公共深夜药店（심야약국）营业到凌晨1点，首尔有39家。之后24小时药店极少，现实做法是去登记的便利店买指定13项成药。"],
    ["在药店要身份证或保险吗？",
     "不用。成药不需要身份证、保险或韩国地址；只有处方药需要处方笺，而处方笺由医生开。"],
    ["不会韩语也能看诊吗？",
     "大学医院设有英语国际诊疗中心。其他医院可出示本页卡片，并打1330请翻译协助。"]
   ],
   "related": ["diet-card", "korea-essentials-1330"],
   "sources": [
    ["韩国观光公社 — 1330旅游热线", "https://english1.visitkorea.or.kr/enu/TRV/TV_ENG_3_1.jsp"],
    ["法务部 — 外国人综合咨询中心1345", "https://immigration.go.kr/immigration/1530/subview.do"],
    ["消防厅 — 119安全报案中心", "https://www.119.go.kr/Center119/"],
    ["保健福祉部 — 药店外销售的安全常备药", "https://www.mohw.go.kr/menu.es?mid=a10702040200"],
    ["首尔市 — 公共深夜药店39处・22点至次日1点", "https://news.seoul.go.kr/welfare/archives/567003"],
    ["中央应急医疗中心 — E-gen急诊室查询", "https://www.e-gen.or.kr/egen/search_emergency_room.do"]
   ]
  }
 },
 "categories": {
  "food": {"name": "饮食与安全", "desc": "吃得安全，以及出事时该打给谁。"}
 }
},

# =====================================================================  KO
"ko": {
 "tools": {
  "emergency": {
   "name": "긴급 연락·약국",
   "oneline": "119·112·1330과 한글 증상 카드",
   "title": "한국 긴급 전화 119·112·1330과 약국 카드 | K-TripKit",
   "checked": "2026년 12월 12일 확인",
   "desc": "119·112·1330·1345에 한 번에 걸고, 지금 문 연 약국과 응급실을 찾고, 약사·의사·경찰에게 보여 줄 한국어 문장 12개를 바로 띄웁니다.",
   "summary": [
    "119는 구급·화재, 112는 경찰이며 둘 다 24시간입니다.",
    "1330은 관광 통역 안내로 영어·일본어·중국어는 24시간이고 119·1345로 연결해 줍니다.",
    "약국은 평일 19시 무렵 닫고 일요일은 대부분 쉽니다. 공공심야약국은 22시부터 새벽 1시까지입니다."
   ],
   "h1": "누구에게 걸고, 무엇을 보여 줄까",
   "lede": "번호 네 개, 지금 문 연 약국, 아픈 곳을 말하는 한국어.",
   "ui": {
    "call_head": "바로 걸기",
    "numbers": {
     "119": {"label": "구급·화재", "note": "24시간·통역 연결"},
     "112": {"label": "경찰", "note": "24시간"},
     "1330": {"label": "관광 통역", "note": "24시간·영일중 / 해외 +82-2-1330"},
     "1345": {"label": "체류·출입국", "note": "평일 9~22시"}
    },
    "call_note": "한국 안에서는 국번 없이 바로 걸립니다. 1330은 밤낮없이 영어·일본어·중국어로 받고 119나 1345로 연결해 줍니다.",
    "sms_head": "말이 안 나올 때는 글로",
    "sms_body": "119 홈페이지와 앱은 2026년 12월 10일부터 영어·중국어·일본어 신고를 받아 한국어로 번역해 접수합니다.",
    "sms_link": "119 신고 페이지",
    "map_head": "지금 문 연 곳 찾기",
    "map_pharmacy": "약국",
    "map_night": "심야약국",
    "map_er": "응급실",
    "map_egen": "E-gen·응급실 수용",
    "map_note": "앞의 세 개는 현재 위치로 네이버 지도가 열립니다. E-gen은 지금 어느 응급실이 받는지 보여 주는 정부 페이지입니다.",
    "show_head": "한국어로 보여 주기",
    "show_sub": "문장을 고르고 화면을 상대에게 돌려 주세요.",
    "group_pharmacy": "약국에서",
    "group_help": "긴급할 때",
    "lines": {
     "fever": "열",
     "stomach": "설사·복통",
     "cold": "기침·감기",
     "rash": "두드러기·알레르기",
     "injury": "넘어짐·찰과상",
     "tooth": "치통",
     "ambulance": "구급차",
     "er": "응급실",
     "nokorean": "한국어를 못함",
     "theft": "도난 신고",
     "lost": "길을 잃음",
     "chest": "가슴 통증"
    },
    "hotel_label": "묵는 곳 (선택)",
    "hotel_ph": "호텔 이름이나 주소",
    "hotel_note": "이 휴대폰에만 저장되어, 다음 카드에도 그대로 들어갑니다.",
    "card_title": "이 화면을 보여 주세요",
    "card_sub": "약사·의사·경찰에게 보여 주는 한국어",
    "close": "닫기",
    "copy": "한국어 복사",
    "share": "공유",
    "speak": "한국어로 듣기",
    "speak_fail": "이 브라우저에서는 음성을 재생할 수 없습니다",
    "copied": "복사했습니다",
    "empty": "문장을 먼저 골라 주세요",
    "note": "의학적 조언이 아닙니다. 어떤 약을 먹을지는 약사·의사가 정합니다.",
    "pharm_note": "약국은 평일 9~19시 무렵이고 일요일은 대부분 쉽니다. 24시간 약국은 드물고, 공공심야약국이 22시~새벽 1시까지 엽니다(서울 39곳, 그중 28곳은 연중무휴).",
    "conv_note": "보건소에 등록된 편의점에서는 정부가 정한 13품목(해열진통제·감기약·소화제·파스)을 1인 1포장까지만 팝니다. 12세 미만에게는 팔지 않습니다."
   },
   "how": [
    ["번호를 누른다", "네 번호 모두 국번 없이 걸립니다. 1330·1345는 해외 유심에서 +82-2-로도 됩니다."],
    ["문 연 곳을 찾는다", "네이버 지도가 현재 위치로 열립니다. 응급실 수용 여부는 E-gen에서 확인합니다."],
    ["문장을 고른다", "열·복통·기침·두드러기·넘어짐·치통, 그리고 구급차·응급실·도난·길 잃음·가슴 통증."],
    ["화면을 건넨다", "큰 한국어 문장을 약사·의사·경찰이 읽습니다. 소리로 들려주려면 듣기를 누릅니다."]
   ],
   "faq": [
    ["119에 영어로 말할 수 있나요?",
     "119 상황실은 영어 등 주요 언어를 통역에 연결해 받습니다. 2026년 12월 10일부터는 홈페이지와 앱에서 영어·중국어·일본어로 쓴 신고도 받아 한국어로 번역해 접수합니다."],
    ["새벽 1시에 약은 어디서 사나요?",
     "공공심야약국(심야약국)이 22시부터 새벽 1시까지 엽니다(서울 39곳). 그 뒤에는 24시간 약국이 거의 없어, 등록된 편의점에서 지정 13품목을 사는 것이 현실적입니다."],
    ["약국에서 신분증이나 보험이 필요한가요?",
     "필요 없습니다. 일반의약품에는 신분증·보험·한국 주소가 필요 없고, 처방전은 처방약에만 필요하며 그건 의사가 발급합니다."],
    ["한국어를 못해도 진료를 받을 수 있나요?",
     "대학병원에는 영어 진료가 가능한 국제진료센터가 있습니다. 그 밖의 병원에서는 이 페이지의 카드를 보여 주고 1330에 통역을 요청하면 됩니다."]
   ],
   "related": ["diet-card", "korea-essentials-1330"],
   "sources": [
    ["한국관광공사 — 1330 관광 통역 안내", "https://english1.visitkorea.or.kr/enu/TRV/TV_ENG_3_1.jsp"],
    ["법무부 — 외국인종합안내센터 1345", "https://immigration.go.kr/immigration/1530/subview.do"],
    ["소방청 — 119안전신고센터", "https://www.119.go.kr/Center119/"],
    ["보건복지부 — 약국 외 판매 안전상비의약품", "https://www.mohw.go.kr/menu.es?mid=a10702040200"],
    ["서울시 — 공공심야약국 39곳·22시~새벽 1시", "https://news.seoul.go.kr/welfare/archives/567003"],
    ["중앙응급의료센터 — E-gen 응급실 찾기", "https://www.e-gen.or.kr/egen/search_emergency_room.do"]
   ]
  }
 },
 "categories": {
  "food": {"name": "먹거리·안전", "desc": "안전하게 먹기, 그리고 문제가 생겼을 때 어디에 거는지."}
 }
},
}
