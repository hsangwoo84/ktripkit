# Deploy notes

## Current state (2026-12-08)

- GitHub: https://github.com/hsangwoo84/ktripkit (public, `main`)
- Cloudflare Pages project: `ktripkit`
  - Production: https://ktripkit.pages.dev
  - Preview pattern: https://<hash>.ktripkit.pages.dev
  - Git integration: `hsangwoo84/ktripkit`, branch `main`, build command empty,
    output directory `public` (the built site is committed).
- Cloudflare zone: `ktripkit.com` added, **pending nameserver change at Gabia**.

## Custom domain — one action left

The zone was created in Cloudflare with these assigned nameservers:

```
tony.ns.cloudflare.com
tricia.ns.cloudflare.com
```

At Gabia (도메인 관리 → 네임서버 변경), replace the current Gabia nameservers
(`ns.gabia.co.kr`, `ns.gabia.net`, `ns1.gabia.co.kr`) with the two above and save.
DNSSEC should be off. Propagation is usually 10 minutes to a few hours.

After the zone becomes **Active**, add the custom domain:
Cloudflare dashboard → Workers & Pages → `ktripkit` → Custom domains →
Set up a custom domain → `ktripkit.com`. Cloudflare creates the CNAME to
`ktripkit.pages.dev` automatically; no manual DNS record is needed on Pages.

Until then the site is fully live on `ktripkit.pages.dev`.

## Domain — live (2026-12-08)

- Zone `ktripkit.com` is active on Cloudflare nameservers
  `tony.ns.cloudflare.com`, `tricia.ns.cloudflare.com`.
- Pages custom domains: `ktripkit.com` (primary) and `www.ktripkit.com`.
- `www` → apex is a **301** handled in `functions/_middleware.js`
  (host starts with `www.` → same path on the apex), so `https://www.ktripkit.com/en/`
  answers `301 https://ktripkit.com/en/`. No zone redirect rule is needed.

### GA4 data filters (2026-12-10)

GA4 has no user-facing "exclude known bots" switch (known bots from the IAB list
are dropped automatically), so the noise that arrived as Boardman (AWS
us-west-2), Ashburn (us-east-1) and North Charleston (Google Cloud) is filtered
by city instead.

| Filter | Type | Operation | Condition | State |
| --- | --- | --- | --- | --- |
| `Data center bot traffic` | Custom condition traffic | Exclude | city (시/군/구) exactly matches Boardman **or** Ashburn **or** North Charleston | **Active** (2026-12-10) |
| `Internal Traffic` | Internal traffic | Exclude | `traffic_type = internal` | Test — matches nothing until internal IP ranges are defined on the stream |

Admin → Data collection and modification → Data filters. A filter applies to data
that arrives after it is activated and cannot be switched off again; past figures
keep the bots (7-day users read 181 before the filter, 130 of them from those
three cities). Add another city by creating a new filter, not by editing this one.

## Analytics and ads (2026-12-08)

| Service | Identifier | Where it is configured |
| --- | --- | --- |
| Google Analytics 4 | **`G-T8WM301EVT`** | `tools/build.py` → `GA_ID`; tag in every page `<head>` |
| GA4 property | `K-TripKit` (account 418619777, property 568240274) | analytics.google.com |
| GA4 web stream | `K-TripKit web`, stream ID `16503275493` | https://ktripkit.com |
| Google AdSense | **`ca-pub-2105760660800495`** (`pub-2105760660800495`) | `tools/build.py` → `ADSENSE_CLIENT` / `ADSENSE_PUB` |
| AdSense site | `ktripkit.com` — ownership verified, **review requested** 2026-12-08 | adsense.google.com |
| ads.txt | `google.com, pub-2105760660800495, DIRECT, f08c47fec0942fa0` | `public/ads.txt` (generated) |

GA4 property settings: time zone (GMT+09:00) Korea, currency KRW, industry
Travel, size 1–10, objectives traffic + engagement.

AdSense: the site shows ownership confirmed and **review requested**; the
Ads.txt column still read "찾을 수 없음" at 17:29 KST because the crawler ran
before `ads.txt` existed — `https://ktripkit.com/ads.txt` now answers 200
`text/plain` with the publisher line and is picked up on the next crawl.

