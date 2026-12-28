#!/usr/bin/env python3
"""K-TripKit `/blog/` — inblog-style hub and articles in five languages.

Structure
    /{lang}/blog/            hub: featured banner, topic chips, 3-column grid
    /{lang}/blog/<slug>/     article: 3-line answer, TOC, 16:9 cover, data table,
                             inline SVG chart, tool landing CTA, FAQ, JSON-LD

Posts are data, not code: one JSON file per article in `src/data/blog/`. A post
carries `publish`; only posts whose date has arrived are rendered, so the daily
scheduler can queue ahead. `body_html` per language holds the sections (h2 ids),
tables and the `{{FIGURE}}` / `{{CTA}}` tokens that this module fills in.

Every number in a post comes from `src/data.py` / `src/data_places.py` (the same
values the tools use) or from the operator source the post lists. Nothing is
invented: `tests/test_tools.py` re-reads the tables in the published HTML.
"""
from __future__ import annotations

import html
import json
import re
from datetime import date
from pathlib import Path

from content.blogcopy import BLOG, CATEGORIES, CATEGORY_ORDER
from content import affiliate
from content import booking
from content import d021

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
POSTS_DIR = SRC / "data" / "blog"
HUB_SUFFIX = "/blog/"
SITE = "K-TripKit"
AUTHOR = "K-TripKit"

REQUIRED = ("short", "kicker", "h1", "lead", "title", "headline", "description",
            "summary", "keywords", "faq", "body")

# A post has to exist in the five languages the daily publisher writes. Spanish
# and Indonesian are added post by post, so a post without them still builds
# everywhere else and the /es/ and /id/ hub sends readers to the English one.
CORE_LANGS = ("en", "ja", "zh-tw", "zh-cn", "ko")


def post_langs(post: dict) -> list[str]:
    """Languages this post is actually written in, in menu order."""
    return [code for code in BLOG if code in (post.get("langs") or {})]


LABELS = {
    "summary": {"en": "In 3 lines", "es": "En 3 líneas", "id": "Dalam 3 baris",
                "ja": "3行まとめ", "zh-tw": "3 行總結", "zh-cn": "3 行总结", "ko": "3줄 요약"},
    "faq": {"en": "FAQ", "es": "Preguntas frecuentes", "id": "Pertanyaan umum",
            "ja": "よくある質問", "zh-tw": "常見問題", "zh-cn": "常见问题", "ko": "자주 묻는 질문"},
    "next": {"en": "Read next", "es": "Para seguir leyendo", "id": "Baca berikutnya",
             "ja": "次に読む", "zh-tw": "接著讀", "zh-cn": "接着读", "ko": "이어서 보기"},
    "from_tool": {"en": "The guide behind this tool", "es": "La guía detrás de esta herramienta",
                  "id": "Panduan di balik alat ini", "ja": "このツールの詳しい解説", "zh-tw": "這個工具的完整說明",
                  "zh-cn": "这个工具的完整说明", "ko": "이 도구의 자세한 설명"},
    "home": {"en": "Home", "es": "Inicio", "id": "Beranda",
             "ja": "ホーム", "zh-tw": "首頁", "zh-cn": "首页", "ko": "홈"},
    "sources": {"en": "Sources", "es": "Fuentes", "id": "Sumber",
                "ja": "出典", "zh-tw": "資料來源", "zh-cn": "资料来源", "ko": "출처"},
    "foot_updated": {
        "en": "Last updated {date}",
        "es": "Última actualización: {date}",
        "id": "Terakhir diperbarui {date}",
        "ja": "最終更新: {date}",
        "zh-tw": "最後更新：{date}",
        "zh-cn": "最后更新：{date}",
        "ko": "최종 수정 {date}",
    },
    "disclaimer": {
        "en": "Independent guide. Fares, timetables and refund schedules change — check the operator on the day.",
        "es": "Guía independiente. Las tarifas, los horarios y las tablas de devolución cambian: confirma con el operador el mismo día.",
        "id": "Panduan independen. Tarif, jadwal, dan tabel pengembalian pajak bisa berubah — periksa lagi ke operator pada hari itu.",
        "ja": "独立系のガイドです。運賃・時刻表・還付表は変わります。当日は運行会社の案内を確認してください。",
        "zh-tw": "獨立指南。票價、時刻表與退稅級距會變動，當天請以營運單位公告為準。",
        "zh-cn": "独立指南。票价、时刻表与退税级距会变动，当天请以运营单位公告为准。",
        "ko": "독립 가이드입니다. 요금·시간표·환급표는 바뀝니다. 당일에는 운영기관 안내를 확인하세요.",
    },
}


