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
from urllib.parse import quote


def _tp(sub: str, target: str) -> str:
    """A Travelpayouts deep link to one Klook product (campaign 137, p 4110)."""
    return ("https://tp.media/r?campaign_id=137&marker=822742&p=4110"
            f"&sub_id={sub}&trs=617709&u={quote(target, safe='')}")


# campaign 541 = Airalo, 137 = Klook; sub_id marks the placement.
LINKS = {
    "esim": ("https://tp.media/r?campaign_id=541&marker=822742&p=8310&sub_id=esim&trs=617709"
             "&u=https%3A%2F%2Fwww.airalo.com%2Fsouth-korea-esim"),
    "arex": ("https://tp.media/r?campaign_id=137&marker=822742&p=4110&sub_id=arex&trs=617709"
             "&u=https%3A%2F%2Fwww.klook.com%2Fen-US%2Factivity%2F1163-airport-to-seoul-city-center"
             "-arex-train-incheon%2F"),
    "seoul": ("https://tp.media/r?campaign_id=137&marker=822742&p=4110&sub_id=seoul&trs=617709"
              "&u=https%3A%2F%2Fwww.klook.com%2Fen-US%2Fdestination%2Fc13-seoul%2F"),
    # K7:a-c — the three Klook products S6 re-verified on 18 December 2026
    # (downloads/s6-top5-verified-2026-12-18.md). One sub_id per product so each
    # is measured on its own. The target is the en-US product page that was
    # checked that day: Klook's per-locale paths (es/ja/zh-TW/zh-CN/id) could not
    # be verified from here, and a guessed path would risk a 404 for those
    # readers, while the product page itself shows the visitor's own currency.
    "dsp": _tp("k7a", "https://www.klook.com/en-US/activity/3819-discover-seoul-pass-seoul/"),
    "lotte": _tp("k7b", "https://www.klook.com/en-US/activity/251-lotte-world-seoul/"),
    "sky": _tp("k7c", "https://www.klook.com/en-US/activity/17678-lotte-world-sky-admission/"),
}

# Icon per card (inline SVG path, 24×24 stroke icons drawn in the house style).
ICONS = {
    "esim": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 5.5h2"/>'
            '<path d="M9.5 12.5h5"/><path d="M9.5 16h3"/>',
    "arex": '<rect x="4" y="3" width="16" height="13" rx="3"/><path d="M4 9h16"/>'
            '<path d="M8 19l-2 3"/><path d="M16 19l2 3"/><path d="M9.5 12.5h.01"/>'
            '<path d="M14.5 12.5h.01"/>',
    "seoul": '<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6-5.4-3-5.4 3 1.2-6L3.3 9.3l6.1-.7z"/>',
    # pass card
    "dsp": '<rect x="2.5" y="5.5" width="19" height="13" rx="2.5"/><path d="M2.5 10h19"/>'
           '<path d="M6 13.5h5"/><path d="M16.5 13.5h1.5"/>',
    # ferris wheel (theme park)
    "lotte": '<circle cx="12" cy="10" r="6"/><path d="M12 4v12"/><path d="M6 10h12"/>'
             '<path d="M8.4 19.5 9.7 16"/><path d="M15.6 19.5 14.3 16"/><path d="M7 21h10"/>',
    # observation tower
    "sky": '<path d="M9.5 20.5V9a2.5 2.5 0 0 1 5 0v11.5"/><path d="M6.5 20.5h11"/>'
           '<path d="M12 6.5V3"/><path d="M9.5 12.5h5"/>',
}

