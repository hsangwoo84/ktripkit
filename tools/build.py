#!/usr/bin/env python3
"""K-TripKit static site builder.

Seven languages, ten tools, six guides. Standard library only.

    python3 tools/build.py          # writes public/
    python3 tools/build.py --check  # parse only
"""
from __future__ import annotations

import copy
import hashlib
import html
import json
import re
import shutil
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path
from string import Template
from urllib.parse import quote, urlparse
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
PUBLIC = ROOT / "public"
sys.path.insert(0, str(SRC))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import data  # noqa: E402
from content import en, ja, zh_tw, zh_cn, ko  # noqa: E402
from content import es as es_c  # noqa: E402
from content import id as id_c  # noqa: E402
from content.additions import ADD  # noqa: E402
from content.additions_zh import ADD_ZH  # noqa: E402
from content.newtools import NT  # noqa: E402
from content.emergency_tool import EMG  # noqa: E402
from content.numbers_tool import NUM  # noqa: E402
from content.slim import SLIM  # noqa: E402
from content.trim import TRIM  # noqa: E402
from content.kpop_hub import HUB  # noqa: E402
from content import affiliate  # noqa: E402
from content import booking  # noqa: E402
from content.r9 import R9  # noqa: E402
from content.trust import TRUST  # noqa: E402
from content.search import SEARCH, SHORTCUTS as SEARCH_SHORTCUTS  # noqa: E402
from content import d021  # noqa: E402  (D-021 A-017 box)
import data_kpop  # noqa: E402
import widgets  # noqa: E402
import blog  # noqa: E402
from content.blogcopy import BLOG as BLOG_COPY  # noqa: E402

RAW = {"en": en.C, "ja": ja.C, "zh-tw": zh_tw.C, "zh-cn": zh_cn.C, "ko": ko.C}


def deep_merge(base: dict, extra: dict) -> dict:
    out = dict(base)
    for k, v in extra.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out


ADD_ALL = {"en": ADD["en"], "ja": ADD["ja"], "zh-tw": ADD_ZH["zh-tw"], "zh-cn": ADD_ZH["zh-cn"], "ko": {}}
CONTENT = {}
for _code in RAW:
    _c = deep_merge(deep_merge(deep_merge(deep_merge(deep_merge(deep_merge(deep_merge(RAW[_code], ADD_ALL[_code]), NT[_code]), EMG[_code]), TRIM[_code]), NUM[_code]), R9.get(_code, {})), {"kpop": HUB[_code]})
    CONTENT[_code] = deep_merge(_c, {"slim": SLIM[_code]})
LANGS = [l[0] for l in data.LANGS]
# Terms / Contact / Editorial & Data Policy + expanded About (en/ja/zh-tw/zh-cn/ko).
for _code in TRUST:
    CONTENT[_code] = deep_merge(CONTENT[_code], TRUST[_code])


def localize(base: dict, table: dict, meta: dict) -> dict:
    """Copy of the English content tree with `table` applied by dotted path.

    Paths that a language file does not carry keep the English string, so a
    half-finished translation still builds; tests/test_tools.py is what makes a
    missing path a failure.
    """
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
    out.update(meta)
    return out


# es / id are written as one path → copy table each, on top of the English tree.
for _code, _mod in (("es", es_c), ("id", id_c)):
    CONTENT[_code] = localize(CONTENT["en"], _mod.T, _mod.META)
LANG_META = {l[0]: {"html": l[1], "native": l[2], "short": l[3], "og": l[4]} for l in data.LANGS}
BASE = data.BASE_URL

# --- Analytics / ads / indexing identifiers ---------------------------------
# GA4 web stream "K-TripKit web" (property K-TripKit, https://ktripkit.com)
GA_ID = "G-T8WM301EVT"
# Google AdSense publisher (same account as moneycodi.com)
ADSENSE_CLIENT = "ca-pub-2105760660800495"
ADSENSE_PUB = "pub-2105760660800495"
# IndexNow key (32 lowercase hex). src/indexnow.txt is copied to public/<key>.txt
INDEXNOW_KEY_FILE = SRC / "indexnow.txt"

TOOLS = data.ALL_TOOLS
GUIDES = data.ALL_GUIDES
CATEGORIES = data.CATEGORIES
# Home "Jump straight in" tile order. The 2026-12-21 7-day K-POP vs travel
# check put the two K-POP tools first (the ticket clock is the hero button);
# the footer, tools index and sitemap keep data.ALL_TOOLS order.
HOME_TILES = ["ticketing-clock", "concert-venues", "tax-refund", "airport-transfer",
              "transit-card", "taxi-card", "korean-numbers", "live-korea", "diet-card", "emergency"]
# Booking-partner cards per tool page (content/affiliate.py). Only the pages a
# visitor reaches right before booking carry them, so the tools stay the subject.
AFFILIATE_TOOLS = {
    # airport-transfer and transit-card now carry the fuller booking blocks
    # below (content/booking.py), so their cards are no longer repeated here.
    "concert-venues": ("seoul", "esim"),
    # The refund counter is at the airport and the shopper is already planning
    # the trip: the eSIM card is the one partner that fits before the flight.
    "tax-refund": ("esim",),
    # R120: the Discover Seoul Pass hands over a T-money card at Incheon and
    # includes the Climate Card option this page compares, so both transit
    # pages are where the choice is actually made.
    "airport-transfer": ("dsp",),
    "transit-card": ("dsp",),
}

# One place per guide where the product the guide explains can be bought
# (R120: the short-term Climate Card is also sold inside the Seoul pass).
GUIDE_AFF = {
    "climate-card-vs-tmoney": ("dsp",),
}

# Route cards that carry one bookable partner product of their own. R121: the
# Gyeongju route is sold as a guided day tour with three morning pickup points
# in Busan, so its card offers the tour under the route itself instead of in
# the Seoul strip at the foot of the page. R122: the Busan route ends at the
# Blueline Park sky capsule in Cheongsapo, so its card carries the two
# Haeundae Klook tickets (Blueline Park, X the Sky) the same way.
COURSE_AFF = {
    "gyeongju-palace-day": ("gyeongju",),
    # 2026-12-22: the K-Tour Pass (ends 31 Dec) and Christmas Village Busan
    # (ends 25 Dec) are sold from Klook until the end of the month, so they
    # lead the Busan strip; the four year-round Busan tickets follow.
    "busan-food-2d": ("xmas", "ktour", "blueline", "xthesky", "spaland", "luge"),
}

# Booking blocks above the "How to use" section, and the one-line strip that
# sits just before the FAQ. Keyed by tool slug.
BOOKING_TOP = {
    "airport-transfer": (booking.airport,),
    "ticketing-clock": (booking.shows_after,),
}
BOOKING_BEFORE_FAQ = {
    "airport-transfer": (booking.esim_line,),
    "transit-card": (booking.airport_line,),
}

TOOL_SCRIPT = {
    "ticketing-clock": "ticketing-clock.js",
    "concert-venues": "concert-venues.js",
    "diet-card": "diet-card.js",
    "tax-refund": "tax-refund.js",
    "transit-card": "transit-card.js",
    "airport-transfer": "airport-transfer.js",
    "taxi-card": "taxi-card.js",
    "live-korea": "live-korea.js",
    "emergency": "emergency.js",
    "korean-numbers": "korean-numbers.js",
}
CHECKED = data.CHECKED
NOW = datetime(2026, 12, 8, 9, 0, tzinfo=timezone(timedelta(hours=9)))


# ------------------------------------------------------------------ helpers
def url(lang: str, suffix: str = "") -> str:
    return f"{BASE}/{lang}{suffix}"


def path(lang: str, suffix: str = "") -> str:
    return f"/{lang}{suffix}"


def e(text: str) -> str:
    return html.escape(str(text), quote=True)


def read_minutes(body: str) -> int:
    text = re.sub(r"<[^>]+>", " ", body)
    return max(2, round(len(text) / 480))


def asset_v(rel: str) -> str:
    p = SRC / "assets" / rel
    return hashlib.md5(p.read_bytes()).hexdigest()[:8] if p.exists() else "0"


def hreflang_block(suffix: str, current: str, langs=None) -> str:
    """Alternates for a page. `langs` narrows them to the languages a blog post
    is actually translated into; everything else carries all of them."""
    codes = langs or LANGS
    out = []
    for code in codes:
        out.append(f'<link rel="alternate" hreflang="{LANG_META[code]["html"]}" href="{url(code, suffix)}">')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{url("en", suffix)}">')
    return "\n".join(out)


def lang_items(suffix: str, current: str, langs=None) -> str:
    out = []
    for code in (langs or LANGS):
        m = LANG_META[code]
        cur = ' aria-current="true"' if code == current else ""
        out.append(f'<li><a href="{path(code, suffix)}" hreflang="{m["html"]}" lang="{m["html"]}"{cur}>'
                   f'<span>{m["native"]}</span><span class="lang-code">{m["short"]}</span></a></li>')
    return "\n          ".join(out)


def jsonld(objs) -> str:
    if not objs:
        return ""
    tags = []
    for o in objs:
        tags.append('<script type="application/ld+json">' +
                    json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "</script>")
    return "\n".join(tags)


def crumbs(C: dict, lang: str, section: str, section_label: str, name: str) -> str:
    return (f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{path(lang)}">{e(C["common"]["home"])}</a>'
            f'<span aria-hidden="true">/</span><a href="{path(lang, "/" + section + "/")}">{e(section_label)}</a>'
            f'<span aria-hidden="true">/</span><span aria-current="page">{e(name)}</span></nav>')


ICONS = {
    "clock": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2"/><path d="M9 2h6"/><path d="M12 2v3"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.9 7 11 7 11z"/><circle cx="12" cy="10" r="2.6"/></svg>',
    "card": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3 10h18"/><path d="M7 15h4"/></svg>',
    "receipt": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6"/><path d="M9 12h6"/></svg>',
    "bus": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="13" rx="2"/><path d="M4 11h16"/><path d="M8 20v-2"/><path d="M16 20v-2"/><circle cx="8.5" cy="14" r=".8"/><circle cx="15.5" cy="14" r=".8"/></svg>',
    "plane": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l18-7-6 17-3.5-6.5L3 11z"/><path d="M11.5 14.5L21 4"/></svg>',
    "taxi": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 17h14"/><path d="M6 17l1.2-5.2A2 2 0 0 1 9.1 10h5.8a2 2 0 0 1 1.9 1.8L18 17"/><circle cx="8" cy="17.5" r="1.5"/><circle cx="16" cy="17.5" r="1.5"/><path d="M10 10V7h4v3"/></svg>',
    "sun": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="M4.9 4.9l1.4 1.4"/><path d="M17.7 17.7l1.4 1.4"/><path d="M19.1 4.9l-1.4 1.4"/><path d="M6.3 17.7l-1.4 1.4"/></svg>',
    "ticket": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9V6.5A1.5 1.5 0 0 1 4.5 5h15A1.5 1.5 0 0 1 21 6.5V9a3 3 0 0 0 0 6v2.5a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 17.5V15a3 3 0 0 0 0-6z"/><path d="M12 7v10"/></svg>',
    "fork": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3v7"/><path d="M10 3v7"/><path d="M7 10h3"/><path d="M8.5 10v11"/><path d="M16 3c1.7 0 2.5 2 2.5 5s-1 4-2.5 4v9"/></svg>',
    "map": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 4 3 6.5v14L9 18l6 2.5 6-2.5v-14L15 6.5 9 4z"/><path d="M9 4v14"/><path d="M15 6.5v14"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h4l2 5-2.5 1.5a12 12 0 0 0 5 5L16 12l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 4 5a2 2 0 0 1 2-2z"/></svg>',
    "shop": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1 12H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
    "cash": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.6"/><path d="M6.5 9.5v.01"/><path d="M17.5 14.5v.01"/></svg>',
    "star": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9L3.5 9.7l5.9-.8z"/></svg>',
}
# Bottom tab bar icons (24 px stroke glyphs, currentColor via CSS)
TAB_ICONS = {
    "home": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.8 10.6 12 3.8l8.2 6.8"/><path d="M6.3 9.6V20h11.4V9.6"/><path d="M10 20v-5.2h4V20"/></svg>',
    "tools": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="7" height="7" rx="1.7"/><rect x="13" y="4" width="7" height="7" rx="1.7"/><rect x="4" y="13" width="7" height="7" rx="1.7"/><rect x="13" y="13" width="7" height="7" rx="1.7"/></svg>',
    "courses": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5.5v9a3 3 0 0 0 3 3h8"/><circle cx="6.4" cy="4.6" r="2"/><path d="M15.6 15.1 18.8 17.5 15.6 19.9"/></svg>',
    "guides": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 6.6C10.4 5.1 8.4 4.6 4.8 4.6v13.2c3.6 0 5.6.5 7.2 2 1.6-1.5 3.6-2 7.2-2V4.6c-3.6 0-5.6.5-7.2 2z"/><path d="M12 6.6v13.2"/></svg>',
    "more": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="5.6" cy="12" r="1.5"/><circle cx="12" cy="12" r="1.5"/><circle cx="18.4" cy="12" r="1.5"/></svg>',
}

