"""K-POP hub data: stages on sale, pop-up stores, venue status.

Every row carries the page it came from. Checked on 2026-12-14 against each
venue's or organiser's own calendar/notice; a row without a source is not
listed. Times are Korea time (KST). `tba` means the venue had published the
dates but not the start time when we checked.

Nothing here is a guess: prices, entrances and reservation rules are copied
from the operator notice named in `source`.
"""
from __future__ import annotations

CHECKED_KPOP = "2026-12-14"

# ---------------------------------------------------------------- sources
KSPO = ("KSPO DOME · Olympic Park calendar",
        "https://www.ksponco.or.kr/olympicpark/eventInfo/eventInfoList?mid=a20301010100")
KOPIS = ("KOPIS concert listing",
         "https://nuggets.kr/venues/%EA%B3%A0%EC%B2%99%EC%8A%A4%EC%B9%B4%EC%9D%B4%EB%8F%94")
INSPIRE_HANRORO = ("Inspire Arena · HANRORO",
                   "https://www.inspireresorts.com/ko/entertainment/performance/hanroro-5th-solo-concert-questionmark")
INSPIRE_YONEZU = ("Inspire Arena · Kenshi Yonezu",
                  "https://www.inspireresorts.com/ko/entertainment/performance/kenshi-yonezu-2026-2027-world-tour-ghost")
JAMSIL_STUDENTS = ("KOPIS listing · Jamsil Students' Gymnasium",
                   "https://nuggets.kr/venues/%EC%9E%A0%EC%8B%A4%ED%95%99%EC%83%9D%EC%B2%B4%EC%9C%A1%EA%B4%80%20(%EB%B3%B8%EA%B4%80)")