### Custom dimensions (event scope)

Registered in GA4 Admin → Custom definitions:
`tool_name`, `from_lang`, `to_lang`, `filter_type`, `filter_value`,
`feedback_type`, `placement`, `method`.

### Events (`src/assets/js/ga.js`)

| Event | When | Parameters |
| --- | --- | --- |
| `lang` | language switcher click (outgoing page, beacon) | `from_lang`, `to_lang`, `method` |
| `lang_landing` | arriving in a new language from another one | `from_lang`, `to_lang` |
| `tool_view` | any `/tools/<slug>/` page view | `tool_name`, `tool_lang` |
| `tool_open` | click on a link to a tool | `tool_name`, `source` |
| `course_filter` | course finder filter button or search | `filter_type`, `filter_value`, `results` |
| `shortcut_save_click` | add-to-home-screen button (banner, header, menu) | `placement`, `method` (`prompt` = one-tap browser prompt, `sheet` = device guide) |
| `feedback_submit` | feedback POST stored by the Pages Function | `feedback_type`, `feedback_result` |
| `share_click` | share/copy result (`ktk:share`) | `tool_name`, `method` |
| `outbound_click` | click to another domain | `link_domain`, `source` |

`feedback.js` dispatches `ktk:feedback` after the API stores a message; the
analytics layer listens for it. No message text is ever sent to GA.

## Search engines

| Engine | State |
| --- | --- |
| Google Search Console | domain property `sc-domain:ktripkit.com`, verified with the Cloudflare DNS TXT `google-site-verification=yPUBJ4pmC7kWcICIoaNILvCd9-zeABkPf3j7CZVCux4`; `sitemap.xml` submitted (96 URLs); indexing requested for `/en/`, `/ja/`, `/zh-tw/`, `/zh-cn/`, `/ko/` |
| Bing Webmaster Tools | site `https://ktripkit.com/` imported from Search Console; `sitemap.xml` submitted 2026-12-08 |
| IndexNow | key **`ecc0b1fc12224cbaf89d3084dabe9228`**, served at `https://ktripkit.com/ecc0b1fc12224cbaf89d3084dabe9228.txt`; 96 URLs pinged 2026-12-08 → Bing `202`, Naver `200` |
| Naver Search Advisor | **not registered** — Naver sign-in stops at the image security check (`보안을 위해 추가 확인을 해주세요` → “구매한 물건은 총 몇 종류입니까?”); needs the account holder, page left open in the browser |
| Daum 검색등록 | **submitted 2026-12-08** — `K-TripKit`, `http://ktripkit.com`, category 여행, 세계정보 > 여행포털, applicant 한상우 / hsangwoo84@gmail.com; result arrives by email |

IndexNow key lives in `src/indexnow.txt`; `tools/build.py` copies it to
`public/<key>.txt`. Re-ping after a content change:

```bash
python3 tools/ping_indexnow.py --check-key
python3 tools/ping_indexnow.py                       # every URL in the sitemap
python3 tools/ping_indexnow.py --url /en/ --url /ko/ # only changed paths
```


## Blog (`/{lang}/blog/`) — live 2026-12-08

- Hub + four articles in five languages (25 URLs). Renderer `tools/blog.py`,
  posts `src/data/blog/<slug>.json`, queue `src/data/blog-backlog.json`,
  rules `docs/blog-editorial-guide.md`.
- Covers: `design/blog-covers/<slug>.png` (git-ignored originals) →
  `src/assets/blog/<slug>-cover.webp` (under 80 KB) + `-cover-og.jpg` (1200×630).
- Feeds: `/rss.xml` (English) and `/{lang}/rss.xml`; `sitemap.xml` now lists 131
  URLs; `llms.txt` / `llms-full.txt` carry the blog section.
- GA4: `article_title` / `article_category` ride on every event of a post;
  events `blog_view`, `blog_filter`, `blog_cta_click`, `blog_faq_open`.
  **Custom dimensions `article_title` and `article_category` still need
  registering** (Admin → Custom definitions, event scope).