TOOL_ICON = {"ticketing-clock": "clock", "concert-venues": "pin", "diet-card": "fork",
             "tax-refund": "receipt", "transit-card": "bus", "airport-transfer": "plane",
             "taxi-card": "taxi", "live-korea": "sun", "emergency": "phone",
             "korean-numbers": "cash"}
TOOL_TINT = {"tax-refund": "blue", "transit-card": "green", "airport-transfer": "teal",
             "taxi-card": "amber", "live-korea": "orange", "ticketing-clock": "purple",
             "concert-venues": "rose", "diet-card": "rose", "emergency": "rose",
             "korean-numbers": "blue"}
GUIDE_ICON = {"olive-young-tax-refund": "receipt", "money-payments-korea": "card",
              "climate-card-vs-tmoney": "bus", "google-maps-korea": "map",
              "seoul-kpop-concert-survival": "ticket", "korea-essentials-1330": "phone"}
GUIDE_TINT = {"olive-young-tax-refund": "blue", "money-payments-korea": "blue",
              "climate-card-vs-tmoney": "green", "google-maps-korea": "teal",
              "seoul-kpop-concert-survival": "purple", "korea-essentials-1330": "rose"}
# Guides that gained contextual cluster links on 2026-12-27 (dateModified).
GUIDE_UPDATED = {"olive-young-tax-refund": "2026-12-27",
                 "seoul-kpop-concert-survival": "2026-12-27",
                 "google-maps-korea": "2026-12-28"}
# 3D clay object images (generated, 160 px WebP) used on tiles and tool cards
TOOL_IMAGE = {
    "tax-refund": "tool-tax-refund", "transit-card": "tool-transit", "airport-transfer": "tool-airport",
    "taxi-card": "tool-taxi", "live-korea": "tool-live", "ticketing-clock": "tool-ticketing",
    "concert-venues": "tool-venues", "diet-card": "tool-diet", "emergency": "tool-emergency",
    "korean-numbers": "tool-numbers",
}
# One photo per course (src/data/course-images.json carries subject, author and
# licence for each). Theme is only a fallback for a course added without a photo.
_COURSE_IMG = json.loads((SRC / "data" / "course-images.json").read_text(encoding="utf-8"))
COURSE_IMAGE = {it["id"]: it["file"] for it in _COURSE_IMG["images"]}
COURSE_IMAGE_THEME = {"kpop": "course-kpop", "food": "course-food", "palace": "course-palace",
                      "shopping": "course-shopping"}


def course_image(c: dict) -> str:
    return COURSE_IMAGE.get(c["id"]) or COURSE_IMAGE_THEME.get(c["theme"], "course-food")


def course_image_src(c: dict) -> str:
    """Image URL with a content hash, so a replaced photo is not served from a
    year-long immutable cache under the same file name."""
    thumb = course_image(c)
    return f"/assets/img/{thumb}.webp?v={asset_v('img/' + thumb + '.webp')}"


def tool_card(C: dict, lang: str, slug: str) -> str:
    t = C["tools"][slug]
    return (f'<a class="card tool-card" href="{path(lang, "/tools/" + slug + "/")}">'
            f'<img class="card-icon" src="/assets/img/{TOOL_IMAGE[slug]}.webp" width="48" height="48" '
            f'alt="" aria-hidden="true" loading="lazy" decoding="async">'
            f'<span class="card-body"><span class="card-name">{e(t["name"])}</span>'
            f'<span class="card-line">{e(t["oneline"])}</span></span>'
            f'<span class="card-go" aria-hidden="true">→</span></a>')


def guide_card(C: dict, lang: str, slug: str) -> str:
    g = C["guides"][slug]
    mins = read_minutes(g["body"])
    icon = ICONS[GUIDE_ICON.get(slug, "star")]
    tint = GUIDE_TINT.get(slug, "blue")
    return (f'<a class="card guide-card" href="{path(lang, "/guides/" + slug + "/")}">'
            f'<span class="card-icon tint-{tint}">{icon}</span>'
            f'<span class="card-tag">{e(C["nav"]["guides"])} · {mins} {e(C["common"]["min"])}</span>'
            f'<span class="card-name">{e(g["name"])}</span>'
            f'<span class="card-line">{e(g["oneline"])}</span>'
            f'<span class="card-go" aria-hidden="true">→</span></a>')


def bottom_nav(C: dict, lang: str, suffix: str, page: str, langs=None) -> str:
    """Mobile bottom tab bar plus its "more" sheet, in the page's language.

    Rendered on every /{lang}/ page; the active tab follows the section so a
    visitor always knows where they are. Root chooser and 404 pass "".
    """
    s = C["slim"]
    n = C["nav"]
    c = C["common"]
    more_cur = page in ("about", "privacy", "feedback", "terms", "contact", "editorial", "search")

    def tab(key: str, href: str, label: str, cur: bool) -> str:
        ac = ' aria-current="page"' if cur else ""
        return (f'<a class="tab{" is-cur" if cur else ""}" href="{href}"{ac}>'
                f'<span class="tab-ico" aria-hidden="true">{TAB_ICONS[key]}</span>'
                f'<span class="tab-label">{e(label)}</span></a>')

    tabs = "".join([
        tab("home", path(lang, "/"), n["home"], suffix == "/"),
        tab("tools", path(lang, "/tools/"), n["tools"], suffix.startswith("/tools") or page == "kpop"),
        tab("courses", path(lang, "/courses/"), n["courses"], suffix.startswith("/courses")),
        tab("guides", path(lang, "/guides/"), n["guides"], suffix.startswith("/guides")),
        f'<button class="tab{" is-cur" if more_cur else ""}" type="button" id="more-tab" '
        f'aria-haspopup="dialog" aria-expanded="false" aria-controls="more-sheet">'
        f'<span class="tab-ico" aria-hidden="true">{TAB_ICONS["more"]}</span>'
        f'<span class="tab-label">{e(s["tab_more"])}</span></button>',
    ])

    lang_links = ""
    for code in (langs or LANGS):
        m = LANG_META[code]
        cur = ' aria-current="true"' if code == lang else ""
        lang_links += (f'<a href="{path(code, "/")}" hreflang="{m["html"]}" lang="{m["html"]}"{cur}>'
                       f'{e(m["native"])}<span class="more-lang-code">{e(m["short"])}</span></a>')

    return f"""
<nav class="tabbar" id="tabbar" aria-label="{e(s['tabbar_label'])}">
  {tabs}
</nav>
<div class="more-sheet" id="more-sheet" hidden>
  <div class="more-scrim" data-more-close></div>
  <div class="more-panel" role="dialog" aria-modal="true" aria-labelledby="more-title">
    <div class="more-head"><b id="more-title">{e(s['more_title'])}</b><button type="button" class="more-close" data-more-close aria-label="{e(c['menu'])}">×</button></div>
    <a class="more-row more-row-emergency" href="{path(lang, '/tools/emergency/')}">
      <span class="more-ico" aria-hidden="true">{ICONS['phone']}</span>
      <span class="more-body"><b>{e(C['tools']['emergency']['name'])}</b><span>119 · 112 · 1330</span></span>
    </a>
    <a class="more-row more-row-blog" href="{path(lang, '/blog/')}">
      <span class="more-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 4h10.5A2.5 2.5 0 0 1 18 6.5V20H7.5A2.5 2.5 0 0 1 5 17.5V4z"/><path d="M8 8h7"/><path d="M8 12h7"/><path d="M8 16h4"/></svg></span>
      <span class="more-body"><b>{e(BLOG_COPY[lang]['nav'])}</b><span>{e(BLOG_COPY[lang]['more_note'])}</span></span>
    </a>
    <button class="more-row" type="button" id="more-install">
      <span class="more-ico" aria-hidden="true">{TAB_ICONS['home']}</span>
      <span class="more-body"><b>{e(c['pwa']['add'])}</b><span>{e(s['more_install_note'])}</span></span>
    </button>
    <a class="more-row" href="{path(lang, '/feedback/')}">
      <span class="more-ico" aria-hidden="true">{ICONS['phone']}</span>
      <span class="more-body"><b>{e(c['feedback'])}</b><span>{e(s['feedback_card_body'])}</span></span>
    </a>
    <a class="more-row" href="{path(lang, '/about/')}">
      <span class="more-ico" aria-hidden="true">{ICONS['star']}</span>
      <span class="more-body"><b>{e(n['about'])}</b></span>
    </a>
    <a class="more-row" href="{path(lang, '/privacy/')}">
      <span class="more-ico" aria-hidden="true">{ICONS['card']}</span>
      <span class="more-body"><b>{e(c['privacy'])}</b></span>
    </a>
    <p class="more-h">{e(c['lang_switch'])}</p>
    <div class="more-langs">{lang_links}</div>
  </div>
</div>
"""


def tldr(C: dict, lines) -> str:
    return (f'<aside class="tldr" aria-label="{e(C["common"]["summary_label"])}">'
            f'<p class="tldr-h"><span class="tldr-dot" aria-hidden="true"></span>{e(C["common"]["summary_label"])}</p>'
            f'<ol>' + "".join(f"<li>{e(x)}</li>" for x in lines) + "</ol></aside>")


def source_list(C: dict, sources, checked: str | None = None) -> str:
    items = "".join(f'<li><a href="{e(u)}" rel="noopener nofollow" target="_blank">{e(t)}<span class="ext" aria-hidden="true">↗</span></a></li>'
                    for t, u in sources)
    return (f'<section class="sources-block"><h2>{e(C["common"]["sources"])}</h2><ul>{items}</ul>'
            f'<p class="tiny muted">{e(checked or C["common"]["updated"])}</p></section>')


def related_section(C: dict, lang: str, t: dict, slug: str) -> str:
    """One "Related" block: the tools and guides beside this one, then the
    posts that point here. Two stacked link blocks made every tool page carry
    the same weight twice at the bottom.
    """
    cards = "".join(tool_card(C, lang, s) if s in TOOLS else guide_card(C, lang, s)
                    for s in t["related"] if s in C["tools"] or s in C["guides"])
    posts = blog.tool_posts_html(lang, slug, wrapper=False)
    return (f'<section class="related"><h2>{e(C["common"]["related"])}</h2>'
            f'<div class="grid grid-2">{cards}</div>{posts}</section>')


def breadcrumb_ld(C: dict, lang: str, items) -> dict:
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                for i, (n, u) in enumerate(items)]}


# ------------------------------------------------------------------ layout
BASE_T = Template((SRC / "templates" / "base.html").read_text())


def head_extra_html() -> str:
    """GA4 tag, the AdSense verification script and the Travelpayouts Drive tag
    (affiliate programme, site 617709) for every page."""
    parts = []
    if GA_ID:
        parts.append(
            "<!-- Google tag (gtag.js) — GA4 -->\n"
            f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n'
            "<script>window.dataLayer=window.dataLayer||[];"
            "function gtag(){dataLayer.push(arguments);}"
            "gtag('js',new Date());"
            f"gtag('config','{GA_ID}');</script>")
    if ADSENSE_CLIENT:
        parts.append(
            f'<meta name="google-adsense-account" content="{ADSENSE_CLIENT}">\n'
            '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
            f'?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>')
    # Travelpayouts Drive — affiliate link layer and site ownership check for
    # ktripkit.com (project 617709). Identical snippet on every page.
    parts.append(
        '<!-- Travelpayouts Drive (affiliate) — project 617709 -->\n'
        '<script nowprocket data-noptimize="1" data-cfasync="false" '
        'data-wpfc-render="false" seraph-accel-crit="1" data-no-defer="1" '
        'data-cmp-ab="2">(function () { var script = document.createElement("script"); '
        'script.async = 1; script.setAttribute("data-cmp-ab","2"); '
        "script.src = 'https://emrldtp.com/NjE3NzA5.js?t=617709'; "
        'document.head.appendChild(script); })();</script>')
    return "\n".join(parts)


HEAD_EXTRA = head_extra_html()


