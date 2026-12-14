# -*- coding: utf-8 -*-
"""Short-form copy: one line per card, a short hero, short section heads.

The user asked for less to read and more to recognise: every oneline below is
a noun phrase that fits two lines on a 390 px screen. Merged after newtools.py.
"""
from __future__ import annotations

TRIM = {
"en": {
 "home": {
  "h1_local": "Korea without guesswork.",
  "lede": "10 tools · 6 guides · 5 languages.",
  "tools_sub": "Money, transit, daily, K-POP, food — one tap each.",
  "guides_sub": "Rules, numbers, sources. Read on the plane.",
  "quick_sub": "Airport, venue, taxi, counter — one tap.",
  "why_body": "Old blog numbers are wrong. Every page shows its check date and source."
 },
 "tools": {
  "tax-refund": {"oneline": "Refund table + instant limits"},
  "transit-card": {"oneline": "Climate Card vs T-money"},
  "airport-transfer": {"oneline": "Incheon or Gimpo → Seoul"},
  "taxi-card": {"oneline": "Korean driver card + fare"},
  "live-korea": {"oneline": "Rates, prices, weather, PM2.5"},
  "ticketing-clock": {"oneline": "KST drop → your timezone"},
  "concert-venues": {"oneline": "5 venues + last trains"},
  "diet-card": {"oneline": "Allergy card in Korean"}
 },
 "guides": {
  "olive-young-tax-refund": {"oneline": "Refund at Olive Young"},
  "money-payments-korea": {"oneline": "Cards, cash, tipping"},
  "climate-card-vs-tmoney": {"oneline": "Which pass wins in 2026"},
  "google-maps-korea": {"oneline": "Why Google Maps fails"},
  "seoul-kpop-concert-survival": {"oneline": "Concert night, step by step"},
  "korea-essentials-1330": {"oneline": "1330, 112, 119 numbers"}
 },
 "categories": {
  "money": {"desc": "Refunds and prices, before the counter."},
  "transit": {"desc": "Airport, transit cards, taxis."},
  "daily": {"desc": "Rates, weather, taxi Korean."},
  "kpop": {"desc": "Tickets, venues, last train."},
  "food": {"desc": "Eating safely, emergencies."}
 }
},
"ja": {
 "home": {
  "h1_local": "迷わない韓国旅行。",
  "lede": "ツール10個・ガイド6本・5言語。",
  "tools_sub": "お金・交通・毎日・K-POP・食事。ワンタップずつ。",
  "guides_sub": "ルールと数字と出典。機内で読めます。",
  "quick_sub": "空港・会場・タクシー・レジ。ワンタップ。",
  "why_body": "古いブログの数字はもう違います。各ページに確認日と出典を。"
 },
 "tools": {
  "tax-refund": {"oneline": "還付表と即時還付の上限"},
  "transit-card": {"oneline": "気候同行カード vs T-money"},
  "airport-transfer": {"oneline": "仁川・金浦 → ソウル"},
  "taxi-card": {"oneline": "韓国語カード＋運賃目安"},
  "live-korea": {"oneline": "為替・物価・天気・PM2.5"},
  "ticketing-clock": {"oneline": "KST販売 → 現地時刻"},
  "concert-venues": {"oneline": "会場5つと終電"},
  "diet-card": {"oneline": "韓国語のアレルギーカード"}
 },
 "guides": {
  "olive-young-tax-refund": {"oneline": "Olive Youngで還付"},
  "money-payments-korea": {"oneline": "カード・現金・チップ"},
  "climate-card-vs-tmoney": {"oneline": "2026年はどちらが得"},
  "google-maps-korea": {"oneline": "Googleマップが使えない理由"},
  "seoul-kpop-concert-survival": {"oneline": "公演の夜、順番に"},
  "korea-essentials-1330": {"oneline": "1330・112・119"}
 },
 "categories": {
  "money": {"desc": "還付と価格、レジの前に。"},
  "transit": {"desc": "空港・交通カード・タクシー。"},
  "daily": {"desc": "為替・天気・タクシーの韓国語。"},
  "kpop": {"desc": "チケット・会場・終電。"},
  "food": {"desc": "安全な食事と、もしもの連絡先。"}
 }
},
"zh-tw": {
 "home": {
  "h1_local": "韓國，不用猜。",
  "lede": "10 個工具 · 6 篇指南 · 5 種語言。",
  "tools_sub": "金錢、交通、日常、K-POP、飲食，一鍵直達。",
  "guides_sub": "規則、數字、出處。飛機上讀完。",
  "quick_sub": "機場、場館、計程車、櫃檯，一鍵直達。",
  "why_body": "舊部落格的數字已經不對。每頁都標確認日與出處。"
 },
 "tools": {
  "tax-refund": {"oneline": "退稅表與即時退稅上限"},
  "transit-card": {"oneline": "氣候同行卡 vs T-money"},
  "airport-transfer": {"oneline": "仁川、金浦 → 首爾"},
  "taxi-card": {"oneline": "韓文卡＋車資估算"},
  "live-korea": {"oneline": "匯率、物價、天氣、PM2.5"},
  "ticketing-clock": {"oneline": "KST 開賣 → 你的時區"},
  "concert-venues": {"oneline": "5 個場館與末班車"},
  "diet-card": {"oneline": "韓文過敏卡"}
 },
 "guides": {
  "olive-young-tax-refund": {"oneline": "Olive Young 退稅"},
  "money-payments-korea": {"oneline": "刷卡、現金、小費"},
  "climate-card-vs-tmoney": {"oneline": "2026 哪張划算"},
  "google-maps-korea": {"oneline": "Google 地圖失靈原因"},
  "seoul-kpop-concert-survival": {"oneline": "演唱會夜流程"},
  "korea-essentials-1330": {"oneline": "1330、112、119"}
 },
 "categories": {
  "money": {"desc": "退稅與價格，結帳前先看。"},
  "transit": {"desc": "機場、交通卡、計程車。"},
  "daily": {"desc": "匯率、天氣、計程車韓文。"},
  "kpop": {"desc": "售票、場館、末班車。"},
  "food": {"desc": "吃得安全，還有緊急聯絡。"}
 }
},
"zh-cn": {
 "home": {
  "h1_local": "韩国，不用猜。",
  "lede": "10 个工具 · 6 篇指南 · 5 种语言。",
  "tools_sub": "金钱、交通、日常、K-POP、饮食，一键直达。",
  "guides_sub": "规则、数字、出处。飞机上读完。",
  "quick_sub": "机场、场馆、出租车、柜台，一键直达。",
  "why_body": "旧博客的数字已经不对。每页都标确认日和出处。"
 },
 "tools": {
  "tax-refund": {"oneline": "退税表与即时退税上限"},
  "transit-card": {"oneline": "气候同行卡 vs T-money"},
  "airport-transfer": {"oneline": "仁川、金浦 → 首尔"},
  "taxi-card": {"oneline": "韩文卡＋车费估算"},
  "live-korea": {"oneline": "汇率、物价、天气、PM2.5"},
  "ticketing-clock": {"oneline": "KST 开卖 → 你的时区"},
  "concert-venues": {"oneline": "5 个场馆与末班车"},
  "diet-card": {"oneline": "韩语过敏卡"}
 },
 "guides": {
  "olive-young-tax-refund": {"oneline": "Olive Young 退税"},
  "money-payments-korea": {"oneline": "刷卡、现金、小费"},
  "climate-card-vs-tmoney": {"oneline": "2026 哪张划算"},
  "google-maps-korea": {"oneline": "Google 地图失灵原因"},
  "seoul-kpop-concert-survival": {"oneline": "演唱会夜流程"},
  "korea-essentials-1330": {"oneline": "1330、112、119"}
 },
 "categories": {
  "money": {"desc": "退税与价格，结账前先看。"},
  "transit": {"desc": "机场、交通卡、出租车。"},
  "daily": {"desc": "汇率、天气、出租车韩文。"},
  "kpop": {"desc": "售票、场馆、末班车。"},
  "food": {"desc": "吃得安全，还有紧急联络。"}
 }
},
"ko": {
 "home": {
  "h1_local": "짐작 없이, 한국.",
  "lede": "도구 10개 · 가이드 6편 · 5개 언어.",
  "tools_sub": "돈·교통·매일·K-POP·식사, 한 번의 탭.",
  "guides_sub": "규칙과 숫자, 출처까지. 비행기에서 읽으세요.",
  "quick_sub": "공항·공연장·택시·계산대, 한 번의 탭.",
  "why_body": "옛 블로그 숫자는 틀렸습니다. 모든 페이지에 확인일과 출처를."
 },
 "tools": {
  "tax-refund": {"oneline": "환급표·즉시환급 한도"},
  "transit-card": {"oneline": "기후동행카드 vs 티머니"},
  "airport-transfer": {"oneline": "인천·김포 → 서울"},
  "taxi-card": {"oneline": "한글 카드 + 요금 계산"},
  "live-korea": {"oneline": "환율·물가·날씨·미세먼지"},
  "ticketing-clock": {"oneline": "KST 오픈 → 내 시간"},
  "concert-venues": {"oneline": "공연장 5곳·막차"},
  "diet-card": {"oneline": "한글 알레르기 카드"}
 },
 "guides": {
  "olive-young-tax-refund": {"oneline": "올리브영 환급"},
  "money-payments-korea": {"oneline": "카드·현금·팁"},
  "climate-card-vs-tmoney": {"oneline": "2026년 유리한 쪽"},
  "google-maps-korea": {"oneline": "구글지도가 안 되는 이유"},
  "seoul-kpop-concert-survival": {"oneline": "공연 밤 동선"},
  "korea-essentials-1330": {"oneline": "1330·112·119"}
 },
 "categories": {
  "money": {"desc": "환급과 가격, 계산대 전에."},
  "transit": {"desc": "공항·교통카드·택시."},
  "daily": {"desc": "환율·날씨·택시 한글."},
  "kpop": {"desc": "티켓·공연장·막차."},
  "food": {"desc": "안전한 식사, 비상 연락."}
 }
}
}
