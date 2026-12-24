"""K-TripKit shared data: languages, tax-refund brackets, venues, diet cards.

Everything here is language-neutral. Localized strings live in src/content/*.py.
Figures are checked on 2026-12-08 against the sources listed in each content file.
"""
from __future__ import annotations

BASE_URL = "https://ktripkit.com"
SITE_NAME = "K-TripKit"
CHECKED = "2026-12-08"

# code, html lang, native name, short label, og locale, direction
LANGS = [
    ("en", "en", "English", "EN", "en_US", "ltr"),
    ("es", "es", "Español", "ES", "es_ES", "ltr"),
    ("id", "id", "Bahasa Indonesia", "ID", "id_ID", "ltr"),
    ("ja", "ja", "日本語", "JA", "ja_JP", "ltr"),
    ("zh-tw", "zh-Hant", "繁體中文", "繁", "zh_TW", "ltr"),
    ("zh-cn", "zh-Hans", "简体中文", "简", "zh_CN", "ltr"),
    ("ko", "ko", "한국어", "KO", "ko_KR", "ltr"),
]
LANG_CODES = [l[0] for l in LANGS]
DEFAULT_LANG = "en"

# ---------------------------------------------------------------- tax refund
# Global Tax Free published refund table (80 bands), checked 2026-12-08.
# Each band: (upper bound exclusive, refund in KRW). Amounts are per receipt,
# VAT included. Other operators (Global Blue, Easy Tax Refund, CubeRefund)
# publish their own tables and can differ by a few thousand won.
_REFUND_STEPS = [
    (30_000, 1_000), (50_000, 2_000), (75_000, 3_000), (100_000, 5_000),
]
_REFUND_STEPS += [(100_000 + 25_000 * i, v) for i, v in enumerate(
    [7_000, 8_000, 9_000, 10_000, 12_000, 13_000, 15_000, 17_000, 19_000,
     21_000, 23_000, 25_000, 27_000, 28_000, 30_000, 32_000], start=1)]
_REFUND_STEPS += [(500_000 + 50_000 * i, v) for i, v in enumerate(
    [35_000, 37_000, 41_000, 45_000, 50_000, 53_000, 57_000, 60_000, 65_000,
     68_000], start=1)]
_REFUND_STEPS += [(1_000_000 + 100_000 * i, v) for i, v in enumerate(
    [75_000, 80_000, 90_000, 95_000, 105_000, 110_000, 115_000, 127_000,
     135_000, 140_000, 150_000, 155_000, 160_000, 170_000, 177_000, 185_000,
     190_000, 200_000, 210_000, 215_000, 225_000, 230_000, 235_000, 240_000,
     250_000, 260_000, 270_000, 280_000, 285_000, 290_000, 300_000, 310_000,
     315_000, 320_000, 333_000, 340_000, 350_000, 360_000, 370_000, 380_000,
     390_000, 400_000, 410_000, 420_000, 430_000, 440_000, 450_000, 460_000,
     470_000, 480_000], start=1)]
# Bands are contiguous: each entry is (lower, upper_exclusive, refund).
# The first starts at 15,000; the last ends at 6,000,000.
REFUND_TABLE = []
_lower = 15_000
for _upper, _refund in _REFUND_STEPS:
    REFUND_TABLE.append((_lower, _upper, _refund))
    _lower = _upper
del _lower, _upper, _refund
REFUND_MIN = 15_000
REFUND_BIG = 6_000_000
INSTANT_MAX_RECEIPT = 1_000_000      # strictly under 1,000,000
INSTANT_MAX_TRIP = 5_000_000         # per trip, all stores
DOWNTOWN_MAX_RECEIPT = 6_000_000     # downtown refund counter cap per receipt
CUSTOMS_CHECK_REFUND = 75_000        # airport: refund at/above this needs customs

# ---------------------------------------------------------------- transit
SUBWAY_FARE = 1_550
BUS_FARE = 1_500
CLIMATE_PASS = {1: 5_000, 2: 8_000, 3: 10_000, 5: 15_000, 7: 20_000}
CLIMATE_CARD_PRICE = 3_000
TMONEY_CARD_PRICE = 3_000
AREX_T1_SEOUL = 4_750
AREX_T2_SEOUL = 5_350
AREX_EXPRESS = 13_000