def L(key: str, lang: str) -> str:
    return LABELS[key][lang]


def e(text: str) -> str:
    return html.escape(str(text), quote=True)


def today() -> str:
    import os
    return os.environ.get("KTRIPKIT_BUILD_DATE") or "2026-12-08"


def load_posts() -> list[dict]:
    posts = []
    seen = set()
    for path in sorted(POSTS_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        slug = data.get("slug") or path.stem
        if slug != path.stem:
            raise SystemExit(f"blog: slug {slug!r} must match file name {path.name}")
        if slug in seen:
            raise SystemExit(f"blog: duplicate slug {slug}")
        seen.add(slug)
        if data.get("category") not in CATEGORIES:
            raise SystemExit(f"blog: bad category {data.get('category')!r} in {path.name}")
        if not data.get("publish"):
            raise SystemExit(f"blog: publish date missing in {path.name}")
        langs = data.get("langs") or {}
        for code, entry in langs.items():
            if code not in BLOG:
                raise SystemExit(f"blog: {path.name} has an unknown language {code!r}")
            missing = [k for k in REQUIRED if not entry.get(k)]
            if missing:
                raise SystemExit(f"blog: {path.name} [{code}] missing {missing}")
            if len(entry["summary"]) != 3:
                raise SystemExit(f"blog: {path.name} [{code}] summary must be 3 lines")
            if len(entry["faq"]) < 3:
                raise SystemExit(f"blog: {path.name} [{code}] needs 3+ FAQ items")
            if not re.search(r"<h2 id=[\"\']", entry["body"]):
                raise SystemExit(f"blog: {path.name} [{code}] has no h2 sections")
            if "{{CTA}}" not in entry["body"]:
                raise SystemExit(f"blog: {path.name} [{code}] misses the {{CTA}} token")
            if not (10 <= len(entry["title"]) <= 90):
                raise SystemExit(f"blog: {path.name} [{code}] title {len(entry['title'])} chars")
            if not (40 <= len(entry["description"]) <= 225):
                raise SystemExit(f"blog: {path.name} [{code}] description {len(entry['description'])} chars")
        for code in CORE_LANGS:
            if code not in langs:
                raise SystemExit(f"blog: {path.name} misses language {code}")
        urls = {code: [u for _, u in langs[code].get("sources") or []] for code in langs}
        if len({tuple(v) for v in urls.values()}) != 1:
            raise SystemExit(f"blog: {path.name} source URLs differ between languages")
        posts.append(data)
    posts.sort(key=lambda p: (p["publish"], p.get("order", 0)), reverse=True)
    return posts


def published(posts: list[dict] | None = None) -> list[dict]:
    day = today()
    return [p for p in (posts or load_posts()) if p["publish"] <= day]


def featured(posts: list[dict]) -> dict | None:
    for p in posts:
        if p.get("featured"):
            return p
    return posts[0] if posts else None


def path(lang: str, suffix: str = "") -> str:
    return f"/{lang}{suffix}"


def post_path(lang: str, slug: str) -> str:
    return path(lang, f"/blog/{slug}/")


def card_entry(post: dict, lang: str) -> dict:
    """The post's text in `lang`, or the English text when it is not translated
    yet — the hub still lists every article, marked EN."""
    return post["langs"].get(lang) or post["langs"]["en"]


def card_path(post: dict, lang: str) -> str:
    """Where a card goes: its own translation, or the English article."""
    return post_path(lang if lang in post["langs"] else "en", post["slug"])


def en_tag(post: dict, lang: str) -> str:
    if lang in post["langs"] or lang == "en":
        return ""
    return '<span class="blog-meta">EN</span>'


def cover_url(slug: str) -> str:
    return f"/assets/blog/{slug}-cover.webp"


def cover_og(slug: str) -> str:
    return f"/assets/blog/{slug}-cover-og.jpg"


def read_minutes(entry: dict) -> int:
    if entry.get("read_minutes"):
        return int(entry["read_minutes"])
    text = re.sub(r"<[^>]+>", " ", entry["body"])
    return max(3, round(len(text) / 520))


def fmt_date(iso: str, lang: str) -> str:
    y, m, d = (int(x) for x in iso.split("-"))
    if lang == "en":
        return f"{d} {('Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec')[m - 1]} {y}"
    if lang == "ko":
        return f"{y}년 {m}월 {d}일"
    if lang == "es":
        return f"{d} {('ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic')[m - 1]} {y}"
    if lang == "id":
        return f"{d} {('Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des')[m - 1]} {y}"
    return f"{y}年{m}月{d}日"


def _headings(body: str) -> list[tuple[int, str, str]]:
    out = []
    for m in re.finditer(r"<h([23]) id=[\"\']([^\"\']+)[\"\']>(.*?)</h\1>", body, re.S):
        out.append((int(m.group(1)), m.group(2), re.sub(r"<[^>]+>", "", m.group(3)).strip()))
    return out


def _toc(body: str, label: str, lang: str) -> tuple[str, str]:
    heads = _headings(body)
    items: list[str] = []
    open_sub = False
    for level, hid, text in heads:
        if level == 2:
            if open_sub:
                items.append("</ol></li>")
                open_sub = False
            elif items:
                items.append("</li>")
            items.append(f'<li><a href="#{hid}">{e(text)}</a>')
        else:
            if not open_sub:
                items.append('<ol class="toc-sub">')
                open_sub = True
            items.append(f'<li class="toc-sub-item"><a href="#{hid}">{e(text)}</a></li>')
    if open_sub:
        items.append("</ol></li>")
    elif items:
        items.append("</li>")
    inner = "\n".join(items)
    desktop = (f'<aside class="article-toc" aria-label="{e(label)}">'
               f'<p class="toc-h">{e(label)}</p>'
               f'<nav class="toc"><ol>{inner}</ol></nav></aside>')
    mobile = (f'<details class="toc-m"><summary>{e(label)} · {len(heads)}</summary>'
              f'<nav class="toc" aria-label="{e(label)}"><ol>{inner}</ol></nav></details>')
    return mobile, desktop


# ------------------------------------------------------------------ figures
def figure_block(entry: dict, lang: str) -> str:
    """In-body bar chart of real values, built as HTML/CSS.

    HTML bars instead of a raster or SVG chart so the labels stay legible at
    390 px and the numbers are text a crawler (and a screen reader) can read.
    """
    fig = entry.get("figure") or {}
    bars = fig.get("bars") or []
    if not bars:
        return ""
    top = max(b["value"] for b in bars) or 1
    rows = []
    for b in bars:
        pct = max(2.0, round(b["value"] / top * 100, 1))
        tone = f' is-{b["tone"]}' if b.get("tone") else ""
        note = f'<span class="bl-bar-note">{e(b["note"])}</span>' if b.get("note") else ""
        rows.append(
            f'<div class="bl-bar-row">'
            f'<div class="bl-bar-head"><span class="bl-bar-label">{e(b["label"])}</span>'
            f'<span class="bl-bar-value">{e(b["text"])}</span></div>'
            f'<div class="bl-bar-track"><span class="bl-bar-fill{tone}" style="width:{pct}%"></span></div>'
            f'{note}</div>')
    cap = entry.get("figure_caption") or ""
    cap_html = f"<figcaption>{cap}</figcaption>" if cap else ""
    return (f'<figure class="bl-fig" role="img" aria-label="{e(entry.get("figure_alt", ""))}">'
            f'<div class="bl-bars">{"".join(rows)}</div>{cap_html}</figure>')


# ------------------------------------------------------------------ pieces
def tool_href(lang: str, slug: str) -> str:
    return path(lang, f"/tools/{slug}/")


def inline_cta(lang: str, post_slug: str, cta: list[str]) -> str:
    copy = BLOG[lang]
    slug = cta[0]
    label = copy["cta_inline"].format(tool=copy["cta_tool"][slug])
    return (f'<p class="bl-inline"><a href="{tool_href(lang, slug)}" data-blog-cta data-cta-position="mid" '
            f'data-cta-to="{slug}" data-post="{post_slug}">{e(label)} <span aria-hidden="true">→</span></a></p>')


def landing_card(lang: str, post_slug: str, cta: list[str]) -> str:
    copy = BLOG[lang]
    slug = cta[0]
    label = copy["cta_tool"][slug]
    alt = ""
    if len(cta) > 1:
        altslug = cta[1]
        if altslug in copy["cta_tool"]:
            alt = (f'<a class="bl-alt" href="{tool_href(lang, altslug)}" data-blog-cta '
                   f'data-cta-position="landing" data-cta-to="{altslug}" data-post="{post_slug}">'
                   f'{e(copy["cta_tool"][altslug])}</a>')
    return (f'<aside class="blog-landing">'
            f'<p class="bl-k">{e(copy["landing_kicker"])}</p>'
            f'<p class="bl-t">{e(label)}</p>'
            f'<a class="bl-btn" href="{tool_href(lang, slug)}" data-blog-cta data-cta-position="landing" '
            f'data-cta-to="{slug}" data-post="{post_slug}">{e(copy["cta_landing"].format(tool=label))}'
            f'<span aria-hidden="true">→</span></a>'
            f'{alt}<p class="bl-note">{e(copy["landing_note"])}</p></aside>')


def badge(lang: str, category: str) -> str:
    return f'<span class="blog-badge">{e(CATEGORIES[category][lang])}</span>'


def faq_html(entry: dict) -> str:
    return "".join(
        f'<details><summary>{e(q)}</summary><div class="a"><p>{e(a)}</p></div></details>'
        for q, a in entry["faq"])


def sources_html(lang: str, entry: dict) -> str:
    rows = entry.get("sources") or []
    if not rows:
        return ""
    items = "".join(
        f'<li><a href="{e(u)}" rel="noopener" target="_blank">{e(t)}<span class="ext" aria-hidden="true">↗</span></a></li>'
        for t, u in rows)
    return (f'<section class="sources-block"><h2>{e(L("sources", lang))}</h2><ul>{items}</ul></section>')


# Cluster explainers pinned to the top of a tool page's reverse list with one
# unified anchor per language (2026-12-27 internal-link pass; Search Console
# had them at 11–20 or unlinked: Gimpo/Incheon refund counter, refund table,
# late-night airport transfer, Inspire Arena transfer).
KEY_POST_LINKS = {
    "tax-refund": {
        "korea-tax-refund-gimpo-vs-incheon-2026": {
            "en": "Gimpo airport tax refund counter",
            "es": "ventanilla de devolución de impuestos en Gimpo",
            "id": "loket pengembalian pajak bandara Gimpo",
            "ja": "金浦と仁川の税金還付",
            "zh-tw": "金浦與仁川退稅",
            "zh-cn": "金浦与仁川退税",
            "ko": "김포·인천 세금환급",
        },
        "korea-tax-refund-brackets-thresholds-2026": {
            "en": "Korea's refund table with cliffs",
            "es": "la tabla de devolución con acantilados",
            "id": "tabel pengembalian dengan tebing",
            "ja": "還付表の崖",
            "zh-tw": "韓國退稅表",
            "zh-cn": "退税表断崖",
            "ko": "환급표의 절벽",
        },
    },
    "airport-transfer": {
        "incheon-airport-to-seoul-late-night-2026": {
            "en": "Incheon Airport to Seoul after midnight",
            "es": "Aeropuerto de Incheon a Seúl de noche",
            "id": "Bandara Incheon ke Seoul lewat tengah malam",
            "ja": "仁川空港から深夜にソウルへ",
            "zh-tw": "仁川機場深夜進首爾",
            "zh-cn": "仁川机场深夜进首尔",
            "ko": "인천공항에서 심야에 서울로",
        },
    },
    "concert-venues": {
        "inspire-arena-incheon-concert-transfer-2026": {
            "en": "Inspire Arena shuttle and last bus",
            "es": "shuttle y último autobús de Inspire Arena",
            "id": "shuttle dan bus terakhir Inspire Arena",
            "ja": "インスパイア・アリーナのシャトルと最終バス",
            "zh-tw": "INSPIRE 體育館接駁與末班車",
            "zh-cn": "INSPIRE 体育馆接驳与末班车",
            "ko": "인스파이어 아레나 셔틀·막차",
        },
    },
}


def tool_posts_html(lang: str, tool_slug: str, posts: list[dict] | None = None, limit: int = 5,
                    wrapper: bool = True) -> str:
    """Reverse of the article CTA: the posts that send readers to this tool.

    Tool pages had no way into the blog, so a visitor who just got a number out
    of a calculator could not read the reasoning behind it, and the articles got
    no internal links from the pages that already receive traffic.

    `wrapper=False` returns just the list, for a page that already has a
    "Related" section and would otherwise stack two link blocks on a phone.

    Five, not three: posts go out faster than the three slots turn over, so a
    post that was still unindexed fell off its tool page before Google crawled
    it again (Search Console 2026-12-11: korea-cash-vs-card-2026,
    seoul-rainy-day-indoor-route-2026, seoul-airport-bus-6015-vs-arex-2026 sat
    at rank 5-6 and had no inbound link except the blog hub).

    KEY_POST_LINKS adds one or two pinned explainers ahead of the newest five,
    with the same anchor text the blog cluster uses.
    """
    copy = BLOG[lang]
    rows = [p for p in (posts if posts is not None else published())
            if tool_slug in (p.get("cta") or []) and lang in p["langs"]]
    if not rows:
        return ""

    def _li(p: dict, title: str) -> str:
        return (f'<li><a href="{post_path(lang, p["slug"])}" data-tool-post="{p["slug"]}">'
                f'<b>{e(title)}</b>'
                f'<span class="tool-blog-meta">{e(CATEGORIES[p["category"]][lang])}'
                f' · {read_minutes(p["langs"][lang])} {e(copy["read"])}</span></a></li>')

    pinned, seen = [], set()
    for slug, names in KEY_POST_LINKS.get(tool_slug, {}).items():
        for p in rows:
            if p["slug"] == slug and lang in names:
                pinned.append(_li(p, names[lang]))
                seen.add(slug)
                break
    rest = [_li(p, p["langs"][lang]["short"]) for p in rows if p["slug"] not in seen][:limit]
    items = "".join(pinned) + "".join(rest)
    ul = f'<ul class="tool-blog-list">{items}</ul>'
    if not wrapper:
        return ul
    return (f'<section class="related tool-blog"><h2>{e(L("from_tool", lang))}</h2>'
            f'{ul}</section>')


def related_html(lang: str, slug: str, category: str, posts: list[dict]) -> str:
    copy = BLOG[lang]
    others = [p for p in posts if p["slug"] != slug and lang in p["langs"]]
    others.sort(key=lambda p: (p["category"] != category, p["publish"]), reverse=True)
    cards = []
    for p in others[:3]:
        t = p["langs"][lang]
        cards.append(
            f'<a class="blog-card" href="{post_path(lang, p["slug"])}" data-cat="{p["category"]}">'
            f'<span class="blog-card-thumb"><img src="{cover_url(p["slug"])}" alt="" aria-hidden="true" '
            f'width="1600" height="900" loading="lazy" decoding="async"></span>'
            f'<span class="blog-card-body"><span class="blog-card-top">{badge(lang, p["category"])}'
            f'<span class="blog-meta">{read_minutes(p["langs"][lang])} {e(copy["read"])}</span></span>'
            f'<b>{e(t["short"])}</b>'
            f'<span class="blog-answer">{e(t["summary"][0])}</span></span></a>')
    if not cards:
        return ""
    return (f'<section class="related"><h2>{e(L("next", lang))}</h2>'
            f'<div class="blog-grid blog-grid-3">{"".join(cards)}</div></section>')


# ------------------------------------------------------------------ pages
def hub_render(lang: str, posts: list[dict] | None = None) -> dict:
    copy = BLOG[lang]
    posts = posts if posts is not None else published()
    n = len(posts)
    counts = {c: 0 for c in CATEGORY_ORDER}
    for p in posts:
        counts[p["category"]] = counts.get(p["category"], 0) + 1

    chips = [f'<button type="button" class="blog-cat is-on" data-blog-filter="all" aria-pressed="true" '
             f'data-label-all="{e(copy["all"])}">{e(copy["all"])} <span class="cnt">{n}</span></button>']
    for key in CATEGORY_ORDER:
        if counts.get(key):
            chips.append(f'<button type="button" class="blog-cat" data-blog-filter="{key}" aria-pressed="false">'
                         f'{e(CATEGORIES[key][lang])} <span class="cnt">{counts[key]}</span></button>')

    feat = featured(posts)
    feat_html = ""
    if feat:
        t = card_entry(feat, lang)
        feat_html = (
            f'<section class="blog-featured" aria-labelledby="blogFeatTitle">'
            f'<a class="bf-card" href="{card_path(feat, lang)}" data-cat="{feat["category"]}">'
            f'<span class="bf-thumb"><img src="{cover_url(feat["slug"])}" alt="{e(t.get("cover_alt", ""))}" '
            f'width="1600" height="900" fetchpriority="high" decoding="async"></span>'
            f'<span class="bf-body"><span class="bf-top">{badge(lang, feat["category"])}'
            f'<span class="bf-lab">{e(copy["featured"])}</span>{en_tag(feat, lang)}</span>'
            f'<b class="bf-title" id="blogFeatTitle">{e(t["h1"])}</b>'
            f'<span class="bf-sum">{e(t["summary"][0])}</span>'
            f'<span class="bf-meta">{fmt_date(feat["publish"], lang)}<span class="bf-sep" aria-hidden="true">·</span>'
            f'{read_minutes(t)} {e(copy["read"])}</span></span></a></section>')

    cards = []
    for p in posts:
        if feat and p["slug"] == feat["slug"]:
            continue
        t = card_entry(p, lang)
        cards.append(
            f'<a class="blog-card" href="{card_path(p, lang)}" data-cat="{p["category"]}">'
            f'<span class="blog-card-thumb"><img src="{cover_url(p["slug"])}" alt="" aria-hidden="true" '
            f'width="1600" height="900" loading="lazy" decoding="async"></span>'
            f'<span class="blog-card-body"><span class="blog-card-top">{badge(lang, p["category"])}'
            f'{en_tag(p, lang)}'
            f'<span class="blog-meta">{read_minutes(t)} {e(copy["read"])}</span></span>'
            f'<b>{e(t["h1"])}</b>'
            f'<span class="blog-answer">{e(t["summary"][0])}</span>'
            f'<span class="blog-card-foot"><span class="blog-meta">{fmt_date(p["publish"], lang)}</span></span>'
            f'</span></a>')

    body = f"""
<div class="wrap page blog-hub">
  <header class="blog-head">
    <p class="kicker">{e(copy["kicker"])}</p>
    <h1>{e(copy["hub_h1"])}</h1>
    <p class="lede">{e(copy["hub_lede"])}</p>
  </header>
{feat_html}
  <div class="blog-cats" role="group" aria-label="{e(copy["filter_label"])}">
    {"".join(chips)}
  </div>
  <div class="blog-grid blog-grid-3" id="blogList">
    {"".join(cards)}
  </div>
  <p class="blog-empty" id="blogEmpty" hidden>{e(copy["empty"])}</p>
  <p class="blog-note">{e(copy["hub_note"])}</p>
</div>
<script src="/assets/js/blog.js?{_v()}" defer></script>
"""
    jsonld = [
        {"@context": "https://schema.org", "@type": "Blog", "name": f"{SITE} Blog",
         "url": "{{BASE}}" + path(lang, HUB_SUFFIX), "inLanguage": _html_lang(lang),
         "description": copy["hub_desc"], "isAccessibleForFree": True,
         "publisher": {"@type": "Organization", "name": SITE, "url": "{{BASE}}/",
                       "logo": {"@type": "ImageObject", "url": "{{BASE}}/assets/img/icon-512.png"}},
         "blogPost": [{"@type": "BlogPosting", "headline": card_entry(p, lang)["headline"],
                       "url": "{{BASE}}" + card_path(p, lang),
                       "datePublished": p["publish"] + "T09:00:00+09:00"} for p in posts]},
        {"@context": "https://schema.org", "@type": "ItemList",
         "name": f"{SITE} blog — {n} articles", "numberOfItems": n,
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": card_entry(p, lang)["h1"],
                              "url": "{{BASE}}" + card_path(p, lang)} for i, p in enumerate(posts)]},
    ]
    return {"suffix": HUB_SUFFIX, "page": "blog", "title": copy["hub_title"], "desc": copy["hub_desc"],
            "body": body, "jsonld": jsonld, "og_type": "website", "og_image": None,
            "breadcrumb": [("home", path(lang, "/")), ("blog", path(lang, HUB_SUFFIX))],
            "article": None}


