# -*- coding: utf-8 -*-
"""D-021 / A-017 — free cheat sheet + K12($9) box on the pages that actually
get views and impressions (owner-approved 2026-12-28).

Evidence (2026-12-28):
- GA4 property 568240274, 2026-12-01~2026-12-28 pagePath x sessionSourceMedium
  (`work/d021_kt_ga4.json`).
- GSC 28d export 2026-12-20 (data 2026-12-07~2026-12-18) + 7d export 2026-12-21;
  the Search Console API returned 403 for the service account.
- CSV: downloads/drive-upload/D-021_ktripkit_28d_pages_sources_2026-12-28.csv

Both links are K-TripKit's own Gumroad products (not affiliate), so the box
carries no affiliate disclosure line. The copy says in the page's own language
that the PDFs are written in English. Every link carries
utm_source=ktripkit&utm_medium=banner&utm_campaign=d021_a017&utm_content={lang}_{page}.
"""
from __future__ import annotations

import html

FREE_URL = "https://moneycodilab.gumroad.com/l/korea-travel-cheat-sheet-2026"
K12_URL = "https://moneycodilab.gumroad.com/l/korea-pocket-card-pack-2026"
UTM = "utm_source=ktripkit&utm_medium=banner&utm_campaign=d021_a017&utm_content="

ALL = ("en", "es", "id", "ja", "zh-tw", "zh-cn", "ko")

# ---- targets ---------------------------------------------------------------
# ③ pages: home (7), tax-refund tool (7), google-maps guide (7) + zh-cn top
# pages + top viewed/impressed tools, guides and posts from the 28-day data.
HOME_LANGS = ALL

TOOL_LANGS = {
    "tax-refund": ALL,
    "airport-transfer": ("en", "zh-tw"),      # GA4 9 PV / GSC 32 imp
    "diet-card": ("en",),                      # GA4 8 PV
    "taxi-card": ("en", "ko", "zh-cn"),        # GSC 15 imp / GA4 7 / GA4 6
    "concert-venues": ("ko", "zh-cn"),         # GA4 9 PV / 5 PV
    "ticketing-clock": ("ko", "zh-cn"),        # GA4 7 PV / 5 PV
}

GUIDE_LANGS = {
    "google-maps-korea": ALL,
    "olive-young-tax-refund": ("en", "zh-tw", "ko"),   # GSC 11 / 15 / 13 imp
    "climate-card-vs-tmoney": ("en",),                 # GSC 13 imp
}

# Index pages that rank in the top viewed pages (GA4): /ko/courses/ 12 PV,
# /ko/tools/ 7 PV, /en/courses/ 5 PV, /en/tools/ 5 PV.
INDEX_LANGS = {"tools": ("en", "ko"), "courses": ("en", "ko")}

BLOG_LANGS = {
    # GSC 28d impressions with 0 clicks (data 12-07~12-18), plus the zh-cn
    # post GA4 shows (6 PV). The three top posts below already carry the
    # 2026-12-27 EN-only k12_top3 keybox (A-005); they also get this box in
    # all seven languages, and the k12_top3 link stays EN-only.
    "korea-tax-refund-gimpo-vs-incheon-2026": ALL,                      # 56 imp (EN), 9 ja, 4 zh-cn, 2 ko
    "gimpo-airport-to-seoul-arrival-guide-2026": ALL,                   # 36 EN / 26 ja / 10 ko / 1 zh-cn
    "korea-t-money-card-where-to-buy-2026": ALL,                        # 27 EN / 7 ja / 2 ko / 2 zh-tw
    "jamsil-indoor-stadium-concert-guide-2026": ("en",),                # 21 imp
    "seoul-airport-bus-6015-vs-arex-2026": ("en",),                     # 20 imp
    "korea-pharmacy-open-late-night-2026": ("en",),                     # 16 imp
    "kspo-dome-gocheok-last-train-after-concert-2026": ("en",),         # 15 imp
    "climate-card-1-3-7-day-breakeven-2026": ("en", "ja"),              # 12 / 14 imp
    "inspire-arena-incheon-concert-transfer-2026": ("en",),             # 14 imp
    "korea-vegan-restaurant-card-phrases-2026": ("en",),                # 12 imp
    "korea-tax-refund-brackets-thresholds-2026": ("en", "zh-cn"),       # 11 / 9 imp
    "incheon-airport-to-seoul-late-night-2026": ("en",),                # 11 imp
    "olive-young-tax-refund-instant-vs-airport-2026": ("zh-tw", "zh-cn"),  # 10 / 19 imp
    "seoul-subway-transfer-rules-2026": ("ko",),                        # 10 imp
    "korea-daily-budget-cafe-convenience-taxi-2026": ("zh-cn",),        # GA4 6 PV
}