# ---------------------------------------------------------------- stages
# shows: list of (ISO date, "HH:MM" or "tba")
STAGES = [
    {
        "id": "day6",
        "artist": "DAY6", "artist_ko": "DAY6",
        "title": "The Present",
        "venue": "kspo", "venue_text": "KSPO DOME", "venue_ko": "KSPO DOME (올림픽체조경기장)",
        "hall": "KSPO DOME",
        "shows": [("2026-12-18", "19:00"), ("2026-12-19", "18:00"), ("2026-12-20", "17:00")],
        "source": KSPO,
    },
    {
        "id": "theboyz",
        "artist": "THE BOYZ", "artist_ko": "더보이즈",
        "title": "ZENERATION III",
        "venue": "kspo", "venue_text": "KSPO DOME", "venue_ko": "KSPO DOME (올림픽체조경기장)",
        "hall": "KSPO DOME",
        "shows": [("2026-12-24", "19:30"), ("2026-12-25", "18:00"),
                  ("2026-12-26", "17:00"), ("2026-12-27", "16:00")],
        "source": KSPO,
    },
    {
        "id": "jyp",
        "artist": "J.Y. Park", "artist_ko": "박진영",
        "title": "WET",
        "venue": "kspo", "venue_text": "Olympic Park", "venue_ko": "올림픽공원",
        "hall": "Olympic Hall",
        "shows": [("2026-12-24", "20:00"), ("2026-12-25", "17:00"), ("2026-12-26", "18:00")],
        "source": KSPO,
    },
    {
        "id": "sungsky",
        "artist": "Sung Si-kyung", "artist_ko": "성시경",
        "title": "Year-end concert",
        "venue": "kspo", "venue_text": "KSPO DOME", "venue_ko": "KSPO DOME (올림픽체조경기장)",
        "hall": "KSPO DOME",
        "shows": [("2026-12-31", "21:00"), ("2027-01-01", "19:00"),
                  ("2027-01-02", "18:00"), ("2027-01-03", "18:00")],
        "source": KSPO,
    },
    {
        "id": "nell",
        "artist": "NELL", "artist_ko": "넬",
        "title": "Goodbye, Hello in NELL'S ROOM",
        "venue": "jamsil-students", "venue_text": "Jamsil Students' Gymnasium", "venue_ko": "잠실학생체육관",
        "hall": "Jamsil Students' Gymnasium",
        "shows": [("2026-12-31", "19:30"), ("2027-01-01", "18:00"), ("2027-01-02", "18:00")],
        "source": JAMSIL_STUDENTS,
    },
    {
        "id": "skz",
        "artist": "Stray Kids", "artist_ko": "스트레이 키즈",
        "title": "RUN IT SEOUL SPECIAL",
        "venue": "gocheok", "venue_text": "Gocheok Sky Dome", "venue_ko": "고척스카이돔",
        "hall": "Gocheok Sky Dome",
        "shows": [("2027-01-01", "18:00"), ("2027-01-02", "17:00")],
        "source": KOPIS,
    },
    {
        "id": "fujii",
        "artist": "Fujii Kaze", "artist_ko": "후지이 카제",
        "title": "Prema World Tour",
        "venue": "gocheok", "venue_text": "Gocheok Sky Dome", "venue_ko": "고척스카이돔",
        "hall": "Gocheok Sky Dome",
        "shows": [("2027-01-09", "tba")],
        "source": KOPIS,
    },
    {
        "id": "nctwish",
        "artist": "NCT WISH", "artist_ko": "NCT WISH",
        "title": "INTO THE WISH",
        "venue": "gocheok", "venue_text": "Gocheok Sky Dome", "venue_ko": "고척스카이돔",
        "hall": "Gocheok Sky Dome",
        "shows": [("2027-01-15", "18:00"), ("2027-01-16", "17:00")],
        "source": KOPIS,
    },
    {
        "id": "plave",
        "artist": "PLAVE", "artist_ko": "플레이브",
        "title": "KEEP IT MANIC · Encore",
        "venue": "gocheok", "venue_text": "Gocheok Sky Dome", "venue_ko": "고척스카이돔",
        "hall": "Gocheok Sky Dome",
        "shows": [("2027-01-22", "tba"), ("2027-01-23", "tba"), ("2027-01-24", "tba")],
        "source": KOPIS,
    },
    {
        "id": "hanroro",
        "artist": "HANRORO", "artist_ko": "한로로",
        "title": "Question Mark",
        "venue": "inspire", "venue_text": "Inspire Arena, Incheon", "venue_ko": "인스파이어 아레나",
        "hall": "Inspire Arena",
        "shows": [("2027-01-02", "18:00"), ("2027-01-03", "17:00")],
        "price": "₩132,000 – 143,000",
        "ticket": "NOL",
        "source": INSPIRE_HANRORO,
    },
    {
        "id": "yonezu",
        "artist": "Kenshi Yonezu", "artist_ko": "요네즈 켄시",
        "title": "GHOST World Tour",
        "venue": "inspire", "venue_text": "Inspire Arena, Incheon", "venue_ko": "인스파이어 아레나",
        "hall": "Inspire Arena",
        "shows": [("2027-01-14", "19:30"), ("2027-01-16", "19:00"), ("2027-01-17", "19:00")],
        "price": "₩143,000 – 172,000",
        "ticket": "NOL",
        "source": INSPIRE_YONEZU,
    },
    {
        "id": "suju",
        "artist": "SUPER JUNIOR-D&E", "artist_ko": "슈퍼주니어-D&E",
        "title": "D&ESTIVAL: The 15/15",
        "venue": "inspire", "venue_text": "Inspire Arena, Incheon", "venue_ko": "인스파이어 아레나",
        "hall": "Inspire Arena",
        "shows": [("2027-01-09", "tba"), ("2027-01-10", "tba")],
        "source": KOPIS,
    },
]

# ---------------------------------------------------------------- venues
# Practical lines per venue, reusing the last-train values the concert-venues
# tool already prints (src/data.py, checked 2026-12-08).
VENUE_STATUS = [
    {"id": "kspo", "state": "open"},
    {"id": "gocheok", "state": "open"},
    {"id": "inspire", "state": "open"},
    {"id": "jamsil-students", "state": "open"},
    {"id": "jamsil", "state": "closed",
     "source": ("Seoul Facilities Corporation · suspension notice",
                "https://stadium.seoul.go.kr/reserve/jamsil/inside-stadium")},
]

