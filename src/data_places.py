# -*- coding: utf-8 -*-
"""Data for the live-Korea widget and the taxi card / fare tool.

Taxi tariffs are the published mid-size (중형) meter rates of each city,
checked on 2026-12-08:
  Seoul   — Seoul Metropolitan Government price information (sftc.seoul.go.kr),
            in force since 2023-02-01.
  Busan   — Busan taxi association rate notice (bstaxi.co.kr), since 2023-06-01.
  Incheon — Incheon city notice, since 2023-07-01.
  Jeju    — Jeju province notice, since 2024-07-01 (over-20 km distance rate 120).

Night surcharge windows are half-open [start, end); end earlier than start
means the window crosses midnight.

Seoul publishes its night bands as their own meter rates, not as a percentage
of the day fare: 22–23 and 02–04 = base 5,800 won / 120 won per 131 m (20%),
23–02 = base 6,700 won / 140 won per 131 m (40%), rounded to the nearest 10
won. So a 5 km ride at 23:30 is 6,700 + 26 x 140 = 10,340 won, where
7,400 x 1.4 = 10,360 is the arithmetic of the percentage alone. Those windows
carry the night base and night step as a fourth and fifth value:
(start, end, surcharge, night_base, night_per_won). Incheon, Busan and Jeju
add the night percentage to the meter fare, so their windows stay 3-tuples.
(check: Seoul Metropolitan Government taxi fares, news.seoul.go.kr/traffic/archives/1659,
updated 2026-10-14; Incheon incheon.go.kr/traffic/TR010201; Busan bstaxi.co.kr;
Jeju jeju.go.kr/traffic/bus/taxifee.htm; checked 2026-12-26)

Place coordinates come from OpenStreetMap (© OpenStreetMap contributors, ODbL);
distances in the tool are straight-line × 1.3, so they are labelled estimates.
"""
from __future__ import annotations

# ---------------------------------------------------------------- taxi tariffs
TAXI_CITIES = {
    "seoul": {
        "base": 4_800, "base_km": 1.6, "per_m": 131, "per_won": 100,
        "time_sec": 30, "time_won": 100,
        "night": [("22:00", "23:00", 0.20, 5_800, 120),
                  ("23:00", "02:00", 0.40, 6_700, 140),
                  ("02:00", "04:00", 0.20, 5_800, 120)],
    },
    "incheon": {
        "base": 4_800, "base_km": 1.6, "per_m": 135, "per_won": 100,
        "time_sec": 33, "time_won": 100,
        "night": [("22:00", "23:00", 0.20), ("23:00", "02:00", 0.40), ("02:00", "04:00", 0.20)],
    },
    "busan": {
        "base": 4_800, "base_km": 2.0, "per_m": 132, "per_won": 100,
        "time_sec": 33, "time_won": 100,
        "night": [("23:00", "00:00", 0.20), ("00:00", "02:00", 0.30), ("02:00", "04:00", 0.20)],
    },
    "jeju": {
        "base": 4_300, "base_km": 2.0, "per_m": 126, "per_won": 100,
        "time_sec": 31, "time_won": 100,
        "night": [("23:00", "04:00", 0.20)],
    },
}
CITY_ORDER = ["seoul", "incheon", "busan", "jeju"]