def article_render(lang: str, post: dict, posts: list[dict]) -> dict:
    copy = BLOG[lang]
    t = post["langs"][lang]
    slug = post["slug"]
    cta = post.get("cta") or ["airport-transfer"]
    kit = d021.box(lang, d021.token(lang, "blog", slug)) if d021.has_blog(lang, slug) else ""
    body_html = t["body"].replace("{{FIGURE}}", figure_block(t, lang)).replace(
        "{{CTA}}", inline_cta(lang, slug, cta))
    # Where-to-stay posts close with the live-rate table: the decision is made in
    # that article, so the bookable link belongs at its end, before the FAQ.
    if slug == "myeongdong-vs-hongdae-where-to-stay-2026":
        body_html += booking.stay(lang)
    # R85: the shows slot right under the 3-line answer on the ticket-drop post.
    # Folded into toc_m so every other article keeps byte-for-byte what it had.
    early_shows = booking.shows_early(lang) if slug == "korea-kpop-ticket-drop-kst-2026" else ""
    toc_m, toc_d = _toc(t["body"], copy["toc"], lang)
    toc_m = early_shows + toc_m
    mins = read_minutes(t)
    cat = CATEGORIES[post["category"]][lang]
    body = f"""
<div class="wrap page blog-post">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{path(lang)}">{e(_home_label(lang))}</a>
    <span aria-hidden="true">/</span><a href="{path(lang, HUB_SUFFIX)}">{e(copy["nav"])}</a>
    <span aria-hidden="true">/</span><span aria-current="page">{e(t["short"])}</span></nav>
  <article>
    <header class="blog-head blog-head-post">
      <a class="blog-badge blog-badge-link" href="{path(lang, HUB_SUFFIX)}?cat={post["category"]}#blogList">{e(cat)}</a>
      <h1>{e(t["h1"])}</h1>
      <p class="ameta">
        <span class="ameta-who"><a href="{path(lang, '/about/')}">{e(copy["author"])}</a></span>
        <span class="sep" aria-hidden="true">·</span>
        <span>{e(copy["published"])} <b>{e(fmt_date(post["publish"], lang))}</b></span>
        <span class="sep" aria-hidden="true">·</span>
        <span>{e(copy["updated"])} <b>{e(fmt_date(post.get("updated") or post["publish"], lang))}</b></span>
        <span class="sep" aria-hidden="true">·</span>
        <span>{mins} {e(copy["read"])}</span>
      </p>
      <p class="lede">{e(t["lead"])}</p>
    </header>
    <figure class="blog-hero"><img src="{cover_url(slug)}" alt="{e(t.get("cover_alt", ""))}"
      width="1600" height="900" fetchpriority="high" decoding="async"></figure>
    <aside class="tldr" aria-label="{e(L("summary", lang))}">
      <p class="tldr-h">{e(L("summary", lang))}</p>
      <ol>{"".join(f"<li>{e(x)}</li>" for x in t["summary"])}</ol>
    </aside>
    {toc_m}
    <div class="article-wrap">
      {toc_d}
      <div class="article-main prose">
        {body_html}
        <section class="faq-block" id="faq"><h2>{e(L("faq", lang))}</h2>
        {faq_html(t)}</section>
      </div>
    </div>
    {landing_card(lang, slug, cta)}
    {affiliate_cta(lang, post["category"], post.get("aff"))}
    {kit}
    {related_html(lang, slug, post["category"], posts)}
    {sources_html(lang, t)}
    <p class="disclaimer">{e(L("disclaimer", lang))}</p>
  </article>
</div>
<script src="/assets/js/blog.js?{_v()}" defer></script>
"""
    head = t["headline"]
    jsonld = [
        {"@context": "https://schema.org", "@type": "BlogPosting",
         "headline": head, "description": t["description"],
         "url": "{{BASE}}" + post_path(lang, slug),
         "mainEntityOfPage": {"@type": "WebPage", "@id": "{{BASE}}" + post_path(lang, slug)},
         "datePublished": post["publish"] + "T09:00:00+09:00",
         "dateModified": (post.get("updated") or post["publish"]) + "T09:00:00+09:00",
         "image": [{"@type": "ImageObject", "url": "{{BASE}}" + cover_og(slug), "width": 1200, "height": 630}],
         "inLanguage": _html_lang(lang), "isAccessibleForFree": True,
         "articleSection": cat, "keywords": t["keywords"],
         "author": {"@type": "Organization", "name": copy["author"], "url": "{{BASE}}" + path(lang, "/about/")},
         "publisher": {"@type": "Organization", "name": SITE, "url": "{{BASE}}/",
                       "logo": {"@type": "ImageObject", "url": "{{BASE}}/assets/img/icon-512.png"}},
         "isPartOf": {"@type": "Blog", "name": f"{SITE} Blog", "url": "{{BASE}}" + path(lang, HUB_SUFFIX)}},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": _home_label(lang), "item": "{{BASE}}" + path(lang)},
             {"@type": "ListItem", "position": 2, "name": copy["nav"], "item": "{{BASE}}" + path(lang, HUB_SUFFIX)},
             {"@type": "ListItem", "position": 3, "name": t["short"], "item": "{{BASE}}" + post_path(lang, slug)}]},
    ]
    return {"suffix": f"/blog/{slug}/", "page": "blog", "title": t["title"], "desc": t["description"],
            "body": body, "jsonld": jsonld, "og_type": "article", "og_image": cover_og(slug),
            "langs": post_langs(post),
            "breadcrumb": [("home", path(lang, "/")), ("blog", path(lang, HUB_SUFFIX))],
            "updated_label": L("foot_updated", lang).format(date=fmt_date(post.get("updated") or post["publish"], lang)),
            "article": {"title": t["h1"], "category": cat, "slug": slug}}


