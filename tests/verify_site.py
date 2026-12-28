#!/usr/bin/env python3
"""Static verification for the built K-TripKit site.

Checks, per page: title/description, canonical, hreflang set, Open Graph,
one h1, JSON-LD parsing, internal links, duplicate ids, leftover placeholders.
Checks globally: language parity, sitemap coverage, robots, llms files,
manifests, service worker, and English leakage on translated pages.
"""
from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "src"))
BASE = "https://ktripkit.com"
LANGS = ["en", "es", "id", "ja", "zh-tw", "zh-cn", "ko"]
HTML_LANG = {"en": "en", "es": "es", "id": "id", "ja": "ja", "zh-tw": "zh-Hant",
             "zh-cn": "zh-Hans", "ko": "ko"}
OG_LOCALES = {"en_US", "es_ES", "id_ID", "ja_JP", "zh_TW", "zh_CN", "ko_KR"}
TOOLS = ["tax-refund", "korean-numbers", "transit-card", "airport-transfer", "taxi-card",
         "live-korea", "ticketing-clock", "concert-venues", "diet-card", "emergency"]
GUIDES = ["olive-young-tax-refund", "money-payments-korea", "climate-card-vs-tmoney",
          "google-maps-korea", "seoul-kpop-concert-survival", "korea-essentials-1330"]

errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


BLOG_POSTS = ["incheon-airport-to-seoul-late-night-2026",
              "olive-young-tax-refund-instant-vs-airport-2026",
              "kspo-dome-gocheok-last-train-after-concert-2026",
              "korea-daily-budget-cafe-convenience-taxi-2026",
              "gimpo-airport-to-seoul-arrival-guide-2026",
              "climate-card-1-3-7-day-breakeven-2026",
              "myeongdong-vs-hongdae-where-to-stay-2026",
              "jamsil-indoor-stadium-concert-guide-2026",
              "korea-t-money-card-where-to-buy-2026",
              "korea-tax-refund-gimpo-vs-incheon-2026",
              "inspire-arena-incheon-concert-transfer-2026",
              "seoul-cafe-study-spots-seongsu-2026",
              "seoul-palace-village-walking-route-2026",
              "seoul-world-cup-stadium-concert-2026",
              "seoul-taxi-app-foreign-card-2026",
              "korea-allergy-card-restaurant-2026",
              "seoul-airport-bus-6015-vs-arex-2026",
              "korea-kpop-ticket-drop-kst-2026",
              "korea-cash-vs-card-2026",
              "seoul-rainy-day-indoor-route-2026",
              "korea-pharmacy-open-late-night-2026",
              "busan-jeju-incheon-taxi-fare-2026",
              "korea-tax-refund-brackets-thresholds-2026",
              "seoul-evening-route-hongdae-mangwon-hangang-2026",
              "incheon-airport-to-seoul-station-2026",
              "gocheok-dome-baseball-concert-day-2026",
              "korea-vegan-restaurant-card-phrases-2026",
              "seoul-4-day-first-itinerary-2026",
              "seoul-airport-arrival-first-hour-2026",
              "korea-tax-refund-deadline-airport-order-2026",
              "seoul-concert-night-to-airport-2026",
              "seoul-subway-transfer-rules-2026",
              "korea-instant-refund-store-list-2026",
              "seoul-shopping-day-myeongdong-dongdaemun-2026",
              "korea-tipping-service-charge-vat-2026",
              "seoul-concert-locker-bag-guide-2026",
              "incheon-airport-t1-vs-t2-2026",
              "korea-transit-card-for-kids-2026",
              "korea-tax-refund-excluded-items-2026",
              "seoul-food-day-gwangjang-noryangjin-2026",
              "seoul-kpop-day-route-2026",
              "busan-two-day-itinerary-gamcheon-haeundae-2026",
              "korean-won-numbers-pronunciation-2026",
              "jeju-three-day-itinerary-hamdeok-seongsan-2026",
              "seoul-to-incheon-airport-departure-2026",
              "korea-trip-savings-price-rules-2026",
              "seoul-station-city-airport-terminal-2026",
              "gyeongju-day-trip-seoul-ktx-2026",
              "seoul-kpop-year-end-calendar-2026-2027",
              "korea-duty-free-customs-allowance-2026",
              "korea-kpop-ticket-booking-nol-world-2026",
              "incheon-airport-taxi-to-seoul-by-area-2026",
              "seoul-palaces-winter-hours-fees-2026",
              "seoul-concert-venues-capacity-station-2026",
              "seoul-to-incheon-airport-night-bus-2026",
              "seoul-meal-prices-8-dishes-2026",
              "ktx-suseo-korail-pass-after-srt-merger-2026",
              "korea-k-eta-exemption-2027-e-arrival-card",
              "korea-medical-cosmetic-vat-refund-ended-2026"]