def layout(C: dict, lang: str, *, title: str, desc: str, body: str, suffix: str,
           page: str, script: str | None = None, jsonld_objs=None, og_type: str = "website",
           og_image: str | None = None, body_attr: str = "", langs=None,
           updated: str | None = None, indexable: bool = True, noindex: bool = False) -> str:
    m = LANG_META[lang]
    nav = C["nav"]
    foot_tools = "".join(f'<a href="{path(lang, "/tools/" + s + "/")}">{e(C["tools"][s]["name"])}</a>' for s in TOOLS)
    foot_guides = "".join(f'<a href="{path(lang, "/guides/" + s + "/")}">{e(C["guides"][s]["name"])}</a>' for s in GUIDES)
    cur = {"tools": "", "courses": "", "guides": "", "about": "", "blog": "", "kpop": ""}
    if page.startswith("tool") or page == "tools":
        cur["tools"] = ' class="is-cur" aria-current="page"'
    elif page == "kpop":
        cur["kpop"] = ' class="is-cur" aria-current="page"'
    elif page == "courses":
        cur["courses"] = ' class="is-cur" aria-current="page"'
    elif page.startswith("guide") or page == "guides":
        cur["guides"] = ' class="is-cur" aria-current="page"'
    elif page in ("about", "privacy", "terms", "contact", "editorial"):
        cur["about"] = ' class="is-cur" aria-current="page"'
    elif page == "blog":
        cur["blog"] = ' class="is-cur" aria-current="page"'
    script_tag = ""
    if script:
        script_tag = f'<script src="/assets/js/{script}?v={asset_v("js/" + script)}" defer></script>'
    # R76: first-part affiliate label on every page that carries a disclosure.
    body = affiliate.top_slot(body, lang, suffix)
    pwa = C["common"]["pwa"]
    return BASE_T.substitute(
        html_lang=m["html"], lang=lang, lang_short=m["short"], og_locale=m["og"], page=page,
        title=e(title), desc=e(desc), canonical=url(lang, suffix),
        robots="noindex,follow" if noindex else "index,follow,max-image-preview:large",
        main_attr="" if not indexable else ' data-pagefind-body',
        search_label=e(SEARCH[lang]["search_label"]),
        hreflang=hreflang_block(suffix, lang, langs),
        og_type=og_type, og_title=e(title), base=BASE, head_extra=HEAD_EXTRA,
        og_image=BASE + (og_image or "/assets/img/og.png"), body_attr=body_attr,
        nav_blog=e(BLOG_COPY[lang]["nav"]), blog_cur=cur["blog"],
        blog_more_note=e(BLOG_COPY[lang]["more_note"]),
        css_v=asset_v("css/style.css"), app_v=asset_v("js/app.js"), ga_v=asset_v("js/ga.js"),
        jsonld=jsonld(jsonld_objs),
        skip=e(C["common"]["skip"]),
        tools_cur=cur["tools"], courses_cur=cur["courses"], guides_cur=cur["guides"], about_cur=cur["about"],
        kpop_cur=cur["kpop"], nav_kpop="K-POP",
        nav_tools=e(nav["tools"]), nav_courses=e(nav["courses"]), nav_guides=e(nav["guides"]), nav_about=e(nav["about"]),
        nav_menu=e(C["common"]["menu"]), nav_feedback=e(C["common"]["feedback"]),
        lang_switch=e(C["common"]["lang_switch"]), lang_items=lang_items(suffix, lang, langs),
        pwa_save=e(pwa["save"]), pwa_add=e(pwa["add"]), pwa_how=e(pwa["how"]),
        pwa_sheet_title=e(pwa["sheet_title"]), pwa_confirm=e(pwa["confirm"]),
        pwa_title=e(pwa["title"]), pwa_body=e(pwa["body"]), pwa_later=e(pwa["later"]),
        pwa_json=json.dumps(pwa, ensure_ascii=False).replace("</", "<\\/"),
        footer_note=e(C["common"]["footer_note"]), updated=e(updated or C["common"]["updated"]),
        privacy=e(C["common"]["privacy"]), disclaimer=e(C["common"]["disclaimer"]),
        terms=e(C["common"]["terms"]), contact=e(C["common"]["contact"]), editorial=e(C["common"]["editorial"]),
        foot_tools=foot_tools, foot_guides=foot_guides, body=body, scripts=script_tag,
        bottom_nav=bottom_nav(C, lang, suffix, page, langs),
    )


# ------------------------------------------------------------------ pages
def quick_tile(C: dict, lang: str, slug: str) -> str:
    t = C["tools"][slug]
    return (f'<a class="tile" href="{path(lang, "/tools/" + slug + "/")}">'
            f'<img class="tile-icon" src="/assets/img/{TOOL_IMAGE[slug]}.webp" width="48" height="48" '
            f'alt="" aria-hidden="true" loading="lazy" decoding="async">'
            f'<b>{e(t["name"])}</b><span class="tile-line">{e(t["oneline"])}</span></a>')


def course_meta(C: dict, c: dict) -> list[str]:
    co = C["courses"]
    mins = sum(st[4] for st in c["stops"])
    return [co["duration"][c["days"]], co["region"][c["region"]], co["theme"][c["theme"]],
            co["stops"].replace("{n}", str(len(c["stops"]))),
            co["total"].replace("{h}", f"{mins / 60:.1f}")]


def course_card(C: dict, lang: str, c: dict) -> str:
    co = C["courses"]
    item = co["items"][c["id"]]
    hay = " ".join([item["title"], item["summary"], co["region"][c["region"]], co["theme"][c["theme"]]] +
                   [st[0] + " " + st[1] + " " + st[2] for st in c["stops"]]).lower()
    stops = ""
    for i, (en, ko, st, line, mins) in enumerate(c["stops"], 1):
        LINE_LABEL = {"SB": "Suin–Bundang", "AREX": "AREX"}
        line_txt = co["line"].replace("{n}", line) if line.isdigit() else LINE_LABEL.get(line, line)
        meta = e(st) + (" · " + e(line_txt) if line_txt else "") + " · " + str(mins) + " " + e(co["min"])
        stops += (f'<li><span class="stop-n" aria-hidden="true">{i}</span>'
                  f'<div class="stop-body"><b>{e(ko)}</b><span class="stop-en">{e(en)}</span>'
                  f'<span class="stop-meta">{meta}</span></div>'
                  f'<a class="stop-map" href="https://map.naver.com/p/search/{quote(ko)}" target="_blank" '
                  f'rel="noopener" aria-label="Naver Map: {e(ko)}">↗</a></li>')
    meta = "".join(f'<span>{e(x)}</span>' for x in course_meta(C, c))
    sponsor = data.sponsors_for(c["region"], c["theme"], "mid")
    sp = ""
    if sponsor:
        sp = render_sponsor(C, sponsor[0], mid=True)
    # R121: only a route with a mapped product gets the block, and it is glued
    # to the closing tag so the other eight cards keep byte-for-byte what they had.
    aff = ("\n  " + affiliate.render(C["lang"], COURSE_AFF[c["id"]], compact=True)) if c["id"] in COURSE_AFF else ""
    thumb_src = course_image_src(c)
    return f'''<article class="course-card" data-course="{c["id"]}" data-days="{c["days"]}"
  data-region="{c["region"]}" data-theme="{c["theme"]}" data-search="{e(hay)}">
  <img class="course-thumb" src="{thumb_src}" width="480" height="270" alt=""
    aria-hidden="true" loading="lazy" decoding="async">
  <div class="course-top">
    <div>
      <h3>{e(item["title"])}</h3>
      <p class="course-sum">{e(item["summary"])}</p>
    </div>
    <div class="course-meta">{meta}</div>
  </div>
  <details class="course-route">
    <summary class="course-toggle"><span class="when-closed">{e(co["view"])}</span><span class="when-open">{e(co["hide"])}</span></summary>
    <ol class="stop-list">{stops}</ol>
    <p class="course-tip">{e(co["map_tip"])}</p>
  </details>{aff}
</article>'''


def render_sponsor(C: dict, sp: dict, mid: bool = False) -> str:
    """Only called when an enabled sponsor matches. Never renders a placeholder."""
    lang = C["lang"]
    title = sp.get("title", {}).get(lang) or sp.get("title", {}).get("en", "")
    benefit = sp.get("benefit", {}).get(lang) or sp.get("benefit", {}).get("en", "")
    label = C["common"]["sponsor"]
    return (f'<aside class="sponsor-card{" sponsor-mid" if mid else ""}" aria-label="{e(label["sponsored"])}">'
            f'<p class="sponsor-badge">{e(sp.get("badge", "Partner Pick"))} · <span>{e(label["sponsored"])}</span></p>'
            f'<p class="sponsor-title">{e(title)}</p><p class="sponsor-benefit">{e(benefit)}</p>'
            f'<a class="btn btn-ghost btn-sm" href="{e(sp.get("url", "#"))}" target="_blank" rel="sponsored noopener">'
            f'{e(title)} ↗</a><p class="tiny muted">{e(label["note"])}</p></aside>')


def course_mini_card(C: dict, lang: str, cid: str) -> str:
    """One compact route row for the slim home. Links to the course page anchor."""
    c = next(x for x in data.COURSES if x["id"] == cid)
    co = C["courses"]
    item = co["items"][cid]
    mins = sum(st[4] for st in c["stops"])
    meta = " · ".join([co["duration"][c["days"]], co["region"][c["region"]],
                       co["total"].replace("{h}", f"{mins / 60:.1f}")])
    return (f'<a class="mini-course" href="{path(lang, "/courses/")}#{cid}">'
            f'<img src="{course_image_src(c)}" width="48" height="48" alt="" aria-hidden="true" '
            f'loading="lazy" decoding="async">'
            f'<span class="mini-course-body"><b>{e(item["title"])}</b><span>{e(meta)}</span></span>'
            f'<span class="card-go" aria-hidden="true">→</span></a>')


def home_page(C: dict, lang: str) -> str:
    h = C["home"]
    s = C["slim"]
    kit = d021.box(lang, d021.token(lang, "home")) if d021.has_home(lang) else ""
    tiles = "".join(quick_tile(C, lang, slug) for slug in HOME_TILES)
    minis = "".join(course_mini_card(C, lang, cid)
                    for cid in ("seoul-kpop-day", "seoul-palace-half", "busan-food-2d"))
    body = f"""
<section class="intro intro-slim">
  <div class="wrap">
    <p class="kicker">{e(h.get('kicker') or 'Korea travel toolkit')} <span class="kicker-sep">·</span> <span class="kicker-date">{e(C['common']['updated'])}</span></p>
    <h1 class="display">{e(h['h1'])}</h1>
    <p class="intro-sub"><b>{e(h['h1_local'])}</b> {e(h['lede'])}</p>
    <div class="intro-actions">
      <a class="btn btn-primary" href="{path(lang, "/tools/ticketing-clock/")}">{e(h['cta_primary'])}</a>
      <a class="btn btn-link" href="#tools">{e(h['cta_secondary'])} <span aria-hidden="true">↓</span></a>
    </div>
  </div>
</section>

<section class="sec quick-sec" id="tools">
  <div class="wrap">
    <a class="home-kpop home-kpop-top" href="{path(lang, "/kpop/")}">
      <span class="home-kpop-badge" aria-hidden="true">K-POP</span>
      <span class="home-kpop-body"><b>{e(C['kpop']['home_kpop_title'])}</b><span>{e(C['kpop']['home_kpop_line'])}</span></span>
      <span class="card-go" aria-hidden="true">→</span>
    </a>
    <header class="sec-head sec-head-sm"><h2>{e(h['quick_title'])}</h2><p>{e(h['quick_sub'])}</p></header>
    <div class="quick-grid">{tiles}</div>
    <p class="home-more-row"><a class="btn btn-link" href="{path(lang, "/tools/")}">{e(C['common']['all_tools'])} <span aria-hidden="true">→</span></a></p>
    {kit}
  </div>
</section>

<section class="sec sec-alt home-sec">
  <div class="wrap">
    <div class="home-block">
      <header class="sec-head sec-head-sm"><h2>{e(s['courses_slim_h'])}</h2><p>{e(h['courses_sub'])}</p></header>
      <div class="mini-course-list">{minis}</div>
      <p class="home-more-row"><a class="btn btn-link" href="{path(lang, "/courses/")}">{e(s['courses_all'])} <span aria-hidden="true">→</span></a></p>
    </div>
    <div class="home-side">
      <a class="home-linkcard" href="{path(lang, "/guides/")}">
        <span class="card-icon tint-blue" aria-hidden="true">{ICONS['star']}</span>
        <span class="home-linkcard-body"><b>{e(h['guides_title'])}</b><span>{e(h['guides_sub'])}</span><em>{e(s['guides_card_cta'])} <span aria-hidden="true">→</span></em></span>
      </a>
      <aside class="home-feedback">
        <p class="home-feedback-h">{e(s['feedback_card_title'])}</p>
        <p class="home-feedback-body">{e(s['feedback_card_body'])}</p>
        <a class="btn btn-ghost btn-sm" href="{path(lang, "/feedback/")}">{e(C['feedback'].get('cta_home') or C['common']['feedback'])} <span aria-hidden="true">→</span></a>
      </aside>
    </div>
  </div>
</section>
"""
    ld = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": "K-TripKit",
         "alternateName": "Korea, Unlocked.", "url": BASE + "/", "inLanguage": LANG_META[lang]["html"],
         "description": h["desc"]},
        {"@context": "https://schema.org", "@type": "Organization", "name": "K-TripKit",
         "url": BASE + "/", "logo": BASE + "/assets/img/icon-512.png",
         "slogan": "Korea, Unlocked."},
    ]
    return layout(C, lang, title=h["title"], desc=h["desc"], body=body, suffix="/", page="home",
                  script="courses.js", jsonld_objs=ld)


