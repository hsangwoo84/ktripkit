"""Booking-partner cards: the affiliate links the site actually earns on.

Links are Travelpayouts markers for project `Ktripkit` (account 822742, site
617709). Airalo pays 12% and Klook 12% on tours and activities through
31 December 2026 (standard 2–5% after that). Commission rates are our business
terms, so they are never printed on the page; every placement carries the
affiliate disclosure line.

Rendered by `render()` from both tools/build.py (tool pages, K-POP hub) and
tools/blog.py (article footer), so the markup stays in one place.
"""
from __future__ import annotations

import html
import re

# campaign 541 = Airalo, 137 = Klook; sub_id marks the placement.
LINKS = {
    "esim": ("https://tp.media/r?campaign_id=541&marker=822742&p=8310&sub_id=esim&trs=617709"
             "&u=https%3A%2F%2Fwww.airalo.com%2Fsouth-korea-esim"),
    "arex": ("https://tp.media/r?campaign_id=137&marker=822742&p=4110&sub_id=arex&trs=617709"
             "&u=https%3A%2F%2Fwww.klook.com%2Fen-US%2Factivity%2F1163-airport-to-seoul-city-center"
             "-arex-train-incheon%2F"),
    "seoul": ("https://tp.media/r?campaign_id=137&marker=822742&p=4110&sub_id=seoul&trs=617709"
              "&u=https%3A%2F%2Fwww.klook.com%2Fen-US%2Fdestination%2Fc13-seoul%2F"),
}

# Icon per card (inline SVG path, 24×24 stroke icons drawn in the house style).
ICONS = {
    "esim": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 5.5h2"/>'
            '<path d="M9.5 12.5h5"/><path d="M9.5 16h3"/>',
    "arex": '<rect x="4" y="3" width="16" height="13" rx="3"/><path d="M4 9h16"/>'
            '<path d="M8 19l-2 3"/><path d="M16 19l2 3"/><path d="M9.5 12.5h.01"/>'
            '<path d="M14.5 12.5h.01"/>',
    "seoul": '<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6-5.4-3-5.4 3 1.2-6L3.3 9.3l6.1-.7z"/>',
}

