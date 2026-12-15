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
        "note": ("Disclosure: this page contains affiliate links. If you book or buy through them, "
                 "K-TripKit may earn a small commission at no extra cost to you."),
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
        "note": ("Aviso: esta página incluye enlaces de afiliados. Si reservas o compras a través de ellos, "
                 "K-TripKit puede recibir una pequeña comisión sin costo adicional para ti."),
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
        "note": ("Pengungkapan: halaman ini mengandung tautan afiliasi. Jika Anda memesan atau membeli melalui "
                 "tautan kami, K-TripKit dapat memperoleh komisi kecil tanpa biaya tambahan bagi Anda."),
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
        "note": ("開示：このページにはアフィリエイトリンクが含まれます。リンク経由で予約・購入された場合、"
                 "K-TripKit は追加費用なしで少額の手数料を受け取ることがあります。"),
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
        "note": ("揭露：本頁含有聯盟行銷連結。若您透過連結預訂或購買，K-TripKit 可能獲得小額佣金，"
                 "您不需額外付費。"),
        "items": {
            "esim": {"name": "韓國 eSIM", "line": "出發前先安裝，落地即可上網。", "cta": "查看 eSIM 方案"},
            "arex": {"name": "AREX 機場快線", "line": "仁川機場到首爾站 43 分鐘，手機票券。", "cta": "預訂 AREX"},
            "seoul": {"name": "首爾行程與票券", "line": "DMZ、宮殿、韓服與 K-POP 體驗，電子憑證即時確認。",
                      "cta": "瀏覽首爾行程"},
        },
    },
    "zh-cn": {
        "head": "预订伙伴",
        "note": ("披露：本页包含联盟营销链接。若您通过链接预订或购买，K-TripKit 可能获得小额佣金，"
                 "您无需额外付费。"),
        "items": {
            "esim": {"name": "韩国 eSIM", "line": "出发前安装，落地即可上网。", "cta": "查看 eSIM 套餐"},
            "arex": {"name": "AREX 机场快线", "line": "仁川机场到首尔站 43 分钟，手机票券。", "cta": "预订 AREX"},
            "seoul": {"name": "首尔行程与门票", "line": "DMZ、宫殿、韩服与 K-POP 体验，电子凭证即时确认。",
                      "cta": "浏览首尔行程"},
        },
    },
    "ko": {
        "head": "예약 파트너",
        "note": ("고지: 이 페이지에는 제휴 링크가 포함되어 있습니다. 링크를 통해 예약·구매하시면 추가 비용 없이 "
                 "K-TripKit이 소정의 수수료를 받을 수 있습니다."),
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