def tools_index(C: dict, lang: str) -> str:
    t = C["tools_index"]
    kit = d021.box(lang, d021.token(lang, "index", "tools")) if d021.has_index(lang, "tools") else ""
    blocks = ""
    for cat in CATEGORIES:
        info = C["categories"][cat["id"]]
        cards = "".join(tool_card(C, lang, s) for s in cat["tools"])
        cards += "".join(guide_card(C, lang, s) for s in cat["guides"])
        if cat["id"] == "kpop":
            cards += (f'<a class="card hub-card" href="{path(lang, "/kpop/")}">'
                      f'<span class="card-icon tint-purple">{ICONS["star"]}</span>'
                      f'<span class="card-tag">K-TripKit · K-POP</span>'
                      f'<span class="card-name">{e(C["kpop"]["hub_card_title"])}</span>'
                      f'<span class="card-line">{e(C["kpop"]["hub_card_line"])}</span>'
                      f'<span class="card-go" aria-hidden="true">→</span></a>')
        blocks += (f'<section class="cat-block"><div class="cat-head"><h2>{e(info["name"])}</h2>'
                   f'<p>{e(info["desc"])}</p></div><div class="grid grid-2">{cards}</div></section>')
    body = f"""
<div class="wrap page">
  {crumbs(C, lang, "tools", C['nav']['tools'], t['h1'])}
  <header class="page-head">
    <p class="kicker">K-TripKit · {e(C['nav']['tools'])}</p>
    <h1>{e(t['h1'])}</h1>
    <p class="lede">{e(t['lede'])}</p>
    {tldr(C, C['home']['categories_summary'])}
  </header>
  <div class="cat-list">{blocks}</div>
  {kit}
</div>
"""
    ld = [breadcrumb_ld(C, lang, [(C["common"]["home"], url(lang, "/")),
                                  (C["nav"]["tools"], url(lang, "/tools/"))]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": t["h1"], "url": url(lang, "/tools/"),
           "inLanguage": LANG_META[lang]["html"], "description": t["desc"]}]
    return layout(C, lang, title=t["title"], desc=t["desc"], body=body, suffix="/tools/", page="tools", jsonld_objs=ld)


def guides_index(C: dict, lang: str) -> str:
    t = C["guides_index"]
    cards = "".join(guide_card(C, lang, s) for s in GUIDES)
    body = f"""
<div class="wrap page">
  {crumbs(C, lang, "guides", C['nav']['guides'], t['h1'])}
  <header class="page-head">
    <p class="kicker">K-TripKit · {e(C['nav']['guides'])}</p>
    <h1>{e(t['h1'])}</h1>
    <p class="lede">{e(t['lede'])}</p>
  </header>
  <div class="grid grid-2">{cards}</div>
</div>
"""
    ld = [breadcrumb_ld(C, lang, [(C["common"]["home"], url(lang, "/")),
                                  (C["nav"]["guides"], url(lang, "/guides/"))]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": t["h1"], "url": url(lang, "/guides/"),
           "inLanguage": LANG_META[lang]["html"], "description": t["desc"]}]
    return layout(C, lang, title=t["title"], desc=t["desc"], body=body, suffix="/guides/", page="guides", jsonld_objs=ld)


def _insert_before_h2(body: str, index: int, block: str) -> str:
    """Put a block just before the Nth <h2> (0-based), so a guide can carry a
    booking table above one particular section without editing seven bodies."""
    seen = -1
    pos = 0
    while True:
        pos = body.find("<h2", pos)
        if pos < 0:
            return body + block
        seen += 1
        if seen == index:
            return body[:pos] + block + "\n" + body[pos:]
        pos += 3


def courses_page(C: dict, lang: str) -> str:
    co = C["courses"]
    kit = d021.box(lang, d021.token(lang, "index", "courses")) if d021.has_index(lang, "courses") else ""
    cards = "".join(course_card(C, lang, c) for c in data.COURSES)
    def chips(group, options):
        out = [f'<button class="chip" type="button" data-filter="{group}" data-value="">{e(co["filters"]["all"])}</button>']
        for key, label in options.items():
            out.append(f'<button class="chip" type="button" data-filter="{group}" data-value="{key}">{e(label)}</button>')
        return "".join(out)
    body = f"""
<div class="wrap page">
  {crumbs(C, lang, "courses", C['nav']['courses'], co['h1'])}
  <header class="page-head">
    <p class="kicker">K-TripKit · {e(C['nav']['courses'])}</p>
    <h1>{e(co['h1'])}</h1>
    <p class="lede">{e(co['lede'])}</p>
  </header>
  <div class="course-finder">
    <div class="filter-row">
      <span class="flabel">{e(co['filters']['duration'])}</span>
      <div class="chips" data-group="days">{chips('days', co['duration'])}</div>
    </div>
    <div class="filter-row">
      <span class="flabel">{e(co['filters']['region'])}</span>
      <div class="chips" data-group="region">{chips('region', co['region'])}</div>
    </div>
    <div class="filter-row">
      <span class="flabel">{e(co['filters']['theme'])}</span>
      <div class="chips" data-group="theme">{chips('theme', co['theme'])}</div>
    </div>
    <div class="search-row">
      <label class="field"><span class="flabel">{e(co['filters']['search'])}</span>
        <input id="course-search" type="search" placeholder="{e(co['filters']['search_ph'])}" autocomplete="off"></label>
      <button class="btn btn-ghost btn-sm" type="button" id="course-reset">{e(co['filters']['reset'])}</button>
    </div>
    <p class="course-count" id="course-count" aria-live="polite">{e(co['results'].replace('{n}', str(len(data.COURSES))))}</p>
  </div>
  <div class="course-list" id="course-list">{cards}</div>
  <p class="empty-note" id="course-empty" hidden>{e(co['no_results'])}</p>
  {kit}
  {affiliate.render(lang, ("kps", "lotte", "sky"))}
  {booking.stay_line(lang)}
  <p class="tiny muted course-url-note">{e(co['saved'])}</p>
</div>
<script type="application/json" id="page-i18n">{json.dumps({"lang": lang, "common": {"share_copied": C["common"]["share_copied"]}, "ui": co}, ensure_ascii=False).replace('</', '<\\/')}</script>
"""
    ld = [breadcrumb_ld(C, lang, [(C["common"]["home"], url(lang, "/")),
                                  (C["nav"]["courses"], url(lang, "/courses/"))]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": co["h1"], "url": url(lang, "/courses/"),
           "inLanguage": LANG_META[lang]["html"], "description": co["desc"],
           "mainEntity": {"@type": "ItemList", "numberOfItems": len(data.COURSES),
                          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": co["items"][c["id"]]["title"],
                                               "url": url(lang, "/courses/") + "#" + c["id"]}
                                              for i, c in enumerate(data.COURSES)]}}]
    return layout(C, lang, title=co["title"], desc=co["desc"], body=body, suffix="/courses/", page="courses",
                  script="courses.js", jsonld_objs=ld)


def tool_page(C: dict, lang: str, slug: str) -> str:
    t = C["tools"][slug]
    ui = t["ui"]
    kit = d021.box(lang, d021.token(lang, "tool", slug)) if d021.has_tool(lang, slug) else ""
    how = "".join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in t["how"])
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t["faq"])
    widget = widgets.build_widget(slug, C, lang)
    extra = widgets.numbers_tables(C) if slug == "korean-numbers" else ""
    book_top = "".join(fn(lang) for fn in BOOKING_TOP.get(slug, ()))
    book_faq = "".join(fn(lang) for fn in BOOKING_BEFORE_FAQ.get(slug, ()))
    # R63: the early CTA under the summary box, airport transfer page only
    # (and, inside that builder, English only). Folded into the summary string
    # so every other tool page keeps byte-for-byte what it had.
    # R85: the shows slot under the summary box on the two concert tools.
    early_cta = ""
    if slug == "airport-transfer":
        early_cta = booking.airport_early(lang)
    elif slug in ("ticketing-clock", "concert-venues"):
        early_cta = booking.shows_early(lang)
    summary = tldr(C, t['summary']) + ("\n    " + early_cta if early_cta else "")
    i18n = {"lang": lang, "common": {"share": C["common"]["share"], "copy": C["common"]["copy"],
                                     "copied": C["common"]["copied"], "share_copied": C["common"]["share_copied"]},
            "ui": ui}
    body = f"""
<div class="wrap page page-tool">
  {crumbs(C, lang, "tools", C['nav']['tools'], t['name'])}
  <header class="page-head">
    <p class="kicker">K-TripKit · {e(C['nav']['tools'])}</p>
    <h1>{e(t['h1'])}</h1>
    <p class="lede">{e(t['lede'])}</p>
    {summary}
  </header>
  <div class="tool-slot">{widget}</div>
  {extra}
  {book_top}
  {kit}
  <section class="prose">
    <h2>{e(C['common']['how_to'])}</h2>
    <ol class="steps">{how}</ol>
  </section>
  <section class="prose faq-block">
    <h2>{e(C['common']['faq'])}</h2>
    {faq}
  </section>
  {book_faq}
  {affiliate.render(lang, AFFILIATE_TOOLS[slug]) if slug in AFFILIATE_TOOLS else ''}
  {related_section(C, lang, t, slug)}
  {source_list(C, t['sources'], t.get('checked'))}
  <p class="disclaimer">{e(C['common']['disclaimer'])}</p>
</div>
<script type="application/json" id="page-i18n">{json.dumps(i18n, ensure_ascii=False).replace('</', '<\\/')}</script>
"""
    ld = [breadcrumb_ld(C, lang, [(C["common"]["home"], url(lang, "/")), (C["nav"]["tools"], url(lang, "/tools/")),
                                  (t["name"], url(lang, "/tools/" + slug + "/"))]),
          {"@context": "https://schema.org", "@type": "WebApplication",
           "name": t["name"], "url": url(lang, "/tools/" + slug + "/"),
           "description": t["desc"], "applicationCategory": "TravelApplication",
           "operatingSystem": "Any (web browser)", "browserRequirements": "Requires JavaScript",
           "inLanguage": LANG_META[lang]["html"],
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"},
           "isPartOf": {"@type": "WebSite", "name": "K-TripKit", "url": BASE + "/"}},
          {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}]
    return layout(C, lang, title=t["title"], desc=t["desc"], body=body,
                  suffix=f"/tools/{slug}/", page="tool", script=TOOL_SCRIPT[slug], jsonld_objs=ld)