def has_home(lang: str) -> bool:
    return lang in HOME_LANGS


def has_tool(lang: str, slug: str) -> bool:
    return lang in TOOL_LANGS.get(slug, ())


def has_guide(lang: str, slug: str) -> bool:
    return lang in GUIDE_LANGS.get(slug, ())


def has_blog(lang: str, slug: str) -> bool:
    return lang in BLOG_LANGS.get(slug, ())


def has_index(lang: str, kind: str) -> bool:
    return lang in INDEX_LANGS.get(kind, ())


def token(lang: str, kind: str, slug: str = "") -> str:
    """utm_content value: {lang}_{page}."""
    if kind == "home":
        return f"{lang}_home"
    if kind == "guide" and slug == "google-maps-korea":
        return f"{lang}_google-maps"
    return f"{lang}_{slug}"


# ---- copy (each page's own language) ---------------------------------------
COPY = {
    "en": {
        "label": "K-TripKit printable cards · English PDF",
        "free_tag": "Free · $0 · English PDF",
        "free_title": "Korea Travel Cheat Sheet 2026",
        "free_line": "8-page English PDF: 2026 tax refund brackets, airport-to-Seoul fares, T-money vs Climate Card, emergency numbers, K-POP ticket times.",
        "free_cta": "Download the free PDF →",
        "k12_tag": "$9 · 9 PDFs · English",
        "k12_title": "Korea Pocket Card Pack 2026",
        "k12_line": "Wallet cards in English to show at the counter: 50 taxi addresses, Seoul fares and transfer rules, last trains, allergy card.",
        "k12_cta": "See the $9 pack →",
        "note": "Both are K-TripKit's own guides, written in English. The free sheet is $0; the $9 pack is a direct download.",
    },
    "es": {
        "label": "Tarjetas imprimibles de K-TripKit · PDF en inglés",
        "free_tag": "Gratis · $0 · PDF en inglés",
        "free_title": "Korea Travel Cheat Sheet 2026",
        "free_line": "PDF en inglés de 8 páginas: tramos de devolución de impuestos 2026, tarifas del aeropuerto a Seúl, T-money vs Climate Card, teléfonos de emergencia y horarios de entradas K-POP.",
        "free_cta": "Descargar el PDF gratis →",
        "k12_tag": "$9 · 9 PDF · en inglés",
        "k12_title": "Korea Pocket Card Pack 2026",
        "k12_line": "Tarjetas en inglés para mostrar en el mostrador: 50 direcciones de taxi, tarifas y transbordos de Seúl, últimos trenes y tarjeta de alergias.",
        "k12_cta": "Ver el pack de $9 →",
        "note": "Ambos son guías propias de K-TripKit, escritas en inglés. La hoja gratis cuesta $0; el pack de $9 es una descarga directa.",
    },
    "id": {
        "label": "Kartu cetak K-TripKit · PDF bahasa Inggris",
        "free_tag": "Gratis · $0 · PDF bahasa Inggris",
        "free_title": "Korea Travel Cheat Sheet 2026",
        "free_line": "PDF bahasa Inggris 8 halaman: tarif pengembalian pajak 2026, tarif bandara ke Seoul, T-money vs Climate Card, nomor darurat, dan jadwal tiket K-POP.",
        "free_cta": "Unduh PDF gratis →",
        "k12_tag": "$9 · 9 PDF · bahasa Inggris",
        "k12_title": "Korea Pocket Card Pack 2026",
        "k12_line": "Kartu bahasa Inggris untuk ditunjukkan di loket: 50 alamat taksi, tarif dan aturan transit Seoul, kereta terakhir, kartu alergi.",
        "k12_cta": "Lihat paket $9 →",
        "note": "Keduanya panduan K-TripKit sendiri, ditulis dalam bahasa Inggris. Lembar gratis $0; paket $9 unduhan langsung.",
    },
    "ja": {
        "label": "K-TripKit 印刷用カード · 英語PDF",
        "free_tag": "無料 · $0 · 英語PDF",
        "free_title": "Korea Travel Cheat Sheet 2026",
        "free_line": "英語PDF 8ページ：2026年の免税還付表、空港→ソウルの運賃、T-moneyと気候同行カード、緊急連絡先、K-POPチケットの時刻。",
        "free_cta": "無料PDFをダウンロード →",
        "k12_tag": "$9 · PDF 9点 · 英語",
        "k12_title": "Korea Pocket Card Pack 2026",
        "k12_line": "窓口で見せる英語のカード：タクシー住所50か所、ソウルの運賃と乗り換え、終電、アレルギーカード。",
        "k12_cta": "$9パックを見る →",
        "note": "どちらもK-TripKit自身のガイドで、英語で書かれています。無料シートは$0、$9パックは即時ダウンロードです。",
    },
    "zh-tw": {
        "label": "K-TripKit 列印卡 · 英文 PDF",
        "free_tag": "免費 · $0 · 英文 PDF",
        "free_title": "Korea Travel Cheat Sheet 2026",
        "free_line": "英文 PDF 8 頁：2026 退稅級距、機場到首爾票價、T-money 與氣候同行卡、緊急電話、K-POP 售票時間。",
        "free_cta": "免費下載 PDF →",
        "k12_tag": "$9 · 9 份 PDF · 英文",
        "k12_title": "Korea Pocket Card Pack 2026",
        "k12_line": "可給櫃檯看的英文錢包卡：50 個計程車地址、首爾票價與轉乘規則、末班車、過敏卡。",
        "k12_cta": "看 $9 套組 →",
        "note": "兩份 PDF 都是 K-TripKit 自製的英文資料。免費表 $0，$9 套組為直接下載。",
    },
    "zh-cn": {
        "label": "K-TripKit 打印卡 · 英文 PDF",
        "free_tag": "免费 · $0 · 英文 PDF",
        "free_title": "Korea Travel Cheat Sheet 2026",
        "free_line": "英文 PDF 8 页：2026 退税档位、机场到首尔票价、T-money 与气候同行卡、紧急电话、K-POP 售票时间。",
        "free_cta": "免费下载 PDF →",
        "k12_tag": "$9 · 9 份 PDF · 英文",
        "k12_title": "Korea Pocket Card Pack 2026",
        "k12_line": "可给柜台看的英文钱包卡：50 个出租车地址、首尔票价与换乘规则、末班车、过敏卡。",
        "k12_cta": "查看 $9 套件 →",
        "note": "两份 PDF 均为 K-TripKit 自制的英文资料。免费表 $0，$9 套件为直接下载。",
    },
    "ko": {
        "label": "K-TripKit 인쇄용 카드 · 영어 PDF",
        "free_tag": "무료 · $0 · 영어 PDF",
        "free_title": "Korea Travel Cheat Sheet 2026",
        "free_line": "영어 PDF 8쪽: 2026 환급 구간표, 공항→서울 요금, T-money vs 기후동행카드, 긴급 연락처, K-POP 티켓 시간.",
        "free_cta": "무료 PDF 받기 →",
        "k12_tag": "$9 · PDF 9종 · 영어",
        "k12_title": "Korea Pocket Card Pack 2026",
        "k12_line": "카운터에서 보여 주는 영어 카드: 택시 주소 50곳, 서울 요금·환승 규칙, 막차, 알레르기 카드.",
        "k12_cta": "$9 팩 보기 →",
        "note": "두 PDF 모두 K-TripKit이 직접 만든 영어 자료입니다. 무료 시트는 $0, $9 팩은 바로 다운로드됩니다.",
    },
}