# ---------------------------------------------------------------- places
# area = the city whose meter applies when you start there.
# addr_ko = Korean road-name address shown on the driver card.
TAXI_PLACES = [
    # ---- Seoul
    {"id": "gyeongbokgung", "en": "Gyeongbokgung Palace", "ko": "경복궁", "addr": "종로구 사직로 161",
     "area": "seoul", "kind": "palace", "lat": 37.57975, "lon": 126.97668},
    {"id": "changdeokgung", "en": "Changdeokgung Palace", "ko": "창덕궁", "addr": "종로구 율곡로 99",
     "area": "seoul", "kind": "palace", "lat": 37.58239, "lon": 126.99170},
    {"id": "bukchon", "en": "Bukchon Hanok Village", "ko": "북촌한옥마을", "addr": "종로구 계동길 37",
     "area": "seoul", "kind": "street", "lat": 37.58239, "lon": 126.98586},
    {"id": "insadong", "en": "Insadong", "ko": "인사동", "addr": "종로구 인사동길",
     "area": "seoul", "kind": "street", "lat": 37.57165, "lon": 126.98642},
    {"id": "myeongdong", "en": "Myeongdong", "ko": "명동", "addr": "중구 명동길",
     "area": "seoul", "kind": "street", "lat": 37.56131, "lon": 126.98509},
    {"id": "namsan_tower", "en": "N Seoul Tower", "ko": "남산서울타워", "addr": "용산구 남산공원길 105",
     "area": "seoul", "kind": "landmark", "lat": 37.55127, "lon": 126.98830},
    {"id": "ddp", "en": "Dongdaemun Design Plaza", "ko": "동대문디자인플라자", "addr": "중구 을지로 281",
     "area": "seoul", "kind": "landmark", "lat": 37.56707, "lon": 127.00990},
    {"id": "gwangjang", "en": "Gwangjang Market", "ko": "광장시장", "addr": "종로구 창경궁로 88",
     "area": "seoul", "kind": "market", "lat": 37.56949, "lon": 126.99786},
    {"id": "hongdae", "en": "Hongdae", "ko": "홍대입구", "addr": "마포구 양화로 160",
     "area": "seoul", "kind": "street", "lat": 37.55727, "lon": 126.92382},
    {"id": "yeonnam", "en": "Yeonnam-dong", "ko": "연남동", "addr": "마포구 동교로 254",
     "area": "seoul", "kind": "street", "lat": 37.56266, "lon": 126.92261},
    {"id": "gangnam", "en": "Gangnam Station", "ko": "강남역", "addr": "강남구 강남대로 396",
     "area": "seoul", "kind": "station", "lat": 37.50023, "lon": 127.02681},
    {"id": "coex", "en": "COEX Mall", "ko": "코엑스", "addr": "강남구 영동대로 513",
     "area": "seoul", "kind": "mall", "lat": 37.51187, "lon": 127.05911},
    {"id": "lotte_world", "en": "Lotte World Mall", "ko": "롯데월드몰", "addr": "송파구 올림픽로 300",
     "area": "seoul", "kind": "mall", "lat": 37.51374, "lon": 127.10425},
    {"id": "jamsil_arena", "en": "Jamsil Indoor Stadium", "ko": "잠실실내체육관", "addr": "송파구 올림픽로 25",
     "area": "seoul", "kind": "venue", "lat": 37.51250, "lon": 127.07520},
    {"id": "kspo", "en": "KSPO DOME", "ko": "올림픽체조경기장", "addr": "송파구 올림픽로 424",
     "area": "seoul", "kind": "venue", "lat": 37.51922, "lon": 127.12747},
    {"id": "gocheok", "en": "Gocheok Sky Dome", "ko": "고척스카이돔", "addr": "구로구 경인로 430",
     "area": "seoul", "kind": "venue", "lat": 37.49819, "lon": 126.86707},
    {"id": "worldcup_stadium", "en": "Seoul World Cup Stadium", "ko": "서울월드컵경기장", "addr": "마포구 월드컵로 240",
     "area": "seoul", "kind": "venue", "lat": 37.56830, "lon": 126.89725},
    {"id": "seongsu", "en": "Seongsu-dong cafés", "ko": "성수동 카페거리", "addr": "성동구 연무장길",
     "area": "seoul", "kind": "street", "lat": 37.54250, "lon": 127.05570},
    {"id": "itaewon", "en": "Itaewon", "ko": "이태원", "addr": "용산구 이태원로",
     "area": "seoul", "kind": "street", "lat": 37.53450, "lon": 126.99437},
    {"id": "garosu", "en": "Garosu-gil", "ko": "가로수길", "addr": "강남구 압구정로14길",
     "area": "seoul", "kind": "street", "lat": 37.52063, "lon": 127.02317},
    {"id": "lotte_dept", "en": "Lotte Department Store", "ko": "롯데백화점 본점", "addr": "중구 남대문로 81",
     "area": "seoul", "kind": "mall", "lat": 37.56468, "lon": 126.98085},
    {"id": "shinsegae", "en": "Shinsegae Department Store", "ko": "신세계백화점 본점", "addr": "중구 소공로 63",
     "area": "seoul", "kind": "mall", "lat": 37.56092, "lon": 126.98114},
    {"id": "oliveyoung_myeongdong", "en": "Olive Young Myeongdong", "ko": "올리브영 명동", "addr": "중구 명동길 53",
     "area": "seoul", "kind": "mall", "lat": 37.56370, "lon": 126.98500},
    {"id": "noryangjin", "en": "Noryangjin Fish Market", "ko": "노량진수산시장", "addr": "동작구 노들로 674",
     "area": "seoul", "kind": "market", "lat": 37.51472, "lon": 126.93774},
    {"id": "yeouido_park", "en": "Yeouido Hangang Park", "ko": "여의도한강공원", "addr": "영등포구 여의동로 330",
     "area": "seoul", "kind": "park", "lat": 37.52567, "lon": 126.93606},
    {"id": "mangwon", "en": "Mangwon Market", "ko": "망원시장", "addr": "마포구 포은로8길 14",
     "area": "seoul", "kind": "market", "lat": 37.55662, "lon": 126.90605},
    {"id": "ikseondong", "en": "Ikseon-dong", "ko": "익선동", "addr": "종로구 수표로28길",
     "area": "seoul", "kind": "street", "lat": 37.57436, "lon": 126.98978},
    {"id": "seoul_station", "en": "Seoul Station", "ko": "서울역", "addr": "용산구 한강대로 405",
     "area": "seoul", "kind": "station", "lat": 37.55389, "lon": 126.96988},
    {"id": "suseo", "en": "Suseo Station", "ko": "수서역", "addr": "강남구 밤고개로 99",
     "area": "seoul", "kind": "station", "lat": 37.48734, "lon": 127.10169},
    {"id": "hybe", "en": "HYBE headquarters", "ko": "하이브", "addr": "용산구 한강대로 42",
     "area": "seoul", "kind": "landmark", "lat": 37.52458, "lon": 126.96421},
    {"id": "city_hall", "en": "Seoul City Hall", "ko": "서울시청", "addr": "중구 세종대로 110",
     "area": "seoul", "kind": "landmark", "lat": 37.56679, "lon": 126.97842},
    {"id": "gimpo_airport", "en": "Gimpo Airport", "ko": "김포국제공항", "addr": "강서구 하늘길 76",
     "area": "seoul", "kind": "airport", "lat": 37.55901, "lon": 126.79424},
    # ---- Incheon
    {"id": "icn_t1", "en": "Incheon Airport T1", "ko": "인천공항 제1터미널", "addr": "영종구 공항로 272",
     "area": "incheon", "kind": "airport", "lat": 37.44957, "lon": 126.45212},
    {"id": "icn_t2", "en": "Incheon Airport T2", "ko": "인천공항 제2터미널", "addr": "영종구 제2터미널대로 446",
     "area": "incheon", "kind": "airport", "lat": 37.46804, "lon": 126.43486},
    {"id": "inspire", "en": "Inspire Arena", "ko": "인스파이어 아레나", "addr": "영종구 공항문화로 127",
     "area": "incheon", "kind": "venue", "lat": 37.46678, "lon": 126.39064},
    # ---- Busan
    {"id": "haeundae", "en": "Haeundae Beach", "ko": "해운대해수욕장", "addr": "해운대구 해운대해변로 264",
     "area": "busan", "kind": "beach", "lat": 35.15870, "lon": 129.16040},
    {"id": "gwangalli", "en": "Gwangalli Beach", "ko": "광안리해수욕장", "addr": "수영구 광안해변로 219",
     "area": "busan", "kind": "beach", "lat": 35.15089, "lon": 129.11678},
    {"id": "jagalchi", "en": "Jagalchi Market", "ko": "자갈치시장", "addr": "중구 자갈치해안로 52",
     "area": "busan", "kind": "market", "lat": 35.09574, "lon": 129.02512},
    {"id": "gamcheon", "en": "Gamcheon Culture Village", "ko": "감천문화마을", "addr": "사하구 감내2로 203",
     "area": "busan", "kind": "landmark", "lat": 35.09634, "lon": 129.00879},
    {"id": "busan_station", "en": "Busan Station", "ko": "부산역", "addr": "동구 중앙대로 206",
     "area": "busan", "kind": "station", "lat": 35.11555, "lon": 129.04259},
    {"id": "seomyeon", "en": "Seomyeon Station", "ko": "서면역", "addr": "부산진구 중앙대로 730",
     "area": "busan", "kind": "station", "lat": 35.15732, "lon": 129.05948},
    {"id": "huinyeoul", "en": "Huinnyeoul Culture Village", "ko": "흰여울문화마을", "addr": "영도구 흰여울길 379",
     "area": "busan", "kind": "landmark", "lat": 35.07740, "lon": 129.04565},
    {"id": "gukje", "en": "Gukje Market", "ko": "국제시장", "addr": "중구 중구로 42",
     "area": "busan", "kind": "market", "lat": 35.10116, "lon": 129.02819},
    # ---- Jeju
    {"id": "jeju_airport", "en": "Jeju Airport", "ko": "제주국제공항", "addr": "제주시 공항로 2",
     "area": "jeju", "kind": "airport", "lat": 33.50707, "lon": 126.49164},
    {"id": "seongsan", "en": "Seongsan Ilchulbong", "ko": "성산일출봉", "addr": "서귀포시 성산읍 일출로 284-12",
     "area": "jeju", "kind": "landmark", "lat": 33.45889, "lon": 126.94082},
    {"id": "hamdeok", "en": "Hamdeok Beach", "ko": "함덕해수욕장", "addr": "제주시 조천읍 조함해안로 525",
     "area": "jeju", "kind": "beach", "lat": 33.54319, "lon": 126.66988},
    {"id": "jungmun", "en": "Jungmun Saekdal Beach", "ko": "중문색달해변", "addr": "서귀포시 중문관광로72번길 100",
     "area": "jeju", "kind": "beach", "lat": 33.24480, "lon": 126.41060},
    {"id": "seogwipo_market", "en": "Seogwipo Olle Market", "ko": "서귀포매일올레시장", "addr": "서귀포시 중앙로62번길 18",
     "area": "jeju", "kind": "market", "lat": 33.25018, "lon": 126.56357},
    {"id": "osulloc", "en": "Osulloc Tea Museum", "ko": "오설록 티뮤지엄", "addr": "서귀포시 안덕면 신화역사로 15",
     "area": "jeju", "kind": "landmark", "lat": 33.30590, "lon": 126.28950},
    {"id": "aewol", "en": "Aewol Handam Beach", "ko": "애월 한담해변", "addr": "제주시 애월읍 한담해안로",
     "area": "jeju", "kind": "beach", "lat": 33.46300, "lon": 126.31800},
]