# ---------------------------------------------------------------- venues
# Last trains are timetable values (weekday / Sat-Sun) from public data,
# checked 2026-12-08. "wd" = weekday, "we" = Saturday/Sunday/holiday.
VENUES = [
    {
        "id": "kspo",
        "name_en": "KSPO DOME",
        "name_ko": "KSPO DOME (올림픽체조경기장)",
        "area": "Olympic Park, Songpa-gu",
        "capacity": "≈15,000",
        "station": "Olympic Park Stn (Line 5 & 9), Exit 3",
        "walk": 10,
        "last_wd": "00:38",
        "last_we": "23:49",
        "last_note": "Line 5 toward Wangsimni; weekend last train is ~49 min earlier",
        "routes": {"myeongdong": (50, 2), "hongdae": (50, 1), "gangnam": (40, 1)},
        "locker": "Lockers inside Olympic Park stations (Olympic Park, Mongchontoseong); limited at the arena.",
        "convenience": "CU/GS25 around Olympic Park station exits; queues after the show.",
        "taxi": "Taxi rank is chaotic after sold-out shows — walk to Olympic Park station or Bangi-dong.",
    },
    {
        "id": "gocheok",
        "name_en": "Gocheok Sky Dome",
        "name_ko": "고척스카이돔",
        "area": "Guro-gu",
        "capacity": "≈17,000",
        "station": "Guil Stn (Line 1), Exit 2",
        "walk": 3,
        "last_wd": "23:07–00:27",
        "last_we": "23:10–00:19",
        "last_note": "Depends on direction; express trains skip Guil",
        "routes": {"myeongdong": (45, 1), "hongdae": (35, 1), "gangnam": (45, 1)},
        "locker": "Guil, Gaebong and Guro stations have lockers; the dome's own lockers are unreliable.",
        "convenience": "Storway inside Guil station; 24h shops around the dome.",
        "taxi": "Guil station gets jammed; walking 15 min to Gaebong often beats queueing.",
    },
    {
        "id": "inspire",
        "name_en": "Inspire Arena",
        "name_ko": "인스파이어 아레나",
        "area": "Yeongjongdo, Incheon (next to Incheon Airport)",
        "capacity": "≈15,000",
        "station": "AREX Cargo Terminal Stn → free arena shuttle (show days)",
        "walk": 0,
        "last_wd": "23:30 shuttle",
        "last_we": "23:30 shuttle",
        "last_note": "Shuttle goes to T2 only; last Seoul-bound AREX from T2 is 23:32",
        "routes": {"myeongdong": (90, 1), "hongdae": (55, 1), "gangnam": (90, 1)},
        "locker": "Coin lockers at Incheon Airport T1/T2; arena lockers are event-dependent.",
        "convenience": "CU/GS25 inside Inspire Resort; airport convenience stores stay open late.",
        "taxi": "A taxi to Seoul costs roughly ₩70,000–90,000 and 60–80 min; book a call van if you are 3–4 people.",
    },
    {
        "id": "jamsil",
        "name_en": "Jamsil Indoor Stadium",
        "name_ko": "잠실실내체육관",
        "closed": "2026-09-21",
        "area": "Songpa-gu",
        "capacity": "≈11,000",
        "station": "Jamsil Stn (Line 2 & 8), Exit 7",
        "walk": 8,
        "last_wd": "00:50 / 00:54",
        "last_we": "23:50 / 23:54",
        "last_note": "Line 2 inner/outer circle; weekend last train is ~1 h earlier",        "routes": {"myeongdong": (40, 1), "hongdae": (50, 0), "gangnam": (15, 0)},
        "locker": "Jamsil station lockers fill early on show days; Lotte World Mall has paid lockers.",
        "convenience": "Convenience stores at every Jamsil exit; Lotte World Mall food court until 22:00.",
        "taxi": "Jamsil intersection is slow after shows; the taxi rank by Exit 7 is the worst spot.",
    },
    {
        "id": "worldcup",
        "name_en": "Seoul World Cup Stadium",
        "name_ko": "서울월드컵경기장",
        "area": "Mapo-gu",
        "capacity": "≈66,000",
        "station": "World Cup Stadium Stn (Line 6), Exit 1",
        "walk": 10,
        "last_wd": "00:45 / 00:49",
        "last_we": "23:49 / 23:57",
        "last_note": "Line 6 only — no nearby alternative line at night",
        "routes": {"myeongdong": (30, 1), "hongdae": (25, 1), "gangnam": (50, 1)},
        "locker": "Stadium lockers are limited; use Hongdae or Digital Media City station lockers.",
        "convenience": "Convenience stores at Exit 2; Homeplus nearby for snacks.",
        "taxi": "Taxi to Hongdae ≈ ₩10,000, 15 min — often faster than Line 6 after a show.",
    },
]