### Indexing state (2026-12-08, after deploy)

| Channel | Result |
| --- | --- |
| IndexNow (Bing) | 13 URLs pinged → **200** |
| IndexNow (Naver) | same payload → **200** |
| Search Console sitemap | resubmitted `https://ktripkit.com/sitemap.xml`; discovered went **96 → 131** |
| Search Console indexing | requested for `/en/blog/`, `/en/blog/incheon-airport-to-seoul-late-night-2026/`, `/en/blog/olive-young-tax-refund-instant-vs-airport-2026/` → all “우선순위 크롤링 대기열에 추가” |
| Quota | the day's limit was reached on the 4th request; `/en/blog/kspo-dome-…/`, `/en/blog/korea-daily-budget-…/` and the `/ko/blog/` hub are queued for the next day's run |

`tools/ping_indexnow.py --check-key` used to answer 403 because Cloudflare's bot
rules refuse the bare urllib user agent; it now sends the same
`K-TripKit-indexnow/1.0` string as the pings.

### Indexing state (2026-12-10)

| Check | Result |
| --- | --- |
| Sitemap | `https://ktripkit.com/sitemap.xml` — last read 2026-12-10, status 성공, **171 pages** discovered |
| Index report (Page indexing) | 0 indexed / 131 not indexed, but the data is stamped **2026-12-07** and is stale |
| Live URL inspection | 3 of the 4 English posts published 2026-12-10 are already indexed; the T-money post and the JA/ZH-TW variants were "Discovered — currently not indexed" |
| Indexing requests made | `en/blog/korea-t-money-card-where-to-buy-2026/`, `zh-tw/blog/inspire-arena-incheon-concert-transfer-2026/`, `ja/blog/korea-t-money-card-where-to-buy-2026/` → all "added to the priority crawl queue" |
| Quota | Exhausted after the 3rd request on 2026-12-10 ("일일 할당량을 초과"); `zh-tw`/`zh-cn` T-money posts are next |

The "Crawled — currently not indexed" reason covered 127 URLs as of 2026-12-07,
which is normal for a three-day-old domain with almost no inbound links; it is not
a penalty. Internal links are the lever we control: every tool page now links to
the three newest posts whose `cta` names it (see below), which gives the articles
links from the pages that already get crawled and visited.

## Functions

- `functions/_middleware.js` — redirects `/` by `request.cf.country` unless the
  `ktk_lang` cookie is set. Crawlers always receive the language chooser.
  It also 301s a bare section path to its `/en/` page (see below) and 301s
  `www` to the apex.
- `functions/api/feedback.js` — private feedback intake.

### Bare paths without a language prefix (2026-12-10)

Every real page lives under `/{lang}/…`, so `/blog/`, `/tools/tax-refund/` and
similar links that lose the prefix used to answer **404**. The middleware now
answers a **301** to the same path under `/en/` (the hreflang `x-default`
language; the visitor can switch language from there).

| Request | Answer |
| --- | --- |
| `/blog/`, `/blog` | `301 https://ktripkit.com/en/blog/` |
| `/blog/<slug>/`, `/blog/<slug>` | `301 /en/blog/<slug>/` |
| `/tools/`, `/tools/<slug>/` | `301 /en/tools/<slug>/` |
| `/courses/`, `/guides/`, `/guides/<slug>/`, `/about/`, `/privacy/`, `/feedback/` | `301 /en/…` |

Rules: GET and HEAD only (POST falls through), the query string is kept, a
trailing slash is added for directory URLs but not for a path whose last
segment has a file extension, and any other path (including every `/{lang}/…`
URL and unknown paths) is passed to the asset server unchanged. Implemented in
the middleware rather than in `_redirects` because Functions already run first
on this project (`www` → apex proves it) and the middleware can normalise the
trailing slash in a single hop.

Check after a deploy:

```bash
curl -sIL https://ktripkit.com/blog/ | grep -Ei '^(HTTP|location)'   # 301 → /en/blog/ → 200
curl -sIL https://ktripkit.com/tools/tax-refund/ | grep -Ei '^(HTTP|location)'
curl -sIL https://ktripkit.com/en/blog/ | grep -Ei '^(HTTP|location)' # 200, untouched
curl -sIL https://ktripkit.com/no-such-page/ | grep -Ei '^(HTTP|location)' # 404
```

Feedback storage resolution:

1. **KV (recommended)** — create a KV namespace (e.g. `KTRIPKIT_FEEDBACK`) and
   bind it to the Pages project as `FEEDBACK_KV`
   (Settings → Bindings → KV namespace). Messages are stored as
   `feedback:<timestamp>:<uuid>` with a 180-day TTL.
2. **Webhook** — set `FEEDBACK_WEBHOOK_URL` as a production environment variable
   (Slack/Discord/Zapier incoming webhook). The function POSTs a JSON record.
3. **Neither** — the API returns `503` with `code: "not_configured"` and the
   user's email; the form turns that into a prefilled `mailto:` to
   hsangwoo84@gmail.com. Nothing is lost or silently accepted.

No public list of feedback exists anywhere in the site.

## Rebuild & redeploy

Because the build command is empty, commit the built output:

```bash
python3 tools/build.py
python3 tests/test_tools.py && python3 tests/verify_site.py && python3 tests/browser_test.py
git add -A && git commit -m "..." && git push
```

Cloudflare Pages deploys on push to `main`.

### Asset hash and the edge cache

`/assets/*` is served `immutable` for a year, so every HTML page loads
`style.css?v=<content hash>`. If the first request for a brand-new `?v=` URL
arrives while the deploy is still copying files, the edge can cache the *old*
body under that URL for a year — the page then keeps the previous CSS with no
way for a returning browser to recover. Seen on 2026-12-08 with the bottom tab
bar. Check after a deploy:

```bash
curl -s https://ktripkit.com/en/ | grep -o 'style.css?v=[a-z0-9]*'
curl -s --compressed "https://ktripkit.com/assets/css/style.css?v=<hash>" | grep -c tabbar
```

If the old body comes back, change the file (even a comment) so the hash and
URL move on; the new URL is a fresh cache key.

## Live data API — `/api/live-korea` (2026-12-08)

`functions/api/live-korea.js` merges three free, key-less upstreams and caches the
JSON for 15 minutes at the edge (`caches.default`, `s-maxage=900`):

- `https://open.er-api.com/v6/latest/KRW` — daily reference rate (no bank rate)
- `https://api.open-meteo.com/v1/forecast` — current weather for Seoul, Busan, Jeju, Incheon
- `https://air-quality-api.open-meteo.com/v1/air-quality` — PM2.5 / PM10

The page falls back to the same upstreams from the browser (CORS is open) when the
function is missing or failing, and shows an explicit error state — it never fills in
invented numbers. Response: `{ok, generated, fx:{base,rates,updated,source}, cities:[…]}`;
upstream failure returns `503 {ok:false, error:"upstream_unavailable"}`.

## Taxi card data

`src/data_places.py` holds the 50 driver presets and the four city tariffs used by
`/{lang}/tools/taxi-card/`:

- Seoul 4,800 / 1.6 km, ₩100 per 131 m (sftc.seoul.go.kr, since 2023-02-01)
- Busan 4,800 / 2 km, ₩100 per 132 m (bstaxi.co.kr, since 2023-06-01)
- Incheon 4,800 / 1.6 km, ₩100 per 135 m (incheon.go.kr, since 2023-07-01)
- Jeju 4,300 / 2 km, ₩100 per 126 m (jeju.go.kr, since 2024-07-01)

Place coordinates come from OpenStreetMap (ODbL) and are credited on the page.
Distance shown is straight-line × 1.3; tolls, call-out fees and waiting time are
excluded. Update the table and the `CHECKED` date together when a city changes rates.

## Artwork

Tool/course images are generated 3D clay objects in `src/assets/img/*.webp`
(tool-*.webp 160 px square, course-*.webp 480×270). Every `<img>` carries
`width`/`height`, `loading="lazy"` except the hero, so LCP/CLS stay at zero.