AFF = {
    "en": {
        "head": "Booking partners",
        "note": ("[Ad] This page contains affiliate links. K-TripKit takes part in affiliate marketing and "
                 "receives a commission from the seller for bookings or purchases made through these links. "
                 "The price you pay does not change."),
        "top": "[Ad] This page has affiliate links. K-TripKit receives a commission on bookings made through them.",
        "items": {
            "esim": {"name": "Korea eSIM", "line": "Install before you fly — data the moment you land.",
                     "cta": "See eSIM plans"},
            "arex": {"name": "AREX airport train", "line": "Incheon Airport → Seoul Station in 43 minutes. Mobile ticket.",
                     "cta": "Book AREX"},
            "seoul": {"name": "Seoul tours & tickets", "line": "DMZ, palaces, hanbok and K-POP experiences with mobile vouchers.",
                      "cta": "Browse Seoul tours"},
        },
    },
    "es": {
        "head": "Socios de reserva",
        "note": ("[Anuncio] Esta página contiene enlaces de afiliados. K-TripKit participa en marketing de "
                 "afiliación y recibe una comisión del vendedor por las reservas o compras hechas a través de "
                 "estos enlaces. El precio que pagas no cambia."),
        "top": ("[Anuncio] Esta página contiene enlaces de afiliados: K-TripKit recibe una comisión por las "
                "reservas hechas a través de ellos."),
        "items": {
            "esim": {"name": "eSIM Corea", "line": "Instálala antes de volar: internet desde que aterrizas.",
                     "cta": "Ver planes eSIM"},
            "arex": {"name": "Tren AREX", "line": "Aeropuerto de Incheon → Seúl en 43 minutos. Billete móvil.",
                     "cta": "Reservar AREX"},
            "seoul": {"name": "Tours en Seúl", "line": "DMZ, palacios, hanbok y experiencias K-POP con bono móvil.",
                      "cta": "Ver tours en Seúl"},
        },
    },
    "id": {
        "head": "Mitra pemesanan",
        "note": ("[Iklan] Halaman ini berisi tautan afiliasi. K-TripKit mengikuti pemasaran afiliasi dan menerima "
                 "komisi dari penjual atas pemesanan atau pembelian melalui tautan ini. Harga yang Anda bayar "
                 "tidak berubah."),
        "top": ("[Iklan] Halaman ini berisi tautan afiliasi: K-TripKit menerima komisi dari pemesanan melalui "
                "tautan tersebut."),
        "items": {
            "esim": {"name": "eSIM Korea", "line": "Pasang sebelum terbang — internet langsung saat mendarat.",
                     "cta": "Lihat paket eSIM"},
            "arex": {"name": "Kereta AREX", "line": "Bandara Incheon → Seoul dalam 43 menit. Tiket seluler.",
                     "cta": "Pesan AREX"},
            "seoul": {"name": "Tur Seoul", "line": "DMZ, istana, hanbok, dan pengalaman K-POP dengan voucher seluler.",
                      "cta": "Lihat tur Seoul"},
        },
    },
    "ja": {
        "head": "予約パートナー",
        "note": ("［広告］このページにはアフィリエイトリンクが含まれます。K-TripKit はアフィリエイト"
                 "マーケティングに参加しており、リンク経由の予約・購入について販売者から手数料を"
                 "受け取ります。お客様の支払額は変わりません。"),
        "top": "［広告］このページには、K-TripKit が手数料を受け取るアフィリエイトリンクがあります。",
        "items": {
            "esim": {"name": "韓国 eSIM", "line": "出発前に設定、到着した瞬間から通信できます。",
                     "cta": "eSIM プランを見る"},
            "arex": {"name": "AREX 空港鉄道", "line": "仁川空港→ソウル駅を43分。モバイルチケット。",
                     "cta": "AREX を予約"},
            "seoul": {"name": "ソウルツアー・チケット", "line": "DMZ・宮殿・韓服・K-POP体験をモバイルバウチャーで。",
                      "cta": "ソウルツアーを見る"},
        },
    },
    "zh-tw": {
        "head": "預訂夥伴",
        "note": ("【廣告】本頁含有聯盟行銷連結。K-TripKit 參與聯盟行銷，透過本頁連結完成的預訂或購買，"
                 "將由銷售方向 K-TripKit 支付佣金。您的支付金額不變。"),
        "top": "【廣告】本頁含有聯盟行銷連結，K-TripKit 會從中獲得佣金。",
        "items": {
            "esim": {"name": "韓國 eSIM", "line": "出發前先安裝，落地即可上網。", "cta": "查看 eSIM 方案"},
            "arex": {"name": "AREX 機場快線", "line": "仁川機場到首爾站 43 分鐘，手機票券。", "cta": "預訂 AREX"},
            "seoul": {"name": "首爾行程與票券", "line": "DMZ、宮殿、韓服與 K-POP 體驗，電子憑證即時確認。",
                      "cta": "瀏覽首爾行程"},
        },
    },
    "zh-cn": {
        "head": "预订伙伴",
        "note": ("【广告】本页含有联盟营销链接。K-TripKit 参与联盟营销，通过本页链接完成的预订或购买，"
                 "将由销售方向 K-TripKit 支付佣金。您的支付金额不变。"),
        "top": "【广告】本页含有联盟营销链接，K-TripKit 会从中获得佣金。",
        "items": {
            "esim": {"name": "韩国 eSIM", "line": "出发前安装，落地即可上网。", "cta": "查看 eSIM 套餐"},
            "arex": {"name": "AREX 机场快线", "line": "仁川机场到首尔站 43 分钟，手机票券。", "cta": "预订 AREX"},
            "seoul": {"name": "首尔行程与门票", "line": "DMZ、宫殿、韩服与 K-POP 体验，电子凭证即时确认。",
                      "cta": "浏览首尔行程"},
        },
    },
    "ko": {
        "head": "예약 파트너",
        "note": ("[광고] 이 페이지에는 제휴 링크가 포함되어 있습니다. K-TripKit은 제휴 마케팅에 참여하며, "
                 "링크를 통한 예약·구매에 대해 그 판매처로부터 수수료를 받습니다. "
                 "예약·구매하시는 분이 내는 금액은 달라지지 않습니다."),
        "top": "[광고] 이 글에는 K-TripKit이 수수료를 받는 제휴 링크가 있습니다.",
        "items": {
            "esim": {"name": "한국 eSIM", "line": "출발 전에 설치하고 도착 즉시 데이터를 쓰세요.",
                     "cta": "eSIM 요금 보기"},
            "arex": {"name": "AREX 공항철도", "line": "인천공항→서울역 43분, 모바일 승차권.",
                     "cta": "AREX 예약"},
            "seoul": {"name": "서울 투어·티켓", "line": "DMZ·궁궐·한복·K-POP 체험을 모바일 바우처로.",
                      "cta": "서울 투어 보기"},
        },
    },
}