# ---------------------------------------------------------------- diet cards
# Korean sentences shown on the card. `key` is used for localized labels.
DIET_ITEMS = [
    {"key": "shellfish", "ko_short": "갑각류", "ko": "갑각류(새우·게·랍스터)에 심한 알레르기가 있습니다. 이 재료가 들어간 음식은 먹을 수 없고, 같은 조리도구를 쓴 음식도 안 됩니다."},
    {"key": "peanut", "ko_short": "땅콩·견과류", "ko": "땅콩과 견과류에 심한 알레르기가 있습니다. 소량도 위험하니 이 재료가 들어간 음식은 먹을 수 없습니다."},
    {"key": "pork", "ko_short": "돼지고기", "ko": "돼지고기를 먹지 않습니다. 돼지고기, 돼지기름, 돼지고기 육수가 들어간 음식은 안 됩니다."},
    {"key": "beef", "ko_short": "소고기", "ko": "소고기를 먹지 않습니다. 소고기와 소고기 육수가 들어간 음식은 안 됩니다."},
    {"key": "dairy", "ko_short": "유제품", "ko": "유제품(우유·치즈·버터)에 알레르기가 있습니다. 유제품이 들어간 음식은 먹을 수 없습니다."},
    {"key": "egg", "ko_short": "달걀", "ko": "달걀에 알레르기가 있습니다. 달걀이 들어간 음식과 달걀로 튀긴 음식은 먹을 수 없습니다."},
    {"key": "gluten", "ko_short": "밀가루(글루텐)", "ko": "밀가루에 알레르기가 있습니다. 국수, 빵, 튀김옷, 밀가루 양념이 들어간 음식은 안 됩니다."},
    {"key": "vegan", "ko_short": "비건", "ko": "저는 비건입니다. 고기, 생선, 해산물, 달걀, 유제품, 꿀을 먹지 않습니다. 채소와 두부 등 식물성 재료만 부탁드립니다."},
    {"key": "halal", "ko_short": "할랄", "ko": "할랄 음식만 먹습니다. 돼지고기와 술이 들어간 음식은 안 되고, 고기는 할랄 인증을 받은 것이어야 합니다."},
    {"key": "nofish", "ko_short": "생선·액젓", "ko": "생선과 액젓(젓갈)을 먹지 않습니다. 김치와 국물에 액젓이 들어갔는지 꼭 확인해 주세요."},
    {"key": "spicy", "ko_short": "매운 음식", "ko": "매운 음식을 잘 못 먹습니다. 고추, 고춧가루, 고추장이 들어가지 않은 음식으로 부탁드립니다."},
    {"key": "severe", "ko_short": "심한 알레르기", "ko": "심한 알레르기라서 아주 적은 양도 위험합니다. 조리 전에 반드시 확인해 주세요.", "modifier": True},
]

# ---------------------------------------------------------------- emergency
# Phone numbers a visitor may need, in call order. Labels and hours live in the
# language files; the numbers themselves do not change.
#   119 fire & ambulance (24 h, interpreter on the call, and since 10 Dec 2026
#       the 119 Safety Report Center takes web/app reports in EN/JA/ZH)
#   112 police (24 h)
#   1330 Korea Travel Helpline (24 h EN/JA/ZH; RU/VI/TH/MS 08:00-19:00)
#   1345 Immigration Contact Center (Mon-Fri 09:00-22:00, 20 languages to 18:00)
EMERGENCY_NUMBERS = [
    {"id": "119", "tel": "119", "abroad": ""},
    {"id": "112", "tel": "112", "abroad": ""},
    {"id": "1330", "tel": "1330", "abroad": "+82-2-1330"},
    {"id": "1345", "tel": "1345", "abroad": "+82-2-1345"},
]