def e(text: str) -> str:
    return html.escape(text, quote=True)


def box(lang: str, page_token: str) -> str:
    """The free cheat sheet ($0) + K12 ($9) box, in the page's language."""
    c = COPY.get(lang) or COPY["en"]
    utm = UTM + page_token
    free_href = e(FREE_URL + "?" + utm)
    k12_href = e(K12_URL + "?" + utm)
    return (
        f'<section class="own-kit" aria-label="{e(c["label"])}">'
        f'<p class="own-kit-h">{e(c["label"])}</p>'
        '<div class="own-kit-grid">'
        f'<a class="own-kit-card" href="{free_href}" target="_blank" rel="noopener">'
        f'<span class="own-kit-tag">{e(c["free_tag"])}</span>'
        f'<b>{e(c["free_title"])}</b>'
        f'<span class="own-kit-line">{e(c["free_line"])}</span>'
        f'<em class="own-kit-go">{e(c["free_cta"])}</em></a>'
        f'<a class="own-kit-card" href="{k12_href}" target="_blank" rel="noopener">'
        f'<span class="own-kit-tag">{e(c["k12_tag"])}</span>'
        f'<b>{e(c["k12_title"])}</b>'
        f'<span class="own-kit-line">{e(c["k12_line"])}</span>'
        f'<em class="own-kit-go">{e(c["k12_cta"])}</em></a>'
        '</div>'
        f'<p class="own-kit-note">{e(c["note"])}</p>'
        '</section>'
    )