def guide_page(C: dict, lang: str, slug: str) -> str:
    g = C["guides"][slug]
    kit = d021.box(lang, d021.token(lang, "guide", slug)) if d021.has_guide(lang, slug) else ""
    # each guide links back to the tool that does the work
    GUIDE_TOOLS = {
        "olive-young-tax-refund": ["tax-refund"],
        "google-maps-korea": ["concert-venues"],
        "climate-card-vs-tmoney": ["transit-card"],
        "seoul-kpop-concert-survival": ["ticketing-clock", "concert-venues"],
        "korea-essentials-1330": ["emergency"],
    }
    cta = "".join(
        (tool_card(C, lang, s) if s in TOOLS else guide_card(C, lang, s))
        for s in GUIDE_TOOLS.get(slug, []))
    guide_body = g['body']
    # R85: the shows slot right under the summary box, inside the header. This
    # page had no affiliate link at all, so layout()'s first-part rule adds the
    # [Ad] line under the lede in the same build.
    guide_early = ""
    if slug == "seoul-kpop-concert-survival":
        # Folded onto the summary box so the other guides keep byte-for-byte
        # what they had.
        guide_early = "\n      " + booking.shows_early(lang)
    if slug == "money-payments-korea":
        guide_body = _insert_before_h2(guide_body, 5, booking.esim(lang))
    # R120: the product this guide explains, offered after the tool cards so it
    # never stands in front of the tool the guide sends readers to.
    guide_aff = affiliate.render(lang, GUIDE_AFF[slug]) if slug in GUIDE_AFF else ""
    i18n = {"lang": lang, "common": {"share": C["common"]["share"], "copy": C["common"]["copy"],
                                     "copied": C["common"]["copied"], "share_copied": C["common"]["share_copied"]}}
    body = f"""
<div class="wrap page page-guide">
  {crumbs(C, lang, "guides", C['nav']['guides'], g['name'])}
  <article>
    <header class="page-head">
      <p class="kicker">K-TripKit · {e(C['nav']['guides'])} · {read_minutes(g['body'])} {e(C['common']['min'])}</p>
      <h1>{e(g['h1'])}</h1>
      <p class="lede">{e(g['lede'])}</p>
      {tldr(C, g['summary'])}{guide_early}
    </header>
    <div class="prose article">
      {guide_body}
    </div>
    <div class="share-row">
      <button class="btn btn-ghost btn-sm" type="button" data-copy-url>{e(C['common']['share'])}</button>
      <span class="tiny muted" id="copy-note" role="status"></span>
    </div>
    {kit}
    <section class="tool-cta">
      <h2>{e(C['common']['tool_cta'])}</h2>
      <div class="grid grid-2">{cta}</div>
    </section>
    {source_list(C, g['sources'])}
    <p class="disclaimer">{e(C['common']['disclaimer'])}</p>
  </article>
</div>
<script type="application/json" id="page-i18n">{json.dumps(i18n, ensure_ascii=False).replace('</', '<\\/')}</script>
"""
    ld = [breadcrumb_ld(C, lang, [(C["common"]["home"], url(lang, "/")), (C["nav"]["guides"], url(lang, "/guides/")),
                                  (g["name"], url(lang, "/guides/" + slug + "/"))]),
          {"@context": "https://schema.org", "@type": "Article",
           "headline": g["h1"], "description": g["desc"],
           "inLanguage": LANG_META[lang]["html"],
           "datePublished": "2026-12-08",
           "dateModified": GUIDE_UPDATED.get(slug, "2026-12-08"),
           "mainEntityOfPage": {"@type": "WebPage", "@id": url(lang, "/guides/" + slug + "/")},
           "author": {"@type": "Organization", "name": "K-TripKit", "url": BASE + "/"},
           "publisher": {"@type": "Organization", "name": "K-TripKit", "logo": {"@type": "ImageObject", "url": BASE + "/assets/img/icon-512.png"}}}]
    if guide_aff:
        # Placed after the tool cards, before the sources. Done here rather than
        # as a template hole so the five guides without a product keep exactly
        # the markup they had.
        body = body.replace('    <p class="disclaimer">',
                            "    " + guide_aff + '\n    <p class="disclaimer">', 1)
    return layout(C, lang, title=g["title"], desc=g["desc"], body=body,
                  suffix=f"/guides/{slug}/", page="guide", jsonld_objs=ld)


def feedback_page(C: dict, lang: str) -> str:
    f = C["feedback"]
    native = LANG_META[lang]["native"]
    types = "".join(
        f'<label class="chk chk-radio"><input type="radio" name="fb-type" value="{k}"{" checked" if k == "tool" else ""}>'
        f'<span class="chk-box" aria-hidden="true"></span><span class="chk-text"><b>{e(v)}</b></span></label>'
        for k, v in f["types"].items())
    promise = ""
    if f.get("promise"):
        promise = (f'<div class="fb-promise">'
                   f'<p class="fb-promise-h">{e(f.get("promise_h", ""))}</p>'
                   f'<p>{e(f["promise"])}</p></div>')
    body = f"""
<div class="wrap page page-narrow">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{path(lang)}">{e(C['common']['home'])}</a><span aria-hidden="true">/</span><span aria-current="page">{e(C['common']['feedback'])}</span></nav>
  <header class="page-head">
    <p class="kicker">K-TripKit · {e(C['common']['feedback'])}</p>
    <h1>{e(f['h1'])}</h1>
    <p class="lede">{e(f['lede'])}</p>
  </header>
  {promise}
  <form class="feedback-form" id="feedback-form" novalidate>
    <fieldset class="fb-fieldset">
      <legend class="flabel">{e(f['type'])}</legend>
      <div class="chk-grid chk-grid-4">{types}</div>
    </fieldset>
    <label class="field">
      <span class="flabel">{e(f['message'])}</span>
      <textarea id="fb-message" name="message" rows="7" minlength="10" maxlength="4000" required placeholder="{e(f['message_ph'])}"></textarea>
    </label>
    <label class="field">
      <span class="flabel">{e(f['email'])}</span>
      <input id="fb-email" name="email" type="email" autocomplete="email" maxlength="120" placeholder="you@example.com">
      <span class="tiny muted">{e(f['email_hint'])}</span>
    </label>
    <div class="fb-hp" aria-hidden="true">
      <label>Website<input id="fb-website" name="website" type="text" tabindex="-1" autocomplete="off"></label>
    </div>
    <input type="hidden" id="fb-lang" name="lang" value="{lang}">
    <div class="btnrow">
      <button class="btn btn-primary" type="submit" id="fb-submit">{e(f['submit'])}</button>
    </div>
    <p class="form-status" id="fb-status" role="status" aria-live="polite"></p>
    <p class="tiny muted">{e(f['email_alt'])} <a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a></p>
    <p class="tiny muted">{e(f['privacy'])}</p>
  </form>
</div>
<script type="application/json" id="page-i18n">{json.dumps({"lang": lang, "common": {"share_copied": C["common"]["share_copied"]}, "ui": f}, ensure_ascii=False).replace('</', '<\\/')}</script>
"""
    ld = [breadcrumb_ld(C, lang, [(C["common"]["home"], url(lang, "/")),
                                  (C["common"]["feedback"], url(lang, "/feedback/"))]),
          {"@context": "https://schema.org", "@type": "ContactPage", "name": f["h1"], "url": url(lang, "/feedback/"),
           "inLanguage": LANG_META[lang]["html"], "description": f["desc"]}]
    return layout(C, lang, title=f["title"], desc=f["desc"], body=body, suffix="/feedback/", page="feedback",
                  script="feedback.js", jsonld_objs=ld, indexable=False)


def search_page(C: dict, lang: str) -> str:
    """Same-language search page (/{lang}/search/).

    The page is a static shell with a noindex,follow meta: it stays out of the
    sitemap and Pagefind's index (no data-pagefind-body), so it adds no thin
    page to the site's search / AdSense footprint. The Pagefind JS and WASM
    bundle is imported by assets/js/search.js only when the visitor focuses the
    box or arrives with ?q=, so no other page loads it.
    """
    s = SEARCH[lang]
    terms = "".join(f'<button class="chip" type="button" data-q="{e(t)}">{e(t)}</button>'
                    for t in s["terms"])
    shortcuts = "".join(
        f'<a class="chip search-shortcut" href="{path(lang, "/tools/" + slug + "/")}">'
        f'{e(C["tools"][slug]["name"])} <span aria-hidden="true">→</span></a>'
        for slug in SEARCH_SHORTCUTS)
    payload = {"lang": lang, "ui": {k: s[k] for k in (
        "ph", "hint", "loading", "count", "top", "none", "error", "types", "results_label")}}
    body = f"""
<div class="wrap page page-search">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{path(lang)}">{e(C['common']['home'])}</a><span aria-hidden="true">/</span><span aria-current="page">{e(s['search_label'])}</span></nav>
  <header class="page-head">
    <p class="kicker">{e(s['kicker'])}</p>
    <h1>{e(s['h1'])}</h1>
    <p class="lede">{e(s['lede'])}</p>
  </header>
  <form class="search-form" id="search-form" role="search" method="get" action="{path(lang, '/search/')}">
    <label class="sr-only" for="site-search">{e(s['label'])}</label>
    <div class="search-box">
      <svg class="search-ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.6 4.6"/></svg>
      <input id="site-search" name="q" type="search" placeholder="{e(s['ph'])}" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search" aria-controls="search-results" aria-describedby="search-status">
      <button class="btn btn-primary" type="submit" id="search-submit">{e(s['submit'])}</button>
    </div>
  </form>
  <p class="search-status" id="search-status" role="status" aria-live="polite">{e(s['hint'])}</p>
  <div class="search-results" id="search-results" aria-label="{e(s['results_label'])}"></div>
  <noscript><p class="search-noscript">{e(s['noscript'])} <a href="{path(lang, '/tools/')}">{e(C['common']['all_tools'])} →</a></p></noscript>
  <section class="search-block" aria-labelledby="search-try-h">
    <h2 id="search-try-h">{e(s['try_h'])}</h2>
    <div class="search-chips">{terms}</div>
  </section>
  <section class="search-block" aria-labelledby="search-quick-h">
    <h2 id="search-quick-h">{e(s['quick_h'])}</h2>
    <div class="search-chips">{shortcuts}</div>
  </section>
</div>
<script type="application/json" id="search-i18n">{json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')}</script>
"""
    return layout(C, lang, title=s["title"], desc=s["desc"], body=body, suffix="/search/",
                  page="search", script="search.js", indexable=False, noindex=True)


def plain_page(C: dict, lang: str, key: str) -> str:
    p = C[key]
    body_html = p["body"].replace("{{LANG}}", lang)
    body = f"""
<div class="wrap page">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{path(lang)}">{e(C['common']['home'])}</a><span aria-hidden="true">/</span><span aria-current="page">{e(p['h1'])}</span></nav>
  <header class="page-head"><h1>{e(p['h1'])}</h1></header>
  <div class="prose article">{body_html}</div>
</div>
"""
    ld = [breadcrumb_ld(C, lang, [(C["common"]["home"], url(lang, "/")), (p["h1"], url(lang, "/" + key + "/"))]),
          {"@context": "https://schema.org", "@type": "WebPage", "name": p["h1"], "url": url(lang, "/" + key + "/"),
           "inLanguage": LANG_META[lang]["html"], "description": p["desc"]}]
    return layout(C, lang, title=p["title"], desc=p["desc"], body=body, suffix=f"/{key}/", page=key, jsonld_objs=ld)


def _kpop_date_cell(C: dict, shows) -> str:
    """12/18, 12/18–12/20 or 2027/1/22–1/24 — the year only when it changes."""
    def p(iso):
        y, m, d = (int(x) for x in iso.split("-"))
        return y, m, d
    y1, m1, d1 = p(shows[0][0])
    y2, m2, d2 = p(shows[-1][0])
    head = f"{y1}/" if y1 != 2026 else ""
    if shows[0][0] == shows[-1][0]:
        return f"{head}{m1}/{d1}"
    if (y1, m1) == (y2, m2):
        return f"{head}{m1}/{d1}–{d2}"
    tail = f"{y2}/" if y2 != y1 else ""
    return f"{head}{m1}/{d1}–{tail}{m2}/{d2}"


def _kpop_start_cell(C: dict, shows) -> str:
    """Fri 19:00 · Sat 18:00 · Sun 17:00, in the page's language."""
    wd = C["kpop"]["weekdays"]
    out = []
    for iso, t in shows:
        y, m, d = (int(x) for x in iso.split("-"))
        if t == "tba":
            out.append(C["kpop"]["ui"]["tba"])
        else:
            out.append(f"{wd[datetime(y, m, d).weekday()]} {t}")
    return " · ".join(out)


_KPOP_SRC = {"ksponco.or.kr": "KSPO", "sisul.or.kr": "Gocheok", "ssg.sen.go.kr": "Jamsil Students", "inspireresorts.com": "Inspire"}