# Korean sentences shown full screen to a pharmacist, a doctor or an officer.
# Written to be read, not to diagnose: no doses, no drug names, no advice.
# "pharmacy" lines answer "what do I need from the counter"; "help" lines are
# for an emergency, where the phone is handed to someone else.
EMERGENCY_LINES = [
    {"key": "fever", "group": "pharmacy",
     "ko": "열이 38도 이상 나고 몸살 기운이 있습니다. 해열진통제를 사고 싶습니다."},
    {"key": "stomach", "group": "pharmacy",
     "ko": "어제부터 설사와 복통이 있습니다. 지사제와 소화제를 사고 싶습니다."},
    {"key": "cold", "group": "pharmacy",
     "ko": "기침과 콧물이 나고 목이 아픕니다. 감기약을 사고 싶습니다."},
    {"key": "rash", "group": "pharmacy",
     "ko": "피부에 두드러기가 나고 가렵습니다. 알레르기 약이 필요합니다."},
    {"key": "injury", "group": "pharmacy",
     "ko": "넘어져서 다쳐 부었습니다. 소독약과 밴드, 파스를 사고 싶습니다."},
    {"key": "tooth", "group": "pharmacy",
     "ko": "이가 아파서 잠을 못 잤습니다. 치통에 듣는 진통제가 필요합니다."},
    {"key": "ambulance", "group": "help",
     "ko": "구급차를 불러 주세요. 지금 이 주소에 있습니다."},
    {"key": "er", "group": "help",
     "ko": "가까운 병원 응급실로 가야 합니다. 안내해 주세요."},
    {"key": "nokorean", "group": "help",
     "ko": "한국어를 못합니다. 통역이 필요합니다."},
    {"key": "theft", "group": "help",
     "ko": "소지품을 도난당했습니다. 경찰에 신고하고 싶습니다."},
    {"key": "lost", "group": "help",
     "ko": "길을 잃었습니다. 이 주소로 가는 방법을 알려 주세요."},
    {"key": "chest", "group": "help",
     "ko": "가슴이 아프고 숨쉬기가 힘듭니다."},
]
EMERGENCY_HOTEL_KO = "저는 {hotel}에 묵고 있습니다."
EMERGENCY_FOOTER_KO = "부탁드립니다. 감사합니다."

# Pages whose facts were re-checked after the site-wide CHECKED date; used for
# the sitemap lastmod so a new or revised page is not dated in the past.
PAGE_UPDATED = {"emergency": "2026-12-12", "korean-numbers": "2026-12-14"}

# ---------------------------------------------------------------- numbers
# Prices a visitor meets first, read in the Sino-Korean numerals the counter
# uses. Every amount is the same value its own tool quotes (subway fare, the
# T-money card price, AREX, the Seoul taxi flag, Climate Card, the refund
# minimum, the airport limousine), so the reading table cannot drift.
# `ko` is the standard spoken form for that amount, checked syllable by
# syllable against the unit table below.
NUMBER_PRICES = [
    {"won": 1_550, "key": "subway", "ko": "천오백오십 원"},
    {"won": 3_000, "key": "tmoney", "ko": "삼천 원"},
    {"won": 4_750, "key": "arex", "ko": "사천칠백오십 원"},
    {"won": 4_800, "key": "taxi", "ko": "사천팔백 원"},
    {"won": 5_000, "key": "climate1", "ko": "오천 원"},
    {"won": 15_000, "key": "refund_min", "ko": "만 오천 원"},
    {"won": 17_000, "key": "bus", "ko": "만 칠천 원"},
    {"won": 20_000, "key": "climate7", "ko": "이만 원"},
]
# Unit words, largest last: Korean counts in fours, not threes, so 100,000 is
# 십만 (ten 만) and 1,000,000 is 백만 (a hundred 만), never "one hundred thousand".
NUMBER_UNITS = [
    {"ko": "십", "rom": "sip", "won": 10},
    {"ko": "백", "rom": "baek", "won": 100},
    {"ko": "천", "rom": "cheon", "won": 1_000},
    {"ko": "만", "rom": "man", "won": 10_000},
    {"ko": "억", "rom": "eok", "won": 100_000_000},
]
# Native numerals, used before a counter (개 items, 명 people, 시 o'clock).
# 1-4 and 20 swap their ending; 5 and up keep the plain form.
NUMBER_COUNTING = [
    {"n": 1, "ko": "한"}, {"n": 2, "ko": "두"}, {"n": 3, "ko": "세"},
    {"n": 4, "ko": "네"}, {"n": 5, "ko": "다섯"}, {"n": 10, "ko": "열"},
    {"n": 20, "ko": "스무"},
]