AFF = {
    "en": {
        "head": "Booking partners",
        "note": ("[Ad] This page contains affiliate links. K-TripKit takes part in affiliate marketing and "
                 "receives a commission from the seller for bookings or purchases made through these links. "
                 "The price you pay does not change."),
        "top": "[Ad] This page has affiliate links. K-TripKit receives a commission on bookings made through them.",
        "checked": ("Prices checked on 18 December 2026 on Klook (USD, before date-specific taxes). "
                    "Hours, cancellation terms and attraction availability can change."),
        "items": {
            "esim": {"name": "Korea eSIM", "line": "Install before you fly — data the moment you land.",
                     "cta": "See eSIM plans"},
            "arex": {"name": "AREX airport train", "line": "Incheon Airport → Seoul Station in 43 minutes. Mobile ticket.",
                     "cta": "Book AREX"},
            "seoul": {"name": "Seoul tours & tickets", "line": "DMZ, palaces, hanbok and K-POP experiences with mobile vouchers.",
                      "cta": "Browse Seoul tours"},
            "dsp": {"name": "Discover Seoul Pass",
                    "line": "24 h US$31.19 · 70+ attractions incl. Lotte World · T-money + 5-day eSIM · free cancellation before use.",
                    "priced": True, "warn": ("Non-Korean passports only. The N Seoul Tower observatory included in the pass "
                             "is closed 1 Jan–31 Mar 2027."),
                    "cta": "Compare pass options"},
            "lotte": {"name": "Lotte World",
                      "line": "One-day pass US$28.39 · inside, open 365 days · no cancellation or refund.",
                      "priced": True, "cta": "Check your date"},
            "sky": {"name": "Seoul Sky",
                    "line": "US$18.15 · Lotte World Tower floors 117–123 · open until 00:30 on 24, 25 and 31 Dec.",
                    "priced": True, "warn": "Non-Korean passports only — bring your passport to the gate; there is no ticket office stop.",
                    "cta": "Pick a sunset slot"},
        },
    },
    "es": {
        "head": "Socios de reserva",
        "note": ("[Anuncio] Esta página contiene enlaces de afiliados. K-TripKit participa en marketing de "
                 "afiliación y recibe una comisión del vendedor por las reservas o compras hechas a través de "
                 "estos enlaces. El precio que pagas no cambia."),
        "top": ("[Anuncio] Esta página contiene enlaces de afiliados: K-TripKit recibe una comisión por las "
                "reservas hechas a través de ellos."),
        "checked": ("Precios comprobados el 18 de diciembre de 2026 en Klook (USD, antes de impuestos por fecha). "
                    "Los horarios, las condiciones de cancelación y las atracciones disponibles pueden cambiar."),
        "items": {
            "esim": {"name": "eSIM Corea", "line": "Instálala antes de volar: internet desde que aterrizas.",
                     "cta": "Ver planes eSIM"},
            "arex": {"name": "Tren AREX", "line": "Aeropuerto de Incheon → Seúl en 43 minutos. Billete móvil.",
                     "cta": "Reservar AREX"},
            "seoul": {"name": "Tours en Seúl", "line": "DMZ, palacios, hanbok y experiencias K-POP con bono móvil.",
                      "cta": "Ver tours en Seúl"},
            "dsp": {"name": "Discover Seoul Pass",
                    "line": "24 h US$31,19 · más de 70 atracciones, incl. Lotte World · T-money + eSIM 5 días · reembolso antes de usar.",
                    "priced": True, "warn": ("Solo pasaportes no coreanos. El observatorio de N Seoul Tower incluido en el pase "
                             "cierra del 1 de enero al 31 de marzo de 2027."),
                    "cta": "Comparar opciones"},
            "lotte": {"name": "Lotte World",
                      "line": "Entrada de un día US$28,39 · todo cubierto, abre 365 días · sin cancelación ni reembolso.",
                      "priced": True, "cta": "Ver precio de tu fecha"},
            "sky": {"name": "Seoul Sky",
                    "line": "US$18,15 · pisos 117–123 · hasta las 00:30 el 24, 25 y 31 de diciembre.",
                    "priced": True, "warn": "Solo pasaportes no coreanos: lleva el pasaporte al acceso, sin pasar por taquilla.",
                    "cta": "Elegir hora del atardecer"},
        },
    },
    "id": {
        "head": "Mitra pemesanan",
        "note": ("[Iklan] Halaman ini berisi tautan afiliasi. K-TripKit mengikuti pemasaran afiliasi dan menerima "
                 "komisi dari penjual atas pemesanan atau pembelian melalui tautan ini. Harga yang Anda bayar "
                 "tidak berubah."),
        "top": ("[Iklan] Halaman ini berisi tautan afiliasi: K-TripKit menerima komisi dari pemesanan melalui "
                "tautan tersebut."),
        "checked": ("Harga dicek pada 18 Desember 2026 di Klook (USD, sebelum pajak per tanggal). "
                    "Jam buka, ketentuan pembatalan, dan atraksi yang tersedia bisa berubah."),
        "items": {
            "esim": {"name": "eSIM Korea", "line": "Pasang sebelum terbang — internet langsung saat mendarat.",
                     "cta": "Lihat paket eSIM"},
            "arex": {"name": "Kereta AREX", "line": "Bandara Incheon → Seoul dalam 43 menit. Tiket seluler.",
                     "cta": "Pesan AREX"},
            "seoul": {"name": "Tur Seoul", "line": "DMZ, istana, hanbok, dan pengalaman K-POP dengan voucher seluler.",
                      "cta": "Lihat tur Seoul"},
            "dsp": {"name": "Discover Seoul Pass",
                    "line": "24 jam US$31,19 · 70+ atraksi termasuk Lotte World · T-money + eSIM 5 hari · refund sebelum dipakai.",
                    "priced": True, "warn": ("Hanya paspor asing. Observatorium N Seoul Tower di dalam pass "
                             "tutup 1 Jan–31 Mar 2027."),
                    "cta": "Bandingkan opsi pass"},
            "lotte": {"name": "Lotte World",
                      "line": "Tiket sehari US$28,39 · di dalam ruangan, buka 365 hari · tanpa pembatalan atau refund.",
                      "priced": True, "cta": "Cek harga tanggalmu"},
            "sky": {"name": "Seoul Sky",
                    "line": "US$18,15 · lantai 117–123 Lotte World Tower · buka sampai 00:30 pada 24, 25, 31 Des.",
                    "priced": True, "warn": "Hanya paspor asing — bawa paspor ke gerbang, tidak perlu ke loket.",
                    "cta": "Pilih slot matahari terbenam"},
        },
    },
    "ja": {
        "head": "予約パートナー",
        "note": ("［広告］このページにはアフィリエイトリンクが含まれます。K-TripKit はアフィリエイト"
                 "マーケティングに参加しており、リンク経由の予約・購入について販売者から手数料を"
                 "受け取ります。お客様の支払額は変わりません。"),
        "top": "［広告］このページには、K-TripKit が手数料を受け取るアフィリエイトリンクがあります。",
        "checked": ("価格は2026年12月18日に Klook で確認（USD・日付別税を除く表示価格）。"
                    "営業時間・キャンセル条件・対象施設は変わることがあります。"),
        "items": {
            "esim": {"name": "韓国 eSIM", "line": "出発前に設定、到着した瞬間から通信できます。",
                     "cta": "eSIM プランを見る"},
            "arex": {"name": "AREX 空港鉄道", "line": "仁川空港→ソウル駅を43分。モバイルチケット。",
                     "cta": "AREX を予約"},
            "seoul": {"name": "ソウルツアー・チケット", "line": "DMZ・宮殿・韓服・K-POP体験をモバイルバウチャーで。",
                      "cta": "ソウルツアーを見る"},
            "dsp": {"name": "ディスカバー・ソウル・パス",
                    "line": "24時間 US$31.19・ロッテワールド含む70施設以上・T-money＋5日eSIM・使用前なら全額返金。",
                    "priced": True, "warn": "韓国パスポート不可。パスに含まれるNソウルタワー展望台は2027年1月1日〜3月31日休止。",
                    "cta": "パスの種類を比較"},
            "lotte": {"name": "ロッテワールド",
                      "line": "1日券 US$28.39・屋内中心で年中無休・キャンセル・返金不可。",
                      "priced": True, "cta": "日付別の料金を見る"},
            "sky": {"name": "ソウルスカイ",
                    "line": "US$18.15・ロッテワールドタワー117〜123階・24/25/31日は翌0:30まで。",
                    "priced": True, "warn": "韓国パスポート不可。チケット売場に寄らず、パスポートを持ってゲートへ。",
                    "cta": "夕景の時間帯を選ぶ"},
        },
    },
    "zh-tw": {
        "head": "預訂夥伴",
        "note": ("【廣告】本頁含有聯盟行銷連結。K-TripKit 參與聯盟行銷，透過本頁連結完成的預訂或購買，"
                 "將由銷售方向 K-TripKit 支付佣金。您的支付金額不變。"),
        "top": "【廣告】本頁含有聯盟行銷連結，K-TripKit 會從中獲得佣金。",
        "checked": ("價格於 2026 年 12 月 18 日在 Klook 確認（USD，未含依日期加收的稅費）。"
                    "營業時間、取消條件與可用設施可能變動。"),
        "items": {
            "esim": {"name": "韓國 eSIM", "line": "出發前先安裝，落地即可上網。", "cta": "查看 eSIM 方案"},
            "arex": {"name": "AREX 機場快線", "line": "仁川機場到首爾站 43 分鐘，手機票券。", "cta": "預訂 AREX"},
            "seoul": {"name": "首爾行程與票券", "line": "DMZ、宮殿、韓服與 K-POP 體驗，電子憑證即時確認。",
                      "cta": "瀏覽首爾行程"},
            "dsp": {"name": "Discover Seoul Pass",
                    "line": "24 小時 US$31.19・含樂天世界等 70 多個景點・T-money＋5 日 eSIM・未使用可全額退款。",
                    "priced": True, "warn": "僅限外國護照。票券包含的 N 首爾塔觀景台於 2027 年 1 月 1 日至 3 月 31 日暫停開放。",
                    "cta": "比較票種"},
            "lotte": {"name": "樂天世界",
                      "line": "一日票 US$28.39・室內樂園、全年無休・不可取消或退款。",
                      "priced": True, "cta": "查看日期價格"},
            "sky": {"name": "首爾天空",
                    "line": "US$18.15・樂天世界塔 117–123 樓・12/24、25、31 開到 00:30。",
                    "priced": True, "warn": "僅限外國護照，請帶護照直接到閘門，不必先去售票處。",
                    "cta": "選擇夕陽時段"},
        },
    },
    "zh-cn": {
        "head": "预订伙伴",
        "note": ("【广告】本页含有联盟营销链接。K-TripKit 参与联盟营销，通过本页链接完成的预订或购买，"
                 "将由销售方向 K-TripKit 支付佣金。您的支付金额不变。"),
        "top": "【广告】本页含有联盟营销链接，K-TripKit 会从中获得佣金。",
        "checked": ("价格于 2026 年 12 月 18 日在 Klook 确认（USD，未含按日期加收的税费）。"
                    "营业时间、取消条件与可用设施可能变动。"),
        "items": {
            "esim": {"name": "韩国 eSIM", "line": "出发前安装，落地即可上网。", "cta": "查看 eSIM 套餐"},
            "arex": {"name": "AREX 机场快线", "line": "仁川机场到首尔站 43 分钟，手机票券。", "cta": "预订 AREX"},
            "seoul": {"name": "首尔行程与门票", "line": "DMZ、宫殿、韩服与 K-POP 体验，电子凭证即时确认。",
                      "cta": "浏览首尔行程"},
            "dsp": {"name": "Discover Seoul Pass",
                    "line": "24 小时 US$31.19・含乐天世界等 70 多个景点・T-money＋5 日 eSIM・未使用可全额退款。",
                    "priced": True, "warn": "仅限外国护照。票券包含的 N 首尔塔观景台于 2027 年 1 月 1 日至 3 月 31 日暂停开放。",
                    "cta": "比较票种"},
            "lotte": {"name": "乐天世界",
                      "line": "一日票 US$28.39・室内乐园、全年无休・不可取消或退款。",
                      "priced": True, "cta": "查看日期价格"},
            "sky": {"name": "首尔天空",
                    "line": "US$18.15・乐天世界塔 117–123 层・12/24、25、31 开到 00:30。",
                    "priced": True, "warn": "仅限外国护照，请带护照直接到闸门，不必先去售票处。",
                    "cta": "选择夕阳时段"},
        },
    },
    "ko": {
        "head": "예약 파트너",
        "note": ("[광고] 이 페이지에는 제휴 링크가 포함되어 있습니다. K-TripKit은 제휴 마케팅에 참여하며, "
                 "링크를 통한 예약·구매에 대해 그 판매처로부터 수수료를 받습니다. "
                 "예약·구매하시는 분이 내는 금액은 달라지지 않습니다."),
        "top": "[광고] 이 글에는 K-TripKit이 수수료를 받는 제휴 링크가 있습니다.",
        "checked": ("가격은 2026년 12월 18일 Klook에서 확인한 USD 표시가(날짜별 세금 제외)입니다. "
                    "운영시간·취소 조건·운영 시설은 바뀔 수 있습니다."),
        "items": {
            "esim": {"name": "한국 eSIM", "line": "출발 전에 설치하고 도착 즉시 데이터를 쓰세요.",
                     "cta": "eSIM 요금 보기"},
            "arex": {"name": "AREX 공항철도", "line": "인천공항→서울역 43분, 모바일 승차권.",
                     "cta": "AREX 예약"},
            "seoul": {"name": "서울 투어·티켓", "line": "DMZ·궁궐·한복·K-POP 체험을 모바일 바우처로.",
                      "cta": "서울 투어 보기"},
            "dsp": {"name": "디스커버 서울 패스",
                    "line": "24시간 US$31.19 · 롯데월드 포함 70곳 이상 · T머니+5일 eSIM · 사용 전 무료 취소.",
                    "priced": True, "warn": "한국 여권 구매 불가. 패스에 포함된 N서울타워 전망대는 2027년 1월 1일~3월 31일 운영 중단.",
                    "cta": "패스 옵션 비교"},
            "lotte": {"name": "롯데월드 어드벤처",
                      "line": "1일권 US$28.39 · 실내 중심, 연중무휴 · 취소·환불 불가.",
                      "priced": True, "cta": "날짜별 가격 보기"},
            "sky": {"name": "서울스카이",
                    "line": "US$18.15 · 롯데월드타워 117~123층 · 24·25·31일은 00:30까지.",
                    "priced": True, "warn": "한국 여권 구매 불가. 매표소에 들르지 말고 여권을 들고 게이트로 가면 됩니다.",
                    "cta": "노을 시간대 고르기"},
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

    `keys` picks the cards (esim / arex / seoul / dsp / lotte / sky) in order;
    one or two cards keep the block to a single row so a tool page does not grow
    into a wall of buttons.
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
    checked = a.get("checked")
    # The checked-date line sits only where a price is printed on the card: the
    # AREX and eSIM cards carry no figure, and those fares were checked on a
    # different day (content/booking.py CHECKED).
    priced = any(a["items"][k].get("priced") for k in keys)
    warns = [a["items"][k].get("warn") for k in keys if a["items"][k].get("warn")]
    warn = f'<p class="tiny muted">{e(" ".join(warns))}</p>' if warns else ""
    src = f'<p class="tiny muted">{e(checked)}</p>' if (checked and priced) else ""
    return (f'<section class="{cls}" aria-label="{e(a["head"])}">'
            f'<p class="aff-h">{e(a["head"])}</p>'
            f'<div class="aff-grid">{"".join(cards)}</div>'
            f'{warn}'
            f'{src}'
            f'<p class="aff-note">{e(a["note"])}</p></section>')