def kpop_hub_page(C: dict, lang: str) -> str:
    """`/{lang}/kpop/` — the stage calendar, the ticket queue, the pop-ups and
    the D-day card generator, in one page the five-tab bar does not have to
    grow for.

    The generator is the only interactive part; everything else is a link out
    to the venue or seller whose page the row came from.
    """
    k = C["kpop"]
    ui = k["ui"]
    kw = data_kpop

    # --- stages table
    rows = ""
    for s in kw.STAGES:
        host = urlparse(s["source"][1]).netloc.replace("www.", "")
        src = _KPOP_SRC.get(host, host)
        artist = s["artist_ko"] if lang == "ko" else s["artist"]
        hall = s["venue_ko"] if lang == "ko" else s["venue_text"]
        extra = ""
        if s.get("price"):
            extra = f'<span class="kp-price">{e(s["price"])} · {e(s.get("ticket", ""))}</span>'
        rows += (f'<tr><td class="kp-date">{e(_kpop_date_cell(C, s["shows"]))}</td>'
                 f'<td><b>{e(artist)}</b><span class="kp-title">{e(s["title"])}</span></td>'
                 f'<td>{e(hall)}{extra}</td>'
                 f'<td class="kp-start">{e(_kpop_start_cell(C, s["shows"]))}</td>'
                 f'<td><a href="{e(s["source"][1])}" rel="noopener" target="_blank">{e(src)}<span class="ext" aria-hidden="true">↗</span></a></td></tr>')

    venue_notes = "".join(
        f'<li><span class="kp-vn-ico" aria-hidden="true">{ICONS["pin"]}</span>{e(k["venue_notes"][v])}</li>'
        for v in ("kspo", "gocheok", "inspire", "jamsil-students") if k["venue_notes"].get(v))

    # --- ticket steps
    steps = "".join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in k["tickets"])

    # --- pop-ups (ended listings drop off at build time)
    pop_rows = ""
    live_popups = kw.active_popups(blog.today())
    for p in live_popups:
        place = p["place_ko"] if lang == "ko" else p["place"]
        dates = _kpop_date_kp(p["dates"][0]) + " – " + _kpop_date_kp(p["dates"][1])
        entry = k["entry"].get(p["entry"], "")
        hours = k["note"].get("dept", "") if p["hours"] == "dept" else p["hours"]
        note = k["note"].get(p["note"], "") if p.get("note") else ""
        note_html = f'<span class="kp-title">{e(note)}</span>' if note else ""
        pop_rows += (f'<tr><td><b>{e(p["name"])}</b><span class="kp-title">{e(p["by"])}</span></td>'
                     f'<td>{e(place)}<span class="kp-title">{e(p["area"])}</span></td>'
                     f'<td class="kp-date">{e(dates)}<span class="kp-title">{e(hours)}</span></td>'
                     f'<td><a href="{e(p["source"][1])}" rel="noopener" target="_blank">{e(entry)}'
                     f'<span class="ext" aria-hidden="true">↗</span></a>{note_html}</td></tr>')

    calendars = "".join(
        f'<li><a href="{e(u)}" rel="noopener" target="_blank">{e(t)}<span class="ext" aria-hidden="true">↗</span></a></li>'
        for t, u in kw.POPUP_CALENDARS)

    # --- tool + guide cards this hub owns
    tool_cards = tool_card(C, lang, "ticketing-clock") + tool_card(C, lang, "concert-venues")
    guide_cards = guide_card(C, lang, "seoul-kpop-concert-survival")
    course = next(c for c in data.COURSES if c["id"] == "seoul-kpop-day")
    course_item = C["courses"]["items"]["seoul-kpop-day"]
    # The two K-POP tools share posts, so build one list: newest first, no
    # repeats, four at most, plus the pinned Inspire Arena transfer explainer
    # (2026-12-27 internal-link pass; same anchor as the ja K-POP cluster).
    kp_seen, kp_rows = set(), []
    _pin_slug = "inspire-arena-incheon-concert-transfer-2026"
    _pin_names = blog.KEY_POST_LINKS.get("concert-venues", {}).get(_pin_slug, {})
    if lang in _pin_names:
        for p in blog.published():
            if p["slug"] == _pin_slug and lang in p["langs"]:
                kp_seen.add(p["slug"])
                kp_rows.append(
                    f'<li><a href="{blog.post_path(lang, p["slug"])}" data-tool-post="{p["slug"]}">'
                    f'<b>{e(_pin_names[lang])}</b>'
                    f'<span class="tool-blog-meta">{e(blog.CATEGORIES[p["category"]][lang])}'
                    f' · {blog.read_minutes(p["langs"][lang])} {e(BLOG_COPY[lang]["read"])}</span></a></li>')
                break
    for p in blog.published():
        if (not (set(p.get("cta") or []) & {"ticketing-clock", "concert-venues"})
                or p["slug"] in kp_seen or lang not in p["langs"]):
            continue
        kp_seen.add(p["slug"])
        kp_rows.append(
            f'<li><a href="{blog.post_path(lang, p["slug"])}" data-tool-post="{p["slug"]}">'
            f'<b>{e(p["langs"][lang]["short"])}</b>'
            f'<span class="tool-blog-meta">{e(blog.CATEGORIES[p["category"]][lang])}'
            f' · {blog.read_minutes(p["langs"][lang])} {e(BLOG_COPY[lang]["read"])}</span></a></li>')
        if len(kp_rows) == 5:
            break
    kpop_posts = "".join(kp_rows)

    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in k["faq"])

    # --- every source once, in the order a reader meets them
    seen, srcs = set(), []
    for pair in ([s["source"] for s in kw.STAGES] + [p["source"] for p in live_popups] +
                 list(kw.POPUP_CALENDARS) + list(kw.TICKET_SOURCES)):
        if pair[1] in seen:
            continue
        seen.add(pair[1])
        srcs.append(pair)

    body = f"""
<div class="wrap page page-kpop">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{path(lang)}">{e(C['common']['home'])}</a><span aria-hidden="true">/</span><span aria-current="page">K-POP</span></nav>
  <header class="page-head page-head-kpop">
    <p class="kicker">{e(k['kicker'])}</p>
    <h1>{e(k['h1'])}</h1>
    <p class="lede">{e(k['lede'])}</p>
    {tldr(C, k['summary'])}
  </header>

  <section class="kp-jump" aria-label="{e(k['guides_h'])}">
    <a class="kp-jump-a" href="#dday"><span class="kp-jump-ico" aria-hidden="true">{ICONS['ticket']}</span><b>{e(k['card_h'])}</b></a>
    <a class="kp-jump-a" href="#stages"><span class="kp-jump-ico" aria-hidden="true">{ICONS['star']}</span><b>{e(k['stages_h'])}</b></a>
    <a class="kp-jump-a" href="#popups"><span class="kp-jump-ico" aria-hidden="true">{ICONS['shop']}</span><b>{e(k['popup_h'])}</b></a>
  </section>

  <section class="kp-sec" id="dday">
    <header class="kp-head"><h2>{e(k['card_h'])}</h2><p>{e(k['card_sub'])}</p></header>
    {widgets.kpop_dday(C)}
  </section>

  <section class="kp-sec" id="stages">
    <header class="kp-head"><h2>{e(k['stages_h'])}</h2><p>{e(k['stages_sub'])}</p></header>
    <div class="table-wrap"><table class="data kp-table">
      <thead><tr>{''.join(f'<th>{e(x)}</th>' for x in k['stage_cols'])}</tr></thead>
      <tbody>{rows}</tbody>
    </table></div>
    {booking.shows(lang, k["checked_short"])}
    <p class="kp-alert"><b>{e(k['alert_title'])}</b> {e(k['jamsil_alert'])}</p>
    <ul class="kp-venues">{venue_notes}</ul>
  </section>

  <section class="kp-sec" id="tickets">
    <header class="kp-head"><h2>{e(k['ticket_h'])}</h2><p>{e(k['ticket_sub'])}</p></header>
    <ol class="steps kp-steps">{steps}</ol>
    <p class="tiny muted">{e(k['ticket_note'])}</p>
  </section>

  <section class="kp-sec" id="popups">
    <header class="kp-head"><h2>{e(k['popup_h'])}</h2><p>{e(k['popup_sub'])}</p></header>
    <div class="table-wrap"><table class="data kp-table kp-table-pop">
      <thead><tr>{''.join(f'<th>{e(x)}</th>' for x in k['popup_cols'])}</tr></thead>
      <tbody>{pop_rows}</tbody>
    </table></div>
    <p class="tiny muted">{e(k['popup_note'])}</p>
    <h3 class="kp-sub-h">{e(k['calendars_h'])}</h3>
    <ul class="kp-cal">{calendars}</ul>
  </section>

  <section class="kp-sec" id="more">
    <header class="kp-head"><h2>{e(k['guides_h'])}</h2><p>{e(k['guides_sub'])}</p></header>
    <div class="grid grid-2">{tool_cards}{guide_cards}</div>
    <p class="kp-course-row"><a class="btn btn-ghost btn-sm" href="{path(lang, '/courses/')}#seoul-kpop-day">{e(course_item['title'])} · {e(C['courses']['duration'][course['days']])} <span aria-hidden="true">→</span></a></p>
    <h3 class="kp-sub-h">{e(k['posts_h'])}</h3>
    <ul class="tool-blog-list kp-posts">{kpop_posts}</ul>
  </section>

  <section class="prose faq-block" id="faq">
    <h2>{e(C['common']['faq'])}</h2>
    {faq}
  </section>

  {source_list(C, srcs, k['checked'])}
  <p class="disclaimer">{e(C['common']['disclaimer'])}</p>
</div>
<script type="application/json" id="page-i18n">{json.dumps({'lang': lang, 'ui': ui, 'sample': _kpop_sample(), 'common': {'share_copied': C['common']['share_copied'], 'copied': C['common']['copied'], 'copy': C['common']['copy']}}, ensure_ascii=False).replace('</', '<\\/')}</script>
"""
    ld = [breadcrumb_ld(C, lang, [(C["common"]["home"], url(lang, "/")), ("K-POP", url(lang, "/kpop/"))]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": k["h1"],
           "url": url(lang, "/kpop/"), "inLanguage": LANG_META[lang]["html"], "description": k["desc"],
           "about": ["K-pop concerts in Seoul", "ticketing", "pop-up stores"]},
          {"@context": "https://schema.org", "@type": "WebApplication", "name": k["card_h"],
           "url": url(lang, "/kpop/") + "#dday", "description": k["card_sub"],
           "applicationCategory": "TravelApplication", "operatingSystem": "Any (web browser)",
           "browserRequirements": "Requires JavaScript", "inLanguage": LANG_META[lang]["html"],
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"},
           "isPartOf": {"@type": "WebSite", "name": "K-TripKit", "url": BASE + "/"}},
          {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in k["faq"]]}]
    return layout(C, lang, title=k["title"], desc=k["desc"], body=body, suffix="/kpop/",
                  page="kpop", script="kpop-card.js", jsonld_objs=ld, updated=k["checked_short"])


def _kpop_date_kp(iso: str) -> str:
    """2026-12-10 -> 12/10 (2027-01-03 -> 2027/1/3)."""
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{m}/{d}" if y == 2026 else f"{y}/{m}/{d}"


def _kpop_sample() -> dict:
    """The example the card fills in: a real show from the table above."""
    s = next((x for x in data_kpop.STAGES if x["id"] == "theboyz"), data_kpop.STAGES[0])
    date, time = s["shows"][0]
    return {"g": s["artist"], "n": s["title"], "v": s["venue_text"],
            "s": f"{date}T{time}", "t": ""}


def root_page() -> str:
    C = CONTENT["en"]
    cards = ""
    for code in LANGS:
        m = LANG_META[code]
        c = CONTENT[code]
        cards += (f'<a class="lang-card" href="/{code}/" hreflang="{m["html"]}" lang="{m["html"]}">'
                  f'<span class="lang-native">{e(m["native"])}</span>'
                  f'<span class="lang-line">{e(c["root"]["lede"])}</span>'
                  f'<span class="card-go" aria-hidden="true">→</span></a>')
    body = f"""
<section class="intro root-intro">
  <div class="wrap">
    <p class="kicker">K-TripKit · Korea, Unlocked.</p>
    <h1 class="display">Korea, Unlocked.</h1>
    <p class="intro-sub">Korea travel tools and guides, in your language.</p>
    <p class="lede">{e(C['root']['lede'])}</p>
    <div class="grid grid-2 lang-grid">{cards}</div>
    <p class="meta-line">{e(C['root']['note'])}</p>
  </div>
</section>
"""
    # Root uses the English chrome but its own hreflang set.
    body = body
    nav = C["nav"]
    foot_tools = "".join(f'<a href="/en/tools/{s}/">{e(C["tools"][s]["name"])}</a>' for s in TOOLS)
    foot_guides = "".join(f'<a href="/en/guides/{s}/">{e(C["guides"][s]["name"])}</a>' for s in GUIDES)
    alts = "\n".join(f'<link rel="alternate" hreflang="{LANG_META[c]["html"]}" href="{BASE}/{c}/">' for c in LANGS)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{BASE}/">'
    pwa = C["common"]["pwa"]
    return BASE_T.substitute(
        html_lang="en", lang="en", lang_short="EN", og_locale="en_US", page="root",
        title=e(C["root"]["title"]), desc=e(C["root"]["desc"]), canonical=BASE + "/",
        hreflang=alts, og_type="website", og_title=e(C["root"]["title"]), base=BASE,
        og_image=BASE + "/assets/img/og.png", body_attr="", robots="index,follow,max-image-preview:large",
        main_attr="", search_label="Search",
        nav_blog=e(BLOG_COPY["en"]["nav"]), blog_cur="", blog_more_note=e(BLOG_COPY["en"]["more_note"]),
        head_extra=HEAD_EXTRA, css_v=asset_v("css/style.css"), app_v=asset_v("js/app.js"), ga_v=asset_v("js/ga.js"),
        jsonld=jsonld([{"@context": "https://schema.org", "@type": "WebSite", "name": "K-TripKit",
                        "alternateName": "Korea, Unlocked.", "url": BASE + "/",
                        "inLanguage": [LANG_META[c]["html"] for c in LANGS]}]),
        skip=e(C["common"]["skip"]), tools_cur="", courses_cur="", guides_cur="", about_cur="",
        kpop_cur="", nav_kpop="K-POP",
        nav_tools=e(nav["tools"]), nav_courses=e(nav["courses"]), nav_guides=e(nav["guides"]), nav_about=e(nav["about"]),
        nav_menu=e(C["common"]["menu"]), nav_feedback=e(C["common"]["feedback"]),
        lang_switch=e(C["common"]["lang_switch"]), lang_items=lang_items("/", "en"),
        pwa_save=e(pwa["save"]), pwa_add=e(pwa["add"]), pwa_how=e(pwa["how"]),
        pwa_sheet_title=e(pwa["sheet_title"]), pwa_confirm=e(pwa["confirm"]),
        pwa_title=e(pwa["title"]), pwa_body=e(pwa["body"]), pwa_later=e(pwa["later"]),
        pwa_json=json.dumps(pwa, ensure_ascii=False).replace("</", "<\\/"),
        footer_note=e(C["common"]["footer_note"]), updated=e(C["common"]["updated"]),
        privacy=e(C["common"]["privacy"]), disclaimer=e(C["common"]["disclaimer"]),
        terms=e(C["common"]["terms"]), contact=e(C["common"]["contact"]), editorial=e(C["common"]["editorial"]),
        foot_tools=foot_tools, foot_guides=foot_guides, body=body,
        scripts="", bottom_nav="",
    )