# ---------------------------------------------------------------- meal prices
# Official Seoul restaurant averages for the eight dishes the Ministry of the
# Interior and Safety publishes monthly (Local Price Information, mirrored on
# the Korea Consumer Agency's Chamgagyeok portal price.go.kr).
# nov = November 2026, released 21 Dec 2026 (MOIS 8-dish release;
# Maeil Business Newspaper 2026-12-21). oct = October 2026, read from the
# price.go.kr Seoul table on 23 Dec 2026. yoy / ytd are the published rates.
# Samgyeopsal is listed as the 200 g converted figure; the as-served average
# (100-250 g) for October 2026 was 18,231 won.
MEAL_PRICES_NOV_2026 = {
    "month": "2026-11",
    "dishes": [
        {"key": "gimbap", "nov": 3_923, "oct": 3_923, "yoy": "+6.0%", "ytd": "+3.2%"},
        {"key": "jajangmyeon", "nov": 7_808, "oct": 7_808, "yoy": "+2.0%", "ytd": "+2.0%"},
        {"key": "kimchi_jjigae", "nov": 8_923, "oct": 8_846, "yoy": "+4.0%", "ytd": "+3.1%"},
        {"key": "kalguksu", "nov": 10_115, "oct": 10_038, "yoy": "+2.7%", "ytd": "+1.9%"},
        {"key": "bibimbap", "nov": 12_077, "oct": 12_077, "yoy": "+4.3%", "ytd": "+4.3%"},
        {"key": "naengmyeon", "nov": 12_692, "oct": 12_692, "yoy": "+2.2%", "ytd": "+1.2%"},
        {"key": "samgyetang", "nov": 18_192, "oct": 18_192, "yoy": "+1.1%", "ytd": "+0.2%"},
        {"key": "samgyeopsal_200g", "nov": 21_509, "oct": 21_406, "yoy": "+3.1%", "ytd": "+2.2%"},
    ],
    "samgyeopsal_as_served_oct": 18_231,
    "budgets": {"budget": 20_654, "mid": 31_115, "bbq": 38_124},
}

# ---------------------------------------------------------------- categories
# Top-level menu is Tools · Courses · Guides. Inside Tools the ten tools are
# grouped into five plain categories, each with the guides that belong to it.
CATEGORIES = [
    {"id": "money", "tools": ["tax-refund", "korean-numbers"], "guides": ["olive-young-tax-refund", "money-payments-korea"]},
    {"id": "transit", "tools": ["transit-card", "airport-transfer"], "guides": ["climate-card-vs-tmoney"]},
    {"id": "daily", "tools": ["live-korea", "taxi-card"], "guides": ["google-maps-korea"]},
    {"id": "kpop", "tools": ["ticketing-clock", "concert-venues"], "guides": ["seoul-kpop-concert-survival"]},
    {"id": "food", "tools": ["diet-card", "emergency"], "guides": ["korea-essentials-1330"]},
]
ALL_TOOLS = ["tax-refund", "korean-numbers", "transit-card", "airport-transfer", "taxi-card",
             "live-korea", "ticketing-clock", "concert-venues", "diet-card", "emergency"]
ALL_GUIDES = ["olive-young-tax-refund", "money-payments-korea", "climate-card-vs-tmoney",
              "google-maps-korea", "seoul-kpop-concert-survival", "korea-essentials-1330"]

