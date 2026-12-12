# K-TripKit 블로그 운영 지침 (blog-editorial-guide.md)

> `ktripkit.com/{lang}/blog/` 의 **기획·작성·검수·발행·색인** 기준입니다.
> 매일 자동 발행하는 실행(스케줄)과 사람이 검토할 때 모두 이 문서를 따릅니다.
> 최종 갱신: 2026-12-08 (초기 4편 개설)

---

## 1. 목표

1. **검색(SEO)**: 외국인 방한객이 실제로 검색하는 롱테일 질문("인천공항 심야버스", "KSPO DOME 막차", "올리브영 즉시환급")에 **숫자 답 + 공식 출처**로 답해 5개 언어로 노출됩니다.
2. **AI 인용(GEO/AEO)**: AI 검색이 그대로 인용할 수 있게 3줄 결론·비교표·기준일·FAQ를 **JS 없이 읽히는 정적 HTML**로 제공합니다.
3. **도구 전환**: 글마다 주제와 직결되는 도구 랜딩 CTA 1개(`/tools/<slug>/`)로 보내 계산·카드·시간표를 쓰게 합니다.
4. **애드센스 수익**: 여행 카테고리는 CPC가 낮으므로 **PV·체류시간·재방문**으로 벌고, 도구 사용자가 다시 오게 만듭니다.

주간 지표: 색인 페이지 수, 검색 노출·클릭, 블로그 세션, 글별 `blog_cta_click`, `tool_view`.

---

## 2. 카테고리 (5개)

| 키 | 이름 (ko / en) | 다루는 것 | 대표 도구 |
|---|---|---|---|
| `transit` | 교통·공항 / Airport & transit | 공항 이동, 심야버스, 지하철 막차, 택시 요금 | `/tools/airport-transfer/`, `/tools/taxi-card/`, `/tools/transit-card/` |
| `money` | 결제·환급 / Money & refunds | 택스리펀드, 카드·현금, 즉시환급 한도 | `/tools/tax-refund/` |
| `kpop` | K-POP·공연 / K-pop & shows | 공연장 경로, 막차, 티켓 오픈 | `/tools/concert-venues/`, `/tools/ticketing-clock/` |
| `food` | 맛집·생활 / Food & daily life | 편의점·카페 물가, 하루 예산, 알레르기 카드 | `/tools/live-korea/`, `/tools/diet-card/` |
| `course` | 코스·동네 / Routes & areas | 반나절·하루 코스, 동네 걷기 | `/tools/live-korea/`, `/courses/` |

- 배지·허브 필터는 위 5개 이름을 그대로 씁니다(`src/content/blogcopy.py` 의 `CATEGORIES`).
- **연속 3편 같은 카테고리 금지.** 표와 데이터가 겹치면 독자·검색엔진 모두 같은 글로 봅니다.

---

## 3. `/guides/`·`/tools/` 와의 역할 분리 (키워드 중복 금지)

| 섹션 | 역할 | 제목 형태 | 예 |
|---|---|---|---|
| `/blog/` | **시점·비교·실측 숫자로 답하는 글** | 연도·수치·비교 대상 포함 | "KSPO DOME과 고척, 공연 끝나고 막차 안 놓치는 법" |
| `/guides/` | 개념·제도·원리 설명 (6편) | 개념 + 방법 | "올리브영 택스리펀드 완전 정리" |
| `/tools/` | 계산기·카드·시간표 | 도구 이름 | "공항 이동 수단 비교" |

규칙:
1. 가이드가 이미 설명한 제도를 블로그에서 다시 설명하지 않습니다. 블로그는 **그 제도에 실제 숫자를 넣은 결과**만 보여 주고 가이드로 링크합니다.
2. 같은 주제를 다시 쓸 때는 **연도·기준 데이터를 갱신**하고, 기존 글은 새 글에서 내부 링크로 잇습니다(301 없음).
3. 도구 페이지의 표를 그대로 복사하지 않습니다. 블로그 표는 **비교·판단**을 위해 다시 구성합니다(예: 도구는 5개 거점 시간, 글은 "23:50 도착 → 어디로" 시나리오).

---

## 4. 글 포맷 표준 (모든 글 필수)

파일: `src/data/blog/<slug>.json` — **언어별 `langs` 블록에 5개 언어를 모두** 넣습니다.

레이아웃 순서: 브레드크럼 → 카테고리 배지 → H1 → 작성자·작성일·수정일·읽기시간 → **16:9 대표 커버(풀폭)** → 3줄 요약 → 목차 → 본문 → FAQ → **하단 랜딩 CTA 카드** → 이어서 보기 → 출처 → 고지. 데스크톱은 좌측 sticky 목차, 모바일은 접힘 목차.