def affiliate_cta(lang: str, category: str, aff=None) -> str:
    """Booking-partner cards at the foot of an article, picked by topic.

    A concert-night post should not push an airport train before a Seoul tour
    card, and a transit post should not lead with tours. A post whose subject
    is one bookable product says so in its own JSON (`"aff": ["dsp"]`); that
    wins over the category default, because the article was written about the
    booking, not about the category.
    """
    if aff:
        keys = tuple(aff)
    else:
        keys = {
            "transit": ("arex", "esim"),
            "kpop": ("seoul", "esim"),
            "course": ("seoul", "esim"),
            "food": ("seoul", "esim"),
            "money": ("esim",),
        }.get(category, ("esim", "arex"))
    return affiliate.render(lang, keys, compact=True)


def _home_label(lang: str) -> str:
    return L("home", lang)


def _html_lang(lang: str) -> str:
    return {"en": "en", "es": "es", "id": "id", "ja": "ja", "zh-tw": "zh-Hant", "zh-cn": "zh-Hans", "ko": "ko"}[lang]


def _v() -> str:
    import hashlib
    p = SRC / "assets" / "js" / "blog.js"
    return hashlib.md5(p.read_bytes()).hexdigest()[:8] if p.exists() else "0"


def render_all(lang: str) -> list[dict]:
    posts = published()
    out = [hub_render(lang, posts)]
    for p in posts:
        if lang not in post_langs(p):
            continue
        out.append(article_render(lang, p, posts))
    return out