# ------------------------------------------------------------------ outputs
def alt_langs(suffix: str):
    """Languages a given suffix exists in. Blog articles only exist where they
    have been translated; every other page exists in all of them."""
    for p in blog.published():
        if suffix == f"/blog/{p['slug']}/":
            return blog.post_langs(p)
    return LANGS


def page_list():
    """(lang, suffix, kind, lastmod) for every built page, sitemap order."""
    out = []
    for lang in LANGS:
        out.append((lang, "/", "home", CHECKED))
        out.append((lang, "/tools/", "tools", CHECKED))
        out.append((lang, "/courses/", "courses", CHECKED))
        out.append((lang, "/guides/", "guides", CHECKED))
        out.append((lang, "/kpop/", "kpop", max(data_kpop.CHECKED_KPOP, data_kpop.POPUPS_VERIFIED)))
        for s in TOOLS:
            out.append((lang, f"/tools/{s}/", "tool", data.PAGE_UPDATED.get(s, CHECKED)))
        for s in GUIDES:
            out.append((lang, f"/guides/{s}/", "guide", CHECKED))
        out.append((lang, "/feedback/", "feedback", CHECKED))
        out.append((lang, "/about/", "about", CHECKED))
        out.append((lang, "/editorial/", "editorial", CHECKED))
        out.append((lang, "/contact/", "contact", CHECKED))
        out.append((lang, "/terms/", "terms", CHECKED))
        out.append((lang, "/privacy/", "privacy", CHECKED))
        for p in blog.published():
            if lang in blog.post_langs(p):
                out.append((lang, f"/blog/{p['slug']}/", "blogpost", p.get("updated") or p["publish"]))
        out.append((lang, "/blog/", "blog", blog.published()[0]["publish"] if blog.published() else CHECKED))
    return out


def write_sitemap():
    rows = []
    PRI = {"home": "1.0", "tool": "0.9", "guide": "0.9", "blog": "0.9", "blogpost": "0.8", "kpop": "0.9"}
    FREQ = {"home": "monthly", "blog": "daily", "blogpost": "monthly"}
    for lang, suffix, kind, lastmod in page_list():
        loc = url(lang, suffix)
        codes = alt_langs(suffix)
        links = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{LANG_META[c]["html"]}" href="{url(c, suffix)}"/>' for c in codes)
        links += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{url("en", suffix)}"/>'
        pri = PRI.get(kind, "0.7")
        rows.append(f'  <url>\n    <loc>{loc}</loc>\n    <lastmod>{lastmod}</lastmod>'
                    f'\n    <changefreq>{FREQ.get(kind, "monthly")}</changefreq>\n    <priority>{pri}</priority>{links}\n  </url>')
    root_links = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{LANG_META[c]["html"]}" href="{BASE}/{c}/"/>' for c in LANGS)
    root_links += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/"/>' 
    rows.insert(0, f'  <url>\n    <loc>{BASE}/</loc>\n    <lastmod>{CHECKED}</lastmod>\n    <changefreq>monthly</changefreq>'
                   f'\n    <priority>1.0</priority>{root_links}\n  </url>')
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
    (PUBLIC / "sitemap.xml").write_text(xml)


def write_robots():
    # /cdn-cgi/ is Cloudflare's own path, not ours. Cloudflare rewrites the
    # plain email on the feedback pages into a /cdn-cgi/l/email-protection#…
    # link, which this site answers 404; Googlebot crawled it (Search Console
    # showed it as the only 404 on 2026-12-11) and it burns crawl budget on a
    # young site, so keep crawlers out of the whole prefix.
    (PUBLIC / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nDisallow: /cdn-cgi/\n\n"
        "User-agent: GPTBot\nAllow: /\n\n"
        "User-agent: OAI-SearchBot\nAllow: /\n\n"
        "User-agent: PerplexityBot\nAllow: /\n\n"
        f"Sitemap: {BASE}/sitemap.xml\n")


def write_llms():
    lines = ["# K-TripKit", "",
             "> Korea, Unlocked. Free, source-linked tools and guides for visitors to Korea, in English,",
             "> Spanish, Indonesian, Japanese, Traditional Chinese, Simplified Chinese and Korean. No login;",
             "> calculations run in the browser.",
             "", f"Site: {BASE}/", "Data checked: December 2026", "", "## Languages"]
    for code in LANGS:
        lines.append(f"- {LANG_META[code]['native']}: {BASE}/{code}/")
    lines += ["", "## Tools"]
    for s in TOOLS:
        t = CONTENT["en"]["tools"][s]
        lines.append(f"- [{t['name']}]({BASE}/en/tools/{s}/): {t['desc']}")
    lines += ["", "## Guides"]
    for s in GUIDES:
        g = CONTENT["en"]["guides"][s]
        lines.append(f"- [{g['h1']}]({BASE}/en/guides/{s}/): {g['desc']}")
    lines += ["", "## K-POP hub",
              f"- [K-POP in Seoul]({BASE}/en/kpop/): {CONTENT['en']['kpop']['desc']}"]
    lines += ["", "## Courses"]
    for c in data.COURSES:
        item = CONTENT["en"]["courses"]["items"][c["id"]]
        lines.append(f"- [{item['title']}]({BASE}/en/courses/#{c['id']}): {item['summary']}")
    for line in blog.llms_lines(BASE):
        lines.append(line)
    lines += ["", "## Key facts used",
              "- Korea tax refund: ₩15,000 minimum per receipt; instant refund under ₩1,000,000 per receipt and ₩5,000,000 per trip; 5–8% back.",
              "- Seoul subway fare: ₩1,550 by card (2026); bus ₩1,500.",
              "- Climate Card short-term pass (1/2/3/5/7 days): ₩5,000/8,000/10,000/15,000/20,000; Seoul-only since 1 October 2026.",
              "- Seoul taxi meter: ₩4,800 for the first 1.6 km, then ₩100 per 131 m; night surcharge 20% (22–23, 02–04) and 40% (23–02).",
              "- Busan taxi: ₩4,800 for 2 km, ₩100 per 132 m, night 20–30%; Incheon ₩4,800/1.6 km, ₩100 per 135 m; Jeju ₩4,300/2 km, ₩100 per 126 m, night 20%.",
              "- Google Maps has no walking or driving directions in Korea as of December 2026; use Naver Map.",
              "- Emergency: 119 fire and ambulance (24 h, interpreter on the call; web/app reports in English, Japanese or Chinese since 10 December 2026), 112 police, 1330 travel hotline (24 h in EN/JA/ZH), 1345 immigration contact centre (Mon-Fri 09:00-22:00).",
              "- Pharmacies: weekday hours about 09:00-19:00, most closed on Sunday; Seoul public late-night pharmacies stay open 22:00-01:00 (39 of them). Registered convenience stores sell 13 listed basics only.",
              "- Korean prices are read in Sino-Korean numerals and count in 만 (10,000): 25,000원 is 이만 오천 원, and 150,000원 is 십오만 원.",
              "- Live rates and weather: exchange rate from open.er-api.com (daily), weather and PM2.5 from Open-Meteo, cached 15 minutes at the edge.",
              "", "## Contact", "Independent site. No accounts or newsletter.",
              f"- Contact: {BASE}/en/contact/ · {BASE}/en/feedback/",
              f"- Editorial & data policy: {BASE}/en/editorial/",
              f"- Terms of use: {BASE}/en/terms/"]
    (PUBLIC / "llms.txt").write_text("\n".join(lines) + "\n")

    def strip(h):
        txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S)
        txt = re.sub(r"<br\s*/?>", "\n", txt)
        txt = re.sub(r"</(p|li|tr|h2|h3|div|ol|ul|table)>", "\n", txt)
        txt = re.sub(r"<[^>]+>", " ", txt)
        txt = html.unescape(txt)
        txt = re.sub(r"[ \t]+", " ", txt)
        txt = re.sub(r"\n\s*\n+", "\n\n", txt)
        return txt.strip()

    full = ["# K-TripKit — Korea, Unlocked.", "", "Full text of the site's tools, guides and courses (English).", ""]
    for s in TOOLS:
        t = CONTENT["en"]["tools"][s]
        full += [f"## Tool: {t['name']}", t["desc"], "", "Summary:", *[f"- {x}" for x in t["summary"]], "",
                 "FAQ:", *[f"Q: {q}\nA: {a}" for q, a in t["faq"]], ""]
    for s in GUIDES:
        g = CONTENT["en"]["guides"][s]
        full += [f"## Guide: {g['h1']}", g["desc"], "", strip(g["body"]), ""]
    full += ["## Courses", ""]
    for c in data.COURSES:
        item = CONTENT["en"]["courses"]["items"][c["id"]]
        stops = "; ".join(f"{st[1]} ({st[2]}, {st[4]} min)" for st in c["stops"])
        full += [f"### {item['title']}", item["summary"], f"Stops: {stops}", ""]
    full += blog.llms_full_sections(BASE)
    (PUBLIC / "llms-full.txt").write_text("\n".join(full) + "\n")


