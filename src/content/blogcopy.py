"""Blog UI copy for the five languages.

Everything the `/blog/` hub and article template print that is not part of a
post's own text lives here, so `tools/blog.py` stays language-agnostic.
Post text itself is in `src/data/blog/<slug>.json`.
"""
from __future__ import annotations

# Hub filter chips and article badges, in the order the chips appear.
CATEGORY_ORDER = ["transit", "money", "kpop", "food", "course"]

BLOG = {
    "en": {
        "nav": "Blog",
        "more_note": "Fares, timetables and refund tables, checked",
        "kicker": "K-TripKit Blog",
        "hub_h1": "Travel notes for Korea, with the numbers attached",
        "hub_title": "K-TripKit Blog — Korea travel guides with real fares, timetables and refund tables",
        "hub_desc": ("Night transfers from Incheon Airport, tax refund rules, last trains after a concert and what a day "
                     "in Seoul costs — built from official fares, timetables and refund schedules, dated, with a free tool."),
        "hub_lede": ("The numbers that decide a trip in Korea — the last AREX train, the refund you get back, the taxi "
                     "after the encore — checked against the operator's own data and turned into a table you can use "
                     "in a queue."),
        "featured": "Featured",
        "all": "All",
        "filter_label": "Filter by topic",
        "published": "Published",
        "updated": "Updated",
        "read": "min read",
        "author": "K-TripKit editorial team",
        "author_note": ("Independent travel editors. Fares, timetables and refund tables are taken from the operator "
                        "or government source named on each page and dated."),
        "toc": "Contents",
        "landing_kicker": "Do it with your own numbers",
        "landing_note": "Free · no sign-up · nothing you type leaves your browser",
        "hub_note": ("Checked 2026-12-08. Fares, timetables and refund schedules change — each article names its source "
                     "and the date it was checked. Not affiliated with any operator."),
        "empty": "No articles in this topic yet.",
        "count": "{n} articles",
        "cta_inline": "{tool}",
        "cta_landing": "{tool}",
        "cta_tool": {
            "airport-transfer": "Plan your airport transfer",
            "taxi-card": "Taxi fare + Korean address card",
            "tax-refund": "Calculate my tax refund",
            "concert-venues": "Venue routes and last trains",
            "live-korea": "Live prices, rates and weather",
            "diet-card": "Korean allergy card",
            "transit-card": "Climate Card vs T-money",
            "ticketing-clock": "Ticket drop countdown",
            "emergency": "Emergency numbers + pharmacy card",
        },
    },
    "ja": {
        "nav": "ブログ",
        "more_note": "運賃・時刻表・還付表を確認日つきで",
        "kicker": "K-TripKit ブログ",
        "hub_h1": "数字で確かめる、韓国旅行の実務",
        "hub_title": "K-TripKit ブログ — 運賃・時刻表・免税還付表の実数で書く韓国旅行ガイド",
        "hub_desc": ("仁川空港からの深夜移動、免税還付のルール、公演後の終電、ソウルの1日の実費。表はすべて公式の運賃・"
                     "時刻表・還付表から作り、確認日を明記して無料ツールにリンクしています。"),
        "hub_lede": ("韓国旅行の分かれ目になる数字——AREXの終電、戻ってくる還付額、アンコール後のタクシー——を"
                     "事業者の公式データで確かめ、列に並びながら使える表にしました。"),
        "featured": "注目記事",
        "all": "すべて",
        "filter_label": "テーマで絞り込む",
        "published": "公開",
        "updated": "更新",
        "read": "分で読めます",
        "author": "K-TripKit 編集部",
        "author_note": ("独立系の旅行編集部です。運賃・時刻表・還付表は各ページに示した事業者・政府の一次資料から取り、"
                        "確認日を添えています。"),
        "toc": "目次",
        "landing_kicker": "自分の数字で確かめる",
        "landing_note": "無料・登録なし・入力した値はブラウザの外に出ません",
        "hub_note": ("2026年12月8日確認。運賃・時刻表・還付表は変わります。各記事に出典と確認日を書いています。"
                     "いずれの事業者とも提携していません。"),
        "empty": "このテーマの記事はまだありません。",
        "count": "{n}件",
        "cta_inline": "{tool}",
        "cta_landing": "{tool}",
        "cta_tool": {
            "airport-transfer": "空港からの移動を比べる",
            "taxi-card": "タクシー運賃＋韓国語住所カード",
            "tax-refund": "還付額を計算する",
            "concert-venues": "会場の経路と終電",
            "live-korea": "為替・物価・天気を今すぐ見る",
            "diet-card": "韓国語アレルギーカード",
            "transit-card": "気候同行カード vs T-money",
            "ticketing-clock": "チケット発売カウントダウン",
            "emergency": "緊急電話と薬局カード",
        },
    },
    "zh-tw": {
        "nav": "部落格",
        "more_note": "票價、時刻表、退稅表都附查核日期",
        "kicker": "K-TripKit 部落格",
        "hub_h1": "用數字說話的韓國旅行實務",
        "hub_title": "K-TripKit 部落格 — 以實際票價、時刻表與退稅表撰寫的韓國旅遊指南",
        "hub_desc": ("仁川機場深夜進市區、退稅規則、演唱會散場末班車、首爾一天的真實花費。每張表都由官方票價、"
                     "時刻表、退稅級距製成，標明確查日期並連到免費試算工具。"),
        "hub_lede": ("決定行程的那些數字——AREX 末班車、實際退回的稅金、安可之後的計程車——都對照營運單位的官方資料，"
                     "整理成排隊時也能看的表。"),
        "featured": "精選文章",
        "all": "全部",
        "filter_label": "依主題篩選",
        "published": "發表",
        "updated": "更新",
        "read": "分鐘閱讀",
        "author": "K-TripKit 編輯團隊",
        "author_note": "獨立旅遊編輯。票價、時刻表與退稅表取自各頁標示的營運單位或政府原始資料，並附上確查日期。",
        "toc": "目錄",
        "landing_kicker": "用自己的數字算一次",
        "landing_note": "免費・免註冊・輸入的內容不會離開瀏覽器",
        "hub_note": ("2026 年 12 月 8 日確查。票價、時刻表與退稅級距會變動，每篇文章都標明出處與確查日期。"
                     "與任何營運單位均無合作關係。"),
        "empty": "這個主題尚無文章。",
        "count": "{n} 篇",
        "cta_inline": "{tool}",
        "cta_landing": "{tool}",
        "cta_tool": {
            "airport-transfer": "比較機場進市區方式",
            "taxi-card": "計程車車資＋韓文地址卡",
            "tax-refund": "試算我的退稅金額",
            "concert-venues": "場館路線與末班車",
            "live-korea": "即時匯率、物價與天氣",
            "diet-card": "韓文過敏卡",
            "transit-card": "氣候同行卡 vs T-money",
            "ticketing-clock": "售票倒數計時",
            "emergency": "緊急電話與藥局卡",
        },
    },
    "zh-cn": {
        "nav": "博客",
        "more_note": "票价、时刻表、退税表都附核查日期",
        "kicker": "K-TripKit 博客",
        "hub_h1": "用数字说话的韩国旅行实务",
        "hub_title": "K-TripKit 博客 — 以实际票价、时刻表与退税表撰写的韩国旅游指南",
        "hub_desc": ("仁川机场深夜进市区、退税规则、演唱会散场末班车、首尔一天的真实花费。每张表都由官方票价、"
                     "时刻表、退税级距制成，标明核查日期并连到免费试算工具。"),
        "hub_lede": ("决定行程的那些数字——AREX 末班车、实际退回的税金、安可之后的出租车——都对照运营单位的官方资料，"
                     "整理成排队时也能看的表。"),
        "featured": "精选文章",
        "all": "全部",
        "filter_label": "按主题筛选",
        "published": "发布",
        "updated": "更新",
        "read": "分钟阅读",
        "author": "K-TripKit 编辑团队",
        "author_note": "独立旅游编辑。票价、时刻表与退税表取自各页标注的运营单位或政府原始资料，并附核查日期。",
        "toc": "目录",
        "landing_kicker": "用自己的数字算一次",
        "landing_note": "免费・无需注册・输入的内容不会离开浏览器",
        "hub_note": ("2026 年 12 月 8 日核查。票价、时刻表与退税级距会变动，每篇文章都标出出处与核查日期。"
                     "与任何运营单位均无合作关系。"),
        "empty": "这个主题暂无文章。",
        "count": "{n} 篇",
        "cta_inline": "{tool}",
        "cta_landing": "{tool}",
        "cta_tool": {
            "airport-transfer": "比较机场进市区方式",
            "taxi-card": "出租车车费＋韩文地址卡",
            "tax-refund": "试算我的退税金额",
            "concert-venues": "场馆路线与末班车",
            "live-korea": "实时汇率、物价与天气",
            "diet-card": "韩文过敏卡",
            "transit-card": "气候同行卡 vs T-money",
            "ticketing-clock": "售票倒计时",
            "emergency": "紧急电话与药局卡",
        },
    },
    "ko": {
        "nav": "블로그",
        "more_note": "요금·시간표·환급표를 확인 날짜와 함께",
        "kicker": "K-TripKit 블로그",
        "hub_h1": "숫자로 확인하는 한국 여행 실무",
        "hub_title": "K-TripKit 블로그 — 실제 요금·시간표·환급표로 쓰는 한국 여행 가이드",
        "hub_desc": ("인천공항 심야 이동, 택스리펀드 규칙, 공연 뒤 막차, 서울 하루 실제 비용. 모든 표는 공식 요금·시간표·"
                     "환급표로 만들고 확인 날짜를 붙였으며 무료 도구로 연결됩니다."),
        "hub_lede": ("여행의 갈림길이 되는 숫자 — AREX 막차, 실제로 돌려받는 환급액, 앙코르가 끝난 뒤의 택시 — 를 "
                     "운영기관 공식 자료로 확인해 줄 서서도 볼 수 있는 표로 정리했습니다."),
        "featured": "대표 글",
        "all": "전체",
        "filter_label": "주제로 고르기",
        "published": "작성",
        "updated": "수정",
        "read": "분",
        "author": "K-TripKit 편집팀",
        "author_note": "독립 여행 편집팀입니다. 요금·시간표·환급표는 각 글에 적은 운영기관·정부 1차 자료에서 가져와 확인 날짜를 붙였습니다.",
        "toc": "목차",
        "landing_kicker": "내 숫자로 바로 계산",
        "landing_note": "무료 · 가입 없음 · 입력한 값은 브라우저 밖으로 나가지 않습니다",
        "hub_note": ("2026년 12월 8일 확인. 요금·시간표·환급표는 바뀝니다. 글마다 출처와 확인 날짜를 적었습니다. "
                     "어떤 운영기관과도 제휴 관계가 없습니다."),
        "empty": "이 주제의 글은 아직 없습니다.",
        "count": "{n}편",
        "cta_inline": "{tool}",
        "cta_landing": "{tool}",
        "cta_tool": {
            "airport-transfer": "공항 이동 수단 비교하기",
            "taxi-card": "택시 요금 ＋ 한국어 주소 카드",
            "tax-refund": "내 환급액 계산하기",
            "concert-venues": "공연장 경로와 막차",
            "live-korea": "환율·물가·날씨 바로 보기",
            "diet-card": "한국어 알레르기 카드",
            "transit-card": "기후동행카드 vs 티머니",
            "ticketing-clock": "티켓 오픈 카운트다운",
            "emergency": "긴급 전화와 약국 카드",
        },
    },
}

CATEGORIES = {
    "transit": {"en": "Airport & transit", "ja": "空港・交通", "zh-tw": "機場・交通", "zh-cn": "机场·交通", "ko": "교통·공항"},
    "money": {"en": "Money & refunds", "ja": "支払い・免税", "zh-tw": "付款・退稅", "zh-cn": "支付·退税", "ko": "결제·환급"},
    "kpop": {"en": "K-pop & shows", "ja": "K-POP・公演", "zh-tw": "K-POP・演出", "zh-cn": "K-POP·演出", "ko": "K-POP·공연"},
    "food": {"en": "Food & daily life", "ja": "グルメ・生活", "zh-tw": "美食・生活", "zh-cn": "美食·生活", "ko": "맛집·생활"},
    "course": {"en": "Routes & areas", "ja": "コース・街歩き", "zh-tw": "路線・街區", "zh-cn": "路线·街区", "ko": "코스·동네"},
}