def e(text: str) -> str:
    return html.escape(text, quote=True)


def note(lang: str) -> str:
    """The disclosure line that sits with the links (§5-1 N)."""
    return (AFF.get(lang) or AFF["en"])["note"]


def note_top(lang: str) -> str:
    """The first-part label (§5-1 T)."""
    return (AFF.get(lang) or AFF["en"])["top"]


_LEDE = re.compile(r'<p class="lede">.*?</p>', re.S)


def top_slot(body: str, lang: str, suffix: str) -> str:
    """Put the [Ad] first-part line at the top of any page that discloses.

    The rule (FTC review guideline Ⅴ.6.다) asks for the label at the start of
    the piece, not only next to the link, so every page carrying an affiliate
    disclosure gets one line under its lede. Pages without a disclosure are
    left alone: the line is only added where `aff-note` already exists.

    The English airport-transfer page runs a CTA experiment (sub_id arex_b) in
    the same header; adding a line above the button would move what is being
    measured, so there the label goes at the end of the header instead.
    """
    if "aff-note" not in body or "aff-top" in body:
        return body
    line = f'<p class="aff-note aff-top">{e(note_top(lang))}</p>'
    if lang == "en" and suffix == "/tools/airport-transfer/":
        return body.replace("</header>", "  " + line + "\n  </header>", 1)
    m = _LEDE.search(body)
    if not m:
        return body
    return body[:m.end()] + "\n    " + line + body[m.end():]


def render(lang: str, keys, compact: bool = False) -> str:
    """The partner card strip plus its disclosure line.

    `keys` picks the cards (esim / arex / seoul) in order; one card keeps the
    block to a single row so a tool page does not grow into a wall of buttons.
    """
    a = AFF.get(lang) or AFF["en"]
    cards = []
    for key in keys:
        item = a["items"][key]
        cards.append(
            f'<a class="aff-card" href="{e(LINKS[key])}" target="_blank" rel="sponsored noopener" '
            f'data-aff="{e(key)}">'
            f'<span class="aff-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'
            f'{ICONS[key]}</svg></span>'
            f'<span class="aff-body"><b>{e(item["name"])}</b><span>{e(item["line"])}</span></span>'
            f'<span class="aff-go">{e(item["cta"])}<span aria-hidden="true"> →</span></span>'
            f'</a>')
    cls = "aff aff-compact" if compact else "aff"
    return (f'<section class="{cls}" aria-label="{e(a["head"])}">'
            f'<p class="aff-h">{e(a["head"])}</p>'
            f'<div class="aff-grid">{"".join(cards)}</div>'
            f'<p class="aff-note">{e(a["note"])}</p></section>')