# ------------------------------------------------------------------ feeds
def sitemap_rows(lang: str, base: str) -> list[tuple[str, str, str, str]]:
    """(suffix, lastmod, changefreq, priority) for the hub and every post."""
    rows = [(HUB_SUFFIX, today(), "daily" if today() else "weekly", "0.9")]
    for p in published():
        if lang in post_langs(p):
            rows.append((f"/blog/{p['slug']}/", p.get("updated") or p["publish"], "monthly", "0.8"))
    return rows


def rss_xml(lang: str, base: str, self_path: str | None = None) -> str:
    """RSS 2.0 feed for one language.

    pubDate is RFC 822 with the KST offset (e.g. `Wed, 23 Dec 2026 09:00:00 +0900`),
    items are newest-published first, and each description carries the article's
    own summary (falling back to the 3-line answer if a description is ever empty
    or a bare fragment). The English feed is also served at /rss.xml.
    """
    from datetime import datetime, timedelta, timezone
    from email.utils import format_datetime
    from xml.sax.saxutils import escape as xe

    kst = timezone(timedelta(hours=9))
    copy = BLOG[lang]
    posts = sorted((p for p in published() if lang in post_langs(p)),
                   key=lambda p: (p["publish"], p.get("order", 0), p["slug"]), reverse=True)

    def _when(day: str) -> datetime:
        y, m, d = (int(x) for x in day.split("-"))
        return datetime(y, m, d, 9, 0, tzinfo=kst)

    items = []
    for p in posts:
        t = p["langs"][lang]
        link = f"{base}{post_path(lang, p['slug'])}"
        desc = (t.get("description") or "").strip()
        if len(desc) < 60:
            desc = " ".join(x.strip() for x in (t.get("summary") or []) if x.strip()) or t.get("lead", "")
        items.append(
            "<item>"
            f"<title>{xe(t['h1'])}</title>"
            f"<link>{link}</link>"
            f'<guid isPermaLink="true">{link}</guid>'
            f"<pubDate>{format_datetime(_when(p['publish']))}</pubDate>"
            f"<category>{xe(CATEGORIES[p['category']][lang])}</category>"
            f"<description>{xe(desc)}</description>"
            "</item>")
    last_build = format_datetime(_when(posts[0]["publish"])) if posts else format_datetime(datetime.now(kst))
    feed_url = f"{base}{self_path or f'/{lang}/rss.xml'}"
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
            f"<title>{xe(SITE)} — {xe(copy['nav'])}</title><link>{base}{path(lang, HUB_SUFFIX)}</link>"
            f"<description>{xe(copy['hub_desc'])}</description><language>{_html_lang(lang)}</language>"
            f"<lastBuildDate>{last_build}</lastBuildDate>"
            f'<atom:link href="{feed_url}" rel="self" type="application/rss+xml"/>'
            + "".join(items) + "</channel></rss>\n")


def llms_lines(base: str) -> list[str]:
    posts = published()
    lines = ["", "## Blog"]
    for p in posts:
        t = p["langs"]["en"]
        lines.append(f"- [{t['h1']}]({base}{post_path('en', p['slug'])}): {t['description']}")
    return lines


def llms_full_sections(base: str) -> list[str]:
    out = []
    for p in published():
        t = p["langs"]["en"]
        out += [f"## Blog: {t['h1']}", t["description"], "",
                "Answer:", *[f"- {x}" for x in t["summary"]], "",
                "FAQ:", *[f"Q: {q}\nA: {a}" for q, a in t["faq"]], ""]
    return out


if __name__ == "__main__":
    for lang in BLOG:
        for page in render_all(lang):
            print(f"{lang} {page['suffix']:<60} title {len(page['title'])} · desc {len(page['desc'])}")