# ---------------------------------------------------------------- airport
# Fares are 2026 values: AREX all-stop T1 4,750 / T2 5,350; Seoul subway 1,550.
# Airport limousine is ≈17,000 (varies by route). Taxi figures are estimates
# including tolls, from official/operator ranges — shown as a range.
AIRPORT_AREAS = [
    {"id": "myeongdong", "arex_min": 70, "bus": "6015", "bus_min": 80, "taxi": (65000, 75000), "taxi_min": 65},
    {"id": "hongdae", "arex_min": 55, "bus": "6002", "bus_min": 65, "taxi": (55000, 65000), "taxi_min": 50},
    {"id": "gangnam", "arex_min": 85, "bus": "6103", "bus_min": 85, "taxi": (75000, 90000), "taxi_min": 75},
    {"id": "jamsil", "arex_min": 95, "bus": "6006", "bus_min": 95, "taxi": (80000, 95000), "taxi_min": 80},
    {"id": "seoul-station", "arex_min": 59, "bus": None, "bus_min": 0, "taxi": (65000, 75000), "taxi_min": 60},
]
AIRPORT_BUS_FARE = 17000
AREX_LAST = {"T1": "23:38", "T2": "23:32"}   # last all-stop train toward Seoul
AREX_EXPRESS_LAST = "22:48"

# ---------------------------------------------------------------- courses
# Stops: (name_en, name_ko, station_ko, line, minutes). line "" means no subway.
COURSES = [
    {"id": "seoul-kpop-day", "days": "1d", "region": "seoul", "theme": "kpop", "stops": [
        ("HYBE headquarters (exterior)", "하이브 사옥", "용산역", "1", 20),
        ("K-Star Road, Apgujeong", "K스타로드 압구정", "압구정로데오역", "SB", 45),
        ("COEX & Starfield Library", "코엑스 · 별마당도서관", "삼성역", "2", 70),
        ("Hongdae busking street", "홍대 버스킹 거리", "홍대입구역", "2", 90),
        ("Myeongdong K-pop shops", "명동 케이팝 굿즈", "명동역", "4", 60),
        ("Jamsil / Olympic Park venue", "잠실 · 올림픽공원 공연장", "잠실역", "2", 40),
    ]},
    {"id": "seoul-palace-half", "days": "half", "region": "seoul", "theme": "palace", "stops": [
        ("Gyeongbokgung Palace", "경복궁", "경복궁역", "3", 100),
        ("Bukchon Hanok Village", "북촌한옥마을", "안국역", "3", 60),
        ("Insadong tea street", "인사동 찻길", "안국역", "3", 60),
        ("Cheonggyecheon stream walk", "청계천 산책", "종각역", "1", 30),
    ]},
    {"id": "seoul-food-day", "days": "1d", "region": "seoul", "theme": "food", "stops": [
        ("Gwangjang Market", "광장시장", "종로5가역", "1", 70),
        ("Ikseon-dong alleys", "익선동 골목", "종로3가역", "1", 90),
        ("Seongsu-dong cafés", "성수동 카페거리", "성수역", "2", 120),
        ("Noryangjin fish market", "노량진수산시장", "노량진역", "1", 60),
    ]},
    {"id": "seoul-beauty-day", "days": "1d", "region": "seoul", "theme": "shopping", "stops": [
        ("Myeongdong beauty stores", "명동 화장품 거리", "명동역", "4", 120),
        ("Dongdaemun DDP & malls", "동대문 DDP · 쇼핑몰", "동대문역사문화공원역", "2", 90),
        ("Seongsu-dong concept stores", "성수동 편집숍", "성수역", "2", 90),
        ("COEX Starfield Mall", "코엑스 스타필드몰", "삼성역", "2", 60),
    ]},
    {"id": "seoul-night-half", "days": "half", "region": "seoul", "theme": "food", "stops": [
        ("Hongdae street food", "홍대 길거리 음식", "홍대입구역", "2", 90),
        ("Mangwon Market", "망원시장", "망원역", "6", 60),
        ("Hangang Park, Yeouido", "여의도 한강공원", "여의나루역", "5", 45),
    ]},
    {"id": "busan-food-2d", "days": "2-3d", "region": "busan", "theme": "food", "stops": [
        ("Gamcheon Culture Village", "감천문화마을", "토성역", "1", 100),
        ("Jagalchi Market", "자갈치시장", "자갈치역", "1", 90),
        ("Gwangalli Beach", "광안리해수욕장", "광안역", "2", 120),
        ("Haeundae Beach", "해운대해수욕장", "해운대역", "2", 120),
        ("Blueline Park sky capsule", "블루라인파크 해변열차", "청사포", "", 120),
    ]},
    {"id": "jeju-3d", "days": "2-3d", "region": "jeju", "theme": "food", "stops": [
        ("Hamdeok Beach", "함덕해수욕장", "함덕", "", 90),
        ("Seongsan Ilchulbong", "성산일출봉", "성산", "", 120),
        ("Seogwipo Maeil Olle Market", "서귀포매일올레시장", "서귀포", "", 90),
        ("Cheonjiyeon Falls", "천지연폭포", "서귀포", "", 60),
        ("Osulloc tea fields", "오설록 차밭", "오설록", "", 70),
    ]},
    {"id": "gyeongju-palace-day", "days": "1d", "region": "gyeongju", "theme": "palace", "stops": [
        ("Bulguksa Temple", "불국사", "불국사", "", 100),
        ("Daereungwon tombs", "대릉원", "대릉원", "", 60),
        ("Cheomseongdae observatory", "첨성대", "첨성대", "", 40),
        ("Hwangnidan-gil", "황리단길", "황리단길", "", 90),
    ]},
    {"id": "seoul-4day-first", "days": "4d", "region": "seoul", "theme": "kpop", "stops": [
        ("Day 1 · Gyeongbokgung & Bukchon", "1일차 · 경복궁 · 북촌", "경복궁역", "3", 240),
        ("Day 2 · K-pop day", "2일차 · 케이팝 코스", "삼성역", "2", 300),
        ("Day 3 · Myeongdong & Seongsu", "3일차 · 명동 · 성수", "명동역", "4", 240),
        ("Day 4 · Hangang & night market", "4일차 · 한강 · 야시장", "여의나루역", "5", 180),
    ]},
]