# ---------------------------------------------------------------- live data
LIVE_CITIES = [
    {"id": "seoul", "lat": 37.5665, "lon": 126.9780},
    {"id": "busan", "lat": 35.1796, "lon": 129.0756},
    {"id": "jeju", "lat": 33.4996, "lon": 126.5312},
    {"id": "incheon", "lat": 37.4563, "lon": 126.7052},
]

# 1 KRW = <rate> units. JPY/VND/KRW are shown without decimals.
CURRENCIES = [
    {"code": "USD", "decimals": 2},
    {"code": "JPY", "decimals": 0},
    {"code": "TWD", "decimals": 2},
    {"code": "CNY", "decimals": 2},
    {"code": "EUR", "decimals": 2},
    {"code": "THB", "decimals": 2},
    {"code": "VND", "decimals": 0},
    {"code": "HKD", "decimals": 2},
    {"code": "SGD", "decimals": 2},
    {"code": "PHP", "decimals": 2},
    {"code": "MYR", "decimals": 2},
    {"code": "AUD", "decimals": 2},
    {"code": "GBP", "decimals": 2},
    {"code": "IDR", "decimals": 0},
]

# Typical shelf prices, checked 2026-12-08 (Seoul, tax included).
SHOP_PRICES = [
    {"key": "coffee", "won": 5_000},
    {"key": "mask", "won": 1_500},
    {"key": "taxi_base", "won": 4_800},
    {"key": "convenience_lunch", "won": 6_500},
]

# PM2.5 grades used by Korea's air quality service (㎍/m³, 24-hour average)
PM25_GRADES = [(15, "good"), (35, "moderate"), (75, "bad"), (10_000, "very_bad")]