def post_langs() -> dict[str, list[str]]:
    """Which languages each blog article exists in (es/id are added post by post)."""
    out = {}
    for f in sorted((ROOT / "src" / "data" / "blog").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        out[d["slug"]] = [code for code in LANGS if code in d["langs"]]
    return out


POST_LANGS = post_langs()


def langs_for(path: str) -> list[str]:
    parts = path.strip("/").split("/")
    if len(parts) == 3 and parts[1] == "blog" and parts[2] in POST_LANGS:
        return POST_LANGS[parts[2]]
    return LANGS


def expected_paths() -> set[str]:
    out = set()
    for lang in LANGS:
        out.add(f"/{lang}/")
        out.add(f"/{lang}/tools/")
        out.add(f"/{lang}/courses/")
        out.add(f"/{lang}/guides/")
        out.add(f"/{lang}/kpop/")
        out.add(f"/{lang}/feedback/")
        out.add(f"/{lang}/about/")
        out.add(f"/{lang}/editorial/")
        out.add(f"/{lang}/contact/")
        out.add(f"/{lang}/terms/")
        out.add(f"/{lang}/privacy/")
        out.add(f"/{lang}/blog/")
        for slug in BLOG_POSTS:
            if lang in POST_LANGS.get(slug, LANGS):
                out.add(f"/{lang}/blog/{slug}/")
        for s in TOOLS:
            out.add(f"/{lang}/tools/{s}/")
        for s in GUIDES:
            out.add(f"/{lang}/guides/{s}/")
    return out


def file_for(url_path: str) -> Path | None:
    p = url_path.split("#")[0].split("?")[0]
    if p in ("", "/"):
        return PUBLIC / "index.html"
    rel = p.lstrip("/")
    cand = PUBLIC / rel
    if p.endswith("/"):
        cand = cand / "index.html"
    if cand.is_file():
        return cand
    if (cand / "index.html").is_file():
        return cand / "index.html"
    return None


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = []
        self.in_title = False
        self.h1 = []
        self.in_h1 = False
        self.metas: dict[str, str] = {}
        self.links: list[dict[str, str]] = []
        self.anchors: list[str] = []
        self.ids: list[str] = []
        self.jsons: list[str] = []
        self.in_script_json = False
        self.script_buf: list[str] = []
        self.html_lang = None
        self.text: list[str] = []
        self.skip_text = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.html_lang = a.get("lang")
        if tag == "title":
            self.in_title = True
        if tag == "h1":
            self.in_h1 = True
        if tag == "meta":
            if a.get("name"):
                self.metas[a["name"].lower()] = a.get("content", "")
            if a.get("property"):
                self.metas[a["property"].lower()] = a.get("content", "")
        if tag == "link":
            self.links.append(a)
        if tag == "a" and a.get("href"):
            self.anchors.append(a["href"])
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "script" and a.get("type") == "application/ld+json":
            self.in_script_json = True
            self.script_buf = []
        if tag in ("script", "style"):
            self.skip_text += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "h1":
            self.in_h1 = False
        if tag == "script" and self.in_script_json:
            self.jsons.append("".join(self.script_buf))
            self.in_script_json = False
        if tag in ("script", "style") and self.skip_text:
            self.skip_text -= 1

    def handle_data(self, data):
        if self.in_title:
            self.title.append(data)
        if self.in_h1:
            self.h1.append(data)
        if self.in_script_json:
            self.script_buf.append(data)
        if not self.skip_text:
            self.text.append(data)


def check_page(path: str, lang: str) -> None:
    f = file_for(path)
    if not f:
        err(f"missing page {path}")
        return
    raw = f.read_text(encoding="utf-8")
    p = Page()
    p.feed(raw)
    title = "".join(p.title).strip()
    desc = p.metas.get("description", "").strip()
    canonical = p.metas.get("canonical") or next((l.get("href") for l in p.links if l.get("rel") == "canonical"), "")
    # canonical lives in a <link>, not meta
    canonical = next((l.get("href", "") for l in p.links if l.get("rel") == "canonical"), canonical)
    where = f"{path}"

    if not raw.lstrip().lower().startswith("<!doctype html>"):
        err(f"{where}: missing doctype")
    if p.html_lang != HTML_LANG[lang]:
        err(f"{where}: html lang {p.html_lang!r} != {HTML_LANG[lang]!r}")
    if not (10 <= len(title) <= 90):
        err(f"{where}: title length {len(title)} — {title!r}")
    minlen = 50 if lang == "en" else 20
    if not (minlen <= len(desc) <= 230):
        err(f"{where}: description length {len(desc)}")
    if canonical != BASE + path:
        err(f"{where}: canonical {canonical!r} != {BASE + path!r}")
    if len(p.h1) != 1:
        err(f"{where}: {len(p.h1)} h1 tags")
    if not p.metas.get("og:title") or not p.metas.get("og:description") or not p.metas.get("og:url"):
        err(f"{where}: missing og title/description/url")
    if p.metas.get("og:url") != canonical:
        err(f"{where}: og:url mismatch")
    og_image = p.metas.get("og:image", "")
    if "/blog/" in path and path.strip("/").count("/") >= 2:
        # an article uses its own cover-og.jpg; the file must actually exist
        slug = path.strip("/").split("/")[-1]
        want_og = f"{BASE}/assets/blog/{slug}-cover-og.jpg"
        if og_image != want_og:
            err(f"{where}: og:image {og_image!r} != {want_og!r}")
        if not (PUBLIC / "assets" / "blog" / f"{slug}-cover-og.jpg").exists():
            err(f"{where}: cover-og.jpg missing")
        if not (PUBLIC / "assets" / "blog" / f"{slug}-cover.webp").exists():
            err(f"{where}: cover.webp missing")
        if p.metas.get("og:type") != "article":
            err(f"{where}: og:type {p.metas.get('og:type')!r} != 'article'")
    elif og_image != BASE + "/assets/img/og.png":
        err(f"{where}: og:image mismatch")
    if p.metas.get("og:locale") not in OG_LOCALES:
        err(f"{where}: og:locale {p.metas.get('og:locale')!r}")

    # hreflang
    alts = [l for l in p.links if l.get("rel") == "alternate" and l.get("hreflang")]
    codes = {l["hreflang"] for l in alts}
    allow = langs_for(path)
    want = {HTML_LANG[c] for c in allow} | {"x-default"}
    if codes != want:
        err(f"{where}: hreflang set {sorted(codes)} != {sorted(want)}")
    for l in alts:
        hp = urlparse(l.get("href", ""))
        if hp.netloc != "ktripkit.com":
            err(f"{where}: hreflang to wrong host {l.get('href')}")
        if not file_for(hp.path):
            err(f"{where}: hreflang target missing {hp.path}")

    # JSON-LD
    for blob in p.jsons:
        try:
            obj = json.loads(blob)
        except Exception as ex:  # noqa: BLE001
            err(f"{where}: bad JSON-LD ({ex})")
            continue
        if isinstance(obj, dict) and obj.get("@context") != "https://schema.org":
            err(f"{where}: JSON-LD missing schema.org context")

    # ids
    dup = {i for i in p.ids if p.ids.count(i) > 1}
    if dup:
        err(f"{where}: duplicate ids {sorted(dup)}")

    # leftovers
    for bad in ("$title", "$body", "None</", "&lt;script"):
        if bad in raw:
            err(f"{where}: leftover placeholder {bad!r}")

    # internal links
    for href in p.anchors:
        if href.startswith(("mailto:", "tel:", "javascript:", "#")):
            continue
        u = urlparse(href)
        if u.scheme in ("http", "https"):
            if u.netloc == "ktripkit.com" and not file_for(u.path):
                err(f"{where}: broken internal link {href}")
            continue
        if href.startswith("/"):
            if not file_for(u.path):
                err(f"{where}: broken link {href}")

    # translated pages must not contain English UI leftovers
    if lang != "en":
        body_text = " ".join(p.text)
        for phrase in ("The short answer", "How to use", "This is a severe allergy", "Your local time",
                       "Receipt total", "The pass pays for itself"):
            if phrase in body_text:
                err(f"{where}: English leftover {phrase!r}")
    return None


def main() -> int:
    if not PUBLIC.exists():
        print("public/ missing — run tools/build.py first")
        return 2
    pages = expected_paths()
    for path in sorted(pages):
        lang = path.split("/")[1]
        check_page(path, lang)

    # language parity: every expected page exists in the languages it is written in
    for path in pages:
        parts = path.split("/")
        for lang in langs_for(path):
            alt = "/" + lang + "/" + "/".join(parts[2:])
            if not file_for(alt):
                err(f"language parity: {alt} missing")

    # --- site search (Pagefind): /{lang}/search/ is noindex,follow, absent from
    # the sitemap and from the Pagefind index; every content page carries
    # <main data-pagefind-body> so the index holds only same-language content.
    sm_xml = (PUBLIC / "sitemap.xml").read_text(encoding="utf-8")
    for lang in LANGS:
        sp = PUBLIC / lang / "search" / "index.html"
        if not sp.exists():
            err(f"/{lang}/search/: search page missing")
            continue
        raw = sp.read_text(encoding="utf-8")
        p = Page()
        p.feed(raw)
        sp_title = "".join(p.title).strip()
        sp_desc = p.metas.get("description", "").strip()
        if p.metas.get("robots") != "noindex,follow":
            err(f"/{lang}/search/: robots {p.metas.get('robots')!r} (want noindex,follow)")
        if "data-pagefind-body" in raw:
            err(f"/{lang}/search/: must not carry data-pagefind-body")
        if len(p.h1) != 1:
            err(f"/{lang}/search/: {len(p.h1)} h1 tags")
        if not (10 <= len(sp_title) <= 90):
            err(f"/{lang}/search/: title length {len(sp_title)}")
        if not ((50 if lang == "en" else 20) <= len(sp_desc) <= 230):
            err(f"/{lang}/search/: description length {len(sp_desc)}")
        if next((l.get("href") for l in p.links if l.get("rel") == "canonical"), "") != f"{BASE}/{lang}/search/":
            err(f"/{lang}/search/: canonical mismatch")
        if p.html_lang != HTML_LANG[lang]:
            err(f"/{lang}/search/: html lang {p.html_lang!r} != {HTML_LANG[lang]!r}")
        codes = {l["hreflang"] for l in p.links if l.get("rel") == "alternate" and l.get("hreflang")}
        if codes != {HTML_LANG[c] for c in LANGS} | {"x-default"}:
            err(f"/{lang}/search/: hreflang set {sorted(codes)}")
        if f'href="/{lang}/search/"' not in raw or 'class="head-search"' not in raw:
            err(f"/{lang}/search/: header search entry missing")
        if '/assets/js/search.js?v=' not in raw:
            err(f"/{lang}/search/: search.js not loaded with a cache-busting version")
        if f"<loc>{BASE}/{lang}/search/</loc>" in sm_xml:
            err(f"sitemap: /{lang}/search/ listed although it is noindex")
        m = re.search(r'<script type="application/json" id="search-i18n">(.*?)</script>', raw, re.S)
        if not m:
            err(f"/{lang}/search/: search-i18n payload missing")
        else:
            try:
                payload = json.loads(m.group(1))
            except Exception as ex:  # noqa: BLE001
                err(f"/{lang}/search/: search-i18n invalid ({ex})")
                payload = {}
            ui = payload.get("ui") or {}
            for key in ("ph", "hint", "loading", "count", "top", "none", "error", "results_label"):
                if not ui.get(key):
                    err(f"/{lang}/search/: search ui.{key} missing")
            for key in ("tool", "guide", "course", "kpop", "blog", "page"):
                if not (ui.get("types") or {}).get(key):
                    err(f"/{lang}/search/: search ui.types.{key} missing")
            if payload.get("lang") != lang:
                err(f"/{lang}/search/: search-i18n lang {payload.get('lang')!r}")

    for path in sorted(pages):
        if path.endswith("/feedback/"):
            continue  # form page: index,follow for Google, but not in the Pagefind index
        f = file_for(path)
        if f and '<main id="main" data-pagefind-body>' not in f.read_text(encoding="utf-8"):
            err(f"{path}: missing data-pagefind-body on <main>")
    for lang in LANGS:
        fb = (PUBLIC / lang / "feedback" / "index.html").read_text(encoding="utf-8")
        if "data-pagefind-body" in fb:
            err(f"/{lang}/feedback/: form page must not be indexed by Pagefind")
        if '<meta name="robots" content="index,follow' not in (PUBLIC / lang / "index.html").read_text(encoding="utf-8"):
            err(f"/{lang}/: content page lost its index,follow robots meta")

    # root + 404
    root = (PUBLIC / "index.html").read_text(encoding="utf-8")
    if "Korea, Unlocked." not in root:
        err("root: slogan missing")
    if 'href="/en/"' not in root:
        err("root: English entry missing")
    for lang in LANGS:
        if f'hreflang="{HTML_LANG[lang]}" href="{BASE}/{lang}/"' not in root:
            err(f"root: hreflang {lang} missing")

    # sitemap
    sm = (PUBLIC / "sitemap.xml").read_text(encoding="utf-8")
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    if len(locs) != len(set(locs)):
        err("sitemap: duplicate loc")
    want_locs = {BASE + p for p in pages} | {BASE + "/"}
    missing = want_locs - set(locs)
    if missing:
        err(f"sitemap: missing {sorted(missing)[:5]}")
    suffixes = {p.split("/", 2)[2] if p.count("/") >= 3 else "" for p in pages}
    for suffix in suffixes:
        tail = ("/" + suffix) if suffix else "/"
        for lang in langs_for("/en" + tail):
            if f"<loc>{BASE}/{lang}{tail}</loc>" not in sm:
                err(f"sitemap: missing {lang}{tail}")
        if f'hreflang="x-default" href="{BASE}/en{tail}"' not in sm:
            err(f"sitemap: no x-default for {suffix}")
    if 'xmlns:xhtml="http://www.w3.org/1999/xhtml"' not in sm:
        err("sitemap: xhtml namespace missing")

    # robots
    rb = (PUBLIC / "robots.txt").read_text(encoding="utf-8")
    if f"Sitemap: {BASE}/sitemap.xml" not in rb:
        err("robots: sitemap line missing")
    if "Allow: /" not in rb:
        err("robots: allow missing")

    # llms
    l1 = (PUBLIC / "llms.txt").read_text(encoding="utf-8")
    l2 = (PUBLIC / "llms-full.txt").read_text(encoding="utf-8")
    if "Korea, Unlocked." not in l1 or BASE not in l1:
        err("llms.txt: brand/domain missing")
    if len(l2) < 6000:
        err(f"llms-full.txt too short ({len(l2)} chars)")
    for s in TOOLS:
        if f"/tools/{s}/" not in l1:
            err(f"llms.txt: tool {s} missing")
    if "/courses/" not in l1:
        err("llms.txt: courses missing")
    if len(l2) < 20000:
        err(f"llms-full.txt too short ({len(l2)} chars)")

    # courses data
    cj = PUBLIC / "data" / "courses.json"
    if not cj.exists():
        err("data/courses.json missing")
    else:
        cd = json.loads(cj.read_text(encoding="utf-8"))
        if len(cd.get("courses", [])) < 8:
            err("courses.json: too few courses")
        for c in cd["courses"]:
            if not c.get("stops"):
                err(f"courses.json: {c.get('id')} has no stops")
            if c.get("sponsors"):
                err(f"courses.json: disabled sponsor leaked for {c.get('id')}")

    # sponsor placeholders must not appear while everything is disabled
    for f in PUBLIC.rglob("*.html"):
        raw = f.read_text(encoding="utf-8")
        if "sponsor-card" in raw or "Partner Pick" in raw:
            err(f"{f.relative_to(PUBLIC)}: sponsor markup rendered while disabled")

    # manifests
    for lang in LANGS:
        mf = PUBLIC / lang / "manifest.webmanifest"
        if not mf.exists():
            err(f"manifest missing for {lang}")
            continue
        m = json.loads(mf.read_text(encoding="utf-8"))
        for key in ("name", "short_name", "start_url", "scope", "display", "icons", "theme_color"):
            if key not in m:
                err(f"manifest {lang}: {key} missing")
        if m.get("start_url") != f"/{lang}/":
            err(f"manifest {lang}: start_url {m.get('start_url')}")
        if "Korea, Unlocked." not in m.get("name", ""):
            err(f"manifest {lang}: slogan missing")
        sc = m.get("shortcuts", [])
        if len(sc) != 8:
            err(f"manifest {lang}: {len(sc)} shortcuts (want 8)")
        urls = " ".join(x.get("url", "") for x in sc)
        for want in ("tax-refund", "diet-card", "transit-card", "courses", "ticketing-clock",
                     "taxi-card", "live-korea", "emergency"):
            if want not in urls:
                err(f"manifest {lang}: shortcut {want} missing")
        for icon in m.get("icons", []):
            if not (PUBLIC / icon["src"].lstrip("/")).exists():
                err(f"manifest {lang}: icon file missing {icon['src']}")

    # live data function: edge cache, real upstreams, honest failure
    live_fn = ROOT / "functions" / "api" / "live-korea.js"
    if not live_fn.exists():
        err("functions/api/live-korea.js missing")
    else:
        ljs = live_fn.read_text(encoding="utf-8")
        for token in ("onRequestGet", "open.er-api.com", "api.open-meteo.com",
                      "air-quality-api.open-meteo.com", "cache.match", "s-maxage", "503"):
            if token not in ljs:
                err(f"live-korea.js: {token} missing")

    # taxi card: 50 presets, Korean names, driver card overlay
    tx = (PUBLIC / "en" / "tools" / "taxi-card" / "index.html").read_text(encoding="utf-8")
    if 'id="taxi-data"' not in tx or 'id="tx-overlay"' not in tx:
        err("taxi-card: widget payload/overlay missing")
    if tx.count("<option value=") < 50:
        err(f"taxi-card: only {tx.count('<option value=')} place options")
    if "경복궁" not in tx:
        err("taxi-card: Korean place names missing")

    # live korea: widget shell that shows an error instead of invented values
    lk = (PUBLIC / "en" / "tools" / "live-korea" / "index.html").read_text(encoding="utf-8")
    for token in ('id="live-data"', 'id="lk-cities"', 'id="lk-shop"', 'id="lk-amount"', 'id="lk-error"'):
        if token not in lk:
            err(f"live-korea: {token} missing")

    # home: eight quick tiles, the compact link blocks, and nothing that is
    # already a page of its own (tool groups, guide list, why cards)
    for lang in LANGS:
        home = (PUBLIC / lang / "index.html").read_text(encoding="utf-8")
        if home.count('class="tile"') != len(TOOLS):
            err(f"{lang}: {home.count('class=\"tile\"')} quick tiles (want {len(TOOLS)})")
        if 'class="cat-block"' in home:
            err(f"{lang}: home still lists the tool category blocks")
        if 'class="start-aside"' in home:
            err(f"{lang}: home still carries the four-row start aside")
        if 'class="why-item"' in home:
            err(f"{lang}: home still carries the why cards")
        if 'class="guide-card"' in home:
            err(f"{lang}: home still lists every guide card")
        if 'class="facts"' in home:
            err(f"{lang}: home still carries the three-number strip")
        for token in ('class="mini-course"', 'class="home-linkcard"', 'class="home-feedback"'):
            if token not in home:
                err(f"{lang}: slim home part {token} missing")
        for target in (f'href="/{lang}/tools/"', f'href="/{lang}/courses/"',
                       f'href="/{lang}/guides/"', f'href="/{lang}/feedback/"'):
            if target not in home:
                err(f"{lang}: home misses the compact link to {target}")

    # bottom tab bar: five tabs, one active tab, the more sheet with its rows
    for lang in LANGS:
        home = (PUBLIC / lang / "index.html").read_text(encoding="utf-8")
        if 'class="tabbar" id="tabbar"' not in home:
            err(f"{lang}: bottom tab bar missing")
        if home.count('class="tab-ico"') != 5:
            err(f"{lang}: {home.count('class=\"tab-ico\"')} tabs (want 5)")
        if home.count('class="tab is-cur"') != 1:
            err(f"{lang}: {home.count('class=\"tab is-cur\"')} active tabs on home (want 1)")
        if f'<a class="tab is-cur" href="/{lang}/" aria-current="page"' not in home:
            err(f"{lang}: home tab not marked aria-current")
        for token in ('id="more-tab"', 'id="more-sheet"', 'id="more-install"', 'class="more-langs"'):
            if token not in home:
                err(f"{lang}: bottom bar part {token} missing")
        if home.count('class="more-langs"') and home.count("more-lang-code") != len(LANGS):
            err(f"{lang}: {home.count('more-lang-code')} language links in the sheet (want 5)")

    # every other language page carries the bar too, with the tab of its section
    for lang in LANGS:
        for suffix, want_tab in (("/tools/", "tools"), ("/courses/", "courses"), ("/guides/", "guides"),
                                 ("/kpop/", "tools"),
                                 ("/about/", "more"), ("/feedback/", "more"),
                                 ("/tools/tax-refund/", "tools"), ("/guides/money-payments-korea/", "guides")):
            page = (PUBLIC / lang / suffix.strip("/") / "index.html").read_text(encoding="utf-8")
            if 'class="tabbar" id="tabbar"' not in page:
                err(f"{lang}{suffix}: bottom tab bar missing")
            active = re.findall(r'class="tab is-cur"[^>]*?(?:href="([^"]*)"|id="more-tab")', page)
            if len(active) != 1:
                err(f"{lang}{suffix}: {len(active)} active tabs (want 1)")
            elif want_tab == "more":
                if 'class="tab is-cur"' in page and 'id="more-tab"' not in re.search(r'class="tab is-cur"[^>]*', page).group(0):
                    err(f"{lang}{suffix}: the more tab is not the active one")
            elif not active[0].endswith("/" + want_tab + "/"):
                err(f"{lang}{suffix}: active tab {active[0]!r} (want /{lang}/{want_tab}/)")

    # root language routing middleware (no 302 on /: the static hub answers 200)
    mw = ROOT / "functions" / "_middleware.js"
    if not mw.exists():
        err("functions/_middleware.js missing")
    else:
        mjs = mw.read_text(encoding="utf-8")
        for token in ("SECTION", "Response.redirect", "301", "next()", "404", "www."):
            if token not in mjs:
                err(f"_middleware.js: {token} missing")
        if "302" in mjs:
            err("_middleware.js: still redirects with 302 (root must answer 200)")

    # footer: About · Contact · Privacy · Terms in all seven languages
    for lang in LANGS:
        html = (PUBLIC / lang / "about" / "index.html").read_text(encoding="utf-8")
        foot = html[html.find('<footer class="site-foot">'):html.find("</footer>")]
        for target in (f'href="/{lang}/about/"', f'href="/{lang}/contact/"',
                       f'href="/{lang}/privacy/"', f'href="/{lang}/terms/"',
                       f'href="/{lang}/editorial/"'):
            if target not in foot:
                err(f"{lang}: footer misses {target}")

    # trust pages: not thin — About, Editorial, Contact, Terms, Privacy
    for lang in LANGS:
        for section, floor in (("about", 900 if lang == "en" else 450),
                               ("editorial", 1500 if lang == "en" else 600),
                               ("contact", 700 if lang == "en" else 350),
                               ("terms", 1500 if lang == "en" else 600)):
            html = (PUBLIC / lang / section / "index.html").read_text(encoding="utf-8")
            body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S)
            text = re.sub(r"<[^>]+>", " ", body)
            text = re.sub(r"\s+", " ", text).strip()
            if len(text) < floor:
                err(f"{lang}/{section}/: thin page ({len(text)} chars < {floor})")

    # RSS feeds: RFC 822 KST pubDate, newest first, real descriptions, 7 languages + root
    import xml.etree.ElementTree as ET
    from datetime import datetime, timedelta, timezone
    from email.utils import parsedate_to_datetime
    feeds = [PUBLIC / lang / "rss.xml" for lang in LANGS] + [PUBLIC / "rss.xml"]
    for fp in feeds:
        if not fp.exists():
            err(f"rss missing: {fp.relative_to(PUBLIC)}")
            continue
        try:
            tree = ET.parse(fp)
        except ET.ParseError as ex:
            err(f"{fp.name}: not valid XML ({ex})")
            continue
        channel = tree.getroot().find("channel")
        items = channel.findall("item")
        if len(items) < 10:
            err(f"{fp.parent.name}/{fp.name}: only {len(items)} items")
        dates = []
        for it in items:
            title = (it.findtext("title") or "").strip()
            link = (it.findtext("link") or "").strip()
            desc = (it.findtext("description") or "").strip()
            raw_pub = (it.findtext("pubDate") or "").strip()
            if not title or not link or len(desc) < 40:
                err(f"{fp.parent.name}/{fp.name}: item missing title/link/description ({title[:30]!r})")
            try:
                d = parsedate_to_datetime(raw_pub)
            except (TypeError, ValueError):
                err(f"{fp.parent.name}/{fp.name}: pubDate not RFC 822 ({raw_pub!r})")
                continue
            if d.tzinfo is None or d.utcoffset() != timedelta(hours=9):
                err(f"{fp.parent.name}/{fp.name}: pubDate not KST +0900 ({raw_pub!r})")
            dates.append(d)
        if dates and any(dates[i] < dates[i + 1] for i in range(len(dates) - 1)):
            err(f"{fp.parent.name}/{fp.name}: items not newest-first")
    # feeds must not carry X-Robots-Tag: noindex
    hdr = (PUBLIC / "_headers").read_text(encoding="utf-8")
    if "X-Robots-Tag: noindex" in hdr:
        err("_headers: X-Robots-Tag noindex still set (feed indexing blocked)")

    # feedback function exists and documents both bindings
    fn = ROOT / "functions" / "api" / "feedback.js"
    if not fn.exists():
        err("functions/api/feedback.js missing")
    else:
        fjs = fn.read_text(encoding="utf-8")
        for token in ("FEEDBACK_KV", "FEEDBACK_WEBHOOK_URL", "onRequestPost", "rel", "no-store"):
            if token not in fjs and token not in ("rel",):
                err(f"feedback.js: {token} missing")

    # home-screen shortcut sheet: banner action, device tabs, 2-step guide, confirm
    for lang in LANGS:
        home = (PUBLIC / lang / "index.html").read_text(encoding="utf-8")
        if 'id="nav-toggle"' not in home or 'id="mnav"' not in home:
            err(f"{lang}: mobile menu (hamburger) missing")
        for token in ('id="add-sheet"', 'id="add-tabs"', 'id="add-steps"', 'id="add-note"', 'id="add-close"',
                      'id="pwa-banner-body"', 'id="mnav-add"'):
            if token not in home:
                err(f"{lang}: shortcut sheet part {token} missing")
        m = re.search(r'<script type="application/json" id="pwa-i18n">(.*?)</script>', home, re.S)
        if not m:
            err(f"{lang}: pwa-i18n payload missing")
        else:
            try:
                pwa = json.loads(m.group(1))
            except Exception as ex:  # noqa: BLE001
                err(f"{lang}: pwa-i18n not valid JSON ({ex})")
                pwa = {}
            for key in ("title", "add", "how", "later", "sheet_title", "confirm", "body_prompt"):
                if not pwa.get(key):
                    err(f"{lang}: pwa.{key} missing")
            devices = pwa.get("devices") or {}
            for dev in ("samsung", "android", "ios", "inapp", "desktop"):
                d = devices.get(dev) or {}
                if len(d.get("steps") or []) != 2:
                    err(f"{lang}: pwa.devices.{dev} needs 2 steps")
                if not d.get("label") or not d.get("note"):
                    err(f"{lang}: pwa.devices.{dev} label/note missing")
            sam = devices.get("samsung") or {}
            if not re.search(r"Samsung|삼성|Galaxy|サムスン", sam.get("label", "") + sam.get("kicker", "")):
                err(f"{lang}: Samsung Internet guide missing")
        if "$pwa_" in home:
            err(f"{lang}: leftover pwa placeholder")
        bm = re.search(r'id="pwa-banner-install"[^>]*>(.*?)</button>', home, re.S)
        if not bm:
            err(f"{lang}: banner shortcut action missing")
        elif pwa and bm.group(1).strip() != pwa.get("how", ""):
            err(f"{lang}: banner action starts as {bm.group(1).strip()!r} "
                f"(want pwa.how {pwa.get('how')!r} until a prompt arrives)")
        mm = re.search(r'id="mnav-add"[^>]*>(.*?)</button>', home, re.S)
        if mm and pwa and mm.group(1).strip() != pwa.get("add", ""):
            err(f"{lang}: mobile menu add label {mm.group(1).strip()!r}")

    # home-screen shortcut behaviour: the browser's own one-tap prompt is
    # captured and used when it exists, the device guide sheet is the fallback
    appjs = (PUBLIC / "assets" / "js" / "app.js").read_text(encoding="utf-8")
    for token in ("beforeinstallprompt", "deferredPrompt", "canPrompt", "syncShortcutLabels",
                  "prompt.prompt()", "userChoice", "ktk:shortcut", "body_prompt", "PWA.add", "PWA.how"):
        if token not in appjs:
            err(f"app.js: hybrid shortcut piece {token!r} missing")
    if "Never trigger the WebAPK install prompt" in appjs:
        err("app.js: still cancels the install prompt instead of capturing it")
    gajs = (PUBLIC / "assets" / "js" / "ga.js").read_text(encoding="utf-8")
    if "ktk:shortcut" not in gajs or "shortcut_save_click" not in gajs:
        err("ga.js: shortcut_save_click does not follow the hybrid tap")
    if "pwa-banner-install" in gajs or "pwa-install-btn" in gajs:
        err("ga.js: button-level shortcut listener left in (event would fire twice)")

    # assets/_headers marks /assets/* immutable for a year: every HTML page must
    # therefore load the stylesheet with a content hash, or returning visitors
    # keep the old CSS after a deploy.
    for f in PUBLIC.rglob("*.html"):
        raw = f.read_text(encoding="utf-8")
        if "/assets/css/style.css" in raw and "style.css?v=" not in raw:
            err(f"{f.relative_to(PUBLIC)}: stylesheet without cache-busting version")
        if "/assets/js/app.js" in raw and "app.js?v=" not in raw:
            err(f"{f.relative_to(PUBLIC)}: app.js without cache-busting version")
        if "/assets/js/ga.js" in raw and "ga.js?v=" not in raw:
            err(f"{f.relative_to(PUBLIC)}: ga.js without cache-busting version")

    # the shipped script URLs must carry the hash of the file that shipped, or
    # an edge cache keeps serving the old JS after a deploy
    import hashlib
    for name in ("app.js", "ga.js"):
        want_v = hashlib.md5((PUBLIC / "assets" / "js" / name).read_bytes()).hexdigest()[:8]
        for f in PUBLIC.rglob("*.html"):
            raw = f.read_text(encoding="utf-8")
            got = re.findall(rf"/assets/js/{re.escape(name)}\?v=([a-z0-9]+)", raw)
            if not got:
                err(f"{f.relative_to(PUBLIC)}: {name} not loaded")
            elif any(v != want_v for v in got):
                err(f"{f.relative_to(PUBLIC)}: {name} version {sorted(set(got))} != content hash {want_v}")

    # service worker + icons
    sw = (PUBLIC / "sw.js").read_text(encoding="utf-8")
    for token in ("install", "activate", "fetch", "caches.open", "/ko/", "/zh-tw/"):
        if token not in sw:
            err(f"sw.js: {token} missing")
    for icon in ("icon-192.png", "icon-512.png", "icon-180.png", "icon.svg", "og.png", "icon-maskable-512.png"):
        if not (PUBLIC / "assets" / "img" / icon).exists():
            err(f"asset missing: {icon}")

    # course thumbnails: nine courses, nine different photos, each URL versioned
    # with the hash of the file that shipped (R119)
    thumb_hash = {p.stem: hashlib.md5(p.read_bytes()).hexdigest()[:8]
                  for p in (PUBLIC / "assets" / "img").glob("course-*.webp")}
    for lang in LANGS:
        ch = (PUBLIC / lang / "courses" / "index.html").read_text(encoding="utf-8")
        cards = re.findall(r'<article class="course-card".*?</article>', ch, re.S)
        srcs = [re.search(r'src="([^"]+)"', c).group(1) for c in cards if 'src="' in c]
        if len(srcs) != len(set(srcs)):
            err(f"{lang}: course thumbnails repeat ({len(srcs) - len(set(srcs))} duplicate)")
        for src in srcs:
            m = re.fullmatch(r"/assets/img/(course-[a-z]+)\.webp\?v=([a-z0-9]+)", src)
            if not m:
                err(f"{lang}: course thumbnail not versioned: {src}")
            elif thumb_hash.get(m.group(1)) != m.group(2):
                err(f"{lang}: {m.group(1)} version {m.group(2)} != content hash {thumb_hash.get(m.group(1))}")

    # tool scripts exist for every tool page
    for s in TOOLS:
        script = PUBLIC / "assets" / "js" / f"{s}.js"
        if not script.exists():
            err(f"tool script missing: {s}.js")
        html = (PUBLIC / "en" / "tools" / s / "index.html").read_text(encoding="utf-8")
        if f'/assets/js/{s}.js' not in html:
            err(f"{s}: page does not load its script")

    for lang in LANGS:
        fh = (PUBLIC / lang / "feedback" / "index.html").read_text(encoding="utf-8")
        if 'id="feedback-form"' not in fh or 'name="fb-type"' not in fh:
            err(f"{lang}: feedback form missing")
        if 'id="fb-email"' not in fh or 'id="fb-lang"' not in fh:
            err(f"{lang}: feedback fields missing")
        if "hsangwoo84@gmail.com" not in fh and "ui.mail" not in fh:
            err(f"{lang}: feedback has no email fallback")
        ch = (PUBLIC / lang / "courses" / "index.html").read_text(encoding="utf-8")
        if 'id="course-list"' not in ch:
            err(f"{lang}: courses list missing")
        if ch.count('data-course=') < 8:
            err(f"{lang}: fewer than 8 course cards")
        if "ItemList" not in ch:
            err(f"{lang}: courses ItemList JSON-LD missing")

    # every tool page must have WebApplication + FAQPage JSON-LD; guides Article
    for lang in LANGS:
        for s in TOOLS:
            html = (PUBLIC / lang / "tools" / s / "index.html").read_text(encoding="utf-8")
            if '"WebApplication"' not in html or '"FAQPage"' not in html:
                err(f"{lang}/{s}: JSON-LD types missing")
            if "In 3 lines" in html and lang != "en":
                err(f"{lang}/{s}: English summary label")
        for s in GUIDES:
            html = (PUBLIC / lang / "guides" / s / "index.html").read_text(encoding="utf-8")
            if '"Article"' not in html:
                err(f"{lang}/{s}: Article JSON-LD missing")

    # K-POP hub: the card generator, the stage table and its outbound sources
    for lang in LANGS:
        kp = (PUBLIC / lang / "kpop" / "index.html").read_text(encoding="utf-8")
        for token in ('id="kd-group"', 'id="kd-show-date"', 'id="kd-show-time"', 'id="kd-ticket-date"',
                      'id="kd-ticket-time"', 'id="kd-tz"', 'id="kd-dday"', 'id="kd-caption"',
                      'id="kd-download"', 'id="kd-share"', 'id="kd-link"', 'id="kd-canvas"',
                      'id="page-i18n"'):
            if token not in kp:
                err(f"{lang}/kpop/: generator part {token} missing")
        if "/assets/js/kpop-card.js" not in kp:
            err(f"{lang}/kpop/: card script not loaded")
        if '"WebApplication"' not in kp or '"FAQPage"' not in kp:
            err(f"{lang}/kpop/: JSON-LD types missing")
        rows = kp.count('class="kp-date"')
        if rows < 10:
            err(f"{lang}/kpop/: only {rows} stage rows")
        if kp.count('class="kp-title"') < rows:
            err(f"{lang}/kpop/: stage rows lost their titles")
        out_links = len(re.findall(r'<td><a href="https://[^"]+" rel="noopener" target="_blank">', kp))
        if out_links < 10:
            err(f"{lang}/kpop/: only {out_links} source links in the tables")
        if not re.search(r'id="kd-caption"[^>]*readonly', kp):
            err(f"{lang}/kpop/: caption is not read-only output")
        m = re.search(r'<script type="application/json" id="page-i18n">(.*?)</script>', kp, re.S)
        if not m:
            err(f"{lang}/kpop/: page-i18n payload missing")
        else:
            try:
                payload = json.loads(m.group(1))
            except Exception as ex:  # noqa: BLE001
                err(f"{lang}/kpop/: page-i18n invalid ({ex})")
                payload = {}
            for key in ("group", "show_date", "ticket_time", "dday", "download", "until_ticket"):
                if not (payload.get("ui") or {}).get(key):
                    err(f"{lang}/kpop/: ui.{key} missing")
            if not (payload.get("sample") or {}).get("s"):
                err(f"{lang}/kpop/: sample show missing")
            if "sponsor" in json.dumps(payload.get("common") or {}):
                err(f"{lang}/kpop/: sponsor copy leaked into the payload")

    # site search bundle: Pagefind index for the seven <html lang> values
    pf_entry = PUBLIC / "pagefind" / "pagefind-entry.json"
    if not pf_entry.exists():
        err("pagefind bundle missing: public/pagefind/pagefind-entry.json (run tools/build.py)")
    else:
        pfe = json.loads(pf_entry.read_text(encoding="utf-8"))
        got_langs = set((pfe.get("languages") or {}).keys())
        want_langs = {"en", "es", "id", "ja", "ko", "zh-hans", "zh-hant"}
        if got_langs != want_langs:
            err(f"pagefind: languages {sorted(got_langs)} != {sorted(want_langs)}")
        pf_total = sum(int(v.get("page_count", 0)) for v in (pfe.get("languages") or {}).values())
        if pf_total < 500:
            err(f"pagefind: only {pf_total} pages indexed")
        for core in ("pagefind.js", "pagefind-worker.js"):
            if not (PUBLIC / "pagefind" / core).exists():
                err(f"pagefind bundle missing {core}")
    srch_js = (PUBLIC / "assets" / "js" / "search.js").read_text(encoding="utf-8")
    if "/pagefind/pagefind.js" not in srch_js or "import(" not in srch_js:
        err("search.js: Pagefind is not lazily imported")
    for f in PUBLIC.rglob("*.html"):
        raw = f.read_text(encoding="utf-8")
        if "/pagefind/" in raw:
            err(f"{f.relative_to(PUBLIC)}: HTML must not reference /pagefind/ directly (search.js imports it lazily)")

    # 2026-12-27 A-005 — GSC 노출 상위 EN 글 3개에 자사 디지털 상품 K12(Gumroad) 링크 1개씩만
    _K12_BASE = ("https://moneycodilab.gumroad.com/l/korea-pocket-card-pack-2026"
                 "?utm_source=ktripkit&amp;utm_medium=blog&amp;utm_campaign=k12_top3&amp;utm_content=")
    for slug, slot in (
        ("gimpo-airport-to-seoul-arrival-guide-2026", "gimpo-arrival"),
        ("korea-tax-refund-gimpo-vs-incheon-2026", "tax-refund-gimpo"),
        ("korea-t-money-card-where-to-buy-2026", "tmoney-buy"),
    ):
        en = PUBLIC / "en" / "blog" / slug / "index.html"
        if not en.exists():
            err(f"k12: en/blog/{slug}/ missing")
            continue
        h = en.read_text(encoding="utf-8")
        kb = h.count("class='keybox'")
        if kb != 1:
            err(f"k12: en/blog/{slug}/ keybox count {kb} (want 1)")
        if h.count("utm_campaign=k12_top3") != 1:
            err(f"k12: en/blog/{slug}/ k12_top3 links {h.count('utm_campaign=k12_top3')} (want 1)")
        if h.count("moneycodilab.gumroad.com") != 3:
            # 1 k12_top3 keybox + 2 links of the D-021 A-017 box (free sheet + K12)
            err(f"k12: en/blog/{slug}/ gumroad links {h.count('moneycodilab.gumroad.com')} (want 3)")
        link = f"<a href='{_K12_BASE}{slot}' target='_blank' rel='noopener'>Korea Pocket Card Pack 2026</a>"
        if link not in h:
            err(f"k12: en/blog/{slug}/ link·utm_content={slot} mismatch")
        if "K-TripKit's own" not in h:
            err(f"k12: en/blog/{slug}/ 'K-TripKit's own' disclosure missing")
        for other in LANGS:
            if other == "en":
                continue
            op = PUBLIC / other / "blog" / slug / "index.html"
            if op.exists() and "utm_campaign=k12_top3" in op.read_text(encoding="utf-8"):
                err(f"k12: {other}/blog/{slug}/ should not carry the EN-only k12_top3 link")

    # 2026-12-28 D-021 A-017 — free cheat sheet ($0) + K12 ($9) box on the pages
    # with the most views / impressions (7 languages). One box = 2 links, each
    # with utm_source=ktripkit&utm_medium=banner&utm_campaign=d021_a017 and
    # utm_content={lang}_{page}; the page's own language must name the PDFs English.
    try:
        from content import d021 as _d021
    except Exception as ex:  # noqa: BLE001
        err(f"d021: cannot import src/content/d021.py ({ex})")
        _d021 = None
    if _d021 is not None:
        _en_label = {"en": "English PDF", "es": "PDF en inglés", "id": "PDF bahasa Inggris",
                     "ja": "英語PDF", "zh-tw": "英文 PDF", "zh-cn": "英文 PDF", "ko": "영어 PDF"}
        _targets = []
        for _lang in LANGS:
            if _d021.has_home(_lang):
                _targets.append((_lang, "/" + _lang + "/", _d021.token(_lang, "home")))
            for _slug in _d021.TOOL_LANGS:
                if _d021.has_tool(_lang, _slug):
                    _targets.append((_lang, f"/{_lang}/tools/{_slug}/", _d021.token(_lang, "tool", _slug)))
            for _slug in _d021.GUIDE_LANGS:
                if _d021.has_guide(_lang, _slug):
                    _targets.append((_lang, f"/{_lang}/guides/{_slug}/", _d021.token(_lang, "guide", _slug)))
            for _slug in _d021.BLOG_LANGS:
                if _d021.has_blog(_lang, _slug):
                    _targets.append((_lang, f"/{_lang}/blog/{_slug}/", _d021.token(_lang, "blog", _slug)))
            for _kind in _d021.INDEX_LANGS:
                if _d021.has_index(_lang, _kind):
                    _targets.append((_lang, f"/{_lang}/{_kind}/", _d021.token(_lang, "index", _kind)))
        for _lang, _path, _tok in _targets:
            _f = PUBLIC / _path.strip("/") / "index.html"
            if not _f.exists():
                err(f"d021: {_path} missing")
                continue
            _h = _f.read_text(encoding="utf-8")
            if _h.count("utm_campaign=d021_a017") != 2:
                err(f"d021: {_path} d021_a017 links {_h.count('utm_campaign=d021_a017')} (want 2)")
            for _base, _name in (("https://moneycodilab.gumroad.com/l/korea-travel-cheat-sheet-2026",
                                  "free-cheat-sheet"),
                                 ("https://moneycodilab.gumroad.com/l/korea-pocket-card-pack-2026",
                                  "k12")):
                _href = (f"{_base}?utm_source=ktripkit&amp;utm_medium=banner&amp;utm_campaign=d021_a017"
                         f"&amp;utm_content={_tok}")
                if _href not in _h:
                    err(f"d021: {_path} missing {_name} link with utm_content={_tok}")
            if _en_label[_lang] not in _h:
                err(f"d021: {_path} missing the '{_en_label[_lang]}' label")
            if 'class="own-kit"' not in _h:
                err(f"d021: {_path} own-kit box missing")
        # pages outside the target list must not carry the box
        for _path in ("/en/tools/transit-card/", "/es/tools/taxi-card/", "/ko/blog/korea-pharmacy-open-late-night-2026/",
                      "/en/blog/myeongdong-vs-hongdae-where-to-stay-2026/", "/ja/tools/taxi-card/"):
            _f = PUBLIC / _path.strip("/") / "index.html"
            if _f.exists() and "d021_a017" in _f.read_text(encoding="utf-8"):
                err(f"d021: {_path} should not carry the d021_a017 box")
        # 4 — title / meta description of the three pages with impressions and 0 clicks
        _retitle = [
            ("/zh-tw/tools/tax-refund/",
             "韓國退稅幾%？2026 退稅表級距＋退稅計算機（實際退多少）| K-TripKit",
             "韓國退稅幾%？2026 退稅表依金額級距約 3–8%（29,999₩ 只退 1,000₩），每張收據滿 15,000₩ 才退。輸入金額，用退稅計算機算出實際退多少。"),
            ("/en/guides/google-maps-korea/",
             "Google Maps Korea 2026: Why It Fails & What to Use Instead",
             "Google Maps can't give walking or driving directions in Korea — here's why, and how to use Naver Map and Kakao T instead: English settings, taxi payment, exit numbers."),
            ("/en/blog/korea-tax-refund-gimpo-vs-incheon-2026/",
             "Gimpo Airport tax refund 2026: counter hours, 3F & limits",
             "Gimpo Airport's staffed tax refund counter is on 3F by gates 36–37, open 06:30–20:00; kiosks run 24h. Incheon T1 07:00–22:00, T2 07:00–21:30. Minimum ₩15,000. Checked 26 Dec 2026."),
        ]
        for _path, _t, _d in _retitle:
            _f = PUBLIC / _path.strip("/") / "index.html"
            if not _f.exists():
                err(f"d021 retitle: {_path} missing")
                continue
            _h = _f.read_text(encoding="utf-8")
            from html import escape as _esc
            if f"<title>{_esc(_t, quote=False)}</title>" not in _h and f"<title>{_t}</title>" not in _h:
                err(f"d021 retitle: {_path} <title> not updated")
            if f'content="{_esc(_d)}"' not in _h and f'content="{_d}"' not in _h:
                err(f"d021 retitle: {_path} meta description not updated")

    print(f"pages checked: {len(pages) + 2}")
    print(f"search pages checked: {len(LANGS)}")
    print(f"errors: {len(errors)}")
    for x in errors:
        print("  ERR", x)
    print(f"warnings: {len(warnings)}")
    for x in warnings:
        print("  WARN", x)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