# ---------------------------------------------------------------- sponsor slots
# Optional local-advertising slot for courses (and future venue/guide pages).
# Nothing renders unless `enabled` is True. The renderer must:
#   - show the badge + "Sponsored" label,
#   - use rel="sponsored noopener" and target="_blank",
#   - place it after the second stop (placement="mid") or after the route (placement="end"),
#   - never alter the factual route text.
# Localized copy lives in `title` / `benefit` keyed by language code.
SPONSORS = [
    {
        "id": "example-seoul-food",
        "enabled": False,
        "badge": "Partner Pick",
        "region": "seoul",
        "theme": "food",
        "placement": "mid",
        "url": "https://example.com/partner",
        "title": {"en": "Example partner", "ja": "例：提携店", "zh-tw": "範例合作店家", "zh-cn": "示例合作商家"},
        "benefit": {"en": "Show this page for a small perk.", "ja": "このページを見せると特典。",
                    "zh-tw": "出示本頁享小優惠。", "zh-cn": "出示本页享小优惠。"},
    },
    {
        "id": "example-busan-tour",
        "enabled": False,
        "badge": "Partner Pick",
        "region": "busan",
        "theme": "food",
        "placement": "end",
        "url": "https://example.com/busan",
        "title": {"en": "Example Busan tour", "ja": "例：釜山ツアー", "zh-tw": "範例釜山行程", "zh-cn": "示例釜山行程"},
        "benefit": {"en": "A local operator we may partner with.", "ja": "提携予定の地元事業者。",
                    "zh-tw": "可能合作的在地業者。", "zh-cn": "可能合作的本地商家。"},
    },
]


def sponsors_for(region: str, theme: str, placement: str):
    """Return enabled sponsors matching a course placement (empty by default)."""
    return [s for s in SPONSORS
            if s.get("enabled") and s.get("region") == region
            and s.get("theme") == theme and s.get("placement", "end") == placement]


# ---------------------------------------------------------------- live data
# Kept in a separate module: tariffs, places, currencies and shop prices.
from data_places import (  # noqa: E402,F401
    TAXI_CITIES, CITY_ORDER, TAXI_PLACES, LIVE_CITIES, CURRENCIES, SHOP_PRICES, PM25_GRADES,
)
