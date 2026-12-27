#!/usr/bin/env python3
"""Python unit tests: refund table, transit math, airport data, course data,
and content key parity across the seven languages."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import data  # noqa: E402
from content import en, ja, zh_tw, zh_cn, ko  # noqa: E402
from content import es, id as id_c  # noqa: E402
from content.additions import ADD  # noqa: E402
from content.additions_zh import ADD_ZH  # noqa: E402
from content.newtools import NT  # noqa: E402
from content.emergency_tool import EMG  # noqa: E402
from content.numbers_tool import NUM  # noqa: E402
from content.slim import SLIM  # noqa: E402
from content.trim import TRIM  # noqa: E402
from content.kpop_hub import HUB  # noqa: E402
from content.trust import TRUST  # noqa: E402

fails: list[str] = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def refund_for(amount: int) -> int:
    if amount < data.REFUND_MIN:
        return 0
    if amount >= data.REFUND_BIG:
        return math.floor(amount / 11 * 0.9 / 100) * 100
    for lo, hi, refund in data.REFUND_TABLE:
        if lo <= amount < hi:
            return refund
    return 0


def deep_merge(a, b):
    out = dict(a)
    for k, v in b.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def diff_keys(a, b, path="") -> list[str]:
    out = []
    for k in a:
        if k not in b:
            out.append(f"{path}.{k} missing")
        elif isinstance(a[k], dict) and isinstance(b[k], dict):
            out += diff_keys(a[k], b[k], f"{path}.{k}")
    return out


# ---------------------------------------------------------------- refund table
check(len(data.REFUND_TABLE) == 80, f"refund bands {len(data.REFUND_TABLE)} != 80")
check(data.REFUND_TABLE[0][0] == 15_000, "first band must start at 15,000")
check(data.REFUND_TABLE[-1][1] == 6_000_000, "last band must end at 6,000,000")
for i in range(1, len(data.REFUND_TABLE)):
    check(data.REFUND_TABLE[i][0] == data.REFUND_TABLE[i - 1][1], f"band {i} not contiguous")
for i in range(1, len(data.REFUND_TABLE)):
    check(data.REFUND_TABLE[i][2] >= data.REFUND_TABLE[i - 1][2], f"refund decreases at band {i}")

vectors = {
    0: 0, 14_999: 0, 15_000: 1_000, 29_999: 1_000, 30_000: 2_000, 49_999: 2_000,
    50_000: 3_000, 74_999: 3_000, 75_000: 5_000, 99_999: 5_000, 100_000: 7_000,
    124_999: 7_000, 200_000: 12_000, 500_000: 35_000, 999_999: 68_000,
    1_000_000: 75_000, 5_999_999: 480_000, 6_000_000: 490_900, 10_000_000: 818_100,
}
for amount, want in vectors.items():
    got = refund_for(amount)
    check(got == want, f"refund_for({amount:,}) = {got:,}, want {want:,}")

check(data.INSTANT_MAX_RECEIPT == 1_000_000, "instant receipt cap")
check(round(100_000 / 11) == 9_091, "VAT inside 100,000")

# ---------------------------------------------------------------- transit
PASS = data.CLIMATE_PASS
FARE = data.SUBWAY_FARE


def best_pass(days, rides):
    best = None
    for p in (1, 2, 3, 5, 7):
        extra = max(0, days - p)
        cost = PASS[p] + extra * rides * FARE
        if best is None or cost < best[0]:
            best = (cost, p, extra)
    return best


def transit(days, rides, airport=False, have_card=False):
    pass_cost, p, extra = best_pass(days, rides)
    card = 0 if have_card else data.CLIMATE_CARD_PRICE
    air = data.AREX_T1_SEOUL * 2 if airport else 0
    climate = pass_cost + card + air
    tmoney = days * rides * FARE + card + air
    return climate, tmoney, p


check(transit(3, 4) == (13_000, 21_600, 3), f"transit 3d/4 {transit(3, 4)}")
check(transit(2, 3, have_card=True)[:2] == (8_000, 9_300), f"transit 2d/3 card {transit(2, 3, True, True)}")
check(transit(1, 2)[:2] == (8_000, 6_100), f"transit 1d/2 {transit(1, 2)}")
check(transit(7, 4, airport=True)[:2] == (32_500, 55_900), f"transit 7d/4/air {transit(7, 4, True)}")
check(transit(4, 5)[2] == 5, "4 days / 5 rides should prefer the 5-day pass")
check(transit(4, 2)[2] == 3, "4 days / 2 rides should prefer the 3-day pass plus one paid day")

# ---------------------------------------------------------------- airport
check(len(data.AIRPORT_AREAS) == 5, "five airport areas")
for a in data.AIRPORT_AREAS:
    lo, hi = a["taxi"]
    check(lo < hi, f"taxi range {a['id']}")
    check(50 <= a["arex_min"] <= 120, f"arex minutes {a['id']}")
check(data.AREX_LAST["T1"] == "23:38" and data.AREX_LAST["T2"] == "23:32", "AREX last trains")

# ---------------------------------------------------------------- courses
check(len(data.COURSES) == 9, f"{len(data.COURSES)} courses")
ids = [c["id"] for c in data.COURSES]
check(len(ids) == len(set(ids)), "duplicate course id")
for c in data.COURSES:
    check(c["region"] in ("seoul", "busan", "jeju", "gyeongju"), f"bad region {c['id']}")
    check(c["theme"] in ("kpop", "food", "palace", "shopping"), f"bad theme {c['id']}")
    check(c["days"] in ("half", "1d", "2-3d", "4d"), f"bad duration {c['id']}")
    check(len(c["stops"]) >= 3, f"too few stops {c['id']}")
    for st in c["stops"]:
        check(len(st) == 5, f"stop tuple {c['id']}")

# ---------------------------------------------------------------- content parity
MERGED = {
    "en": deep_merge(deep_merge(deep_merge(deep_merge(deep_merge(en.C, ADD["en"]), NT["en"]), EMG["en"]), TRIM["en"]), NUM["en"]),
    "ja": deep_merge(deep_merge(deep_merge(deep_merge(deep_merge(ja.C, ADD["ja"]), NT["ja"]), EMG["ja"]), TRIM["ja"]), NUM["ja"]),
    "zh-tw": deep_merge(deep_merge(deep_merge(deep_merge(deep_merge(zh_tw.C, ADD_ZH["zh-tw"]), NT["zh-tw"]), EMG["zh-tw"]), TRIM["zh-tw"]), NUM["zh-tw"]),
    "zh-cn": deep_merge(deep_merge(deep_merge(deep_merge(deep_merge(zh_cn.C, ADD_ZH["zh-cn"]), NT["zh-cn"]), EMG["zh-cn"]), TRIM["zh-cn"]), NUM["zh-cn"]),
    "ko": deep_merge(deep_merge(deep_merge(deep_merge(ko.C, NT["ko"]), EMG["ko"]), TRIM["ko"]), NUM["ko"]),
}
for _code, _merged in MERGED.items():
    _merged["slim"] = SLIM[_code]
    _merged["kpop"] = HUB[_code]
    if _code in TRUST:
        _merged.update(deep_merge(_merged, TRUST[_code]))


def localize(base, table):
    """Same dotted-path copy build.py makes: es/id are written as a path → copy
    table over the English tree."""
    import copy
    out = copy.deepcopy(base)
    for dotted, value in table.items():
        parts = dotted.split(".")
        cur = out
        for part in parts[:-1]:
            cur = cur[int(part)] if isinstance(cur, list) else cur[part]
        last = parts[-1]
        if isinstance(cur, list):
            cur[int(last)] = value
        else:
            cur[last] = value
    return out


MERGED["es"] = localize(MERGED["en"], es.T)
MERGED["id"] = localize(MERGED["en"], id_c.T)
for code in ("es", "id", "ja", "zh-tw", "zh-cn", "ko"):
    missing = diff_keys(MERGED["en"], MERGED[code])
    check(not missing, f"{code}: {len(missing)} missing keys, first: {missing[:5]}")


def leaf_paths(obj, prefix=""):
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            out += leaf_paths(v, f"{prefix}.{k}" if prefix else str(k))
    elif isinstance(obj, (list, tuple)):
        out.append(prefix)
    else:
        out.append(prefix)
    return out


# es / id: every English leaf has to be written, not left in English. A missing
# path silently falls back to English at build time, so it fails here instead.
for code, table in (("es", es.T), ("id", id_c.T)):
    base_paths = [p for p in leaf_paths(MERGED["en"])
                  if p not in ("lang", "html_lang", "native", "og_locale")]
    untranslated = [p for p in base_paths if p not in table]
    check(not untranslated,
          f"{code}: {len(untranslated)} paths left in English, first: {untranslated[:6]}")

for code, C in MERGED.items():
    for t in data.ALL_TOOLS:
        check(t in C["tools"], f"{code}: tool {t} missing")
        check(len(C["tools"][t]["summary"]) == 3, f"{code}/{t}: summary not 3 lines")
        check(len(C["tools"][t]["faq"]) >= 3, f"{code}/{t}: faq short")
    for g in data.ALL_GUIDES:
        check(g in C["guides"], f"{code}: guide {g} missing")
        check(len(C["guides"][g]["summary"]) == 3, f"{code}/{g}: summary not 3 lines")
        limit = 2000 if code == "en" else 1200
        check(len(C["guides"][g]["body"]) > limit, f"{code}/{g}: body too short")
    for c in data.COURSES:
        item = C["courses"]["items"].get(c["id"])
        check(item and item.get("title") and item.get("summary"), f"{code}: course {c['id']} copy missing")

# card copy must stay short enough to scan: one line, no full sentences
for code, C in MERGED.items():
    limit = 46 if code == "en" else (34 if code in ("es", "id") else 28)
    for t in data.ALL_TOOLS:
        line = C["tools"][t]["oneline"]
        check(len(line) <= limit, f"{code}/{t}: oneline {len(line)} chars > {limit}: {line!r}")
        check(not line.rstrip().endswith("."), f"{code}/{t}: oneline is a sentence")
    for g in data.ALL_GUIDES:
        line = C["guides"][g]["oneline"]
        check(len(line) <= limit, f"{code}/{g}: oneline {len(line)} chars > {limit}: {line!r}")
    check(len(C["home"]["lede"]) <= (60 if code == "en" else 40), f"{code}: hero lede too long")

# the bottom tab bar and slim home read from these keys in every language
for code, C in MERGED.items():
    for key in ("tabbar_label", "tab_more", "more_title", "more_install_note", "courses_slim_h",
                "courses_all", "guides_card_cta", "feedback_card_title", "feedback_card_body"):
        check(bool(C["slim"].get(key)), f"{code}: slim.{key} missing")

# sponsor slots stay disabled and empty
check(all(not s["enabled"] for s in data.SPONSORS), "sponsor enabled unexpectedly")
check(data.sponsors_for("seoul", "food", "mid") == [], "sponsor match leaked")

# ---------------------------------------------------------------- taxi tariffs
check(set(data.TAXI_CITIES) == {"seoul", "incheon", "busan", "jeju"}, "taxi cities")
for cid, t in data.TAXI_CITIES.items():
    check(t["base"] in (4_300, 4_800), f"{cid}: base fare {t['base']}")
    check(1.0 <= t["base_km"] <= 2.5, f"{cid}: base distance")
    check(120 <= t["per_m"] <= 140, f"{cid}: per-metre rate")
    check(t["night"], f"{cid}: no night window")
    for w in t["night"]:
        check(len(w) in (3, 5) and 0 < w[2] <= 0.5, f"{cid}: night window {w}")
        if len(w) == 5:
            check(w[3] > t["base"] and w[4] > t["per_won"], f"{cid}: night meter {w}")
check(data.TAXI_CITIES["seoul"]["night"][1][2] == 0.40, "Seoul 23-02 surcharge must be 40%")
# Seoul publishes its own night meter (2023-02-01): base 5,800 / 6,700 won,
# distance 120 / 140 won per 131 m — 5 km at 23:30 = 6,700 + 26 x 140 = 10,340.
_s20 = data.TAXI_CITIES["seoul"]["night"][0]
_s40 = data.TAXI_CITIES["seoul"]["night"][1]
check(len(_s20) == 5 and _s20[3:] == (5_800, 120), f"Seoul 20% night meter {_s20}")
check(len(_s40) == 5 and _s40[3:] == (6_700, 140), f"Seoul 40% night meter {_s40}")


def taxi_fare(city, km, hhmm="12:00"):
    c = data.TAXI_CITIES[city]
    steps = round(max(0, km - c["base_km"]) * 1000 / c["per_m"])
    h, m = map(int, hhmm.split(":"))
    now = h * 60 + m
    win = None
    for w in c["night"]:
        sh, sm = map(int, w[0].split(":"))
        eh, em = map(int, w[1].split(":"))
        s, e = sh * 60 + sm, eh * 60 + em
        inside = (s <= now < e) if s < e else (now >= s or now < e)
        if inside and (win is None or w[2] > win[2]):
            win = w
    if win is None:
        return round((c["base"] + steps * c["per_won"]) / 10) * 10, 0.0
    if len(win) == 5:   # Seoul: the meter switches to its night rates
        return round((win[3] + steps * win[4]) / 10) * 10, win[2]
    return round((c["base"] + steps * c["per_won"]) * (1 + win[2]) / 10) * 10, win[2]


check(taxi_fare("seoul", 4.2) == (6_800, 0.0), f"Seoul 4.2 km day {taxi_fare('seoul', 4.2)}")
check(taxi_fare("seoul", 1.0) == (4_800, 0.0), "Seoul base fare under 1.6 km")
check(taxi_fare("seoul", 5) == (7_400, 0.0), f"Seoul 5 km day {taxi_fare('seoul', 5)}")
check(taxi_fare("seoul", 5, "22:30") == (8_920, 0.20), f"Seoul 5 km 22:30 {taxi_fare('seoul', 5, '22:30')}")
check(taxi_fare("seoul", 5, "23:30") == (10_340, 0.40), f"Seoul 5 km 23:30 {taxi_fare('seoul', 5, '23:30')}")
check(taxi_fare("seoul", 5, "02:30") == (8_920, 0.20), f"Seoul 5 km 02:30 {taxi_fare('seoul', 5, '02:30')}")
check(taxi_fare("seoul", 10, "23:30") == (15_660, 0.40), f"Seoul 10 km 23:30 {taxi_fare('seoul', 10, '23:30')}")
check(taxi_fare("seoul", 4.2, "23:30") == (9_500, 0.40), f"Seoul 4.2 km late night {taxi_fare('seoul', 4.2, '23:30')}")
check(taxi_fare("seoul", 10, "02:30")[1] == 0.20, "Seoul 02:30 is a 20% window")
check(taxi_fare("busan", 10, "00:30")[1] == 0.30, "Busan 00:30 is a 30% window")
check(taxi_fare("jeju", 10, "22:00")[1] == 0.0, "Jeju has no surcharge at 22:00")
check(taxi_fare("jeju", 10, "23:30")[1] == 0.20, "Jeju 23:30 is 20%")

check(45 <= len(data.TAXI_PLACES) <= 52, f"{len(data.TAXI_PLACES)} taxi places")
ids = [p["id"] for p in data.TAXI_PLACES]
check(len(ids) == len(set(ids)), "duplicate taxi place id")
areas = {p["area"] for p in data.TAXI_PLACES}
check(areas == {"seoul", "incheon", "busan", "jeju"}, f"place areas {areas}")
for p in data.TAXI_PLACES:
    check(bool(p["ko"]) and bool(p["addr"]), f"{p['id']}: empty Korean name/address")
    check(33.0 <= p["lat"] <= 38.7 and 124.5 <= p["lon"] <= 132.0, f"{p['id']}: coordinate outside Korea")
    check(p["area"] in data.TAXI_CITIES, f"{p['id']}: unknown area")

# Seoul Station to Myeongdong should land inside a plausible taxi distance
st = next(p for p in data.TAXI_PLACES if p["id"] == "seoul_station")
md = next(p for p in data.TAXI_PLACES if p["id"] == "myeongdong")
d_lat = (md["lat"] - st["lat"]) * 111.32
d_lon = (md["lon"] - st["lon"]) * 111.32 * math.cos(math.radians((st["lat"] + md["lat"]) / 2))
km = math.hypot(d_lat, d_lon) * 1.3
check(1.0 <= km <= 4.0, f"Seoul Station > Myeongdong {km:.2f} km")

# ---------------------------------------------------------------- live data
check(len(data.LIVE_CITIES) == 4, "four live cities")
for c in data.LIVE_CITIES:
    check(33.0 <= c["lat"] <= 38.7 and 124.5 <= c["lon"] <= 132.0, f"live city {c['id']} coordinate")
codes = [c["code"] for c in data.CURRENCIES]
for want in ("USD", "JPY", "TWD", "CNY", "EUR", "THB", "VND"):
    check(want in codes, f"currency {want} missing")
check(len(codes) == len(set(codes)), "duplicate currency")
check(len(data.SHOP_PRICES) >= 4, "shop price examples")
check(data.PM25_GRADES[0][0] == 15 and data.PM25_GRADES[1][0] == 35, "PM2.5 grade thresholds")

# footer must stay truthful now that AdSense runs on every page
for code, C in MERGED.items():
    foot = C["common"]["footer_note"]
    check("no ads" not in foot.lower() and "광고도 없" not in foot and "広告なし" not in foot
          and "無廣告" not in foot and "无广告" not in foot, f"{code}: footer still claims no ads")

# ---------------------------------------------------------------- blog posts
# Every published article must quote the same numbers the tools use. If a fare
# or a timetable changes in src/data.py, this fails until the article is updated.
import glob  # noqa: E402
import json  # noqa: E402
import re  # noqa: E402

POSTS = {}
for path in sorted(glob.glob(str(ROOT / "src" / "data" / "blog" / "*.json"))):
    post = json.loads(Path(path).read_text(encoding="utf-8"))
    POSTS[post["slug"]] = post
check(len(POSTS) >= 4, f"blog: {len(POSTS)} posts (want 4+)")
for slug, post in POSTS.items():
    check(re.fullmatch(r"\d{4}-\d{2}-\d{2}", post["publish"]), f"blog {slug}: publish date")
    check({"en", "ja", "zh-tw", "zh-cn", "ko"} <= set(post["langs"]), f"blog {slug}: core languages")
    check(set(post["langs"]) <= {"en", "es", "id", "ja", "zh-tw", "zh-cn", "ko"}, f"blog {slug}: unknown language")
    urls = {tuple(u for _, u in post["langs"][code]["sources"]) for code in post["langs"]}
    check(len(urls) == 1, f"blog {slug}: source URLs differ between languages")
    for code, entry in post["langs"].items():
        check(len(entry["summary"]) == 3, f"blog {slug} [{code}]: 3-line summary")
        check(len(entry["faq"]) >= 3, f"blog {slug} [{code}]: FAQ count")
        check("{{CTA}}" in entry["body"] and "{{FIGURE}}" in entry["body"], f"blog {slug} [{code}]: tokens")
        heads = re.findall(r"<h2 id=['\"]([^'\"]+)", entry["body"])
        check(len(set(heads)) == len(heads), f"blog {slug} [{code}]: duplicate heading ids")

# numbers that must match src/data.py exactly, per published article
AIR = POSTS["incheon-airport-to-seoul-late-night-2026"]["langs"]["en"]["body"]
check(f"{data.AREX_LAST['T1']}" in AIR and f"{data.AREX_LAST['T2']}" in AIR,
      "airport post: AREX last train times drifted from data.py")
check(f"{data.AREX_EXPRESS_LAST}" in AIR, "airport post: express last train drifted")
check(f"{data.AREX_T1_SEOUL:,}" in AIR, "airport post: AREX T1 fare drifted")
check(f"{data.SUBWAY_FARE:,}" in AIR, "airport post: subway fare drifted")
for bus_fare in ("17,000", "18,000"):
    check(bus_fare in AIR, f"airport post: night bus fare {bus_fare} missing")
REF = POSTS["olive-young-tax-refund-instant-vs-airport-2026"]["langs"]["en"]["body"]
check(f"{data.INSTANT_MAX_RECEIPT:,}" in REF, "refund post: instant cap drifted")
check(f"{data.INSTANT_MAX_TRIP:,}" in REF, "refund post: trip cap drifted")
check(f"{data.REFUND_MIN:,}" in REF, "refund post: minimum receipt drifted")
for amount, want in ((50_000, 3_000), (100_000, 7_000), (300_000, 19_000), (500_000, 35_000), (1_000_000, 75_000)):
    check(refund_for(amount) == want, f"refund table: {amount} -> {refund_for(amount)} (article says {want})")
    check(f"{want:,}" in REF, f"refund post: {amount:,} basket refund {want:,} missing")
V = {v["id"]: v for v in data.VENUES}
KPOP = POSTS["kspo-dome-gocheok-last-train-after-concert-2026"]["langs"]["en"]["body"]
for vid in ("kspo", "gocheok"):
    check(V[vid]["last_wd"] in KPOP, f"kpop post: {vid} weekday last train drifted")
    check(V[vid]["last_we"] in KPOP, f"kpop post: {vid} weekend last train drifted")
DAILY = POSTS["korea-daily-budget-cafe-convenience-taxi-2026"]["langs"]["en"]["body"]
check(f"{data.SUBWAY_FARE:,}" in DAILY and f"{data.BUS_FARE:,}" in DAILY,
      "daily post: transit fares drifted from data.py")
check(f"{data.CLIMATE_PASS[1]:,}" in DAILY, "daily post: 1-day pass price drifted")
check(f"{data.TAXI_CITIES['seoul']['base']:,}" in DAILY, "daily post: taxi base fare drifted")
# the sample days must add up
check(4 * data.SUBWAY_FARE + 6500 + 5000 == 17700, "daily post: frugal day arithmetic")
check(data.CLIMATE_PASS[1] + 6500 + 10000 + data.TAXI_CITIES["seoul"]["base"] == 26300,
      "daily post: comfortable day arithmetic")
check(data.AREX_T1_SEOUL + 2 * data.SUBWAY_FARE + 6500 + 5000 == 19350, "daily post: arrival day arithmetic")

# --- 2026-12-09 batch -------------------------------------------------------
# Gimpo: fares come from the AREX station-to-station table (operator source,
# not data.py, because the site has no Gimpo fare field).
GIMPO = POSTS["gimpo-airport-to-seoul-arrival-guide-2026"]["langs"]["en"]["body"]
for fare in ("1,750", "1,650"):
    check(fare in GIMPO, f"gimpo post: airport-train fare {fare} missing")
check(f"{data.SUBWAY_FARE:,}" in GIMPO, "gimpo post: base fare drifted from data.py")
check(f"{data.BUS_FARE:,}" in GIMPO, "gimpo post: bus fare drifted from data.py")
check(f"{data.TAXI_CITIES['seoul']['base']:,}" in GIMPO, "gimpo post: taxi base drifted")
check(f"{data.CLIMATE_PASS[1]:,}" in GIMPO, "gimpo post: 1-day pass drifted")
check(f"{data.TAXI_CITIES['seoul']['per_m']} m" in GIMPO, "gimpo post: per-metre step drifted")

# Climate Card: every break-even and scenario must follow from the pass table.
CLIMATE = POSTS["climate-card-1-3-7-day-breakeven-2026"]["langs"]["en"]["body"]
for days, taps in ((1, 4), (2, 6), (3, 7), (5, 10), (7, 13)):
    price = data.CLIMATE_PASS[days]
    check(-(-price // data.SUBWAY_FARE) == taps, f"climate post: {days}-day break-even math")
    check(f"{price:,}" in CLIMATE, f"climate post: {days}-day price {price:,} missing")
check(f"{data.CLIMATE_CARD_PRICE:,}" in CLIMATE, "climate post: card price drifted")
for taps, pass_days in ((6, 2), (9, 3), (12, 3), (16, 5), (21, 7)):
    tmoney = taps * data.SUBWAY_FARE
    pass_cost = data.CLIMATE_PASS[pass_days] + data.CLIMATE_CARD_PRICE
    check(f"{tmoney:,}" in CLIMATE, f"climate post: T-money total {tmoney:,} missing")
    check(f"{pass_cost:,}" in CLIMATE, f"climate post: pass total {pass_cost:,} missing")

# Where to stay: airport times and taxi ranges must match AIRPORT_AREAS.
STAY = POSTS["myeongdong-vs-hongdae-where-to-stay-2026"]["langs"]["en"]["body"]
AREAS = {a["id"]: a for a in data.AIRPORT_AREAS}
for aid in ("myeongdong", "hongdae"):
    a = AREAS[aid]
    check(f"{a['arex_min']} min" in STAY, f"stay post: {aid} airport-train minutes drifted")
    check(f"{a['bus']}" in STAY and f"{a['bus_min']} min" in STAY, f"stay post: {aid} bus drifted")
    check(f"{a['taxi'][0]:,}" in STAY and f"{a['taxi'][1]:,}" in STAY, f"stay post: {aid} taxi range drifted")
for v in data.VENUES:
    for area in ("myeongdong", "hongdae"):
        minutes, transfers = v["routes"][area]
        check(f"{minutes} min" in STAY, f"stay post: {v['id']} from {area} ({minutes} min) missing")

# Jamsil: last trains, walk time and the three routes come from VENUES.
JAMSIL = POSTS["jamsil-indoor-stadium-concert-guide-2026"]["langs"]["en"]["body"]
J = {v["id"]: v for v in data.VENUES}["jamsil"]
check(J["last_wd"] in JAMSIL or all(t in JAMSIL for t in J["last_wd"].split(" / ")),
      "jamsil post: weekday last train drifted")
check(J["last_we"] in JAMSIL or all(t in JAMSIL for t in J["last_we"].split(" / ")),
      "jamsil post: weekend last train drifted")
check(f"{J['walk']} minutes" in JAMSIL, "jamsil post: walk minutes drifted")
for area, (minutes, _t) in J["routes"].items():
    check(f"{minutes} min" in JAMSIL, f"jamsil post: route to {area} ({minutes} min) missing")
check(f"{data.TAXI_CITIES['seoul']['base']:,}" in JAMSIL, "jamsil post: taxi base drifted")

# T-money post: card price, fares and the single-use surcharge come from data.py.
TMONEY = POSTS["korea-t-money-card-where-to-buy-2026"]["langs"]["en"]["body"]
check(f"{data.TMONEY_CARD_PRICE:,}" in TMONEY, "t-money post: card price drifted")
check(f"{data.SUBWAY_FARE:,}" in TMONEY, "t-money post: subway fare drifted")
check(f"{data.SUBWAY_FARE + 100:,}" in TMONEY, "t-money post: single-use fare drifted")
check(f"{data.BUS_FARE:,}" in TMONEY, "t-money post: bus fare drifted")
check("90,000" in TMONEY and "500,000" in TMONEY, "t-money post: top-up limits drifted")
check(f"{data.AREX_T1_SEOUL:,}" in TMONEY, "t-money post: AREX T1 fare drifted")
check(f"{data.AREX_T2_SEOUL:,}" in TMONEY, "t-money post: AREX T2 fare drifted")
check(f"{data.AREX_EXPRESS:,}" in TMONEY, "t-money post: express fare drifted")

# Refund post: the caps and the customs threshold come from data.py.
REFUND2 = POSTS["korea-tax-refund-gimpo-vs-incheon-2026"]["langs"]["en"]["body"]
check(f"{data.REFUND_MIN:,}" in REFUND2, "refund post: minimum receipt drifted")
check(f"{data.INSTANT_MAX_RECEIPT:,}" in REFUND2, "refund post: instant cap drifted")
check(f"{data.INSTANT_MAX_TRIP:,}" in REFUND2, "refund post: trip cap drifted")
check(f"{data.DOWNTOWN_MAX_RECEIPT:,}" in REFUND2, "refund post: downtown cap drifted")
check(f"{data.CUSTOMS_CHECK_REFUND:,}" in REFUND2, "refund post: customs threshold drifted")
for amount in (100_000, 300_000, 1_000_000):
    check(f"{refund_for(amount):,}" in REFUND2, f"refund post: {amount:,} refund missing")

# Inspire Arena: last departures and the venue routes come from data.py.
INSPIRE = POSTS["inspire-arena-incheon-concert-transfer-2026"]["langs"]["en"]["body"]
check(data.AREX_LAST["T2"] in INSPIRE, "inspire post: AREX T2 last train drifted")
check(data.AREX_LAST["T1"] in INSPIRE, "inspire post: AREX T1 last train drifted")
check(data.AREX_EXPRESS_LAST in INSPIRE, "inspire post: express last train drifted")
I = {v["id"]: v for v in data.VENUES}["inspire"]
check("23:30" in INSPIRE, "inspire post: shuttle last departure drifted")
for area, (minutes, _t) in I["routes"].items():
    check(f"{minutes} min" in INSPIRE or f"{minutes} minutes" in INSPIRE,
          f"inspire post: route to {area} ({minutes} min) missing")
check("70,000" in INSPIRE and "90,000" in INSPIRE, "inspire post: taxi range drifted")

# Seongsu post: fares and shelf prices come from data.py.
SEONG = POSTS["seoul-cafe-study-spots-seongsu-2026"]["langs"]["en"]["body"]
PRICES = {p["key"]: p["won"] for p in data.SHOP_PRICES}
check(f"{data.SUBWAY_FARE:,}" in SEONG, "seongsu post: subway fare drifted")
check(f"{data.SUBWAY_FARE * 2:,}" in SEONG, "seongsu post: return fare drifted")
check(f"{PRICES['coffee']:,}" in SEONG, "seongsu post: coffee price drifted")
check(f"{PRICES['convenience_lunch']:,}" in SEONG, "seongsu post: lunch price drifted")
check(f"{data.SUBWAY_FARE * 2 + PRICES['coffee'] + PRICES['convenience_lunch']:,}" in SEONG,
      "seongsu post: half-day total drifted")

# --- 2026-12-11 batch -------------------------------------------------------
# Palace route: stop minutes come from data.COURSES, the fare from data.py.
PALACE = POSTS["seoul-palace-village-walking-route-2026"]["langs"]["en"]["body"]
COURSE = {c["id"]: c for c in data.COURSES}["seoul-palace-half"]
for _name_en, _name_ko, _stn, _line, minutes in COURSE["stops"]:
    check(f"{minutes} min" in PALACE, f"palace post: {minutes}-minute stop missing")
check(sum(s[4] for s in COURSE["stops"]) == 250, "palace post: stop minutes no longer add up to 250")
check(f"{sum(s[4] for s in COURSE['stops']) // 60} hours {sum(s[4] for s in COURSE['stops']) % 60} minutes" in PALACE,
      "palace post: total hours/minutes drifted")
check(f"{data.SUBWAY_FARE:,}" in PALACE, "palace post: subway fare drifted")
check("3,000" in PALACE and "6,000" in PALACE, "palace post: admission prices drifted")
check("₩10,000" not in PALACE, "palace post: old combination-ticket price still present")

# World Cup Stadium: capacity, walk, last trains and routes come from VENUES.
CUP = POSTS["seoul-world-cup-stadium-concert-2026"]["langs"]["en"]["body"]
WC = {v["id"]: v for v in data.VENUES}["worldcup"]
check(WC["capacity"].replace("≈", "") in CUP, "world-cup post: capacity drifted")
check(f"{WC['walk']}-minute walk" in CUP, "world-cup post: walk minutes drifted")
for _t in WC["last_wd"].split(" / "):
    check(_t in CUP, f"world-cup post: weekday last train {_t} drifted")
for _t in WC["last_we"].split(" / "):
    check(_t in CUP, f"world-cup post: weekend last train {_t} drifted")
for _area, (minutes, _tr) in WC["routes"].items():
    check(f"{minutes} min" in CUP, f"world-cup post: route to {_area} ({minutes} min) missing")
# the 56-minute gap the headline claims must follow from the times themselves
def _mins(t):
    h, m = (int(x) for x in t.split(":"))
    return h * 60 + m + (1440 if h < 12 else 0)   # past-midnight departures
_wd = [_mins(t) for t in WC["last_wd"].split(" / ")]
_we = [_mins(t) for t in WC["last_we"].split(" / ")]
check(min(_wd) - min(_we) == 56, "world-cup post: Friday-Saturday gap no longer 56 minutes")

# Taxi post: the day fare must fall out of TAXI_CITIES; the night rates are the
# operator's published night table, checked as strings.
TAXI = POSTS["seoul-taxi-app-foreign-card-2026"]["langs"]["en"]["body"]
S = data.TAXI_CITIES["seoul"]
check(f"{S['base']:,}" in TAXI, "taxi post: base fare drifted")
check(f"{S['per_m']} m" in TAXI, "taxi post: per-metre step drifted")
check(f"{data.SUBWAY_FARE:,}" in TAXI and f"{data.BUS_FARE:,}" in TAXI, "taxi post: transit fares drifted")
_N20 = next(w for w in S["night"] if w[2] == 0.20)
_N40 = next(w for w in S["night"] if w[2] == 0.40)
for km in (3, 5, 8):
    steps = round((km * 1000 - int(S["base_km"] * 1000)) / S["per_m"])
    check(f"{S['base'] + steps * S['per_won']:,}" in TAXI, f"taxi post: {km} km day fare drifted")
    check(f"{_N20[3] + steps * _N20[4]:,}" in TAXI, f"taxi post: {km} km 22:00 fare drifted")
    check(f"{_N40[3] + steps * _N40[4]:,}" in TAXI, f"taxi post: {km} km 23:00 fare drifted")

# Allergy post: the card sentence count and the 19/11/8 split.
ALLERGY = POSTS["korea-allergy-card-restaurant-2026"]["langs"]["en"]["body"]
check(len(data.DIET_ITEMS) == 12, "allergy post: diet card no longer has 12 sentences")
check("twelve Korean sentences" in ALLERGY, "allergy post: 12-sentence count drifted")
LABELLED = ["egg", "milk", "buckwheat", "peanut", "soy", "wheat", "mackerel", "crab", "shrimp",
            "pork", "peach", "tomato", "sulphites", "walnut", "chicken", "beef", "squid", "shellfish", "pine nut"]
CARD_COVERS = ["egg", "milk", "peanut", "walnut", "pine nut", "pork", "beef", "crab", "shrimp",
               "wheat", "mackerel"]
check(len(LABELLED) == 19, "allergy post: labelled allergen list no longer has 19 items")
check(len(CARD_COVERS) == 11, "allergy post: card coverage no longer counts 11 items")
check(len(set(LABELLED) - set(CARD_COVERS)) == 8, "allergy post: gap no longer 8 items")
for _word, _ko in (("soy", "대두"), ("buckwheat", "메밀"), ("shellfish", "조개류")):
    check(_ko in ALLERGY, f"allergy post: Korean word for {_word} missing")
check("1330" in ALLERGY, "allergy post: 1330 hotline missing")

# --- 2026-12-12 batch -------------------------------------------------------
# Airport bus 6015 vs the all-stop train: fares and door-to-door minutes come
# from data.py; the 6015 timetable is the operator's, checked as strings.
BUS615 = POSTS["seoul-airport-bus-6015-vs-arex-2026"]["langs"]["en"]["body"]
check(f"{data.AIRPORT_BUS_FARE:,}" in BUS615, "6015 post: limousine fare drifted")
check(f"{4 * data.AIRPORT_BUS_FARE:,}" in BUS615, "6015 post: four-person bus total drifted")
check(f"{data.AREX_T1_SEOUL:,}" in BUS615 and f"{data.AREX_T2_SEOUL:,}" in BUS615,
      "6015 post: airport train fares drifted")
check(f"{data.AREX_EXPRESS:,}" in BUS615, "6015 post: express fare drifted")
for _fare in (data.AREX_T1_SEOUL, data.AREX_T2_SEOUL, data.AREX_EXPRESS):
    check(f"{4 * _fare:,}" in BUS615, f"6015 post: four-person total {4 * _fare:,} missing")
for _a in data.AIRPORT_AREAS:
    check(f"{_a['arex_min']} min" in BUS615, f"6015 post: {_a['id']} train minutes drifted")
    if _a["bus"]:
        check(_a["bus"] in BUS615 and f"{_a['bus_min']} min" in BUS615,
              f"6015 post: {_a['id']} bus {_a['bus']} drifted")
_taxi = AREAS["myeongdong"]["taxi"]
check(f"{_taxi[0]:,}" in BUS615 and f"{_taxi[1]:,}" in BUS615, "6015 post: taxi range drifted")
check(data.AREX_LAST["T1"] in BUS615 and data.AREX_LAST["T2"] in BUS615,
      "6015 post: airport train last departures drifted")
check(data.AREX_EXPRESS_LAST in BUS615, "6015 post: express last departure drifted")
check("23:19" in BUS615 and "22:59" in BUS615, "6015 post: bus last departures drifted")

# Ticket drop: the local clock in the table must follow from KST = UTC+9.
DROP = POSTS["korea-kpop-ticket-drop-kst-2026"]["langs"]["en"]["body"]
for _off, _clock in ((9, "20:00"), (8, "19:00"), (7, "18:00"), (4, "15:00"), (3, "14:00"),
                     (1, "12:00"), (0, "11:00"), (-3, "08:00"), (-5, "06:00"), (-6, "05:00"),
                     (-7, "04:00"), (-8, "03:00"), (-10, "01:00"), (11, "22:00")):
    _local = (20 * 60 - (9 - _off) * 60) % (24 * 60)
    check(f"{_local // 60:02d}:{_local % 60:02d}" == _clock, f"ticket post: UTC{_off:+d} conversion")
    check(_clock in DROP, f"ticket post: local time {_clock} for UTC{_off:+d} missing")

# Ticket clock: the offsets above are the December ones. A DST rule change moves
# two of them, so pin a winter and a summer row for the same city, and fail if
# tzdata no longer agrees with the printed table.
try:
    from zoneinfo import ZoneInfo
    import datetime as _dt

    for _tz, _dec, _jun in (("Australia/Sydney", 11, 10), ("America/New_York", -5, -4)):
        _w = _dt.datetime(2026, 12, 15, 12, 0, tzinfo=_dt.timezone.utc).astimezone(ZoneInfo(_tz))
        _s = _dt.datetime(2026, 6, 15, 12, 0, tzinfo=_dt.timezone.utc).astimezone(ZoneInfo(_tz))
        check(int(_w.utcoffset().total_seconds() // 3600) == _dec,
              f"ticket clock: {_tz} winter offset is not UTC{_dec:+d}")
        check(int(_s.utcoffset().total_seconds() // 3600) == _jun,
              f"ticket clock: {_tz} summer offset is not UTC{_jun:+d}")
except Exception as _e:  # tzdata absent in this environment
    print(f"  (skipped DST pair: {_e})")

# Cash post: the five cash items must add up to the total the article prints.
CASH = POSTS["korea-cash-vs-card-2026"]["langs"]["en"]["body"]
_S = data.TAXI_CITIES["seoul"]
_cash_steps = round((5000 - int(_S["base_km"] * 1000)) / _S["per_m"])
_cash_n40 = next(w for w in _S["night"] if w[2] == 0.40)
_night5 = _cash_n40[3] + _cash_steps * _cash_n40[4]
DAY_CASH = (data.AREX_T1_SEOUL + data.TMONEY_CARD_PRICE + PRICES["convenience_lunch"]
            + PRICES["coffee"] + _night5)
check(DAY_CASH == 29_590, f"cash post: five items add up to {DAY_CASH:,}, not 29,590")
for _v in (data.AREX_T1_SEOUL, data.TMONEY_CARD_PRICE, PRICES["convenience_lunch"],
           PRICES["coffee"], _night5, DAY_CASH):
    check(f"{_v:,}" in CASH, f"cash post: {_v:,} missing")
check("30,000" in CASH and "50,000" in CASH, "cash post: the float figures drifted")
check(f"{data.SUBWAY_FARE:,}" in CASH and f"{data.BUS_FARE:,}" in CASH, "cash post: transit fares drifted")
check("90,000" in CASH and "500,000" in CASH, "cash post: top-up limits drifted")

# Rain route: stop minutes come from data.COURSES, the fares from data.py.
RAIN = POSTS["seoul-rainy-day-indoor-route-2026"]["langs"]["en"]["body"]
SHOP = {c["id"]: c for c in data.COURSES}["seoul-beauty-day"]
for _s in SHOP["stops"]:
    check(f"{_s[4]} min" in RAIN, f"rain post: {_s[4]}-minute stop missing")
check(sum(s[4] for s in SHOP["stops"]) == 360, "rain post: stops no longer add up to 360 minutes")
check("360 minutes" in RAIN, "rain post: the six-hour total drifted")
for _v in (data.SUBWAY_FARE, 3 * data.SUBWAY_FARE, 4 * data.SUBWAY_FARE,
           4 * data.SUBWAY_FARE + PRICES["convenience_lunch"] + PRICES["coffee"]):
    check(f"{_v:,}" in RAIN, f"rain post: fare {_v:,} missing")
check(data.PM25_GRADES[1][0] == 35 and "35 ㎍/㎥" in RAIN and "36 ㎍/㎥" in RAIN,
      "rain post: PM2.5 grade boundary drifted")

# --- 2026-12-13 batch -------------------------------------------------------
# Pharmacy post: the hotline numbers, the hours and the night taxi figures come
# from data.py / the operator lists quoted in the post.
PHARM = POSTS["korea-pharmacy-open-late-night-2026"]["langs"]["en"]["body"]
for _num in data.EMERGENCY_NUMBERS:
    check(_num["tel"] in PHARM, f"pharmacy post: {_num['tel']} missing")
for _v in ("39", "28", "13", "22:00", "01:00", "09:00", "19:00", "08:00", "12"):
    check(_v in PHARM, f"pharmacy post: {_v} missing")
_S = data.TAXI_CITIES["seoul"]
_ph_steps = round((5000 - int(_S["base_km"] * 1000)) / _S["per_m"])
_ph_n40 = next(w for w in _S["night"] if w[2] == 0.40)
for _v in (f"{_S['base']:,}", f"{data.SUBWAY_FARE:,}", f"{data.BUS_FARE:,}",
           f"{_ph_n40[3] + _ph_steps * _ph_n40[4]:,}", f"{_S['base'] + _ph_steps * _S['per_won']:,}"):
    check(_v in PHARM, f"pharmacy post: {_v} missing")

# Taxi post: every distance fare must fall out of TAXI_CITIES, and the night
# estimates must follow from the published night percentages.
TAXICITY = POSTS["busan-jeju-incheon-taxi-fare-2026"]["langs"]["en"]["body"]

def _fare(city, km):
    c = data.TAXI_CITIES[city]
    extra = max(0, km - c["base_km"])
    return c["base"] + round(extra * 1000 / c["per_m"]) * c["per_won"]

for _city in ("seoul", "incheon", "busan", "jeju"):
    _c = data.TAXI_CITIES[_city]
    check(f"{_c['base']:,}" in TAXICITY, f"taxi-cities post: {_city} base fare missing")
    check(f"{_c['per_m']} m" in TAXICITY, f"taxi-cities post: {_city} step {_c['per_m']} m missing")
    for _km in (3, 5, 10):
        check(f"{_fare(_city, _km):,}" in TAXICITY,
              f"taxi-cities post: {_city} {_km} km fare {_fare(_city, _km):,} missing")
check(_fare("jeju", 10) < _fare("busan", 10) < _fare("incheon", 10) < _fare("seoul", 10) + 1,
      "taxi-cities post: the day order Seoul >= Incheon >= Busan >= Jeju no longer holds")
# Seoul's 10 km night fare is its own night meter (6,700 + 64 x 140 = 15,660);
# the other three apply their night percentage to the day fare.
_sn40 = next(w for w in data.TAXI_CITIES["seoul"]["night"] if w[2] == 0.40)
_ssteps = round((10000 - int(data.TAXI_CITIES["seoul"]["base_km"] * 1000)) / data.TAXI_CITIES["seoul"]["per_m"])
_seoul10n = _sn40[3] + _ssteps * _sn40[4]
check(_seoul10n == 15_660 and "15,660" in TAXICITY,
      f"taxi-cities post: Seoul 10 km 23:30 night meter {_seoul10n:,} missing")
for _city, _pct in (("incheon", 0.4), ("busan", 0.2), ("busan", 0.3), ("jeju", 0.2)):
    _est = round(_fare(_city, 10) * (1 + _pct) / 100) * 100
    check(f"{_est:,}" in TAXICITY, f"taxi-cities post: {_city} 10 km at +{int(_pct*100)}% ({_est:,}) missing")

# Refund post: every bracket, split and cap printed must follow from the table.
BRACKET = POSTS["korea-tax-refund-brackets-thresholds-2026"]["langs"]["en"]["body"]
for _amount in (15_000, 20_000, 30_000, 50_000, 75_000, 100_000, 200_000, 300_000, 500_000, 1_000_000):
    check(f"{refund_for(_amount):,}" in BRACKET, f"bracket post: refund for {_amount:,} missing")
for _under, _over in ((29_999, 30_000), (49_999, 50_000), (74_999, 75_000), (99_999, 100_000)):
    check(refund_for(_over) - refund_for(_under) > 0,
          f"bracket post: {_under:,} -> {_over:,} is no longer a rise")
    check(f"{refund_for(_under):,}" in BRACKET and f"{refund_for(_over):,}" in BRACKET,
          f"bracket post: the {_over:,} cliff figures drifted")
for _total, _parts in ((200_000, 2), (300_000, 3), (400_000, 4), (500_000, 5)):
    _each = (_total // _parts // 1000) * 1000
    _split = refund_for(_each) * _parts
    check(f"{_split:,}" in BRACKET, f"bracket post: {_parts} x {_each:,} split refund {_split:,} missing")
check(refund_for(300_000) + 2_000 == refund_for(100_000) * 3, "bracket post: 300,000 split maths")
check(refund_for(1_000_000) - 5_000 == refund_for(500_000) * 2, "bracket post: 1,000,000 split maths")
for _v in (data.REFUND_MIN, data.INSTANT_MAX_RECEIPT, data.INSTANT_MAX_TRIP,
           data.DOWNTOWN_MAX_RECEIPT, data.CUSTOMS_CHECK_REFUND):
    check(f"{_v:,}" in BRACKET, f"bracket post: cap {_v:,} missing")

# Evening route: stop minutes come from data.COURSES, fares from data.py.
EVENING = POSTS["seoul-evening-route-hongdae-mangwon-hangang-2026"]["langs"]["en"]["body"]
NIGHT = {c["id"]: c for c in data.COURSES}["seoul-night-half"]
for _s in NIGHT["stops"]:
    check(f"{_s[4]} min" in EVENING, f"evening post: {_s[4]}-minute stop missing")
check(sum(s[4] for s in NIGHT["stops"]) == 195, "evening post: stops no longer add up to 195 minutes")
check("195 minutes" in EVENING, "evening post: the three-hour total drifted")
for _v in (data.SUBWAY_FARE, 3 * data.SUBWAY_FARE,
           3 * data.SUBWAY_FARE + PRICES["coffee"]):
    check(f"{_v:,}" in EVENING, f"evening post: fare {_v:,} missing")
check(f"{PRICES['coffee']:,}" in EVENING, "evening post: coffee price drifted")
check(f"{data.TAXI_CITIES['seoul']['base']:,}" in EVENING, "evening post: taxi base drifted")

# Airport to Seoul Station: fares, journey time and last trains come from data.py.
STATION = POSTS["incheon-airport-to-seoul-station-2026"]["langs"]["en"]["body"]
for _v in (data.AREX_T1_SEOUL, data.AREX_T2_SEOUL, data.AREX_EXPRESS,
           data.SUBWAY_FARE):
    check(f"{_v:,}" in STATION, f"station post: fare {_v:,} missing")
for _t in (data.AREX_LAST["T1"], data.AREX_LAST["T2"], data.AREX_EXPRESS_LAST):
    check(_t in STATION, f"station post: last train {_t} drifted")
_SEOUL_STN = {a["id"]: a for a in data.AIRPORT_AREAS}["seoul-station"]
check(f"{_SEOUL_STN['arex_min']} minutes" in STATION,
      f"station post: {_SEOUL_STN['arex_min']}-minute AREX time drifted")
check(f"{_SEOUL_STN['taxi'][0]:,}" in STATION and f"{_SEOUL_STN['taxi'][1]:,}" in STATION,
      "station post: the taxi range drifted")
check(f"{4 * data.AREX_T1_SEOUL:,}" in STATION, "station post: four-ticket total drifted")

# Gocheok: station, walk, last-train windows and route times come from VENUES.
GOCHEOK_POST = POSTS["gocheok-dome-baseball-concert-day-2026"]["langs"]["en"]["body"]
_G = V["gocheok"]
for _t in (_G["last_wd"], _G["last_we"]):
    check(_t in GOCHEOK_POST, f"gocheok post: last-train window {_t} drifted")
check(f"{_G['walk']} minutes" in GOCHEOK_POST, "gocheok post: walk time drifted")
for _area, (_mins, _x) in _G["routes"].items():
    check(f"{_mins} min" in GOCHEOK_POST, f"gocheok post: {_area} route time drifted")
check(_G["last_wd"] == "23:07–00:27" and _G["last_we"] == "23:10–00:19",
      "gocheok post: the windows the article calls 80 minutes changed")
check("16,000" in GOCHEOK_POST and "25,000" in GOCHEOK_POST,
      "gocheok post: operator attendance figures missing")

# Diet card: the article counts the sentences in data.DIET_ITEMS.
VEGAN = POSTS["korea-vegan-restaurant-card-phrases-2026"]["langs"]["en"]["body"]
check(len(data.DIET_ITEMS) == 12, f"vegan post: card now has {len(data.DIET_ITEMS)} lines, article says 12")
check("12" in VEGAN, "vegan post: the sentence count drifted")
for _key, _want in (("allergy", 5), ("diet", 5)):
    _groups = {"allergy": {"shellfish", "peanut", "dairy", "egg", "gluten"},
               "diet": {"pork", "beef", "vegan", "halal", "nofish"}}[_key]
    check(_groups <= {i["key"] for i in data.DIET_ITEMS}, f"vegan post: {_key} keys went missing")
    check(_want == len(_groups), f"vegan post: {_key} group count changed")

# Four-day course: minutes and fares come from data.COURSES and data.py.
FOURDAY = POSTS["seoul-4-day-first-itinerary-2026"]["langs"]["en"]["body"]
_FOUR = {c["id"]: c for c in data.COURSES}["seoul-4day-first"]
for _s in _FOUR["stops"]:
    check(f"{_s[4]}" in FOURDAY, f"four-day post: {_s[4]}-minute day missing")
check(sum(s[4] for s in _FOUR["stops"]) == 960, "four-day post: the days no longer add up to 960")
check("960 minutes" in FOURDAY, "four-day post: the total drifted")
for _v in (data.SUBWAY_FARE, 2 * data.SUBWAY_FARE, 8 * data.SUBWAY_FARE,
           4 * (2 * data.SUBWAY_FARE + PRICES["coffee"] + PRICES["convenience_lunch"])):
    check(f"{_v:,}" in FOURDAY, f"four-day post: figure {_v:,} missing")

# First hour at Incheon: fares, times and last trains from data.py / AIRPORT_AREAS.
FIRST = POSTS["seoul-airport-arrival-first-hour-2026"]["langs"]["en"]["body"]
for _v in (data.AREX_T1_SEOUL, data.AREX_T2_SEOUL, data.AREX_EXPRESS,
           data.TMONEY_CARD_PRICE, data.AIRPORT_BUS_FARE, data.SUBWAY_FARE):
    check(f"{_v:,}" in FIRST, f"first-hour post: fare {_v:,} missing")
for _t in (data.AREX_LAST["T1"], data.AREX_LAST["T2"], data.AREX_EXPRESS_LAST):
    check(_t in FIRST, f"first-hour post: last train {_t} drifted")
_STN = {a["id"]: a for a in data.AIRPORT_AREAS}["seoul-station"]
check(f"{_STN['arex_min']} min" in FIRST, "first-hour post: AREX journey time drifted")
check(f"{_STN['taxi'][0]:,}" in FIRST and f"{_STN['taxi'][1]:,}" in FIRST,
      "first-hour post: taxi range drifted")
check(data.AREX_EXPRESS - data.AREX_T1_SEOUL == 8_250, "first-hour post: express premium changed")
check("8,250" in FIRST and round(8_250 / 16) == 516 and "516" in FIRST,
      "first-hour post: the per-minute arithmetic drifted")
check(f"{_STN['taxi'][0] // 4:,}" in FIRST and f"{_STN['taxi'][1] // 4:,}" in FIRST,
      "first-hour post: four-way taxi split drifted")
check(data.AREX_T1_SEOUL + data.TMONEY_CARD_PRICE + 5_000 + 6_500 + 10_340 == 29_590,
      "first-hour post: the 30,000-won cash day no longer adds up")
FIRST_ALL = json.dumps(POSTS["seoul-airport-arrival-first-hour-2026"]["langs"]["en"], ensure_ascii=False)
check("29,590" in FIRST_ALL, "first-hour post: cash day total drifted")

# Refund deadline: the caps stay tied to data.py, the rates to REFUND_TABLE.
DEAD = POSTS["korea-tax-refund-deadline-airport-order-2026"]["langs"]["en"]["body"]
for _v in (data.REFUND_MIN, data.INSTANT_MAX_RECEIPT, data.INSTANT_MAX_TRIP,
           data.DOWNTOWN_MAX_RECEIPT, data.CUSTOMS_CHECK_REFUND):
    check(f"{_v:,}" in DEAD, f"deadline post: cap {_v:,} missing")
for _amount in (20_000, 100_000, 1_000_000):
    check(f"{refund_for(_amount):,}" in DEAD,
          f"deadline post: {_amount:,} refund {refund_for(_amount):,} missing")
check(refund_for(20_000) * 100 // 20_000 == 5 and "5.0%" in DEAD,
      "deadline post: the 5.0% rate drifted")
check(refund_for(1_000_000) * 100 // 1_000_000 == 7 and "7.5%" in DEAD,
      "deadline post: the 7.5% rate drifted")
check("Three months" in DEAD and "one to two months" in DEAD,
      "deadline post: the time limits drifted")

# Concert night: venue windows and route times from VENUES, fares from data.py.
NIGHT_ENTRY = POSTS["seoul-concert-night-to-airport-2026"]["langs"]["en"]
NIGHT_POST = json.dumps(NIGHT_ENTRY, ensure_ascii=False)
for _vid in ("kspo", "gocheok", "worldcup", "inspire"):
    _v = V[_vid]
    for _t in (_v["last_wd"], _v["last_we"]):
        check(_t in NIGHT_POST, f"concert-night post: {_vid} last train {_t} drifted")
    check(f"{_v['routes']['myeongdong'][0]} min" in NIGHT_POST,
          f"concert-night post: {_vid} route time drifted")
check(data.AREX_EXPRESS_LAST in NIGHT_POST and "23:40" in NIGHT_POST,
      "concert-night post: the airport-bound last train drifted")
_AREA = {a["id"]: a for a in data.AIRPORT_AREAS}
for _aid in ("hongdae", "myeongdong", "gangnam", "jamsil"):
    _a = _AREA[_aid]
    check(f"{_a['taxi'][0]:,}" in NIGHT_POST and f"{_a['taxi'][1]:,}" in NIGHT_POST,
          f"concert-night post: {_aid} taxi range drifted")
# the margins must follow from the published minutes: leave by 23:40 minus walk, route and 10
for _vid, _leave in (("kspo", "22:30"), ("gocheok", "22:42"), ("worldcup", "22:50")):
    _v = V[_vid]
    _need = _v["walk"] + _v["routes"]["myeongdong"][0] + 10
    _total = 23 * 60 + 40 - _need
    check(f"{_total // 60:02d}:{_total % 60:02d}" == _leave,
          f"concert-night post: {_vid} leave-by time no longer computes")
    check(_leave in NIGHT_POST, f"concert-night post: {_vid} leave-by {_leave} missing")
    check(f"{_v['walk']} min" in NIGHT_POST, f"concert-night post: {_vid} walk time drifted")
_INSPIRE_NEED = V["inspire"]["routes"]["myeongdong"][0] + 10
check(23 * 60 + 40 - _INSPIRE_NEED == 22 * 60 and "22:00" in NIGHT_POST,
      "concert-night post: Inspire leaves no margin any more")
check("05:20" in NIGHT_POST, "concert-night post: first train drifted")
check(5 * 60 + 20 + _STN["arex_min"] == 6 * 60 + 19 and "06:20" in NIGHT_POST,
      "concert-night post: 05:20 plus 59 minutes is no longer 06:20")
# 9023348 (2026-12-18) replaced the dead Seoul taxi source link in all 7
# languages; the post's updated date follows that content fix. The 26 Dec
# deep source refresh replaced its Incheon Airport source link again; the
# 2026-12-27 internal-link pass added the K-pop hub link.
check(POSTS["seoul-concert-night-to-airport-2026"]["updated"] in ("2026-12-26", "2026-12-27"),
      "concert-night post: updated date missing")
_NIGHT_SRC = {tuple(u for _, u in e["sources"]) for e in POSTS["seoul-concert-night-to-airport-2026"]["langs"].values()}
check(len(_NIGHT_SRC) == 1 and any(
          "english.seoul.go.kr/policy/transportation/modes-of-transport/taxi/" in u
          for u in next(iter(_NIGHT_SRC))),
      "concert-night post: live Seoul taxi source link missing")

# Transfer rules: fares from data.py, the 30/60-minute windows and the 10 km band.
TRANSFER = POSTS["seoul-subway-transfer-rules-2026"]["langs"]["en"]["body"]
for _v in (data.SUBWAY_FARE, data.BUS_FARE):
    check(f"{_v:,}" in TRANSFER, f"transfer post: fare {_v:,} missing")
check(data.SUBWAY_FARE + 100 == 1_650 and "1,650" in TRANSFER,
      "transfer post: the single-journey ticket drifted")
check(data.SUBWAY_FARE - 310 == 1_240 and "1,240" in TRANSFER,
      "transfer post: the early-morning fare drifted")
for _s in ("30 minutes", "60 minutes", "15 minutes", "100 won per 5 km", "10 km"):
    check(_s in TRANSFER, f"transfer post: {_s!r} missing")

# Instant refund shops: the caps stay tied to data.py, the amounts to REFUND_TABLE.
STORE = POSTS["korea-instant-refund-store-list-2026"]["langs"]["en"]["body"]
for _v in (data.REFUND_MIN, data.INSTANT_MAX_RECEIPT, data.INSTANT_MAX_TRIP,
           data.DOWNTOWN_MAX_RECEIPT, data.CUSTOMS_CHECK_REFUND):
    check(f"{_v:,}" in STORE, f"refund-store post: cap {_v:,} missing")
for _amount in (20_000, 100_000):
    check(f"{refund_for(_amount):,}" in STORE,
          f"refund-store post: {_amount:,} refund {refund_for(_amount):,} missing")
check(refund_for(300_000) == 19_000 and "19,000" in STORE,
      "refund-store post: the 300,000-won refund drifted")

# Shopping day: stop minutes from COURSES, fares from data.py.
SHOP = POSTS["seoul-shopping-day-myeongdong-dongdaemun-2026"]["langs"]["en"]["body"]
_SHOP_COURSE = {c["id"]: c for c in data.COURSES}["seoul-beauty-day"]
_SHOP_MIN = sum(s[4] for s in _SHOP_COURSE["stops"])
check(_SHOP_MIN == 360, f"shopping-day post: course minutes are {_SHOP_MIN}, not 360")
for _stop in _SHOP_COURSE["stops"]:
    check(f"{_stop[4]}" in SHOP, f"shopping-day post: stop minutes {_stop[4]} missing")
check(4 * data.SUBWAY_FARE == 6_200 and "6,200" in SHOP,
      "shopping-day post: four fares no longer add to 6,200")

# --- 2026-12-17 batch -------------------------------------------------------
# Tipping / VAT: the tax inside a VAT-inclusive price is price / 11, and the
# prices are the same ones the site's price list and fare table use.
TIP = POSTS["korea-tipping-service-charge-vat-2026"]["langs"]["en"]["body"]
_TIP_PRICES = [data.TAXI_CITIES["seoul"]["base"],
               {s["key"]: s["won"] for s in data.SHOP_PRICES}["coffee"],
               {s["key"]: s["won"] for s in data.SHOP_PRICES}["convenience_lunch"],
               data.AIRPORT_BUS_FARE, 100_000]
for _p in _TIP_PRICES:
    check(f"{_p:,}" in TIP, f"tipping post: price {_p:,} missing")
    _vat = round(_p / 11)
    check(f"{_vat:,}" in TIP, f"tipping post: VAT inside {_p:,} should be {_vat:,}")
check(round(7_000 / round(100_000 / 11) * 100) == 77 and "77%" in TIP,
      "tipping post: the refund share of the VAT no longer computes")
check(refund_for(100_000) == 7_000 and refund_for(20_000) == 1_000
      and refund_for(300_000) == 19_000, "tipping post: refund table drifted")
check(f"{data.REFUND_MIN:,}" in TIP, "tipping post: minimum receipt drifted")

# Concert bags: every venue's walk and both last-train values come from VENUES.
LOCK = POSTS["seoul-concert-locker-bag-guide-2026"]["langs"]["en"]
LOCK_JSON = json.dumps(LOCK, ensure_ascii=False)
for _vid in ("kspo", "gocheok", "inspire", "jamsil", "worldcup"):
    _v = V[_vid]
    check(f"{_v['walk']} min" in LOCK_JSON, f"locker post: {_vid} walk time drifted")
    for _t in (_v["last_wd"].split(" ")[0], _v["last_we"].split(" ")[0]):
        check(_t in LOCK_JSON, f"locker post: {_vid} last train {_t} drifted")
check(V["jamsil"]["closed"] == "2026-09-21" and "21 September 2026" in LOCK_JSON,
      "locker post: the Jamsil closure date drifted")
check(data.AREX_LAST["T2"] in LOCK_JSON, "locker post: the T2 airport train drifted")

# T1 vs T2: AREX fares, the two last trains and the arithmetic between them.
TERM = POSTS["incheon-airport-t1-vs-t2-2026"]["langs"]["en"]["body"]
for _v in (data.AREX_T1_SEOUL, data.AREX_T2_SEOUL, data.AREX_EXPRESS):
    check(f"{_v:,}" in TERM, f"terminal post: AREX fare {_v:,} missing")
check(data.AREX_LAST["T1"] in TERM and data.AREX_LAST["T2"] in TERM,
      "terminal post: the two last trains drifted")
check(data.AREX_EXPRESS_LAST in TERM, "terminal post: the express last train drifted")
check(data.AREX_T2_SEOUL - data.AREX_T1_SEOUL == 600 and "600" in TERM,
      "terminal post: the 600-won difference no longer holds")
for _n in (4 * data.AREX_T1_SEOUL, 4 * data.AREX_T2_SEOUL, 4 * data.AREX_EXPRESS):
    check(f"{_n:,}" in TERM, f"terminal post: four-adult total {_n:,} missing")
check(data.AREX_EXPRESS - data.AREX_T2_SEOUL == 7_650 and "7,650" in TERM,
      "terminal post: the express premium drifted")
check(round((data.AREX_EXPRESS - data.AREX_T1_SEOUL) / 16) == 516 and "516" in TERM,
      "terminal post: won-per-minute no longer computes")

# --- 2026-12-18 batch -------------------------------------------------------
# Child fares: the adult base fare from data.py, the bands from the Seoul fare
# tables, the 20% early-morning cut and the family arithmetic.
KIDS = POSTS["korea-transit-card-for-kids-2026"]["langs"]["en"]["body"]
check(f"{data.SUBWAY_FARE:,}" in KIDS, "kids post: adult subway fare drifted")
for _v in (900, 550, 1_650, 1_240, 720, 440):
    check(f"{_v:,}" in KIDS, f"kids post: fare {_v:,} missing")
check(round(data.SUBWAY_FARE * 0.8) == 1_240, "kids post: early-morning adult fare")
check(round(900 * 0.8) == 720 and round(550 * 0.8) == 440,
      "kids post: early-morning youth and child fare")
check(2 * data.SUBWAY_FARE + 2 * 550 == 4_200 and "4,200" in KIDS,
      "kids post: family of four fare no longer computes")
check(4 * data.SUBWAY_FARE == 6_200 and "6,200" in KIDS,
      "kids post: four adult fares no longer compute")
check(6_200 - 4_200 == 2_000 and "2,000" in KIDS,
      "kids post: family saving per ride drifted")
check((6_200 - 4_200) * 4 == 8_000 and "8,000" in KIDS,
      "kids post: family saving over four rides drifted")
check(2 * data.SUBWAY_FARE + 900 + 550 == 4_550 and "4,550" in KIDS,
      "kids post: two adults, a teen and a child no longer adds to 4,550")
check(data.SUBWAY_FARE + 100 == 1_650 and "1,650" in KIDS,
      "kids post: the single-journey ticket drifted")
check(data.TMONEY_CARD_PRICE == 3_000 and "3,000" in KIDS,
      "kids post: the T-money card price drifted")
check(data.BUS_FARE == 1_500 and "1,500" in KIDS, "kids post: trunk bus fare drifted")
for _v in ("3,000", "1,800", "1,100", "2,500", "1,600", "1,200", "600", "400",
           "1,400", "800", "500", "1,700"):
    check(_v in KIDS, f"kids post: bus fare {_v} missing")
check("30 times" in KIDS, "kids post: the child-card fine drifted")

# Refund exclusions: caps from data.py, amounts from REFUND_TABLE, percentages.
EXCL = POSTS["korea-tax-refund-excluded-items-2026"]["langs"]["en"]["body"]
for _v in (data.REFUND_MIN, data.INSTANT_MAX_RECEIPT, data.INSTANT_MAX_TRIP,
           data.DOWNTOWN_MAX_RECEIPT, data.CUSTOMS_CHECK_REFUND):
    check(f"{_v:,}" in EXCL, f"refund-excluded post: cap {_v:,} missing")
for _amount in (20_000, 50_000, 100_000, 300_000, 1_000_000):
    check(f"{refund_for(_amount):,}" in EXCL,
          f"refund-excluded post: {_amount:,} refund {refund_for(_amount):,} missing")
check(round(refund_for(20_000) / 20_000 * 100, 1) == 5.0 and "5.0%" in EXCL,
      "refund-excluded post: the 20,000 rate drifted")
check(round(refund_for(100_000) / 100_000 * 100, 1) == 7.0 and "7.0%" in EXCL,
      "refund-excluded post: the 100,000 rate drifted")
check(round(refund_for(1_000_000) / 1_000_000 * 100, 1) == 7.5 and "7.5%" in EXCL,
      "refund-excluded post: the 1,000,000 rate drifted")
check("USD 800" in EXCL, "refund-excluded post: the duty-free allowance drifted")
check("30 nights" in EXCL, "refund-excluded post: the accommodation cap drifted")

# Food day: stop minutes from COURSES, fares from data.py, prices from SHOP_PRICES.
FOODDAY = POSTS["seoul-food-day-gwangjang-noryangjin-2026"]["langs"]["en"]["body"]
_FOOD_COURSE = {c["id"]: c for c in data.COURSES}["seoul-food-day"]
_FOOD_MIN = sum(s[4] for s in _FOOD_COURSE["stops"])
check(_FOOD_MIN == 340, f"food-day post: course minutes are {_FOOD_MIN}, not 340")
for _stop in _FOOD_COURSE["stops"]:
    check(f"{_stop[4]}" in FOODDAY, f"food-day post: stop minutes {_stop[4]} missing")
check(4 * data.SUBWAY_FARE == 6_200 and "6,200" in FOODDAY,
      "food-day post: four fares no longer add to 6,200")
check(3 * data.SUBWAY_FARE == 4_650 and "4,650" in FOODDAY,
      "food-day post: three fares no longer add to 4,650")
check(data.SUBWAY_FARE + 100 == 1_650 and 4 * 1_650 == 6_600 and "6,600" in FOODDAY,
      "food-day post: four single-journey tickets no longer add to 6,600")
_SHOP = {s["key"]: s["won"] for s in data.SHOP_PRICES}
check(_SHOP["coffee"] == 5_000 and _SHOP["convenience_lunch"] == 6_500
      and "5,000" in FOODDAY and "6,500" in FOODDAY,
      "food-day post: the price anchors drifted")
check(2 * 5_000 + 6_500 == 16_500 and "16,500" in FOODDAY,
      "food-day post: two coffees and a convenience lunch no longer add to 16,500")
check(16_500 + 6_200 == 22_700 and "22,700" in FOODDAY,
      "food-day post: the 22,700-won day drifted")
check(340 + 3 * 15 == 385 and "385" in FOODDAY,
      "food-day post: the 385-minute day drifted")

# --- 2026-12-19 batch -------------------------------------------------------
# K-pop day: stop minutes from COURSES seoul-kpop-day, fares from data.py,
# the venue last trains and closure date from VENUES.
KPOPDAY = POSTS["seoul-kpop-day-route-2026"]["langs"]["en"]["body"]
_KP_COURSE = {c["id"]: c for c in data.COURSES}["seoul-kpop-day"]
_KP_MIN = sum(s[4] for s in _KP_COURSE["stops"])
check(_KP_MIN == 325, f"kpop-day post: course minutes are {_KP_MIN}, not 325")
check(len(_KP_COURSE["stops"]) == 6, "kpop-day post: stop count drifted")
for _stop in _KP_COURSE["stops"]:
    check(f"{_stop[4]}" in KPOPDAY, f"kpop-day post: stop minutes {_stop[4]} missing")
check(6 * data.SUBWAY_FARE == 9_300 and "9,300" in KPOPDAY,
      "kpop-day post: six fares no longer add to 9,300")
check(data.SUBWAY_FARE + 100 == 1_650 and 6 * 1_650 == 9_900 and "9,900" in KPOPDAY,
      "kpop-day post: six single tickets no longer add to 9,900")
check(9_900 - 9_300 == 600 and "600" in KPOPDAY,
      "kpop-day post: the single-ticket difference drifted")
check("500-won deposit" in KPOPDAY, "kpop-day post: the deposit is missing")
_SHOP = {s["key"]: s["won"] for s in data.SHOP_PRICES}
check(_SHOP["coffee"] == 5_000 and "5,000" in KPOPDAY, "kpop-day post: coffee anchor drifted")
check(9_300 + 5_000 == 14_300 and "14,300" in KPOPDAY,
      "kpop-day post: the coffee-day total drifted")
check(325 + 5 * 15 == 400 and "400" in KPOPDAY,
      "kpop-day post: the 400-minute day drifted")
check("30-minute transfer window" in KPOPDAY, "kpop-day post: transfer window missing")
check(V["kspo"]["last_wd"] == "00:38" and "00:38" in KPOPDAY
      and V["kspo"]["last_we"] == "23:49" and "23:49" in KPOPDAY,
      "kpop-day post: KSPO last trains drifted")
check(V["jamsil"]["last_wd"] == "00:50 / 00:54" and "00:50" in KPOPDAY and "00:54" in KPOPDAY,
      "kpop-day post: Jamsil weekday last trains drifted")
check(V["jamsil"]["last_we"] == "23:50 / 23:54" and "23:50" in KPOPDAY and "23:54" in KPOPDAY,
      "kpop-day post: Jamsil weekend last trains drifted")
check(V["jamsil"].get("closed") == "2026-09-21" and "21 September 2026" in KPOPDAY,
      "kpop-day post: the Jamsil closure date drifted")
check(V["kspo"]["walk"] == 10 and "10-minute walk" in KPOPDAY
      and V["jamsil"]["walk"] == 8 and "8-minute walk" in KPOPDAY,
      "kpop-day post: venue walk times drifted")
check("10:30–22:00" in KPOPDAY, "kpop-day post: Starfield Library hours drifted")

# Busan two-day course: stop minutes from COURSES busan-food-2d, taxi meter
# figures from TAXI_CITIES busan.
BUSAN = POSTS["busan-two-day-itinerary-gamcheon-haeundae-2026"]["langs"]["en"]["body"]
_BS_COURSE = {c["id"]: c for c in data.COURSES}["busan-food-2d"]
_BS_MIN = sum(s[4] for s in _BS_COURSE["stops"])
check(_BS_MIN == 550, f"busan post: course minutes are {_BS_MIN}, not 550")
check(len(_BS_COURSE["stops"]) == 5, "busan post: stop count drifted")
for _stop in _BS_COURSE["stops"]:
    check(f"{_stop[4]}" in BUSAN, f"busan post: stop minutes {_stop[4]} missing")
check(100 + 90 + 120 == 310 and "310" in BUSAN, "busan post: day 1 minutes drifted")
check(120 + 120 == 240 and "240" in BUSAN, "busan post: day 2 minutes drifted")
check(310 + 240 == 550, "busan post: days no longer add to 550")
check(550 - 120 == 430 and "430" in BUSAN, "busan post: the no-capsule course drifted")
check(430 - 120 == 310 and "310" in BUSAN, "busan post: the three-stop course drifted")
check(550 + 4 * 15 == 610 and "610" in BUSAN, "busan post: the 610-minute total drifted")
check(610 // 2 == 305 and "305" in BUSAN, "busan post: the per-day average drifted")
_BT = data.TAXI_CITIES["busan"]
check(_BT["base"] == 4_800 and _BT["base_km"] == 2.0 and "4,800" in BUSAN and "2.0 km" in BUSAN,
      "busan post: taxi base drifted")
check(_BT["per_m"] == 132 and _BT["per_won"] == 100 and "132 m" in BUSAN,
      "busan post: taxi distance step drifted")
def _busan_fare(km: float) -> int:
    return _BT["base"] + math.ceil(max(0.0, km - _BT["base_km"]) * 1000 / _BT["per_m"]) * _BT["per_won"]
for _km, _won in ((3, 5_600), (5, 7_100), (10, 10_900)):
    check(_busan_fare(_km) == _won, f"busan post: {_km} km taxi fare computed {_busan_fare(_km)}")
    check(f"{_won:,}" in BUSAN, f"busan post: {_won:,} taxi fare missing")
check(round(10_900 * 1.2 / 100) * 100 == 13_100 and "13,100" in BUSAN,
      "busan post: the 23:30 night fare drifted")
check(round(10_900 * 1.3 / 100) * 100 == 14_200 and "14,200" in BUSAN,
      "busan post: the 01:00 night fare drifted")
check(_BT["night"][1][2] == 0.3, "busan post: the 30% night band drifted")
for _band in ("23:00", "00:00", "02:00", "04:00"):
    check(_band in BUSAN, f"busan post: night band time {_band} missing")

# Korean numbers for prices: the eight NUMBER_PRICES readings, the unit words
# and the native counting forms all come from data.py.
WON = POSTS["korean-won-numbers-pronunciation-2026"]["langs"]["en"]["body"]
for _p in data.NUMBER_PRICES:
    check(_p["ko"] in WON, f"won post: reading {_p['ko']!r} missing")
    check(f"{_p['won']:,}" in WON, f"won post: amount {_p['won']:,} missing")
check(data.SUBWAY_FARE == 1_550 and data.TMONEY_CARD_PRICE == 3_000
      and data.AREX_T1_SEOUL == 4_750 and data.AIRPORT_BUS_FARE == 17_000
      and data.REFUND_MIN == 15_000 and data.CLIMATE_PASS[7] == 20_000
      and data.TAXI_CITIES["seoul"]["base"] == 4_800 and data.CLIMATE_PASS[1] == 5_000,
      "won post: the eight price anchors drifted from data.py")
for _u in data.NUMBER_UNITS:
    check(_u["ko"] in WON, f"won post: unit {_u['ko']} missing")
    check(f"{_u['won']:,}" in WON, f"won post: unit value {_u['won']:,} missing")
for _c in data.NUMBER_COUNTING:
    check(_c["ko"] in WON, f"won post: counting word {_c['ko']} missing")
check("십만 원" in WON and "백만 원" in WON, "won post: the ten-thousand readings drifted")
check("십오천" in WON, "won post: the colloquial 십오천 is missing")

# Gimpo guide backfill: es/id now exist with the same sources.
_GG = POSTS["gimpo-airport-to-seoul-arrival-guide-2026"]["langs"]
check("es" in _GG and "id" in _GG, "gimpo post: es/id backfill missing")
check("₩1.750" in _GG["es"]["body"] and "₩1.650" in _GG["es"]["body"],
      "gimpo post: es fare figures missing")
check("₩1.750" in _GG["id"]["body"] and "₩1.650" in _GG["id"]["body"],
      "gimpo post: id fare figures missing")

# Jeju three-day course: stop minutes from COURSES jeju-3d, taxi fares from
# TAXI_CITIES jeju, one night band 23:00-04:00 at 20%.
JEJU = POSTS["jeju-three-day-itinerary-hamdeok-seongsan-2026"]["langs"]["en"]["body"]
_JJ = {c["id"]: c for c in data.COURSES}["jeju-3d"]
_JJ_MIN = sum(s[4] for s in _JJ["stops"])
check(_JJ_MIN == 430, f"jeju post: course minutes are {_JJ_MIN}, not 430")
check(len(_JJ["stops"]) == 5, "jeju post: stop count drifted")
check(all(s[3] == "" for s in _JJ["stops"]), "jeju post: a stop now has a subway line")
for _stop in _JJ["stops"]:
    check(f"{_stop[4]}" in JEJU, f"jeju post: stop minutes {_stop[4]} missing")
check(90 + 120 == 210 and "210" in JEJU, "jeju post: Day 1 minutes drifted")
check(90 + 60 == 150 and "150" in JEJU, "jeju post: Day 2 minutes drifted")
check(210 + 150 + 70 == 430, "jeju post: days no longer add to 430")
check(430 - 70 == 360 and "360" in JEJU, "jeju post: the two-day course drifted")
check(90 + 120 + 90 == 300 and "300" in JEJU, "jeju post: the three-stop course drifted")
_JT = data.TAXI_CITIES["jeju"]
check(_JT["base"] == 4_300 and _JT["base_km"] == 2.0 and "4,300" in JEJU and "2.0 km" in JEJU,
      "jeju post: taxi base drifted")
check(_JT["per_m"] == 126 and _JT["per_won"] == 100 and "126 m" in JEJU,
      "jeju post: taxi distance step drifted")
check(_JT["time_sec"] == 31 and "31 seconds" in JEJU, "jeju post: taxi time step drifted")
def _jeju_fare(km: float) -> int:
    return _JT["base"] + round(max(0.0, km - _JT["base_km"]) * 1000 / _JT["per_m"]) * _JT["per_won"]
for _km, _won in ((3, 5_100), (5, 6_700), (10, 10_600)):
    check(_jeju_fare(_km) == _won, f"jeju post: {_km} km taxi fare computed {_jeju_fare(_km)}")
    check(f"{_won:,}" in JEJU, f"jeju post: {_won:,} taxi fare missing")
check(round(_jeju_fare(10) * 1.2 / 100) * 100 == 12_700 and "12,700" in JEJU,
      "jeju post: the 23:30 night fare drifted")
check(_JT["night"] == [("23:00", "04:00", 0.20)], "jeju post: the single 20% night band drifted")
for _t in ("23:00", "04:00"):
    check(_t in JEJU, f"jeju post: night band time {_t} missing")

# Seoul to Incheon Airport: AREX fares, first/last trains, AIRPORT_AREAS
# minutes and taxi ranges, and the express premium arithmetic.
TOICN = POSTS["seoul-to-incheon-airport-departure-2026"]["langs"]["en"]["body"]
check(data.AREX_T1_SEOUL == 4_750 and data.AREX_T2_SEOUL == 5_350 and data.AREX_EXPRESS == 13_000,
      "to-airport post: AREX fares drifted")
for _v in ("4,750", "5,350", "13,000", "17,000", "05:20", "23:40", "22:48", "43", "59"):
    check(_v in TOICN, f"to-airport post: {_v} missing")
for _a in data.AIRPORT_AREAS:
    check(f"{_a['arex_min']} min" in TOICN, f"to-airport post: train {_a['arex_min']} min missing")
    lo, hi = _a["taxi"]
    check(f"{lo:,}–{hi:,}" in TOICN, f"to-airport post: taxi range {lo:,}–{hi:,} missing")
    if _a.get("bus"):
        check(f"{_a['bus']}" in TOICN and f"{_a['bus_min']} min" in TOICN,
              f"to-airport post: bus {_a['bus']} {_a['bus_min']} min missing")
_ga = data.AIRPORT_AREAS
check(data.AIRPORT_BUS_FARE == 17_000 and "17,000" in TOICN, "to-airport post: bus fare drifted")
check(data.AREX_EXPRESS - data.AREX_T1_SEOUL == 8_250 and "8,250" in TOICN,
      "to-airport post: the express premium drifted")
check(59 - 43 == 16 and round(8_250 / 16) == 516 and "516" in TOICN,
      "to-airport post: the 516 won a minute figure drifted")
check(data.AREX_T1_SEOUL * 4 == 19_000 and data.AREX_EXPRESS * 4 == 52_000
      and "19,000" in TOICN and "52,000" in TOICN, "to-airport post: four-adult totals drifted")
_my = {a["id"]: a for a in data.AIRPORT_AREAS}["myeongdong"]["taxi"]
check(_my == (65_000, 75_000) and "16,250" in TOICN and "18,750" in TOICN,
      "to-airport post: four-way taxi split drifted")
_se = data.TAXI_CITIES["seoul"]
check([w[:3] for w in _se["night"]] == [("22:00", "23:00", 0.20), ("23:00", "02:00", 0.40), ("02:00", "04:00", 0.20)],
      "to-airport post: Seoul night bands drifted")

# Savings post: nine price rules, all from data.py values.
SAVE = POSTS["korea-trip-savings-price-rules-2026"]["langs"]["en"]["body"]
check(data.SUBWAY_FARE == 1_550 and data.TMONEY_CARD_PRICE == 3_000
      and "1,550" in SAVE and "1,650" in SAVE and "1,240" in SAVE,
      "savings post: subway fare anchors drifted")
check(data.TMONEY_CARD_PRICE // (1_650 - 1_550) == 30 and "30th ride" in SAVE,
      "savings post: the 30-ride break-even drifted")
for _p, _taps in ((1, 4), (3, 7), (7, 13)):
    check(math.ceil(data.CLIMATE_PASS[_p] / data.SUBWAY_FARE) == _taps,
          f"savings post: Climate Card {_p}-day break-even drifted")
for _v in ("5,000", "10,000", "20,000", "32,550", "23,000", "9,550"):
    check(_v in SAVE, f"savings post: {_v} missing")
check(1_550 * 21 == 32_550 and 20_000 + 3_000 == 23_000 and 32_550 - 23_000 == 9_550,
      "savings post: the 7-day Climate Card arithmetic drifted")
check(2 * 1_550 + 900 + 550 == 4_550 and 4 * 1_550 == 6_200 and 2 * 1_550 + 2 * 550 == 4_200,
      "savings post: family fare arithmetic drifted")
for _v in ("4,550", "6,200", "4,200", "550", "900"):
    check(_v in SAVE, f"savings post: family figure {_v} missing")
for _amt in (15_000, 20_000, 50_000, 100_000, 300_000, 1_000_000):
    check(f"{refund_for(_amt):,}" in SAVE, f"savings post: refund for {_amt:,} missing")
check(refund_for(100_000) * 3 == 21_000 and "21,000" in SAVE, "savings post: split refund drifted")
for _v in (data.REFUND_MIN, data.INSTANT_MAX_RECEIPT, data.INSTANT_MAX_TRIP,
           data.DOWNTOWN_MAX_RECEIPT, data.CUSTOMS_CHECK_REFUND):
    check(f"{_v:,}" in SAVE, f"savings post: cap {_v:,} missing")
_ST = data.TAXI_CITIES["seoul"]
check(_ST["base"] == 4_800 and _ST["base_km"] == 1.6 and "4,800" in SAVE and "1.6 km" in SAVE,
      "savings post: Seoul taxi base drifted")
def _seoul_fare5() -> int:
    return _ST["base"] + round((5 - _ST["base_km"]) * 1000 / _ST["per_m"]) * _ST["per_won"]
check(_seoul_fare5() == 7_400 and "7,400" in SAVE, "savings post: 5 km daytime fare drifted")
check("8,920" in SAVE and "10,340" in SAVE, "savings post: 5 km night fares missing")
for _v in ("455", "591", "909", "9,091", "77%"):
    check(_v in SAVE, f"savings post: VAT figure {_v} missing")

# Brackets-post es/id backfill: both languages present with the same table.
_BK = POSTS["korea-tax-refund-brackets-thresholds-2026"]["langs"]
check("es" in _BK and "id" in _BK, "brackets post: es/id backfill missing")
check("₩7.000" in _BK["es"]["body"] and "74.999" in _BK["es"]["body"],
      "brackets post: es figures missing")
check("₩7.000" in _BK["id"]["body"] and "74.999" in _BK["id"]["body"],
      "brackets post: id figures missing")

# --- 2026-12-21 batch -------------------------------------------------------
_SEVEN = {"en", "es", "id", "ja", "zh-tw", "zh-cn", "ko"}
CT = POSTS["seoul-station-city-airport-terminal-2026"]["langs"]
check(set(CT) == _SEVEN, "city terminal post: 7 languages missing")
CTT = CT["en"]["body"]
for _v in ("05:20", "19:00", "18:50", "05:30", "3 h 20", "13,000", "9,500", "43 min", "51 min",
           "06:10", "22:50", "4,750", "5,350", "18,500", "19,100", "150 cm", "50 kg",
           "06:30", "17:00", "05:00", "20:20", "1599-7788", "1544-7788"):
    check(_v in CTT, f"city terminal post: {_v} missing")
check(f"{data.AREX_EXPRESS:,}" in CTT and f"{data.AREX_T1_SEOUL:,}" in CTT
      and f"{data.AREX_T2_SEOUL:,}" in CTT, "city terminal post: AREX fares drifted")
check("14:00" in CTT and "13:40" in CTT, "city terminal post: 17:00 worked example missing")
check("21:50" in CTT and "22:10" in CTT, "city terminal post: last-flight arithmetic drifted")

D4 = POSTS["seoul-4-day-first-itinerary-2026"]["langs"]
check("es" in D4 and "id" in D4, "4-day post: es/id backfill missing")
check("960" in D4["es"]["body"] and "960" in D4["id"]["body"]
      and "12.400" in D4["es"]["body"] and "12.400" in D4["id"]["body"],
      "4-day post: es/id figures missing")

GJ = POSTS["gyeongju-day-trip-seoul-ktx-2026"]["langs"]
check(set(GJ) == _SEVEN, "gyeongju post: 7 languages missing")
GJT = GJ["en"]["body"]
_GJ_COURSE = next(c for c in data.COURSES if c["id"] == "gyeongju-palace-day")
_check_mins = [s[4] for s in _GJ_COURSE["stops"]]
check(_check_mins == [100, 60, 40, 90] and sum(_check_mins) == 290,
      "gyeongju post: course minutes drifted from data.py")
for _v in ("100", "60", "40", "90", "290", "44,500", "89,000", "05:13", "21:33",
           "1,450", "1,500", "5,800", "94,800", "97,800", "3,000", "30 minutes",
           "17:00", "21:30", "4 May 2023", "10 km", "50, 51 and 70", "700, 710 and 711"):
    check(_v in GJT, f"gyeongju post: {_v} missing")
check(2 * 44_500 == 89_000 and 4 * 1_450 == 5_800 and 89_000 + 5_800 == 94_800
      and 94_800 + 3_000 == 97_800, "gyeongju post: arithmetic drifted")

KC = POSTS["seoul-kpop-year-end-calendar-2026-2027"]["langs"]
check(set(KC) == _SEVEN, "kpop calendar post: 7 languages missing")
KCT = KC["en"]["body"]
import data_kpop  # noqa: E402
_ups = [s for s in data_kpop.STAGES if any(d >= "2026-12-21" for d, _ in s["shows"])]
check(len(_ups) == 11, f"kpop calendar post: {len(_ups)} upcoming shows (want 11)")
check(sum(1 for s in _ups for d, _ in s["shows"] if d >= "2026-12-21") == 29,
      "kpop calendar post: night count drifted")
check(V["kspo"]["last_wd"] in KCT and V["kspo"]["last_we"] in KCT,
      "kpop calendar post: KSPO last trains drifted")
check(V["gocheok"]["last_wd"] in KCT and V["gocheok"]["last_we"] in KCT,
      "kpop calendar post: Gocheok last trains drifted")
check("23:30" in KCT and "23:32" in KCT and "70,000–90,000" in KCT,
      "kpop calendar post: Inspire shuttle values missing")
check("25 December" in KCT and "1 January" in KCT and "holiday" in KCT,
      "kpop calendar post: holiday rule missing")

# --- 2026-12-22 batch -------------------------------------------------------
_DF = POSTS["korea-duty-free-customs-allowance-2026"]["langs"]
check(set(_DF) == _SEVEN, "duty-free post: 7 languages missing")
_DFT = _DF["en"]["body"]
for _v in ("US$800", "2 L", "US$400", "200 cigarettes", "20 ml", "100 ml", "US$10,000",
           "30%", "200,000 won", "40%", "60%", "100,000 won", "5 kg", "40 kg",
           "under 19", "nicotine &lt; 1%", "Terminal 1", "Terminal 2"):
    check(_v in _DFT, f"duty-free post: {_v} missing")
check(len({tuple(u for _, u in e["sources"]) for e in _DF.values()}) == 1
      and len(_DF["en"]["sources"]) == 4, "duty-free post: source URLs differ or count drifted")
for _v in ("{{FIGURE}}", "{{CTA}}"):
    check(all(_v in e["body"] for e in _DF.values()), f"duty-free post: {_v} token missing")

_PH2 = POSTS["korea-pharmacy-open-late-night-2026"]["langs"]
check("es" in _PH2 and "id" in _PH2, "pharmacy post: es/id backfill missing")
check("10.340" in _PH2["es"]["body"] and "10.340" in _PH2["id"]["body"],
      "pharmacy post: es/id taxi figure missing")
check(len({tuple(u for _, u in e["sources"]) for e in _PH2.values()}) == 1,
      "pharmacy post: es/id sources differ")

_KB = POSTS["korea-kpop-ticket-booking-nol-world-2026"]["langs"]
check(set(_KB) == _SEVEN, "kpop booking post: 7 languages missing")
_KBT = _KB["en"]["body"]
for _v in ("world.nol.com", "Interpark Global", "₩8,000", "24 hours", "10 minutes",
           "7 minutes", "Visa", "Mastercard", "AMEX", "JCB", "UnionPay", "20:00",
           "19:55", "132,000", "143,000", "172,000", "4.7–6.1%"):
    check(_v in _KBT, f"kpop booking post: {_v} missing")
_KBJ = json.dumps(_KB["en"], ensure_ascii=False)
check("Melon Ticket" in _KBJ and "YES24" in _KBJ, "kpop booking post: Korean-first sellers missing")
check(round(8000 / 132000 * 100, 1) == 6.1 and round(8000 / 172000 * 100, 1) == 4.7,
      "kpop booking post: fee percentage arithmetic drifted")

_AT = POSTS["incheon-airport-taxi-to-seoul-by-area-2026"]["langs"]
check(set(_AT) == _SEVEN, "airport taxi post: 7 languages missing")
_ATT = _AT["en"]["body"]
for _a in data.AIRPORT_AREAS:
    _lo, _hi = _a["taxi"]
    check(f"{_lo:,}–{_hi:,}" in _ATT, f"airport taxi post: {_a['id']} range missing")
    check(f"₩{_lo // 4:,}–{_hi // 4:,}" in _ATT, f"airport taxi post: {_a['id']} per-head split missing")
    check(f"{_a['taxi_min']}" in _ATT and f"{_a['arex_min']} min" in _ATT,
          f"airport taxi post: {_a['id']} minutes missing")
    if _a.get("bus"):
        check(_a["bus"] in _ATT and f"{_a['bus_min']} min" in _ATT,
              f"airport taxi post: {_a['id']} bus missing")
for _v in (f"{data.AIRPORT_BUS_FARE:,}", f"{data.AREX_T1_SEOUL:,}", f"{data.AREX_T2_SEOUL:,}",
           f"{data.AREX_EXPRESS:,}", f"{4 * data.AIRPORT_BUS_FARE:,}",
           f"{4 * data.AREX_T1_SEOUL:,}", "10,340", "7,400", "22:00", "23:00", "02:00",
           data.AREX_LAST["T1"], data.AREX_LAST["T2"], data.AREX_EXPRESS_LAST):
    check(_v in _ATT, f"airport taxi post: {_v} missing")

# taxi night-meter clarification (₩10,340 night table vs 7,400 × 1.4) and the
# savings-post lead that now names both night bands.
check("6,700" in TAXI and "140" in TAXI and "10,360" in TAXI,
      "taxi post: night meter clarification missing")
_SAVE_L = POSTS["korea-trip-savings-price-rules-2026"]["langs"]
check("after 23:00" not in _SAVE_L["en"]["lead"] and "22:00" in _SAVE_L["en"]["lead"],
      "savings post: en lead still says after 23:00 only")
check("22:00" in _SAVE_L["es"]["lead"] and "22:00" in _SAVE_L["id"]["lead"],
      "savings post: es/id lead lacks the 22:00 band")
check("22시" in _SAVE_L["ko"]["lead"] and "22時" in _SAVE_L["ja"]["lead"],
      "savings post: ko/ja lead lacks the 22:00 band")

# --- 2026-12-23 advance batch (published 2026-12-22) -----------------------
_PL = POSTS["seoul-palaces-winter-hours-fees-2026"]["langs"]
check(set(_PL) == _SEVEN, "palaces post: 7 languages missing")
_PLT = _PL["en"]["body"]
for _v in ("16:00", "17:00", "17:30", "16:30", "20:00", "21:00", "3,000", "2,400",
           "1,000", "800", "5,000", "2,500", "10:30", "11:30", "14:30",
           "13:30", "12:30", "10:00", "15:30", "18:00", "18:30", "6,000",
           "6 months", "20 May 2024", "Jongmyo", "100 visitors", "50 online"):
    check(_v in _PLT, f"palaces post: {_v} missing")
check("₩10,000 to ₩6,000" in _PLT, "palaces post: integrated ticket correction missing")
check("₩10,000 for adults" not in _PLT and "valid for 3 months" not in _PLT,
      "palaces post: old integrated-ticket figure still present")
check(len({tuple(u for _, u in e["sources"]) for e in _PL.values()}) == 1
      and len(_PL["en"]["sources"]) == 5, "palaces post: source URLs differ or count drifted")
for _v in ("{{FIGURE}}", "{{CTA}}"):
    check(all(_v in e["body"] for e in _PL.values()), f"palaces post: {_v} token missing")

_VN = POSTS["seoul-concert-venues-capacity-station-2026"]["langs"]
check(set(_VN) == _SEVEN, "venues post: 7 languages missing")
_VNT = _VN["en"]["body"]
for _v in ("66,000", "17,000", "15,000", "11,000", "Exit 3", "Exit 2", "Exit 1", "Exit 7",
           "10 min", "3 min", "8 min", "21 September 2026", "Olympic Park", "Guil"):
    check(_v in _VNT, f"venues post: {_v} missing")
for _vid, _ven in V.items():
    check(_ven["capacity"] in _VNT, f"venues post: {_vid} capacity drifted")
    check(_ven["last_wd"] in _VNT and _ven["last_we"] in _VNT,
          f"venues post: {_vid} last trains drifted")
check(set(POSTS["seoul-concert-venues-capacity-station-2026"]["cta"]) & {"concert-venues", "ticketing-clock"},
      "venues post: kpop-hub CTA missing")
check(len({tuple(u for _, u in e["sources"]) for e in _VN.values()}) == 1
      and len(_VN["en"]["sources"]) == 5, "venues post: source URLs differ or count drifted")
for _v in ("{{FIGURE}}", "{{CTA}}"):
    check(all(_v in e["body"] for e in _VN.values()), f"venues post: {_v} token missing")

_NB = POSTS["seoul-to-incheon-airport-night-bus-2026"]["langs"]
check(set(_NB) == _SEVEN, "night bus post: 7 languages missing")
_NBT = _NB["en"]["body"]
for _v in ("05:20", "06:20", "59", "N6002", "N6000", "N6701", "N6703",
           "17,000", "18,000", "10,000", "12,000", "22:20", "03:20", "23:20", "03:30",
           "23:00", "02:55", "03:15", "04:15", "04:35", "04:40", "04:50", "04:57",
           "04:45", "05:00", "05:07", "10,340", "7,400", "13,000", "43 minutes"):
    check(_v in _NBT, f"night bus post: {_v} missing")
check(len({tuple(u for _, u in e["sources"]) for e in _NB.values()}) == 1
      and len(_NB["en"]["sources"]) == 5, "night bus post: source URLs differ or count drifted")
for _v in ("{{FIGURE}}", "{{CTA}}"):
    check(all(_v in e["body"] for e in _NB.values()), f"night bus post: {_v} token missing")

_VG = POSTS["korea-vegan-restaurant-card-phrases-2026"]["langs"]
check("es" in _VG and "id" in _VG, "vegan post: es/id backfill missing")
check("12" in _VG["es"]["body"] and "1330" in _VG["es"]["body"]
      and "1330" in _VG["id"]["body"] and "1345" in _VG["id"]["body"],
      "vegan post: es/id figures missing")
check(len({tuple(u for _, u in e["sources"]) for e in _VG.values()}) == 1,
      "vegan post: es/id sources differ")
check(POSTS["korea-vegan-restaurant-card-phrases-2026"]["updated"] == "2026-12-26",
      "vegan post: updated date missing")

# --- 2026-12-24 batch (S10 draft, Nov 2026 Seoul dining-out prices) ---------
_MP = POSTS["seoul-meal-prices-8-dishes-2026"]
check(_MP["category"] == "food" and _MP["publish"] == "2026-12-24",
      "meal prices post: category or publish date drifted")
_MPL = _MP["langs"]
check(set(_MPL) == _SEVEN, "meal prices post: 7 languages missing")
_MPD = {d["key"]: d for d in data.MEAL_PRICES_NOV_2026["dishes"]}
_MPT = _MPL["en"]["body"]
for _k, _d in _MPD.items():
    check(f"₩{_d['nov']:,}" in _MPT, f"meal prices post: {_k} Nov 2026 price missing")
    check(f"₩{_d['oct']:,}" in _MPT, f"meal prices post: {_k} Oct 2026 price missing")
    check(_d["yoy"] in _MPT and _d["ytd"] in _MPT, f"meal prices post: {_k} rate missing")
    check(f"{_d['nov']:,}" in _MPL["ko"]["body"] and f"{_d['nov']:,}" in _MPL["ja"]["body"],
          f"meal prices post: {_k} number missing in ko/ja")
# the October table read on price.go.kr and the converted/ as-served split
check(str(data.MEAL_PRICES_NOV_2026["samgyeopsal_as_served_oct"]) == "18231"
      and "18,231" in _MPT and "18.231" in _MPL["es"]["body"] and "18.231" in _MPL["id"]["body"],
      "meal prices post: as-served samgyeopsal figure missing")
# three daily budgets are the sum of the dish prices above
_b = data.MEAL_PRICES_NOV_2026["budgets"]
check(_MPD["gimbap"]["nov"] + _MPD["jajangmyeon"]["nov"] + _MPD["kimchi_jjigae"]["nov"] == _b["budget"],
      "meal prices post: budget day arithmetic drifted")
check(_MPD["kimchi_jjigae"]["nov"] + _MPD["kalguksu"]["nov"] + _MPD["bibimbap"]["nov"] == _b["mid"],
      "meal prices post: mid-range day arithmetic drifted")
check(_MPD["gimbap"]["nov"] + _MPD["naengmyeon"]["nov"] + _MPD["samgyeopsal_200g"]["nov"] == _b["bbq"],
      "meal prices post: BBQ day arithmetic drifted")
for _k, _v in (("budget", _b["budget"]), ("mid", _b["mid"]), ("bbq", _b["bbq"])):
    check(f"{_v:,}" in _MPT and f"{_v:,}" in _MPL["ko"]["body"],
          f"meal prices post: {_k} budget {_v} missing")
# monthly moves and inflation figures
for _v in ("+₩77", "+0.9%", "+₩103", "+0.5%", "+0.8%", "2.9%", "2.8%", "2.7%",
           "2.5% → 2.9% → 3.0%", "13-month", "₩18,231", "₩21,406", "10% VAT"):
    check(_v in _MPT, f"meal prices post: {_v} missing")
check("₩3,700" in _MPL["en"]["faq"][3][1] and "3,700" in _MPL["ko"]["faq"][3][1],
      "meal prices post: Nov 2025 gimbap comparison missing")
check("Statistics Korea" not in _MPT, "meal prices post: old agency name (Statistics Korea) still present")
check("Ministry of Data and Statistics" in _MPT,
      "meal prices post: Ministry of Data and Statistics missing")
# every language carries the same figure bars and tokens
for _code, _e in _MPL.items():
    check([x["value"] for x in _e["figure"]["bars"]] == [_d["nov"] for _d in data.MEAL_PRICES_NOV_2026["dishes"]],
          f"meal prices post: {_code} figure bars drifted")
    for _t in ("{{FIGURE}}", "{{CTA}}"):
        check(_t in _e["body"], f"meal prices post: {_code} {_t} token missing")
check(len({tuple(u for _, u in e["sources"]) for e in _MPL.values()}) == 1
      and len(_MPL["en"]["sources"]) == 5, "meal prices post: source URLs differ or count drifted")
check("price.go.kr" in _MPL["en"]["sources"][0][1] and "12239441" in _MPL["en"]["sources"][2][1],
      "meal prices post: primary source links drifted")
check(set(_MP["cta"]) == {"live-korea", "diet-card"}, "meal prices post: CTA drifted")

# --- 2026-12-22 es/id backfill batch (6 posts) -------------------------------
_BACKFILL = {
    "korea-t-money-card-where-to-buy-2026": ("3.000", "1.550", "500"),
    "olive-young-tax-refund-instant-vs-airport-2026": ("75.000", "1.000.000", "15.000"),
    "seoul-airport-bus-6015-vs-arex-2026": ("17.000", "4.750", "23:19"),
    "korea-allergy-card-restaurant-2026": ("19", "11", "1330"),
    "kspo-dome-gocheok-last-train-after-concert-2026": ("00:38", "23:49", "23:07"),
    "inspire-arena-incheon-concert-transfer-2026": ("23:30", "23:32", "70.000"),
}
_BACKFILL_UPDATED = {
    "olive-young-tax-refund-instant-vs-airport-2026",
    "seoul-airport-bus-6015-vs-arex-2026",
    "korea-allergy-card-restaurant-2026",
    "kspo-dome-gocheok-last-train-after-concert-2026",
}  # source links refreshed 26 Dec 2026 (deep-source pass)
for _slug, _nums in _BACKFILL.items():
    _L = POSTS[_slug]["langs"]
    check("es" in _L and "id" in _L, f"backfill {_slug}: es/id missing")
    check(len({tuple(u for _, u in e["sources"]) for e in _L.values()}) == 1,
          f"backfill {_slug}: es/id sources differ")
    # korea-t-money-card: 2026-12-27 EN 글에 자사 디지털 상품(K12) keybox 링크 1개 추가
    _LINKED_1227 = {"olive-young-tax-refund-instant-vs-airport-2026", "seoul-airport-bus-6015-vs-arex-2026",
                    "kspo-dome-gocheok-last-train-after-concert-2026", "inspire-arena-incheon-concert-transfer-2026",
                    "korea-t-money-card-where-to-buy-2026"}
    _want_upd = ("2026-12-27" if _slug in _LINKED_1227 else
                 ("2026-12-26" if _slug in _BACKFILL_UPDATED else "2026-12-22"))
    check(POSTS[_slug]["updated"] == _want_upd, f"backfill {_slug}: updated date missing")
    for _code in ("es", "id"):
        for _n in _nums:
            check(_n in _L[_code]["body"], f"backfill {_slug} [{_code}]: {_n} missing")

# --- 2026-12-22 es/id backfill batch 2 (6 posts) -----------------------------
_BACKFILL2 = {
    "myeongdong-vs-hongdae-where-to-stay-2026": ("1.550", "55 min", "4.750"),
    "korea-daily-budget-cafe-convenience-taxi-2026": ("1.550", "6.500", "26.300"),
    "seoul-evening-route-hongdae-mangwon-hangang-2026": ("195", "4.650", "1.550"),
    "seoul-taxi-app-foreign-card-2026": ("4.800", "10.340", "131"),
    "korea-cash-vs-card-2026": ("29.590", "4.750", "10.340"),
    "gocheok-dome-baseball-concert-day-2026": ("16.000", "25.000", "23:07"),
}
for _slug, _nums in _BACKFILL2.items():
    _L = POSTS[_slug]["langs"]
    check("es" in _L and "id" in _L, f"backfill2 {_slug}: es/id missing")
    check(len({tuple(u for _, u in e["sources"]) for e in _L.values()}) == 1,
          f"backfill2 {_slug}: es/id sources differ")
    check(POSTS[_slug]["updated"] >= "2026-12-22", f"backfill2 {_slug}: updated date missing")
    for _code in ("es", "id"):
        for _n in _nums:
            check(_n in _L[_code]["body"], f"backfill2 {_slug} [{_code}]: {_n} missing")
check("/es/tools/diet-card/" in POSTS["korea-daily-budget-cafe-convenience-taxi-2026"]["langs"]["es"]["body"]
      and "/id/tools/taxi-card/" in POSTS["korea-daily-budget-cafe-convenience-taxi-2026"]["langs"]["id"]["body"],
      "backfill2 daily budget: localised tool links missing")

# --- 2026-12-22 es/id backfill batch 3 (final 6 posts → 55/55 × 7 languages) --
_BACKFILL3 = {
    "busan-jeju-incheon-taxi-fare-2026": ("11.200", "10.600", "15.660", "126 m"),
    "incheon-airport-to-seoul-station-2026": ("4.750", "5.350", "13.000", "23:38"),
    "seoul-cafe-study-spots-seongsu-2026": ("14.600", "3.100", "132 m", "304 m"),
    "seoul-palace-village-walking-route-2026": ("3.000", "6.000", "16:00", "100.000"),
    "seoul-rainy-day-indoor-route-2026": ("6.200", "17.700", "360", "4.650"),
    "seoul-world-cup-stadium-concert-2026": ("66.000", "23:49", "00:45", "56"),
}
for _slug, _nums in _BACKFILL3.items():
    _L = POSTS[_slug]["langs"]
    check(set(_L) == _SEVEN, f"backfill3 {_slug}: seven languages missing")
    check(len({tuple(u for _, u in e["sources"]) for e in _L.values()}) == 1,
          f"backfill3 {_slug}: es/id sources differ")
    check(POSTS[_slug]["updated"] >= "2026-12-22", f"backfill3 {_slug}: updated date missing")
    for _code in ("es", "id"):
        for _n in _nums:
            check(_n in _L[_code]["body"], f"backfill3 {_slug} [{_code}]: {_n} missing")
        for _tok in ("{{FIGURE}}", "{{CTA}}"):
            check(_tok in _L[_code]["body"], f"backfill3 {_slug} [{_code}]: {_tok} missing")
        check(len(_L[_code]["summary"]) == 3 and len(_L[_code]["faq"]) >= 3,
              f"backfill3 {_slug} [{_code}]: summary/faq drift")
_PL3 = POSTS["seoul-palace-village-walking-route-2026"]["langs"]
check("Jardín Secreto" in _PL3["es"]["body"] and "Secret Garden" in _PL3["id"]["body"]
      and "10.000" not in json.dumps(_PL3["es"], ensure_ascii=False)
      and "10.000" not in json.dumps(_PL3["id"], ensure_ascii=False),
      "backfill3 palace: combination ticket correction (6,000 won, Secret Garden excluded) missing")
check("tres meses" not in _PL3["es"]["faq"][4][1] and "tiga bulan" not in _PL3["id"]["faq"][4][1],
      "backfill3 palace: old 3-month ticket still present")

# --- 2026-12-25 batch (S10 draft, SRT merger KTX fares + Korail Pass) --------
_KX = POSTS["ktx-suseo-korail-pass-after-srt-merger-2026"]
check(_KX["category"] == "transit" and _KX["publish"] == "2026-12-25",
      "ktx post: category or publish date drifted")
_KXL = _KX["langs"]
check(set(_KXL) == _SEVEN, "ktx post: 7 languages missing")
_KT = _KXL["en"]["body"]
# official Korail fare table (2026-09-01) numbers
for _v in ("₩54,400", "₩78,900", "₩52,900", "₩76,700", "₩39,000", "₩56,600",
           "₩21,600", "₩31,300", "₩42,000", "₩60,900", "₩40,900", "₩27,600",
           "₩33,100", "₩37,500", "₩20,100", "₩47,800", "₩42,600", "₩28,600"):
    check(_v in _KT, f"ktx post: {_v} missing from en body")
# Korail Pass official prices and the break-even arithmetic
for _v in ("₩131,000", "₩66,000", "₩186,000", "₩93,000", "₩234,000", "₩117,000",
           "₩275,000", "₩138,000"):
    check(_v in _KT, f"ktx post: pass price {_v} missing")
check(54_400 * 2 == 108_800 and 52_900 * 2 == 105_800, "ktx post: round-trip arithmetic drifted")
check(131_000 - 108_800 == 22_200 and 131_000 - 105_800 == 25_200,
      "ktx post: pass saving arithmetic drifted")
check(108_800 + 78_000 == 186_800 and 186_800 - 186_000 == 800,
      "ktx post: 3-day pass arithmetic drifted")
for _v in ("₩108,800", "₩105,800", "₩22,200", "₩25,200", "₩186,800", "₩800"):
    check(_v in _KT and _v.lstrip("₩") in _KXL["ko"]["body"], f"ktx post: {_v} missing")
# 1 Sep 2026 merger facts, booking window and the 3-year condition
for _v in ("1 September 2026", "KTX-Sancheon", "Korail+", "3 August 2026",
           "1 October 2026", "07:00 KST", "10%", "three years", "+82-1599-7777",
           "5 h 16 min", "6 h 16 min", "Fri–Sun"):
    check(_v in _KT, f"ktx post: {_v} missing")
check("4 h 40 min" not in _KT and "6 h 20 min" not in _KT,
      "ktx post: old ITX/Mugunghwa duration range still present")
# es/id number formatting carries the same fares
for _code in ("es", "id"):
    for _v in ("54.400", "52.900", "78.900", "76.700", "131.000", "108.800", "105.800", "22.200"):
        check(_v in _KXL[_code]["body"], f"ktx post [{_code}]: {_v} missing")
# every language carries the same figure bars and tokens
for _code, _e in _KXL.items():
    check([x["value"] for x in _e["figure"]["bars"]] == [108800, 105800, 131000],
          f"ktx post: {_code} figure bars drifted")
    for _t in ("{{FIGURE}}", "{{CTA}}"):
        check(_t in _e["body"], f"ktx post: {_code} {_t} token missing")
    check(len(_e["summary"]) == 3 and len(_e["faq"]) >= 3,
          f"ktx post: {_code} summary/faq drift")
# sources: five official first-party URLs only, identical across languages
check(len({tuple(u for _, u in e["sources"]) for e in _KXL.values()}) == 1
      and len(_KXL["en"]["sources"]) == 5, "ktx post: source URLs differ or count drifted")
_KXURLS = " ".join(u for _, u in _KXL["en"]["sources"])
check("rankthree" not in _KXURLS and "tistory" not in _KXURLS,
      "ktx post: secondary blog source still listed")
check("korail.com" in _KXURLS and "info.korail.com" in _KXURLS and "korea.kr" in _KXURLS,
      "ktx post: official source links missing")
check(set(_KX["cta"]) == {"transit-card", "airport-transfer"}, "ktx post: CTA drifted")

# --- 2026-12-26 batch (S10 draft, K-ETA exemption extended to 2027 vs e-Arrival Card) ---
_KE = POSTS["korea-k-eta-exemption-2027-e-arrival-card"]
check(_KE["category"] == "transit" and _KE["publish"] == "2026-12-26" and _KE["updated"] in ("2026-12-26", "2026-12-27"),
      "keta post: category or publish date drifted")
_KEL = _KE["langs"]
check(set(_KEL) == _SEVEN, "keta post: 7 languages missing")
_KET = _KEL["en"]["body"]
# official source facts: 22 countries, 72 hours, 3% card fee, US$99 warning, 10,000 won
for _v in ("22 countries", "72-hour window", "72 hours", "3% card processing fee", "US$99",
           "₩10,000", "January 1, 2027", "December 31, 2027", "www.e-arrivalcard.go.kr",
           "www.k-eta.go.kr", "Up to 9 people", "non-refundable"):
    check(_v in _KET, f"keta post: {_v!r} missing from en body")
check(10_000 * 1.03 == 10_300, "keta post: card fee arithmetic drifted")
for _v in ("3%", "99", "72"):
    check(_v in _KEL["es"]["body"] and _v in _KEL["id"]["body"], f"keta post: {_v} missing in es/id")
check(("₩10,000" in _KEL["es"]["body"] or "₩10.000" in _KEL["es"]["body"])
      and "₩10.000" in _KEL["id"]["body"], "keta post: 10,000 fee missing in es/id")
for _code, _e in _KEL.items():
    check([x["value"] for x in _e["figure"]["bars"]] == [0, 10000, 10300],
          f"keta post: {_code} figure bars drifted")
    for _t in ("{{FIGURE}}", "{{CTA}}"):
        check(_t in _e["body"], f"keta post: {_code} {_t} token missing")
    check(_e["body"].count("<table") == 1 and len(_e["summary"]) == 3 and len(_e["faq"]) == 3,
          f"keta post: {_code} table/summary/faq drift")
    check("klook" not in _e["body"].lower() and "tp.media" not in _e["body"],
          f"keta post: {_code} affiliate link inside article body")
_KEURLS = " ".join(u for _, u in _KEL["en"]["sources"])
check(len({tuple(u for _, u in e["sources"]) for e in _KEL.values()}) == 1
      and len(_KEL["en"]["sources"]) == 4, "keta post: source URLs differ or count drifted")
check("k-eta.go.kr" in _KEURLS and "korea.net" in _KEURLS and "mofa.go.kr" in _KEURLS,
      "keta post: official source links missing")
check("tistory" not in _KEURLS and "blogspot" not in _KEURLS and "medium.com" not in _KEURLS,
      "keta post: secondary blog source listed")
check(set(_KE["cta"]) == {"airport-transfer", "transit-card"}, "keta post: CTA drifted")

check(all(set(p["langs"]) == _SEVEN for p in POSTS.values()),
      "blog: some post is still missing one of the seven languages")
# --- 2026-12-27 batch (S10 draft, cosmetic medical VAT refund ended 31 Dec 2025) ---
_MC = POSTS["korea-medical-cosmetic-vat-refund-ended-2026"]
check(_MC["category"] == "money" and _MC["publish"] == "2026-12-27" and _MC["updated"] == "2026-12-27",
      "cosmetic-vat post: category or publish date drifted")
_MCL = _MC["langs"]
check(set(_MCL) == _SEVEN, "cosmetic-vat post: 7 languages missing")
_MCT = _MCL["en"]["body"]
for _v in ("December 31, 2025", "Act No. 22152", "January 1, 2027", "December 22, 2026",
           "Enforcement Rule Art. 2(1)", "KTO Guide", "₩15,000", "₩1,000,000", "₩5,000,000",
           "₩6,000,000", "3 months", "double eyelid surgery"):
    check(_v in _MCT, f"cosmetic-vat post: {_v!r} missing from en body")
check("Act No. 21467" in _MCL["en"]["lead"], "cosmetic-vat post: current Act No. 21467 missing from en lead")
for _code, _e in _MCL.items():
    check([x["value"] for x in _e["figure"]["bars"]] == [1000000, 1100000, 15000],
          f"cosmetic-vat post: {_code} figure bars drifted")
    for _t in ("{{FIGURE}}", "{{CTA}}"):
        check(_t in _e["body"], f"cosmetic-vat post: {_code} {_t} token missing")
    check(_e["body"].count("<table") == 1 and len(_e["summary"]) == 3 and len(_e["faq"]) == 4,
          f"cosmetic-vat post: {_code} table/summary/faq drift")
    check("2025" in _e["title"] and ("31" in _e["title"] or "31日" in _e["title"] or "31號" in _e["title"] or "31日" in _e["title"]),
          f"cosmetic-vat post: {_code} title does not state the 2025-12-31 cutoff")
    check("ended in 2026" not in _e["title"].lower() and "2026年に終了" not in _e["title"]
          and "於2026年終止" not in _e["title"] and "于2026年终止" not in _e["title"],
          f"cosmetic-vat post: {_code} title still says the refund ended in 2026")
    check("2025" in _e["body"], f"cosmetic-vat post: {_code} body lacks the 2025 cutoff")
    for _bad in ("klook", "tp.media", "travelpayouts", "tistory", "blogspot"):
        check(_bad not in (_e["body"] + " ".join(u for _, u in _e["sources"])).lower(),
              f"cosmetic-vat post: {_code} contains {_bad}")
_MCURLS = " ".join(u for _, u in _MCL["en"]["sources"])
check(len({tuple(u for _, u in e["sources"]) for e in _MCL.values()}) == 1
      and len(_MCL["en"]["sources"]) == 7, "cosmetic-vat post: source URLs differ or count drifted")
check("292831" in _MCURLS and "law.go.kr" in _MCURLS and "english.visitkorea.or.kr" in _MCURLS
      and "pal.assembly.go.kr" in _MCURLS, "cosmetic-vat post: official source links missing")
check(set(_MC["cta"]) == {"tax-refund", "live-korea"}, "cosmetic-vat post: CTA drifted")
check(len(POSTS) == 59, "blog: post count drifted from 59")
for _slug, _p in POSTS.items():
    if _p.get("updated"):
        check(_p["updated"] >= _p["publish"],
              f"blog: {_slug} updated {_p['updated']} is before publish {_p['publish']}")

# the hub must feature exactly one post
check(sum(1 for p in POSTS.values() if p.get("featured")) == 1,
      "blog: more than one featured post")

# Every tool page links back to the posts whose CTA sends readers to it, in all
# five languages. This is the tool → blog hop that the articles alone lacked.
sys.path.insert(0, str(ROOT / "tools"))
import blog  # noqa: E402

PUBLIC = ROOT / "public"
for lang in blog.BLOG:
    TOOLS_WITH_POSTS: dict[str, list[str]] = {}
    for post in blog.published():
        if lang not in post["langs"]:
            continue
        for tool in post.get("cta") or []:
            TOOLS_WITH_POSTS.setdefault(tool, []).append(post["slug"])
    for tool, slugs in TOOLS_WITH_POSTS.items():
        expected = slugs[:5]  # the tool page shows the five newest posts in that language
        page = PUBLIC / lang / "tools" / tool / "index.html"
        check(page.exists(), f"tool page missing: {lang}/tools/=={tool}/")
        if page.exists():
            html_text = page.read_text(encoding="utf-8")
            for slug in expected:
                check(f'data-tool-post="{slug}"' in html_text,
                      f"{lang}/tools/{tool}/ has no link to blog post {slug}")

# --- 2026-12-27 internal-link pass on the refund / airport / K-pop clusters ---
# Contextual in-body links before {{CTA}} with one unified anchor per target.
_ZH_REFUND = ["korea-tax-refund-brackets-thresholds-2026", "korea-tax-refund-gimpo-vs-incheon-2026",
              "korea-tax-refund-deadline-airport-order-2026", "korea-instant-refund-store-list-2026",
              "korea-tax-refund-excluded-items-2026", "olive-young-tax-refund-instant-vs-airport-2026",
              "korea-medical-cosmetic-vat-refund-ended-2026", "korea-duty-free-customs-allowance-2026",
              "korea-trip-savings-price-rules-2026", "korea-tipping-service-charge-vat-2026",
              "seoul-shopping-day-myeongdong-dongdaemun-2026"]
for _s in _ZH_REFUND:
    _zb = POSTS[_s]["langs"]["zh-tw"]["body"]
    check("<a href='/zh-tw/tools/tax-refund/'>韓國退稅級距表</a>" in _zb,
          f"links 1227: {_s} lacks the zh-tw refund tool anchor")
    if _s != "korea-tax-refund-brackets-thresholds-2026":
        check("<a href='/zh-tw/blog/korea-tax-refund-brackets-thresholds-2026/'>韓國退稅表</a>" in _zb,
              f"links 1227: {_s} lacks the zh-tw refund table anchor")
    if _s != "korea-tax-refund-gimpo-vs-incheon-2026":
        check("<a href='/zh-tw/blog/korea-tax-refund-gimpo-vs-incheon-2026/'>金浦與仁川退稅</a>" in _zb,
              f"links 1227: {_s} lacks the zh-tw Gimpo/Incheon anchor")
    _eb = POSTS[_s]["langs"]["en"]["body"]
    check("<a href='/en/tools/tax-refund/'>Korea tax refund calculator</a>" in _eb,
          f"links 1227: {_s} lacks the en refund calculator anchor")
    if _s != "korea-tax-refund-gimpo-vs-incheon-2026":
        check("<a href='/en/blog/korea-tax-refund-gimpo-vs-incheon-2026/'>Gimpo airport tax refund counter</a>" in _eb,
              f"links 1227: {_s} lacks the en Gimpo counter anchor")
_AIRPORT_1227 = ["incheon-airport-to-seoul-station-2026", "incheon-airport-t1-vs-t2-2026",
                 "seoul-to-incheon-airport-departure-2026", "seoul-airport-arrival-first-hour-2026",
                 "gimpo-airport-to-seoul-arrival-guide-2026", "seoul-airport-bus-6015-vs-arex-2026",
                 "seoul-to-incheon-airport-night-bus-2026", "seoul-station-city-airport-terminal-2026",
                 "korea-k-eta-exemption-2027-e-arrival-card"]
for _s in _AIRPORT_1227:
    check("<a href='/en/blog/incheon-airport-to-seoul-late-night-2026/'>Incheon Airport to Seoul after midnight</a>"
          in POSTS[_s]["langs"]["en"]["body"],
          f"links 1227: {_s} lacks the en late-night anchor")
_KP_HUB = {"en": ("/en/kpop/", "K-pop in Seoul"), "es": ("/es/kpop/", "K-pop en Seúl"),
           "id": ("/id/kpop/", "K-pop di Seoul"), "ja": ("/ja/kpop/", "ソウルのK-POP"),
           "zh-tw": ("/zh-tw/kpop/", "首爾 K-POP"), "zh-cn": ("/zh-cn/kpop/", "首尔 K-POP"),
           "ko": ("/ko/kpop/", "서울 K-POP")}
for _s, _p in POSTS.items():
    if _p["category"] != "kpop":
        continue
    for _code, (_href, _anchor) in _KP_HUB.items():
        check(f"<a href='{_href}'>{_anchor}</a>" in _p["langs"][_code]["body"],
              f"links 1227: {_s} [{_code}] lacks the K-pop hub anchor")
for _s in ("seoul-concert-venues-capacity-station-2026", "seoul-kpop-year-end-calendar-2026-2027",
           "korea-kpop-ticket-booking-nol-world-2026", "seoul-concert-night-to-airport-2026",
           "seoul-world-cup-stadium-concert-2026"):
    check("<a href='/ja/blog/inspire-arena-incheon-concert-transfer-2026/'>インスパイア・アリーナのシャトルと最終バス</a>"
          in POSTS[_s]["langs"]["ja"]["body"],
          f"links 1227: {_s} lacks the ja Inspire anchor")
for _rel, _want in (("en/tools/tax-refund/index.html", "Gimpo airport tax refund counter"),
                    ("en/tools/tax-refund/index.html", "refund table with cliffs"),
                    ("en/tools/airport-transfer/index.html", "Incheon Airport to Seoul after midnight"),
                    ("ja/tools/concert-venues/index.html", "インスパイア・アリーナのシャトルと最終バス"),
                    ("ja/kpop/index.html", "インスパイア・アリーナのシャトルと最終バス"),
                    ("en/guides/olive-young-tax-refund/index.html", "Korea tax refund calculator"),
                    ("zh-tw/guides/olive-young-tax-refund/index.html", "韓國退稅級距表"),
                    ("en/guides/seoul-kpop-concert-survival/index.html", "K-pop in Seoul"),
                    ("ja/guides/seoul-kpop-concert-survival/index.html", "インスパイア・アリーナのシャトルと最終バス")):
    _pg = PUBLIC / _rel
    check(_pg.exists() and _want in _pg.read_text(encoding="utf-8"),
          f"links 1227: {_rel} lacks {_want!r}")

# --- 2026-12-27 deep source pass: every source is a specific first-party page ---
# All root-only URLs, the dead gocheokdom.com domain and the nuggets.kr KOPIS
# mirror were replaced with official deep pages (26 Dec 2026 check date).
# A new post must not bring a bare-domain or secondary source back in.
_SECONDARY_HOSTS = ("nuggets.kr", "gocheokdom.com", "tistory", "blogspot", "medium.com")
for _slug, _p in POSTS.items():
    _urls = [u for _, u in _p["langs"]["en"]["sources"]]
    check(len(set(_urls)) == len(_urls) or _slug == "",
          f"blog {_slug}: duplicate source URL")
    for _u in _urls:
        _pp = urlparse(_u)
        check(_pp.scheme in ("http", "https") and _pp.path not in ("", "/"),
              f"blog {_slug}: source URL is a bare domain: {_u}")
        check(not any(h in _pp.netloc for h in _SECONDARY_HOSTS),
              f"blog {_slug}: secondary or dead source host: {_u}")
check(all(urlparse(s["source"][1]).path not in ("", "/") for s in data_kpop.STAGES),
      "kpop hub: a stage source is a bare domain")
check(not any("nuggets.kr" in s["source"][1] for s in data_kpop.STAGES),
      "kpop hub: stage source still points at nuggets.kr")

# --- 2026-12-27 site search (Pagefind): copy in seven languages ---
from content.search import SEARCH, SHORTCUTS as SEARCH_SHORTCUTS  # noqa: E402
_SEVEN = ("en", "es", "id", "ja", "zh-tw", "zh-cn", "ko")
_SKEYS = ("title", "desc", "kicker", "h1", "lede", "ph", "label", "submit", "hint",
          "loading", "count", "top", "none", "error", "noscript", "try_h", "terms",
          "quick_h", "types", "search_label", "results_label")
check(set(SEARCH) == set(_SEVEN), f"search: languages {sorted(SEARCH)} (want 7)")
for _code in _SEVEN:
    _s = SEARCH.get(_code, {})
    for _k in _SKEYS:
        check(bool(_s.get(_k)), f"search/{_code}: {_k} missing")
    check("{q}" in _s.get("count", "") and "{n}" in _s.get("count", ""),
          f"search/{_code}: count placeholders ")
    check("{shown}" in _s.get("top", "") and "{total}" in _s.get("top", ""),
          f"search/{_code}: top placeholders ")
    check("{q}" in _s.get("none", ""), f"search/{_code}: none lacks {{q}}")
    check(isinstance(_s.get("terms"), list) and len(_s["terms"]) >= 4,
          f"search/{_code}: fewer than 4 try terms")
    for _t in _s.get("terms") or []:
        check(isinstance(_t, str) and bool(_t.strip()), f"search/{_code}: empty try term")
    check(set(_s.get("types") or {}) == {"tool", "guide", "course", "kpop", "blog", "page"},
          f"search/{_code}: types keys drifted")
    if _code != "en":
        for _k in ("ph", "hint", "loading", "none", "error", "try_h", "quick_h", "submit"):
            check(_s.get(_k) != SEARCH["en"].get(_k),
                  f"search/{_code}: {_k} left in English")
for _slug in SEARCH_SHORTCUTS:
    check(_slug in data.ALL_TOOLS, f"search: shortcut tool {_slug} unknown")
check(len(SEARCH_SHORTCUTS) >= 4, "search: too few shortcut tools")

# built output: seven search pages, noindex,follow, no pagefind-body; bundle present
_PUB = ROOT / "public"
if (_PUB / "en" / "search" / "index.html").exists():
    for _code in _SEVEN:
        _sp = _PUB / _code / "search" / "index.html"
        check(_sp.exists(), f"search page missing: {_code}/search/")
        if _sp.exists():
            _raw = _sp.read_text(encoding="utf-8")
            check('content="noindex,follow"' in _raw, f"{_code}/search/: noindex,follow missing")
            check("data-pagefind-body" not in _raw, f"{_code}/search/: must not be pagefind-indexed")
            check(f'class="head-search" href="/{_code}/search/"' in _raw,
                  f"{_code}/search/: header search link missing")
    check((_PUB / "pagefind" / "pagefind-entry.json").exists(), "pagefind bundle missing in public/")
    _sm = (_PUB / "sitemap.xml").read_text(encoding="utf-8")
    for _code in _SEVEN:
        check(f"/{_code}/search/</loc>" not in _sm, f"sitemap: {_code}/search/ listed")

print(f"checks failed: {len(fails)}")
for f in fails:
    print("  FAIL", f)
sys.exit(1 if fails else 0)