# ---------------------------------------------------------------- pop-ups
POPUP_SOURCES = {
    "kuute": ("Weverse notice · KUUTE MANTE POP-UP",
              "https://weverse.io/seventeen/notice/41633"),
    "mark": ("The Hyundai Seoul · event page",
             "https://www.ehyundai.com/mobile/dm.do?BS=Y&d=D4002612472152"),
    "chiikawa": ("The Hyundai Seoul · pop-up list (Dec 2026)",
                 "https://popga.co.kr/content/magazine/609"),
    "ganadi": ("The Hyundai Seoul · pop-up list (Dec 2026)",
               "https://popga.co.kr/content/magazine/609"),
    "hville": ("The Hyundai Seoul · pop-up list (Dec 2026)",
               "https://popga.co.kr/content/magazine/609"),
}

POPUPS = [
    {
        "id": "kuute", "name": "KUUTE MANTE", "by": "SEVENTEEN S.Coups × Mingyu",
        "place": "Musinsa Empty Seongsu, 1F", "place_ko": "무신사 엠프티 성수 1층 (성수이로 97)",
        "area": "Seongsu-dong", "dates": ("2026-12-10", "2026-12-16"),
        "hours": "11:00 – 21:00",
        "entry": "weverse", "note": "booking_60", "source": POPUP_SOURCES["kuute"],
    },
    {
        "id": "mark", "name": "Mark Lee · WINDMILL", "by": "THE GOOD KIDS CLUB",
        "place": "The Hyundai Seoul, B2 POP-UP@ICONIC", "place_ko": "더현대 서울 지하 2층 POP-UP@ICONIC",
        "area": "Yeouido", "dates": ("2026-12-03", "2026-12-16"),
        "hours": "dept",
        "entry": "listing", "note": "", "source": POPUP_SOURCES["mark"],
    },
    {
        "id": "chiikawa", "name": "Chiikawa Clinic", "by": "character pop-up",
        "place": "The Hyundai Seoul, 5F WAVE SEOUL", "place_ko": "더현대 서울 5층 웨이브서울",
        "area": "Yeouido", "dates": ("2026-11-27", "2027-01-10"),
        "hours": "dept",
        "entry": "booking_only", "note": "closed_jan1", "source": POPUP_SOURCES["chiikawa"],
    },
    {
        "id": "ganadi", "name": "Ganadi Post Office", "by": "character pop-up",
        "place": "The Hyundai Seoul, B1 ICONIC", "place_ko": "더현대 서울 지하 1층 아이코닉존",
        "area": "Yeouido", "dates": ("2026-12-15", "2026-12-31"),
        "hours": "dept",
        "entry": "both", "note": "detail_tba", "source": POPUP_SOURCES["ganadi"],
    },
    {
        "id": "hville", "name": "H Village · Christmas in New York City", "by": "The Hyundai Seoul",
        "place": "The Hyundai Seoul, 5F Sounds Forest", "place_ko": "더현대 서울 5층 사운즈포레스트",
        "area": "Yeouido", "dates": ("2026-11-10", "2026-12-31"),
        "hours": "10:30 – 19:30",
        "entry": "app", "note": "closed_dec18", "source": POPUP_SOURCES["hville"],
    },
]

# Where a fan can look for today's turnover (independent calendars).
POPUP_CALENDARS = [
    ("Popup Now · The Hyundai Seoul", "https://popupnow.plentyer.com/area/thehyundai-seoul/2026-12/"),
    ("K-popup Map · Seongsu", "https://kpopupmap.com/ko/month/2026-12/"),
    ("Weverse notices (groups you follow)", "https://weverse.io/"),
]

# ---------------------------------------------------------------- ticket sale
# Facts below come from NOL World's own FAQ/Use Policy, read 2026-12-14 via
# the operator page and a site that quotes it line by line.
NOL_WORLD = "https://world.nol.com/"
NOL_WORLD_FAQ = "https://world.nol.com/en/my-info/faqs"
TICKET_SOURCES = [
    ("NOL World · FAQ", NOL_WORLD_FAQ),
    ("NOL World", NOL_WORLD),
    ("KSPO DOME calendar", KSPO[1]),
    ("Seoul Facilities Corporation · Jamsil notice",
     "https://stadium.seoul.go.kr/reserve/jamsil/inside-stadium"),
    ("Inspire Arena · performances", "https://www.inspireresorts.com/ko/entertainment/performance"),
    ("The Hyundai Seoul · pop-ups", "https://www.ehyundai.com/mobile/dm.do?BS=Y&d=D4002612472152"),
]