1. **H1**: 질문 또는 결론 한 줄. `title`은 90자 이내, 접미사 없이 사이트가 붙입니다.
2. **3줄 요약(`summary`)**: 첫 줄 가장 중요한 숫자, 둘째 줄 반전·주의, 셋째 줄 실행. **정확히 3줄**.
3. **대표 커버(필수)**: 글자·로고 없는 16:9 에디토리얼 일러스트.
   - **화풍 원칙 (사용자 지시 2026-12-11)**: 한국 특유의 정서와 향수를 자극하는 따뜻한 일러스트(예: 석양 아래 고궁 기와지붕·골목길, 비 오는 날 포장마차·노란 택시 불빛, 한옥 처마와 남산타워가 보이는 풍경 등)로 생성합니다.
   - 원본 `design/blog-covers/<slug>.png` → `python3 tools/make_blog_covers.py <slug>`
   - 산출 `src/assets/blog/<slug>-cover.webp`(1600×900, **80KB 미만**, 상세한 그림은 자동으로 폭을 줄여 맞춤) + `<slug>-cover-og.jpg`(1200×630, og:image)
   - `cover_alt`는 그림을 설명하는 한 문장. 허브 카드에서는 같은 파일을 lazy로 재사용합니다.
4. **본문**: H2 5~7개 + 필요하면 H3. 첫 섹션은 "결론 → 근거". 표는 `table.data`(모바일 가로 스크롤), 표마다 기준·출처·기준일 캡션(`caption`, `tbl-note`).
5. **본문 시각화(필수)**: `{{FIGURE}}` 자리에 `figure.bars` 로 막대 차트가 들어갑니다(HTML/CSS, JS 없음, 모바일에서도 글자 크기 유지).
   - `figure.bars[].label / text / value / note / tone` — 값은 실제 숫자, `value`는 막대 길이 비율.
   - `figure_caption`에 "무엇을 비교했는지"와 기준일을 씁니다.
6. **본문 중간 CTA**: `{{CTA}}` 1개 — 문맥 속 한 줄 링크(`.bl-inline`)로 도구로 보냅니다.
7. **FAQ 3~5개**: 실제 검색 질문 형태. `FAQPage` JSON-LD와 문장이 같습니다.
8. **하단 랜딩 CTA(필수)**: `cta: ["<주요 도구>", "<보조 도구>"]` — 글 주제와 직접 연결. 클릭은 `data-blog-cta` → GA4 `blog_cta_click`(`from_post`, `cta_position`, `to_page`).
9. **출처(`sources`)**: 공식 1차 자료 3~4개. **5개 언어의 URL 목록이 완전히 같아야** 빌드가 통과합니다(라벨만 번역).
10. **JSON-LD**: `BlogPosting` + `FAQPage` + `BreadcrumbList`, hreflang 5개 언어 + `x-default`, canonical, OG(`og:type=article`, 글별 cover-og).

문체: 두괄식, 숫자 먼저, 한 문단 2~4문장. 언어별로 **그 언어의 관광객이 쓰는 말**로 씁니다(직역 금지, 숫자·표·출처는 동일).

---

## 5. 데이터 원칙 — 가짜 수치 금지

- 숫자는 **`src/data.py`, `src/data_places.py`, 또는 글에 적은 운영기관 1차 자료**에서만 가져옵니다.
  - 환급표 `REFUND_TABLE`(80구간), 즉시환급 한도 `INSTANT_MAX_RECEIPT`/`INSTANT_MAX_TRIP`, 최저 `REFUND_MIN`, 세관 `CUSTOMS_CHECK_REFUND`
  - 지하철 `SUBWAY_FARE`, 버스 `BUS_FARE`, 기후동행카드 `CLIMATE_PASS`, AREX 요금·막차 `AREX_*`
  - 택시 `TAXI_CITIES`(기본요금·거리·심야 20/40/20), `AIRPORT_AREAS`(거점별 택시 범위·소요)
  - 공연장 `VENUES`(요일별 막차·경로·환승)
  - 물가 `SHOP_PRICES`
- **`tests/test_tools.py`가 글 본문의 핵심 숫자를 데이터와 대조합니다.** 데이터를 바꾸면 테스트가 깨지고, 글을 갱신해야 통과합니다. 이 장치를 우회하지 마세요.
- 공표되지 않은 값은 "공표되지 않음"이라고 씁니다. 추정은 "추정"으로 표시하고 가정을 본문에 적습니다.
- 시각표·요금은 **확인 날짜**를 글과 표 캡션에 적습니다(`checked`, `updated`).

---

## 6. 발행 파이프라인 (매일 3~4편)

```bash
cd projects/ktripkit
git pull --rebase
python3 tools/blog.py            # 현재 글 검증 + 언어별 페이지 수 확인
python3 tools/build.py           # public/ 생성
python3 tests/test_tools.py && python3 tests/verify_site.py && python3 tests/browser_test.py
git add -A && git commit -m "Blog: <제목 요약>" && git push
python3 tools/ping_indexnow.py --url /en/blog/<slug>/ --url /ko/blog/<slug>/
```

### 일일 체크리스트