def write_courses_json():
    """Public data for the course finder and for future partners.

    Disabled sponsor drafts are filtered out so nothing unused ships.
    """
    regions = CONTENT["en"]["courses"]["region"]
    themes = CONTENT["en"]["courses"]["theme"]
    payload = {
        "site": "K-TripKit",
        "checked": CHECKED,
        "language": "en",
        "languages": LANGS,
        "courses": [
            {
                "id": c["id"],
                "title": CONTENT["en"]["courses"]["items"][c["id"]]["title"],
                "summary": CONTENT["en"]["courses"]["items"][c["id"]]["summary"],
                "days": c["days"],
                "region": c["region"],
                "regionName": regions[c["region"]],
                "theme": c["theme"],
                "themeName": themes[c["theme"]],
                "stops": [
                    {"name_en": st[0], "name_ko": st[1], "station": st[2], "line": st[3], "minutes": st[4]}
                    for st in c["stops"]
                ],
                "sponsors": [
                    {"id": sp["id"], "badge": sp.get("badge", ""), "title": sp.get("title", {}).get("en", ""),
                     "benefit": sp.get("benefit", {}).get("en", ""), "url": sp.get("url", ""),
                     "placement": sp.get("placement", "end")}
                    for sp in data.SPONSORS
                    if sp.get("enabled") and sp.get("region") == c["region"] and sp.get("theme") == c["theme"]
                ],
            }
            for c in data.COURSES
        ],
    }
    (PUBLIC / "data").mkdir(exist_ok=True)
    (PUBLIC / "data" / "courses.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2))


def write_manifests():
    icon = lambda n: f"/assets/img/icon-{n}.png"
    for lang in LANGS:
        C = CONTENT[lang]
        m = {
            "name": "K-TripKit — Korea, Unlocked.",
            "short_name": "K-TripKit",
            "description": C["home"]["desc"],
            "lang": LANG_META[lang]["html"],
            "start_url": f"/{lang}/",
            "scope": "/",
            "display": "standalone",
            "orientation": "portrait",
            "background_color": "#fbfaf7",
            "theme_color": "#0f172a",
            "categories": ["travel", "utilities", "productivity"],
            "icons": [
                {"src": icon(192), "sizes": "192x192", "type": "image/png", "purpose": "any"},
                {"src": icon(512), "sizes": "512x512", "type": "image/png", "purpose": "any"},
                {"src": icon(512), "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
            ],
            "shortcuts": [
                {"name": C["tools"]["emergency"]["name"], "url": f"/{lang}/tools/emergency/"},
                {"name": C["tools"]["taxi-card"]["name"], "url": f"/{lang}/tools/taxi-card/"},
                {"name": C["tools"]["live-korea"]["name"], "url": f"/{lang}/tools/live-korea/"},
                {"name": C["tools"]["tax-refund"]["name"], "url": f"/{lang}/tools/tax-refund/"},
                {"name": C["tools"]["diet-card"]["name"], "url": f"/{lang}/tools/diet-card/"},
                {"name": C["tools"]["transit-card"]["name"], "url": f"/{lang}/tools/transit-card/"},
                {"name": C["nav"]["courses"], "url": f"/{lang}/courses/"},
                {"name": C["tools"]["ticketing-clock"]["name"], "url": f"/{lang}/tools/ticketing-clock/"},
            ],
        }
        (PUBLIC / lang).mkdir(parents=True, exist_ok=True)
        (PUBLIC / lang / "manifest.webmanifest").write_text(json.dumps(m, ensure_ascii=False, indent=2))


def write_sw():
    core = ["/"] + [f"/{lang}/" for lang in LANGS] + [
            "/assets/css/style.css",
            "/assets/js/app.js", "/assets/js/ticketing-clock.js", "/assets/js/concert-venues.js",
            "/assets/js/diet-card.js", "/assets/js/tax-refund.js", "/assets/js/transit-card.js",
            "/assets/js/taxi-card.js", "/assets/js/live-korea.js", "/assets/js/emergency.js",
            "/assets/js/korean-numbers.js",
            "/assets/img/icon-192.png", "/assets/img/icon.svg", "/en/manifest.webmanifest"]
    version = hashlib.md5(("".join(sorted(core)) + CHECKED).encode()).hexdigest()[:10]
    js = f"""/* K-TripKit service worker — offline shell for the tools. */
const V = 'ktk-{version}';
const CORE = {json.dumps(core)};
const LANGS = {json.dumps(LANGS)};
self.addEventListener('install', (e) => {{
  e.waitUntil(caches.open(V).then((c) => c.addAll(CORE)).catch(() => null).then(() => self.skipWaiting()));
}});
self.addEventListener('activate', (e) => {{
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== V).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
}});
/* Offline navigation lands on the same language the visitor was reading. */
function fallbackFor(pathname) {{
  const seg = (pathname || '/').split('/')[1];
  const lang = LANGS.indexOf(seg) !== -1 ? seg : 'en';
  return caches.match('/' + lang + '/').then((r) => r || caches.match('/en/'));
}}
self.addEventListener('fetch', (e) => {{
  const req = e.request;
  if (req.method !== 'GET') return;
  const u = new URL(req.url);
  if (u.origin !== location.origin) return;
  if (req.mode === 'navigate') {{
    e.respondWith(fetch(req).then((r) => {{
      const copy = r.clone();
      caches.open(V).then((c) => c.put(req, copy));
      return r;
    }}).catch(() => caches.match(req).then((r) => r || fallbackFor(u.pathname))));
    return;
  }}
  e.respondWith(caches.match(req).then((hit) => hit || fetch(req).then((r) => {{
    if (r.ok && (u.pathname.startsWith('/assets/'))) {{
      const copy = r.clone();
      caches.open(V).then((c) => c.put(req, copy));
    }}
    return r;
  }})));
}});
"""
    (PUBLIC / "sw.js").write_text(js)


def write_headers():
    (PUBLIC / "_headers").write_text(
        "/*\n"
        "  X-Content-Type-Options: nosniff\n"
        "  Referrer-Policy: strict-origin-when-cross-origin\n"
        "  X-Frame-Options: SAMEORIGIN\n"
        "  Permissions-Policy: geolocation=(), microphone=(), camera=()\n"
        "\n"
        "/assets/*\n"
        "  Cache-Control: public, max-age=31536000, immutable\n"
        "\n"
        "/sw.js\n"
        "  Cache-Control: no-cache\n"
        "\n"
        # RSS feeds are ordinary content feeds: no X-Robots-Tag noindex here.
        # (The old noindex stopped search engines from listing the feeds, but it also
        # read as an indexing block on a site whose recovery depends on crawlable pages.)
        "/*.xml\n"
        "  Cache-Control: public, max-age=3600\n"
        "\n"
        "/*.txt\n"
        "  Cache-Control: public, max-age=3600\n")


def write_404():
    C = CONTENT["en"]
    body = """
<div class="wrap page">
  <header class="page-head"><p class="kicker">404</p><h1>This page took a wrong exit.</h1>
  <p class="lede">The link may be old. Try the tools or pick your language.</p>
  <div class="btnrow btn-wrap"><a class="btn btn-primary" href="/en/tools/">All tools</a>
  <a class="btn btn-ghost" href="/">Languages</a></div></header>
</div>
"""
    pwa = C["common"]["pwa"]
    page = BASE_T.substitute(
        html_lang="en", lang="en", lang_short="EN", og_locale="en_US", page="404",
        title="404 — K-TripKit", desc="Page not found.", canonical=BASE + "/404.html",
        hreflang="", og_type="website", og_title="404 — K-TripKit", base=BASE,
        og_image=BASE + "/assets/img/og.png", body_attr="", robots="noindex,follow", main_attr="",
        search_label="Search",
        nav_blog="Blog", blog_cur="", blog_more_note="",
        head_extra=HEAD_EXTRA, css_v=asset_v("css/style.css"), app_v=asset_v("js/app.js"), ga_v=asset_v("js/ga.js"), jsonld="",
        skip=e(C["common"]["skip"]), tools_cur="", courses_cur="", guides_cur="", about_cur="",
        kpop_cur="", nav_kpop="K-POP",
        nav_tools="Tools", nav_courses="Courses", nav_guides="Guides", nav_about="About",
        nav_menu="Menu", nav_feedback="Feedback",
        lang_switch="Language", lang_items=lang_items("/", "en"),
        pwa_save=e(pwa["save"]), pwa_add=e(pwa["add"]), pwa_how=e(pwa["how"]),
        pwa_sheet_title=e(pwa["sheet_title"]), pwa_confirm=e(pwa["confirm"]),
        pwa_title=e(pwa["title"]), pwa_body=e(pwa["body"]), pwa_later=e(pwa["later"]),
        pwa_json=json.dumps(pwa, ensure_ascii=False).replace("</", "<\\/"),
        footer_note=e(C["common"]["footer_note"]), updated=e(C["common"]["updated"]),
        privacy="Privacy", terms="Terms", contact="Contact", editorial="Editorial", disclaimer=e(C["common"]["disclaimer"]),
        foot_tools="", foot_guides="", body=body, scripts="", bottom_nav="")
    # A 404 is an error response, not a page to index: drop the canonical (the
    # template's default is a normal page's).
    page = page.replace(f'<link rel="canonical" href="{BASE}/404.html">\n', "", 1)
    (PUBLIC / "404.html").write_text(page)


def write_ads_txt():
    """AdSense ads.txt — declares the publisher that is allowed to sell this inventory."""
    (PUBLIC / "ads.txt").write_text(
        f"google.com, {ADSENSE_PUB}, DIRECT, f08c47fec0942fa0\n", encoding="utf-8")


def write_blog_feeds():
    """RSS for every language plus the English feed at /rss.xml."""
    for lang in LANGS:
        (PUBLIC / lang).mkdir(parents=True, exist_ok=True)
        (PUBLIC / lang / "rss.xml").write_text(blog.rss_xml(lang, BASE), encoding="utf-8")
    (PUBLIC / "rss.xml").write_text(blog.rss_xml("en", BASE, self_path="/rss.xml"), encoding="utf-8")


def write_indexnow_key():
    """Copy the IndexNow key to /<key>.txt so engines can verify ownership."""
    if not INDEXNOW_KEY_FILE.exists():
        raise SystemExit(f"missing IndexNow key file: {INDEXNOW_KEY_FILE}")
    key = INDEXNOW_KEY_FILE.read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"[a-f0-9]{32}", key):
        raise SystemExit(f"IndexNow key must be 32 lowercase hex chars: {key!r}")
    (PUBLIC / f"{key}.txt").write_text(key + "\n", encoding="utf-8")


def copy_assets():
    dst = PUBLIC / "assets"
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(SRC / "assets", dst)


def main(check: bool = False) -> int:
    if check:
        print("parse ok:", len(CONTENT), "languages,", len(TOOLS), "tools,", len(GUIDES), "guides")
        return 0
    if PUBLIC.exists():
        shutil.rmtree(PUBLIC)
    PUBLIC.mkdir(parents=True)
    copy_assets()
    for lang in LANGS:
        C = CONTENT[lang]
        for suffix, kind in (("/", "home"), ("/tools/", "tools"), ("/courses/", "courses"),
                             ("/guides/", "guides"), ("/kpop/", "kpop"), ("/feedback/", "feedback"),
                             ("/about/", "about"), ("/editorial/", "editorial"),
                             ("/contact/", "contact"), ("/terms/", "terms"),
                             ("/privacy/", "privacy")):
            out = PUBLIC / lang / suffix.strip("/")
            out.mkdir(parents=True, exist_ok=True)
            if kind == "home":
                page = home_page(C, lang)
            elif kind == "tools":
                page = tools_index(C, lang)
            elif kind == "courses":
                page = courses_page(C, lang)
            elif kind == "guides":
                page = guides_index(C, lang)
            elif kind == "kpop":
                page = kpop_hub_page(C, lang)
            elif kind == "feedback":
                page = feedback_page(C, lang)
            else:
                page = plain_page(C, lang, kind)
            (out / "index.html").write_text(page, encoding="utf-8")
        for s in TOOLS:
            out = PUBLIC / lang / "tools" / s
            out.mkdir(parents=True, exist_ok=True)
            (out / "index.html").write_text(tool_page(C, lang, s), encoding="utf-8")
        for s in GUIDES:
            out = PUBLIC / lang / "guides" / s
            out.mkdir(parents=True, exist_ok=True)
            (out / "index.html").write_text(guide_page(C, lang, s), encoding="utf-8")
        # Same-language search page (noindex, not in sitemap, not indexed by Pagefind)
        out = PUBLIC / lang / "search"
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(search_page(C, lang), encoding="utf-8")
        for item in blog.render_all(lang):
            out = PUBLIC / lang / item["suffix"].strip("/")
            out.mkdir(parents=True, exist_ok=True)
            attr = ""
            if item.get("article"):
                a = item["article"]
                attr = (f' data-article-title="{e(a["title"])}" data-article-category="{e(a["category"])}"'
                        f' data-article-slug="{e(a["slug"])}" data-content-group="blog"')
            filled = json.loads(json.dumps(item["jsonld"]).replace("{{BASE}}", BASE))
            (out / "index.html").write_text(
                layout(C, lang, title=item["title"], desc=item["desc"], body=item["body"],
                       suffix=item["suffix"], page="blog", jsonld_objs=filled,
                       og_type=item["og_type"], og_image=item["og_image"], body_attr=attr,
                       langs=item.get("langs"), updated=item.get("updated_label")),
                encoding="utf-8")
    (PUBLIC / "index.html").write_text(root_page(), encoding="utf-8")
    write_sitemap()
    write_blog_feeds()
    write_robots()
    write_ads_txt()
    write_indexnow_key()
    write_llms()
    write_courses_json()
    write_manifests()
    write_sw()
    write_headers()
    write_404()
    # Pagefind (MIT) index for the lazy search page. Rebuilt every time because
    # public/ is wiped above; skipped with a warning when the binary is absent.
    try:
        import search_index
        st = search_index.build_index(PUBLIC)
        print(f"search index: pagefind {st['version']} · {st['pages']} pages · "
              f"{st['files']} files · {st['bytes'] / 1048576:.1f} MB · "
              f"{', '.join(f'{k} {v}' for k, v in st['languages'].items())}")
    except Exception as ex:  # noqa: BLE001
        print(f"WARNING: search index not built: {ex}")
        print("         run tools/fetch_pagefind.sh (once), then tools/search_index.py")
    pages = len(list(PUBLIC.rglob("*.html")))
    print(f"built {pages} html pages, {len(list(PUBLIC.rglob('*')))} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main("--check" in sys.argv))
