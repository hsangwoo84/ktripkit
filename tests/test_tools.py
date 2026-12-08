#!/usr/bin/env python3
"""Python unit tests: refund table, transit math, airport data, course data,
and content key parity across the five languages."""
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import data  # noqa: E402
from content import en, ja, zh_tw, zh_cn, ko  # noqa: E402
from content.additions import ADD  # noqa: E402
from content.additions_zh import ADD_ZH  # noqa: E402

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
    "en": deep_merge(en.C, ADD["en"]),
    "ja": deep_merge(ja.C, ADD["ja"]),
    "zh-tw": deep_merge(zh_tw.C, ADD_ZH["zh-tw"]),
    "zh-cn": deep_merge(zh_cn.C, ADD_ZH["zh-cn"]),
    "ko": ko.C,
}
for code in ("ja", "zh-tw", "zh-cn", "ko"):
    missing = diff_keys(MERGED["en"], MERGED[code])
    check(not missing, f"{code}: {len(missing)} missing keys, first: {missing[:5]}")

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

# sponsor slots stay disabled and empty
check(all(not s["enabled"] for s in data.SPONSORS), "sponsor enabled unexpectedly")
check(data.sponsors_for("seoul", "food", "mid") == [], "sponsor match leaked")

print(f"checks failed: {len(fails)}")
for f in fails:
    print("  FAIL", f)
sys.exit(1 if fails else 0)