1. **주제 선정**: `src/data/blog-backlog.json` 의 `priority` 순으로 3~4개. 카테고리 연속 3편 금지. 이미 있는 `slug`는 건너뜁니다.
2. **데이터 확인**: 위 §5의 모듈에서 뽑고, 필요한 운영기관 페이지를 연다(밤 버스 시간표는 인천공항 공식 페이지). 표에 기준일 표기.
3. **글 작성**: `src/data/blog/<slug>.json` — 5개 언어, `summary` 3줄, `faq` 3개 이상, `{{CTA}}`·`{{FIGURE}}` 토큰, `sources` 동일 URL.
4. **커버**: `images` CLI로 글자 없는 16:9 일러스트 → `design/blog-covers/<slug>.png` → `python3 tools/make_blog_covers.py <slug>` (80KB·원본은 커밋, 산출물은 `src/assets/blog/`).
5. **예약/발행**: `publish`를 오늘 날짜로. 미래 날짜는 빌드에서 빠집니다(`KTRIPKIT_BUILD_DATE`로 테스트 가능).
6. **검증**: `test_tools` · `verify_site` · `browser_test` 통과(CLS 0, 콘솔 에러 0, 390/1280 가로 넘침 0). 새 글 페이지는 `tests/verify_site.py`의 `BLOG_POSTS`와 `tests/browser_test.py`의 페이지 목록에 추가합니다.
7. **배포**: commit & push → Cloudflare Pages 자동 배포(빌드 명령 없음, `public/` 커밋됨).
8. **색인**: 라이브 200 확인 → `python3 tools/ping_indexnow.py --url ...`(네이버·Bing) → 구글 서치콘솔(`sc-domain:ktripkit.com`) 사이트맵 재제출 + 신규 URL 색인 요청.
9. **자동 반영 확인**: `sitemap.xml`, `llms.txt`, `llms-full.txt`, `/{lang}/rss.xml`, 허브 카드·필터 카운트.
10. **기록**: `scheduled-actions/✍️-ktripkit-블로그-매일-발행/notes.md` 에 날짜·제목·URL·카테고리·핵심 수치·색인 결과를 남기고, 백로그에서 쓴 항목을 표시합니다.

---

## 7. GA4 측정

- 모든 페이지 body 에 `data-page` 가 있고, 블로그 글은 추가로 `data-article-title`, `data-article-category`, `data-article-slug`, `data-content-group="blog"` 를 가집니다.
- `ga.js` 가 **글 페이지의 모든 이벤트에 `article_title`·`article_category` 를 자동으로 붙입니다.**
- 이벤트: `blog_view`(글 진입), `blog_filter`(허브 주제 필터), `blog_cta_click`(`from_post`, `cta_position`=mid/landing, `to_page`), `blog_faq_open`, `tool_open`, `outbound_click`.
- GA4 맞춤 측정기준(이벤트 범위) 등록 필요: `article_title`, `article_category` — **아직 미등록**. 등록 경로: 관리 → 데이터 표시 → 맞춤 정의 → 맞춤 측정기준(범위 이벤트).
- 보는 곳: 탐색 → 자유 형식, 행 `article_title`, 값 `조회수`·`blog_cta_click` → 인기 글과 도구 전환.

---

## 8. 품질·법적 기준

- 수치를 지어내지 않습니다. 출처가 없으면 쓰지 않습니다.
- 요금·시간표는 바뀝니다. 모든 글 하단에 "기준일·출처·한계" 성격의 고지를 넣습니다.
- 검색어와 무관한 홍보 문구, 내부 설명("가이드와 무엇이 다른가"), 서비스 자랑을 넣지 않습니다.
- 애드센스 정책: 허위 보장("무조건", "보장"), 과장 표현 금지. 여행·금융 조언은 참고용임을 명시.
- 다른 사람의 사진·글을 가져오지 않습니다. 커버는 생성 이미지, 표는 자체 계산.

---

## 9. 파일 지도

| 파일 | 역할 |
|---|---|
| `src/data/blog/<slug>.json` | 글 1편 = 파일 1개, 5개 언어 본문 |
| `src/data/blog-backlog.json` | 다음 주제 큐(36개), 우선순위·검색의도·도구 매핑 |
| `tools/blog.py` | 렌더러(허브·글), 차트, RSS, llms, sitemap 행, 검증 |
| `tools/make_blog_covers.py` | 대표 커버 WebP(80KB)·OG JPEG 생성 |
| `src/content/blogcopy.py` | 5개 언어 UI 문구·카테고리 이름 |
| `src/assets/css/style.css` | `.blog-*` 섹션(허브·글·차트·CTA) |
| `src/assets/js/blog.js` | 허브 필터·`?cat=` 딥링크·CTA 계측 |
| `design/blog-covers/` | 커버 원본(배포하지 않음) |
| `tests/verify_site.py` | 블로그 페이지 SEO·hreflang·OG·링크 검증 |
| `tests/browser_test.py` | 허브 필터·CTA 이벤트·레이아웃·CLS 검증 |
| `scheduled-actions/✍️-ktripkit-블로그-매일-발행/` | 매일 발행 실행·기록 |
