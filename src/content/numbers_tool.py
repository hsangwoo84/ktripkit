# -*- coding: utf-8 -*-
"""Copy for the `korean-numbers` tool (added 2026-12-14).

A visitor hears "이만 오천 원" at a counter and has to turn a sound into a
number. The widget converts in the browser; this file holds the words around
it. The Korean readings and the prices in the table come from src/data.py
(NUMBER_PRICES), the same amounts the transit, airport, taxi and tax-refund
tools quote, so nothing here can drift from those tables.

Reading rules used by the converter and by the table labels:
* Sino-Korean numerals (일, 이, 삼 …) for money, phone numbers, dates, minutes.
* Four-digit grouping: 만 = 10,000, 억 = 10^8; so 100,000 is 십만 and
  1,000,000 is 백만, never "one hundred thousand".
* 일 is dropped before a leading unit: 1,000 is 천, 15,000 is 만 오천.
* Native numerals (하나, 둘, 셋, 넷 → 한, 두, 세, 네) only before a counter,
  such as 개, 명, 시, and they stop being natural above 99 — the National
  Institute of Korean Language answers say the same.
"""
from __future__ import annotations

NUM = {
# =====================================================================  EN
"en": {
 "tools": {
  "korean-numbers": {
   "name": "Korean numbers & money",
   "oneline": "Read any price in Korean",
   "title": "Korean numbers and prices, read aloud (2026) | K-TripKit",
   "checked": "Checked 14 December 2026",
   "desc": "Type any amount and see how the counter says it in Korean — 25,000 is 이만 오천 원 — with the unit words decoded, a card to hold up and Korean audio.",
   "summary": [
    "Koreans read prices in Sino-Korean numerals — 일, 이, 삼 — and never 하나, 둘.",
    "십 10, 백 100, 천 1,000, 만 10,000: 25,000 is 이만 오천, not 이십오천.",
    "Big prices count in 만: 100,000 is 십만 and 1,000,000 is 백만."
   ],
   "h1": "Every price, the way the counter says it",
   "lede": "Type what the receipt or the meter shows, and get the Korean, the pieces it is built from, and a card to hold up.",
   "ui": {
    "amount": "Amount in won",
    "amount_hint": "Digits only, up to 999,999,999",
    "said": "How it is said",
    "parts": "In pieces",
    "empty": "Type an amount first",
    "speak": "Play in Korean",
    "speak_fail": "This browser cannot play Korean audio",
    "show": "Show the card",
    "copy": "Copy Korean",
    "copied": "Copied",
    "card_title": "Is this the price?",
    "card_foot": "Hold it up, or tap play and let them hear it.",
    "close": "Close"
   },
   "how": [
    ["Type the amount", "What the receipt, the meter or the menu says: 4800 or 25,000. Punctuation does not matter."],
    ["Read the pieces", "Each chip is one unit word. 이만 is 20,000 and 오천 is 5,000, so the sound maps onto the price."],
    ["Say it or show it", "Play the Korean, or turn the phone around: the card asks whether that is the price."]
   ],
   "faq": [
    ["Why is 25,000 이만 오천 and not 이십오천?",
     "Korean groups digits by four, so 만 is 10,000. A price is read as so many 만 plus what is left: 이(2)만 오천(5,000). 이십오천 is understood, but the counter says 이만 오천."],
    ["Sino-Korean or native numbers — which do shops use?",
     "Money, prices, phone numbers, dates and minutes use the Sino-Korean set: 일, 이, 삼. Native numbers (하나, 둘) come before a counter only — 한 개, 두 명, 세 시 — and stop being natural above 99."],
    ["The driver said 십오천 — is that 15,000?",
     "Yes. Some people read 15,000 as 십오천 (ten thousand, five thousand) instead of 만 오천. Both are 15,000 won, so listen for 만 as the marker for 10,000."],
    ["Does it work without a signal?",
     "Everything is in the page: the conversion runs in your browser and the audio uses the Korean voice already on your phone. Opened once, it keeps working in a subway tunnel."]
   ],
   "related": ["taxi-card", "live-korea"],
   "sources": [
    ["National Institute of Korean Language — numerals and how they combine", "https://korean.go.kr/nkview/nknews/200408/73_5.html"],
    ["Standard Korean Language Dictionary — 수사 entries", "https://kdict.korean.go.kr/standard/main/main.do"],
    ["Bank of Korea — banknotes and coins in use", "https://www.bok.or.kr/portal/main/contents.do?menuNo=200738"]
   ],
   "tables": {
    "units_head": "The five words behind every price",
    "units_cols": ["Korean", "Worth", "Sounds like"],
    "prices_head": "Prices you will hear this week",
    "prices_cols": ["What", "Korean", "Amount"],
    "count_head": "Counting things uses a different set",
    "count_body": "Before a counter the native numerals come back: 한 개 (one item), 두 명 (two people), 세 시 (three o'clock). From five up the plain form works — 다섯, 열, 스무.",
    "labels": {
     "subway": "One subway ride",
     "tmoney": "T-money card, empty",
     "arex": "AREX train, T1 → Seoul",
     "taxi": "Seoul taxi, flag fall",
     "climate1": "Climate Card, 1 day",
     "refund_min": "Tax refund minimum per receipt",
     "bus": "Airport limousine bus",
     "climate7": "Climate Card, 7 days"
    }
   }
  }
 },
 "categories": {"money": {"name": "Money & Shopping", "desc": "Refunds, prices, and the words for both."}}
},

# =====================================================================  JA
"ja": {
 "tools": {
  "korean-numbers": {
   "name": "韓国語の数字とお金",
   "oneline": "値段を韓国語で読む",
   "title": "韓国の数字と価格を韓国語で読む（2026） | K-TripKit",
   "checked": "2026年12月14日 確認",
   "desc": "金額を入れると、レジで言われる韓国語が出ます。25,000は이만 오천 원。単位の意味、見せるカード、韓国語の音声つき。",
   "summary": [
    "韓国語の値段は漢数詞（일・이・삼）。하나・둘は使いません。",
    "십10・백100・천1,000・만10,000。25,000は이만 오천で、이십오천とは言いません。",
    "大きな金額は만で数えます。100,000は십만、1,000,000は백만。"
   ],
   "h1": "どの値段も、レジの言い方で",
   "lede": "レシートやメーターの数字を入れると、韓国語とその組み立て、相手に見せるカードが出ます。",
   "ui": {
    "amount": "金額（ウォン）",
    "amount_hint": "数字のみ・999,999,999まで",
    "said": "レジでの言い方",
    "parts": "単位ごとの内訳",
    "empty": "先に金額を入れてください",
    "speak": "韓国語で再生",
    "speak_fail": "このブラウザは韓国語の音声を再生できません",
    "show": "カードを見せる",
    "copy": "韓国語をコピー",
    "copied": "コピーしました",
    "card_title": "この金額で合っていますか",
    "card_foot": "画面を向けるか、再生して聞かせてください。",
    "close": "閉じる"
   },
   "how": [
    ["金額を入れる", "レシート・メーター・メニューの数字をそのまま。4800でも25,000でも、記号は要りません。"],
    ["内訳を読む", "チップは単位ごと。이만は20,000、오천は5,000。音と金額がつながります。"],
    ["言うか、見せる", "韓国語を再生するか、画面を相手に向けます。カードは金額が合っているかを尋ねます。"]
   ],
   "faq": [
    ["25,000が이만 오천なのはなぜですか。",
     "韓国語は4桁で区切るので、만は10,000です。値段は「万の数＋残り」で読み、25,000は이(2)만 오천(5,000)。이십오천でも通じますが、レジでは이만 오천と言います。"],
    ["漢数詞と固有数詞、店で使うのはどちらですか。",
     "お金・価格・電話番号・日付・分は漢数詞（일・이・삼）です。固有数詞（하나・둘）は助数詞の前だけで、한 개・두 명・세 시のように使い、99を超えると自然ではありません。"],
    ["십오천と言われたら15,000ですか。",
     "はい。15,000を만 오천ではなく십오천（10千＋5千）と言う人がいます。どちらも15,000ウォンです。만の音を10,000の印として聞いてください。"],
    ["電波がなくても使えますか。",
     "変換はブラウザの中で、音声は端末の音声で動きます。一度開けば地下鉄の中でも使えます。"]
   ],
   "related": ["taxi-card", "live-korea"],
   "sources": [
    ["国立国語院 — 数詞とその組み合わせ", "https://korean.go.kr/nkview/nknews/200408/73_5.html"],
    ["標準国語大辞典 — 수사（数詞）の項目", "https://kdict.korean.go.kr/standard/main/main.do"],
    ["韓国銀行 — 現在発行されている紙幣と硬貨", "https://www.bok.or.kr/portal/main/contents.do?menuNo=200738"]
   ],
   "tables": {
    "units_head": "値段を支える5つの単位",
    "units_cols": ["韓国語", "値", "読み"],
    "prices_head": "今週よく聞く値段",
    "prices_cols": ["内容", "韓国語", "金額"],
    "count_head": "物を数えるときは別の数え方",
    "count_body": "助数詞の前は固有数詞に戻ります。한 개（1個）、두 명（2人）、세 시（3時）。5以上は다섯・열・스무のようにそのままの形です。",
    "labels": {
     "subway": "地下鉄1回",
     "tmoney": "T-moneyカード（残高なし）",
     "arex": "空港鉄道 T1→ソウル駅",
     "taxi": "ソウルのタクシー初乗り",
     "climate1": "気候同行カード1日",
     "refund_min": "免税還付の最低額（1レシート）",
     "bus": "空港リムジンバス",
     "climate7": "気候同行カード7日"
    }
   }
  }
 },
 "categories": {"money": {"name": "お金・買い物", "desc": "還付、値段、その両方の言い方。"}}
},

# =====================================================================  ZH-TW
"zh-tw": {
 "tools": {
  "korean-numbers": {
   "name": "韓文數字與價格",
   "oneline": "把價格讀成韓文",
   "title": "韓國數字與價格：用韓文讀出金額（2026） | K-TripKit",
   "checked": "2026年12月14日 確認",
   "desc": "輸入金額，就看到櫃檯會怎麼說：25,000 是 이만 오천 원。含單位拆解、可出示的卡片與韓文語音。",
   "summary": [
    "韓文的價格用漢字音數字：일、이、삼，不用 하나、둘。",
    "십 10、백 100、천 1,000、만 10,000。25,000 是 이만 오천，不是 이십오천。",
    "大金額以 만 為單位：100,000 是 십만，1,000,000 是 백만。"
   ],
   "h1": "每個價格，櫃檯怎麼說",
   "lede": "把收據或計程車錶上的數字打進去，得到韓文、組成方式，以及一張可以舉起來的卡片。",
   "ui": {
    "amount": "金額（韓元）",
    "amount_hint": "只填數字，最多 999,999,999",
    "said": "櫃檯的說法",
    "parts": "單位拆解",
    "empty": "請先輸入金額",
    "speak": "用韓文播放",
    "speak_fail": "此瀏覽器無法播放韓文語音",
    "show": "出示卡片",
    "copy": "複製韓文",
    "copied": "已複製",
    "card_title": "是這個金額嗎",
    "card_foot": "把手機舉起來，或按播放讓他聽。",
    "close": "關閉"
   },
   "how": [
    ["輸入金額", "照收據、計程車錶或菜單上的數字填：4800 或 25,000，標點不影響。"],
    ["讀拆解", "每個標籤是一個單位：이만 是 20,000、오천 是 5,000，聲音就和金額對上了。"],
    ["說出來或出示", "播放韓文，或把手機轉向對方：卡片會問這個金額是否正確。"]
   ],
   "faq": [
    ["為什麼 25,000 是 이만 오천，不是 이십오천？",
     "韓文以四位為一組，만 是 10,000。價格讀成「幾個萬＋剩下的」：이(2)만 오천(5,000)。이십오천 聽得懂，但櫃檯會說 이만 오천。"],
    ["漢字音數字和固有數字，店裡用哪一種？",
     "金錢、價格、電話、日期、分鐘用漢字音：일、이、삼。固有數字（하나、둘）只用在量詞前——한 개、두 명、세 시——超過 99 就不自然。"],
    ["司機說 십오천，就是 15,000 嗎？",
     "是。有人把 15,000 說成 십오천（十千＋五千），而不是 만 오천。兩者都是 15,000 韓元，聽到 만 就代表 10,000。"],
    ["沒有網路也能用嗎？",
     "全在頁面裡：換算在瀏覽器執行，語音用你手機原有的韓文聲音。開過一次，在地鐵裡也能用。"]
   ],
   "related": ["taxi-card", "live-korea"],
   "sources": [
    ["國立國語院 — 數詞與組合方式", "https://korean.go.kr/nkview/nknews/200408/73_5.html"],
    ["標準國語大辭典 — 수사（數詞）條目", "https://kdict.korean.go.kr/standard/main/main.do"],
    ["韓國銀行 — 現行紙鈔與硬幣", "https://www.bok.or.kr/portal/main/contents.do?menuNo=200738"]
   ],
   "tables": {
    "units_head": "撐起每個價格的五個字",
    "units_cols": ["韓文", "數值", "讀音"],
    "prices_head": "這週常聽到的價格",
    "prices_cols": ["項目", "韓文", "金額"],
    "count_head": "數東西要用另一組數字",
    "count_body": "量詞前換回固有數字：한 개（一個）、두 명（兩人）、세 시（三點）。五以上用原形——다섯、열、스무。",
    "labels": {
     "subway": "地鐵單程",
     "tmoney": "T-money 空卡",
     "arex": "機場鐵路 T1→首爾站",
     "taxi": "首爾計程車起跳價",
     "climate1": "氣候同行卡 1 日",
     "refund_min": "每張收據退稅門檻",
     "bus": "機場利木津巴士",
     "climate7": "氣候同行卡 7 日"
    }
   }
  }
 },
 "categories": {"money": {"name": "金錢與購物", "desc": "退稅、價格，以及兩者的說法。"}}
},

# =====================================================================  ZH-CN
"zh-cn": {
 "tools": {
  "korean-numbers": {
   "name": "韩语数字与价格",
   "oneline": "把价格读成韩文",
   "title": "韩国数字与价格：用韩文读出金额（2026） | K-TripKit",
   "checked": "2026年12月14日 确认",
   "desc": "输入金额，就看到柜台会怎么说：25,000 是 이만 오천 원。含单位拆解、可出示的卡片和韩文语音。",
   "summary": [
    "韩文的价格用汉字音数字：일、이、삼，不用 하나、둘。",
    "십 10、백 100、천 1,000、만 10,000。25,000 是 이만 오천，不是 이십오천。",
    "大金额以 만 为单位：100,000 是 십만，1,000,000 是 백만。"
   ],
   "h1": "每个价格，柜台怎么说",
   "lede": "把收据或出租车计价器上的数字输进去，得到韩文、组成方式，以及一张可以举起来的卡片。",
   "ui": {
    "amount": "金额（韩元）",
    "amount_hint": "只填数字，最多 999,999,999",
    "said": "柜台的读法",
    "parts": "单位拆解",
    "empty": "请先输入金额",
    "speak": "用韩文播放",
    "speak_fail": "此浏览器无法播放韩文语音",
    "show": "出示卡片",
    "copy": "复制韩文",
    "copied": "已复制",
    "card_title": "是这个金额吗",
    "card_foot": "把手机举起来，或按播放让他听。",
    "close": "关闭"
   },
   "how": [
    ["输入金额", "照收据、计价器或菜单上的数字填：4800 或 25,000，标点不影响。"],
    ["读拆解", "每个标签是一个单位：이만 是 20,000、오천 是 5,000，声音就和金额对上了。"],
    ["说出来或出示", "播放韩文，或把手机转向对方：卡片会问这个金额是否正确。"]
   ],
   "faq": [
    ["为什么 25,000 是 이만 오천，不是 이십오천？",
     "韩文以四位为一组，만 是 10,000。价格读成「几个万＋剩下的」：이(2)만 오천(5,000)。이십오천 能听懂，但柜台会说 이만 오천。"],
    ["汉字音数字和固有数字，店里用哪一种？",
     "金钱、价格、电话、日期、分钟用汉字音：일、이、삼。固有数字（하나、둘）只用在量词前——한 개、두 명、세 시——超过 99 就不自然。"],
    ["司机说 십오천，就是 15,000 吗？",
     "是。有人把 15,000 说成 십오천（十千＋五千），而不是 만 오천。两者都是 15,000 韩元，听到 만 就代表 10,000。"],
    ["没有网络也能用吗？",
     "全在页面里：换算在浏览器执行，语音用你手机原有的韩文声音。打开过一次，在地铁里也能用。"]
   ],
   "related": ["taxi-card", "live-korea"],
   "sources": [
    ["国立国语院 — 数词与组合方式", "https://korean.go.kr/nkview/nknews/200408/73_5.html"],
    ["标准国语大辞典 — 수사（数词）条目", "https://kdict.korean.go.kr/standard/main/main.do"],
    ["韩国银行 — 现行纸币与硬币", "https://www.bok.or.kr/portal/main/contents.do?menuNo=200738"]
   ],
   "tables": {
    "units_head": "撑起每个价格的五个字",
    "units_cols": ["韩文", "数值", "读音"],
    "prices_head": "这周常听到的价格",
    "prices_cols": ["项目", "韩文", "金额"],
    "count_head": "数东西要用另一组数字",
    "count_body": "量词前换回固有数字：한 개（一个）、두 명（两人）、세 시（三点）。五以上用原形——다섯、열、스무。",
    "labels": {
     "subway": "地铁单程",
     "tmoney": "T-money 空卡",
     "arex": "机场铁路 T1→首尔站",
     "taxi": "首尔出租车起步价",
     "climate1": "气候同行卡 1 日",
     "refund_min": "每张收据退税门槛",
     "bus": "机场利木津巴士",
     "climate7": "气候同行卡 7 日"
    }
   }
  }
 },
 "categories": {"money": {"name": "金钱与购物", "desc": "退税、价格，以及两者的说法。"}}
},

# =====================================================================  KO
"ko": {
 "tools": {
  "korean-numbers": {
   "name": "한국어 숫자·금액",
   "oneline": "금액을 한국어로 읽기",
   "title": "한국어 숫자와 금액 읽기 (2026) | K-TripKit",
   "checked": "2026년 12월 14일 확인",
   "desc": "금액을 넣으면 계산대에서 말하는 한국어가 나옵니다. 25,000은 '이만 오천 원'. 단위 풀이, 보여 주는 카드, 한국어 음성까지.",
   "summary": [
    "금액은 한자어 수사(일·이·삼)로 읽고, 하나·둘은 쓰지 않습니다.",
    "십 10, 백 100, 천 1,000, 만 10,000. 25,000은 '이만 오천'이지 '이십오천'이 아닙니다.",
    "큰 금액은 만 단위로 셉니다. 100,000은 십만, 1,000,000은 백만."
   ],
   "h1": "모든 금액을 계산대 말투로",
   "lede": "영수증이나 미터기의 숫자를 넣으면 한국어, 그 구성, 그리고 보여 줄 카드가 나옵니다.",
   "ui": {
    "amount": "금액(원)",
    "amount_hint": "숫자만, 999,999,999까지",
    "said": "계산대에서 하는 말",
    "parts": "단위별 풀이",
    "empty": "금액을 먼저 넣어 주세요",
    "speak": "한국어로 재생",
    "speak_fail": "이 브라우저에서는 한국어 음성을 재생할 수 없습니다",
    "show": "카드 보여 주기",
    "copy": "한국어 복사",
    "copied": "복사했습니다",
    "card_title": "이 금액이 맞나요",
    "card_foot": "화면을 보여 주거나 재생해서 들려주세요.",
    "close": "닫기"
   },
   "how": [
    ["금액 넣기", "영수증·미터기·메뉴의 숫자를 그대로. 4800도 25,000도 되고, 쉼표는 상관없습니다."],
    ["단위 읽기", "표시 하나가 단위 하나입니다. 이만은 20,000, 오천은 5,000. 소리와 금액이 연결됩니다."],
    ["말하거나 보여 주기", "한국어를 재생하거나 화면을 돌려 줍니다. 카드가 금액이 맞는지 묻습니다."]
   ],
   "faq": [
    ["25,000이 왜 '이만 오천'인가요?",
     "한국어는 네 자리씩 묶어 만을 10,000으로 씁니다. 금액은 '몇 만 + 나머지'로 읽어 25,000은 이(2)만 오천(5,000)입니다. '이십오천'도 알아듣지만 계산대에서는 '이만 오천'이라고 합니다."],
    ["한자어 수사와 고유어 수사, 가게에서는 무엇을 쓰나요?",
     "돈·가격·전화번호·날짜·분은 한자어(일·이·삼)입니다. 고유어(하나·둘)는 단위 앞에서만 — 한 개, 두 명, 세 시 — 쓰고 99를 넘으면 자연스럽지 않습니다."],
    ["기사님이 '십오천'이라고 하면 15,000인가요?",
     "네. 15,000을 '만 오천' 대신 '십오천'(만 + 오천)으로 말하는 사람이 있습니다. 둘 다 15,000원이고, '만' 소리를 10,000의 표시로 들으면 됩니다."],
    ["신호가 없어도 되나요?",
     "모두 페이지 안에 있습니다. 계산은 브라우저에서, 음성은 휴대폰의 한국어 음성으로 재생합니다. 한 번 열면 지하철에서도 됩니다."]
   ],
   "related": ["taxi-card", "live-korea"],
   "sources": [
    ["국립국어원 — 수사와 그 결합", "https://korean.go.kr/nkview/nknews/200408/73_5.html"],
    ["표준국어대사전 — 수사 항목", "https://kdict.korean.go.kr/standard/main/main.do"],
    ["한국은행 — 현용 은행권과 주화", "https://www.bok.or.kr/portal/main/contents.do?menuNo=200738"]
   ],
   "tables": {
    "units_head": "모든 금액을 만드는 다섯 글자",
    "units_cols": ["한국어", "값", "읽는 소리"],
    "prices_head": "이번 주에 자주 듣는 금액",
    "prices_cols": ["무엇", "한국어", "금액"],
    "count_head": "물건을 셀 때는 다른 숫자",
    "count_body": "단위 앞에서는 고유어로 돌아갑니다. 한 개, 두 명, 세 시. 다섯부터는 다섯·열·스무처럼 그대로 씁니다.",
    "labels": {
     "subway": "지하철 한 번",
     "tmoney": "T-money 카드(빈 카드)",
     "arex": "공항철도 T1→서울역",
     "taxi": "서울 택시 기본요금",
     "climate1": "기후동행카드 1일",
     "refund_min": "영수증 1장당 환급 최소금액",
     "bus": "공항 리무진 버스",
     "climate7": "기후동행카드 7일"
    }
   }
  }
 },
 "categories": {"money": {"name": "돈·쇼핑", "desc": "환급, 금액, 그리고 둘을 말하는 법."}}
},
}
