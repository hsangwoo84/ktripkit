# K-TripKit — Korea, Unlocked.

Free, source-linked tools and guides for visitors to Korea, in seven languages
(English, Spanish, Indonesian, Japanese, Traditional Chinese, Simplified Chinese, Korean).

**Live:** https://ktripkit.com (Pages preview: https://ktripkit.pages.dev)

## What is here

| Area | Path | Notes |
| --- | --- | --- |
| Home | `/{lang}/` | slim hero, 8-tile launcher, compact course/guide links |
| Tools | `/{lang}/tools/` | ten tools grouped into Money, Transit, Daily, K-pop, Food |
| Courses | `/{lang}/courses/` | 9 routes, filter by length / region / theme / text |
| Guides | `/{lang}/guides/` | six long-form guides |
| Blog | `/{lang}/blog/` | hub + articles: fares, timetables and refund tables, five core languages; es/id articles added one by one |
| K-POP | `/{lang}/kpop/` | stages on sale, NOL World ticket steps, pop-ups, D-day card generator |
| Feedback | `/{lang}/feedback/` | private 1:1 form (Pages Function) |
| Search | `/{lang}/search/` | Pagefind 1.6.0 static index, lazy-loaded, `noindex,follow`, not in the sitemap |

On phones (≤768 px) every language page carries a fixed bottom tab bar —
Home · Tools · Courses · Guides · More — where More opens a sheet with the
home-screen shortcut, feedback, about, privacy and the language switch. The
header hamburger stays for the 769–900 px band; the bar hides in print.
Home-to-page links (`/{lang}/tools/`, `/{lang}/courses/`, `/{lang}/guides/`)
are the only full lists, so the home stays under half its old scroll length.

Tools:
1. `tax-refund` — Global Tax Free 2026 brackets, instant-refund limits
2. `transit-card` — Climate Card short-term pass vs T-money
3. `airport-transfer` — ICN T1/T2 or Gimpo to five Seoul bases
4. `taxi-card` — 50 Korean address cards for drivers + 2026 meter fare estimate
5. `live-korea` — daily exchange rate, shop prices, weather and PM2.5 (`/api/live-korea`)
6. `ticketing-clock` — KST ticket drop → local time, countdown, checklist
7. `concert-venues` — five venues, routes, last trains, facilities
8. `diet-card` — Korean allergy / vegan / halal card, fullscreen + copy/share
9. `emergency` — 119/112/1330/1345 one-tap, open pharmacy & ER (Naver Map, E-gen), 12 Korean cards (2026-12-12)
10. `korean-numbers` — read Korean prices in Sino-Korean numerals, 만 units, table + card

The K-POP hub at `/{lang}/kpop/` (2026-12-14) carries the D-day & ticketing card
generator (`assets/js/kpop-card.js`), the stage calendar from each venue's own
page, the NOL World sale steps and this week's pop-ups. Rows live in
`src/data_kpop.py` with their source URL; copy lives in `src/content/kpop_hub.py`.
A stage is only listed with a link to the page it came from — `tests/verify_site.py`
fails if the table loses them.

## Build

```bash
python3 tools/make_assets.py   # icons + og.png (only when changing artwork)
python3 tools/make_blog_covers.py  # blog covers (only when adding a post)
KTRIPKIT_BUILD_DATE=2026-12-26 python3 tools/build.py  # writes public/ + public/pagefind/
python3 tests/test_tools.py    # data + Python unit tests
python3 tests/verify_site.py   # 604 pages: SEO, hreflang, links, JSON-LD, search pages
python3 tests/search_test.py   # Playwright: lazy load + real search in all 7 languages
python3 tests/browser_test.py  # Playwright: 1280/390, console 0, CLS, tools
```

Search: [Pagefind](https://pagefind.app/) (MIT) indexes the built site at
build time into `public/pagefind/` (zero server cost). Only `<main
data-pagefind-body>` is indexed, and Pagefind makes one index per `<html
lang>` (`en`, `es`, `id`, `ja`, `zh-hant`, `zh-hans`, `ko`), so `/ko/search/`
returns Korean pages only. The search page is `noindex,follow` and stays out of
the sitemap and the index; Pagefind's JS/WASM is imported by
`assets/js/search.js` only when the visitor focuses the box or opens `?q=…`.
`tools/build.py` rebuilds the index after every build (`public/` is wiped),
using the extended CLI that `bash tools/fetch_pagefind.sh` downloads once to
`.tmp/pfbin/pagefind_extended` (override with `PAGEFIND_BIN`).

`public/` is the deployable output. `functions/` holds Cloudflare Pages
Functions (root language routing, www→apex redirect, feedback API, live data API).

Blog: posts are one JSON per article in `src/data/blog/`, topic queue in
`src/data/blog-backlog.json`, rules in `docs/blog-editorial-guide.md`, renderer
in `tools/blog.py`. Feeds at `/rss.xml` and `/{lang}/rss.xml`.

Tool ↔ blog both ways: an article's `cta` list sends readers to a tool
(`inline_cta`, `landing_card`), and `blog.tool_posts_html()` puts the three newest
posts that name the tool on that tool page (2026-12-10). Adding a post with
`"cta": ["ticketing-clock"]` is what makes it appear on
`/en/tools/ticketing-clock/`; `tests/test_tools.py` fails if the link is missing,
so give a new tool at least one post with it in `cta`.

Analytics, ads and indexing identifiers live at the top of `tools/build.py`
(`GA_ID`, `ADSENSE_CLIENT`); the IndexNow key is `src/indexnow.txt`. See
`docs/deploy-notes.md` for the IDs and `tools/ping_indexnow.py` for re-pinging
Bing and Naver after a content change.

## Languages and routing

- `/en/`, `/ja/`, `/zh-tw/`, `/zh-cn/`, `/ko/` — all static.
- `/` is a language chooser for crawlers and an entry point; for people,
  `functions/_middleware.js` redirects by `request.cf.country` unless the
  `ktk_lang` cookie is set. The switcher writes that cookie.
- Every page carries `hreflang` for all seven languages plus `x-default` (en); a blog
  article only lists the languages it is actually written in.

## Privacy

No accounts. Google Analytics 4 (`G-T8WM301EVT`) and Google AdSense
(`ca-pub-2105760660800495`) load on every page — see `/privacy/`. Calculator inputs stay
in the browser; share links encode only the values needed to restore a result.
Feedback messages are private and never listed publicly.

## License / content

Editorial content is original. Facts are checked against official sources
(Seoul Metropolitan Government, VisitKorea, Korea Customs Service, AREX,
public transit timetable data, venue operators) and dated on every page.
