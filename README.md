# K-TripKit — Korea, Unlocked.

Free, source-linked tools and guides for visitors to Korea, in five languages
(English, Japanese, Traditional Chinese, Simplified Chinese, Korean).

**Live:** https://ktripkit.com (Pages preview: https://ktripkit.pages.dev)

## What is here

| Area | Path | Notes |
| --- | --- | --- |
| Home | `/{lang}/` | editorial intro, quick tiles, four categories |
| Tools | `/{lang}/tools/` | six tools grouped into Money, Transit, K-pop, Food |
| Courses | `/{lang}/courses/` | 9 routes, filter by length / region / theme / text |
| Guides | `/{lang}/guides/` | six long-form guides |
| Feedback | `/{lang}/feedback/` | private 1:1 form (Pages Function) |

Tools:
1. `tax-refund` — Global Tax Free 2026 brackets, instant-refund limits
2. `transit-card` — Climate Card short-term pass vs T-money
3. `airport-transfer` — ICN T1/T2 or Gimpo to five Seoul bases
4. `ticketing-clock` — KST ticket drop → local time, countdown, checklist
5. `concert-venues` — five venues, routes, last trains, facilities
6. `diet-card` — Korean allergy / vegan / halal card, fullscreen + copy/share

## Build

```bash
python3 tools/make_assets.py   # icons + og.png (only when changing artwork)
python3 tools/build.py         # writes public/
python3 tests/test_tools.py    # data + Python unit tests
python3 tests/verify_site.py   # 97 pages: SEO, hreflang, links, JSON-LD
python3 tests/browser_test.py  # Playwright: 1280/390, console 0, CLS, tools
```

`public/` is the deployable output. `functions/` holds Cloudflare Pages
Functions (root language routing, www→apex redirect, feedback API).

Analytics, ads and indexing identifiers live at the top of `tools/build.py`
(`GA_ID`, `ADSENSE_CLIENT`); the IndexNow key is `src/indexnow.txt`. See
`docs/deploy-notes.md` for the IDs and `tools/ping_indexnow.py` for re-pinging
Bing and Naver after a content change.

## Languages and routing

- `/en/`, `/ja/`, `/zh-tw/`, `/zh-cn/`, `/ko/` — all static.
- `/` is a language chooser for crawlers and an entry point; for people,
  `functions/_middleware.js` redirects by `request.cf.country` unless the
  `ktk_lang` cookie is set. The switcher writes that cookie.
- Every page carries `hreflang` for all five languages plus `x-default` (en).

## Privacy

No accounts. Google Analytics 4 (`G-T8WM301EVT`) and Google AdSense
(`ca-pub-2105760660800495`) load on every page — see `/privacy/`. Calculator inputs stay
in the browser; share links encode only the values needed to restore a result.
Feedback messages are private and never listed publicly.

## License / content

Editorial content is original. Facts are checked against official sources
(Seoul Metropolitan Government, VisitKorea, Korea Customs Service, AREX,
public transit timetable data, venue operators) and dated on every page.
