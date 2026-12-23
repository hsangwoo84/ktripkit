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
    # K8:a-b — the two Klook products from S6's 18 December 2026 routine
    # (downloads/s6-affiliate-2026-12-18.md, track A): 74595 Klook Pass Seoul
    # and 74147 Gyeongju one-day tour from Busan. Same en-US pages the routine
    # opened that day; one sub_id per product so each is measured on its own.
    "kps": _tp("k8a", "https://www.klook.com/en-US/activity/74595-seoul-pass/"),
    "gyeongju": _tp("k8b", "https://www.klook.com/en-US/activity/74147-gyeongju-oneday-tour-gyeongju/"),
    # K9:a-b — the two Busan Klook products from S6's 19 December 2026 routine
    # (downloads/s6-affiliate-2026-12-19.md, track A): 133293 Haeundae Blueline
    # Park sky capsule & beach train and 81280 Busan X the Sky. One sub_id per
    # product; same en-US pages the routine opened on 19 December.
    "blueline": _tp("k9a", "https://www.klook.com/en-US/activity/133293-haeundae-blueline-park-ticket-in-busan/"),
    "xthesky": _tp("k9b", "https://www.klook.com/en-US/activity/81280-busan-haeundae-lct-x-the-sky-admission-ticket/"),
    # K10:a-b — the two Busan Klook products from S6's 21 December 2026 routine
    # (downloads/s6-affiliate-2026-12-21.md, track A): 33180 Spa Land Centum
    # City and 95929 Skyline Luge Busan. One sub_id per product; same en-US
    # pages the routine opened on 21 December.
    "spaland": _tp("k10a", "https://www.klook.com/en-US/activity/33180-spa-land-centum-city-ticket-busan/"),
    "luge": _tp("k10b", "https://www.klook.com/en-US/activity/95929-skyline-luge-ticket-busan/"),
    # K11:a-b — the two Klook products from S6's 22 December 2026 routine
    # (downloads/s6-affiliate-2026-12-22.md, track A): 234730 K-Tour Pass
    # (ends 31 Dec 2026) and 258663 Christmas Village Busan (ends 25 Dec 2026).
    # One sub_id per product; same en-US pages the routine opened that day.
    "ktour": _tp("k11a", "https://www.klook.com/en-US/activity/234730-k-tour-pass/"),
    "xmas": _tp("k11b", "https://www.klook.com/en-US/activity/258663-christmas-village-busan-ticket/"),
    # K12:a-b — the two Klook products from S6's 23 December 2026 routine
    # (downloads/s6-affiliate-2026-12-23.md, track A): 75094 Busan Lotte World
    # Ticket and 98838 CLUBD OASIS Spa & Water Park. One sub_id per product;
    # same en-US pages the routine opened that day.
    "lottebusan": _tp("k12a", "https://www.klook.com/en-US/activity/75094-lotte-world-busan/"),
    "clubdoasis": _tp("k12b", "https://www.klook.com/en-US/activity/98838-clubd-oasis-spa-water-park-admission-busan/"),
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
    # attraction pass: notched ticket with a plus (pick 2–6)
    "kps": '<path d="M4 5.5h16a2 2 0 0 1 2 2v2.1a2 2 0 0 0 0 3.8v2.1a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2'
           'v-2.1a2 2 0 0 0 0-3.8V7.5a2 2 0 0 1 2-2z"/><path d="M12 9.2v5.6"/><path d="M9.2 12h5.6"/>',
    # temple gate (Gyeongju heritage day tour)
    "gyeongju": '<path d="M3.5 10 12 4l8.5 6"/><path d="M5.5 10h13"/><path d="M7 10v9"/>'
                '<path d="M12 10v9"/><path d="M17 10v9"/><path d="M4.5 19h15"/>',
    # sky capsule hanging from its 4.8 km rail
    "blueline": '<path d="M3 4h18"/><path d="M12 4v2.5"/><rect x="4.5" y="6.5" width="15" height="9.5" rx="4.75"/>'
                 '<path d="M4.5 11h15"/><path d="M8 20h8"/>',
    # LCT landmark tower and its observation deck
    "xthesky": '<path d="M7.5 21 9.2 8h5.6L16.5 21"/><path d="M8.4 12h7.2"/><path d="M12 8V3.5"/>'
                '<path d="M5 21h14"/><path d="M10.5 16.5h3"/>',
    # steamy bath (Spa Land jjimjilbang)
    "spaland": '<path d="M4 19.5h16"/><path d="M5.5 19.5v-3.5a6.5 6.5 0 0 1 13 0v3.5"/><path d="M8.5 12c0-1.6 1.2-1.9 1.2-3.4"/>'
               '<path d="M12 11c0-1.6 1.2-1.9 1.2-3.4"/><path d="M15.5 12c0-1.6 1.2-1.9 1.2-3.4"/>',
    # luge cart sliding down a slope (Skyline Luge)
    "luge": '<path d="M3 6.5l18 8.5"/><path d="M5.5 14h7.5a2.5 2.5 0 0 0 2.2-1.3l1-2"/><circle cx="8" cy="18.5" r="1.6"/>'
            '<circle cx="14.5" cy="18.5" r="1.6"/>',
    # all-in-one pass: ticket with a star
    "ktour": '<path d="M4 5.5h16a2 2 0 0 1 2 2v2.1a2 2 0 0 0 0 3.8v2.1a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2'
             'v-2.1a2 2 0 0 0 0-3.8V7.5a2 2 0 0 1 2-2z"/><path d="M12 8.6l1.1 2.3 2.5.3-1.8 1.7.4 2.5-2.2-1.2-2.2 1.2.4-2.5-1.8-1.7 2.5-.3z"/>',
    # christmas tree with a star
    "xmas": '<path d="M12 3.5l4 5.5h-2.4l3.4 4.8h-2.6l3.4 4.7H6.2l3.4-4.7H7l3.4-4.8H8z"/><path d="M12 18.5v3"/><path d="M9.5 21.5h5"/>',
    # theme park (ferris wheel) — Busan Lotte World
    "lottebusan": '<circle cx="12" cy="10" r="6"/><path d="M12 4v12"/><path d="M6 10h12"/><path d="M8.4 19.5 9.7 16"/><path d="M15.6 19.5 14.3 16"/><path d="M7 21h10"/>',
    # steamy bath (hot spring) — CLUBD OASIS
    "clubdoasis": '<path d="M4 19.5h16"/><path d="M5.5 19.5v-3.5a6.5 6.5 0 0 1 13 0v3.5"/><path d="M8.5 12c0-1.6 1.2-1.9 1.2-3.4"/><path d="M12 11c0-1.6 1.2-1.9 1.2-3.4"/><path d="M15.5 12c0-1.6 1.2-1.9 1.2-3.4"/>',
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
        "checked19": ("Prices checked on 19 December 2026 on Klook (USD, before date-specific taxes). "
                      "Hours, cancellation terms and attraction availability can change."),
        "checked21": ("Prices checked on 21 December 2026 on Klook (USD, before date-specific taxes). "
                      "Hours, cancellation terms and attraction availability can change."),
        "checked22": "Prices checked on 22 December 2026 on Klook (USD, before date-specific taxes). Hours, cancellation terms and attraction availability can change.",
        "checked23": "Prices checked on 23 December 2026 on Klook (USD, before date-specific taxes). Hours, cancellation terms and attraction availability can change.",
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
            "kps": {"name": "Klook Pass Seoul",
                    "line": "2 attractions US$37.09 · 3 US$47.45 · 6 US$94.39 · 23 to pick (4 premium add-ons), incl. Seoul Sky & COEX Aquarium · refund before activation.",
                    "priced": True, "warn": ("Non-Korean passports only. 30 days from booking to make your first reservation, then 30 days for the rest; "
                             "one visit per attraction, popular ones book up to 60 days ahead."),
                    "cta": "Compare passes"},
            "gyeongju": {"name": "Gyeongju day tour from Busan",
                         "line": "Seokguram route US$36.00 · Oct–Mar route US$50.55 adult / US$49.05 child · guide and round trip from Busan · free cancellation 24 h before.",
                         "priced": True, "warn": ("For December–March dates pick the Oct–Mar package (Apr–Sep cannot be booked then). "
                                  "\"Busan Station Exit 2\" is not the KTX station exit — look for the Lecirt sign."),
                         "cta": "Choose package"},
            "blueline": {"name": "Haeundae Blueline Park: Sky Capsule & Beach Train",
                         "line": "Sky Capsule (one way, per capsule) 2 people US$37.25 · 3 US$40.95 · 4 US$44.65 · Beach Train 1 ride from US$7.45 · 2 rides US$10.45 · all-station US$11.90 · free cancellation 24 h before.",
                         "priced": True, "on": "19",
                         "warn": ("December Sky Capsule is sold out (checked 19 Dec: only 11–17 Jan 2027 left). Sky Capsule and Beach Train are separate tickets; "
                                  "a capsule holds 4, so a group of 5 splits 2+3. Arriving 30+ min late means denied boarding, no refund. "
                                  "For a 3/4-person capsule, entry is the 30 min before your slot (2-person: within 30 min of it). Children 3+ pay the adult fare."),
                         "cta": "Check dates"},
            "xthesky": {"name": "Busan X the Sky (Haeundae LCT)",
                        "line": "US$14.10 (retail US$21.59) · adult 13+ and child 3–12 same price · 98–100F of the 411.6 m LCT Tower · daily 10:00–21:00, last entry 20:30 · free cancellation before redemption.",
                        "priced": True, "on": "19",
                        "warn": ("X the Sky: non-Korean passports only. All dates 19–31 Dec show US$14.10. No refund once redeemed or expired; "
                                 "exchange the voucher at the Busan X the Sky Ticket Counter. No outside food or drink, no re-entry; under 36 months free with documents."),
                        "cta": "Pick your date"},
            "spaland": {"name": "Spa Land Centum City (Busan)",
                        "line": "US$14.99 (retail US$19.39) · 4-hour admission to 18 hot-spring baths & 13 jjimjil rooms · voucher valid until 30 Sep 2027 · daily 08:00–23:00, last entry 22:00 · no cancellation or refund.",
                        "priced": True, "on": "21",
                        "warn": ("Same price all ages. Born 2019 or earlier (7+) only; children born 2014–2019 need a same-gender paying adult. "
                                 "Entry limited to 4 h; overtime KRW 5,000 per hour. No refunds — the voucher is an open-date ticket. "
                                 "Centum City Stn Exit 12, Shinsegae Centum City 1F."),
                        "cta": "Check the ticket"},
            "luge": {"name": "Skyline Luge Busan",
                     "line": "[Promotion] 5-ride pass US$22.39 · 3 rides from US$26.85 · 4 from US$29.09 · 5 from US$31.29 · luge rides + Skyride lift included · valid only on the chosen date · free cancellation before redemption.",
                     "priced": True, "on": "21",
                     "warn": ("110 cm+ pays the adult fare and rides alone; 85–110 cm with a paying adult (150 cm+, child ticket sold on site only). "
                              "Exchange the Klook voucher for a physical ticket — all rides must be used the same day. "
                              "Daily 10:00–18:00, last admission 30 min before closing (ticket sales close 45 min before). "
                              "Some tracks may close; check the official site on the day. Gijang, east Busan."),
                     "cta": "See dates & passes"},
            "ktour": {"name": "K-Tour Pass (Busan)",
                      "line": "US$11.25 for Busan 1 or Busan 2 · 1 of 35 Busan attractions free + AREX 50% coupon (up to KRW 6,000) + 40% off a train or bus to Busan (up to KRW 24,000), or KRW 24,000 off a Korail Pass + WOWPASS card + 5–40% at 50 partners · valid until 31 Dec 2026 · book in the Klook app or mobile web only.",
                      "priced": True, "on": "22",
                      "warn": ("Non-Korean passports only; same price all ages and infants count. Not bookable on desktop web. Free cancellation only before any benefit is redeemed or looked up — no refund after that. Show the live barcode (screenshots may be refused); the WOWPASS card is issued with a 0 won balance, top up first. Busan 1 and Busan 2 cost the same."),
                      "cta": "See dates and book"},
            "xmas": {"name": "Christmas Village Busan 2026",
                     "line": "Weekday ticket US$5.19 (16:00–22:00) · Christmas Season ticket US$11.95 (24–25 Dec, 11:00–22:00) · event 26 Nov–25 Dec 2026 at Busan Cinema Center, Haeundae · free cancellation 24 h before · non-Korean passports only.",
                     "priced": True, "on": "22",
                     "warn": ("Ends 25 Dec 2026. Klook's Weekday option shows 23 Dec only; 24–25 Dec need the Christmas Season ticket. Show your booking name at the entrance — no ticket exchange or passport check. Under 36 months free with proof of age. Valid only on the chosen date; date or option changes may not be possible."),
                     "cta": "See dates and book"},
            "lottebusan": {"name": "Busan Lotte World Ticket",
                           "line": "1-day pass US$25.35 (retail US$35.15) · foreign passports only · no cancellation or refund · CookieRun winter event until 1 Mar 2027 · Osiria Station, Gijang.",
                           "priced": True, "on": "23",
                           "warn": ("Foreign passport holders only — Korean passport holders are denied entry with no refund. Valid only on the chosen date; "
                                    "23–31 Dec 2026 all show US$25.35 (no January dates yet). Mon–Fri 10:00–19:00, Sat–Sun 10:00–20:00; "
                                    "rides stop below 5 °C, in rain over 5 mm/h or wind over 15 m/s. Children 0–2 free with passport, 3+ pay the adult rate."),
                           "cta": "See dates and book"},
            "clubdoasis": {"name": "CLUBD OASIS Busan",
                           "line": "Combo (spa + water park) US$24.60 · Spa Ticket 6 h US$15.35 · Night Spa from 4 PM US$12.75 · free cancellation before your date · LCT Haeundae 3–6F.",
                           "priced": True, "on": "23",
                           "warn": ("Valid only on the selected date; changes allowed until the activity starts. Water park 10:00–18:00, Infinity Pool 12:00–17:00; "
                                    "the outdoor Oasis Pool and Aqua Slide are closed in winter. A hat and aqua shoes are required (rental or purchase); "
                                    "sunbeds and meals are paid separately; All-Use ticket holders must visit the 4F Rental Shop before 12:00."),
                           "cta": "See dates and book"},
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
        "checked19": ("Precios comprobados el 19 de diciembre de 2026 en Klook (USD, antes de impuestos por fecha). "
                      "Los horarios, las condiciones de cancelación y las atracciones disponibles pueden cambiar."),
        "checked21": ("Precios comprobados el 21 de diciembre de 2026 en Klook (USD, antes de impuestos por fecha). "
                      "Los horarios, las condiciones de cancelación y las atracciones disponibles pueden cambiar."),
        "checked22": "Precios comprobados el 22 de diciembre de 2026 en Klook (USD, antes de impuestos por fecha). Los horarios, las condiciones de cancelación y las atracciones disponibles pueden cambiar.",
        "checked23": "Precios comprobados el 23 de diciembre de 2026 en Klook (USD, antes de impuestos por fecha). Los horarios, las condiciones de cancelación y las atracciones disponibles pueden cambiar.",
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
            "kps": {"name": "Klook Pass Seoul",
                    "line": "2 atracciones US$37,09 · 3 por US$47,45 · 6 por US$94,39 · 23 a elegir (4 mejoras premium), incl. Seoul Sky y el acuario COEX · reembolso antes de activar.",
                    "priced": True, "warn": ("Solo pasaportes no coreanos. 30 días desde la compra para la primera reserva y 30 días más para el resto; "
                             "una visita por atracción; las populares se reservan hasta 60 días antes."),
                    "cta": "Comparar pases"},
            "gyeongju": {"name": "Tour de un día a Gyeongju desde Busan",
                         "line": "Ruta Seokguram US$36,00 · ruta oct–mar US$50,55 adulto / US$49,05 niño · guía y transporte ida y vuelta desde Busan · cancelación gratis hasta 24 h antes.",
                         "priced": True, "warn": ("Para fechas de diciembre a marzo elige el paquete oct–mar (el de abr–sep no se puede reservar). "
                                  "La \"salida 2 de la estación de Busan\" no es la del KTX: busca el cartel de Lecirt."),
                         "cta": "Elegir paquete"},
            "blueline": {"name": "Haeundae Blueline Park: Sky Capsule y Beach Train",
                         "line": "Sky Capsule (ida, por cápsula) 2 pers. US$37,25 · 3 pers. US$40,95 · 4 pers. US$44,65 · Beach Train 1 viaje desde US$7,45 · 2 viajes US$10,45 · todas las paradas US$11,90 · cancelación gratis hasta 24 h antes.",
                         "priced": True, "on": "19",
                         "warn": ("En diciembre la Sky Capsule está agotada (comprobado el 19 de diciembre: solo quedan del 11 al 17 de enero de 2027). "
                                  "La Sky Capsule y el Beach Train son boletos separados; la cápsula admite 4 personas y un grupo de 5 se divide 2+3. "
                                  "Llegar 30 minutos tarde o más implica denegar el embarque sin reembolso. "
                                  "En la opción de 3/4 personas el acceso es en los 30 minutos previos a tu turno (en la de 2, dentro de los 30 minutos). Niños de 3 años o más pagan tarifa de adulto."),
                         "cta": "Ver fechas"},
            "xthesky": {"name": "Busan X the Sky (Haeundae LCT)",
                        "line": "US$14,10 (precio de lista US$21,59) · adulto 13+ y niño 3–12 al mismo precio · pisos 98–100 de la torre LCT de 411,6 m · todos los días 10:00–21:00, último acceso 20:30 · reembolso total antes de canjear.",
                        "priced": True, "on": "19",
                        "warn": ("X the Sky: solo pasaportes no coreanos. Todas las fechas del 19 al 31 de diciembre muestran US$14,10. "
                                 "Sin reembolso tras canjear o si caduca; canjea el voucher por un boleto físico en el Busan X the Sky Ticket Counter. "
                                 "No se permite comida ni bebida externa ni reentrada; menores de 36 meses gratis con documentos."),
                        "cta": "Elegir fecha"},
            "spaland": {"name": "Spa Land Centum City (Busan)",
                        "line": "US$14,99 (precio de lista US$19,39) · entrada de 4 h a 18 baños termales y 13 salas de jjimjil · voucher válido hasta el 30 de sep. de 2027 · todos los días 08:00–23:00, última entrada 22:00 · sin cancelación ni reembolso.",
                        "priced": True, "on": "21",
                        "warn": ("Mismo precio para todas las edades. Solo nacidos en 2019 o antes (7+ años); los nacidos entre 2014 y 2019 deben ir con un adulto de pago del mismo sexo. "
                                 "La entrada es de 4 h; cada hora extra cuesta KRW 5.000. Sin reembolsos: el voucher es de fecha abierta. "
                                 "Salida 12 de la estación Centum City, 1.er piso de Shinsegae Centum City."),
                        "cta": "Ver entrada"},
            "luge": {"name": "Skyline Luge Busan",
                     "line": "[Promoción] pase de 5 bajadas US$22,39 · 3 bajadas desde US$26,85 · 4 desde US$29,09 · 5 desde US$31,29 · bajadas en luge + Skyride (telesilla) incluido · válido solo la fecha elegida · cancelación gratis antes del canje.",
                     "priced": True, "on": "21",
                     "warn": ("110 cm o más paga tarifa de adulto y baja solo; 85–110 cm con un adulto de pago (más de 150 cm; el boleto de acompañante solo se vende en taquilla). "
                              "Canjea el voucher de Klook por un boleto físico; todas las bajadas se usan el mismo día. "
                              "Todos los días 10:00–18:00, última entrada 30 min antes del cierre (la venta de boletos cierra 45 min antes). "
                              "Algunas pistas pueden cerrar; consulta la web oficial el mismo día. Gijang, este de Busan."),
                     "cta": "Ver fechas y pases"},
            "ktour": {"name": "K-Tour Pass (Busan)",
                      "line": "US$11,25 para Busan 1 o Busan 2 · 1 de 35 atracciones de Busan gratis + cupón AREX 50% (hasta KRW 6.000) + 40% en tren o autobús a Busan (hasta KRW 24.000), o KRW 24.000 en Korail Pass + tarjeta WOWPASS + 5–40% en 50 comercios · válido hasta el 31 de dic. de 2026 · reserva solo en la app de Klook o web móvil.",
                      "priced": True, "on": "22",
                      "warn": ("Solo pasaportes no coreanos; mismo precio para todas las edades y los bebés cuentan. No se puede reservar en web de escritorio. Cancelación gratis solo antes de canjear o consultar cualquier beneficio; después no hay reembolso. Muestra el código de barras en vivo (pueden rechazar capturas); la tarjeta WOWPASS se emite con saldo 0, cárgala antes. Busan 1 y Busan 2 cuestan lo mismo."),
                      "cta": "Ver fechas y reservar"},
            "xmas": {"name": "Christmas Village Busan 2026",
                     "line": "Entrada de día de semana US$5,19 (16:00–22:00) · entrada de temporada navideña US$11,95 (24–25 dic, 11:00–22:00) · evento 26 nov–25 dic 2026 en Busan Cinema Center, Haeundae · cancelación gratis 24 h antes · solo pasaportes no coreanos.",
                     "priced": True, "on": "22",
                     "warn": ("Termina el 25 de dic. de 2026. La opción Weekday de Klook solo muestra el 23 de dic.; el 24–25 de dic. exige la Christmas Season. Muestra tu nombre de reserva en la entrada: sin canje de entrada ni control de pasaporte. Menores de 36 meses gratis con prueba de edad. Válida solo el día elegido; puede no ser posible cambiar fecha u opción."),
                     "cta": "Ver fechas y reservar"},
            "lottebusan": {"name": "Busan Lotte World — pase de 1 día",
                           "line": "Pase de 1 día US$25,35 (lista US$35,15) · solo pasaporte extranjero · sin cancelación ni reembolso · evento de invierno CookieRun hasta el 1 de mar. de 2027 · estación Osiria, Gijang.",
                           "priced": True, "on": "23",
                           "warn": ("Solo pasaportes extranjeros: con pasaporte coreano se deniega la entrada sin reembolso. Válido solo el día elegido; "
                                    "23–31 dic de 2026 a US$25,35 (aún sin fechas de enero). Lun–vie 10:00–19:00, sáb–dom 10:00–20:00; "
                                    "las atracciones paran bajo 5 °C, con lluvia de más de 5 mm/h o viento de más de 15 m/s. De 0 a 2 años gratis con pasaporte; desde 3 años, tarifa de adulto."),
                           "cta": "Ver fechas y reservar"},
            "clubdoasis": {"name": "CLUBD OASIS Busan",
                           "line": "Combo (spa + parque acuático) US$24,60 · Spa 6 h US$15,35 · Night Spa desde las 16:00 US$12,75 · cancelación gratis antes de la fecha · LCT de Haeundae, plantas 3–6.",
                           "priced": True, "on": "23",
                           "warn": ("Válido solo el día elegido; se permite cambiar hasta que empiece la actividad. Parque acuático 10:00–18:00, piscina infinita 12:00–17:00; "
                                    "la piscina exterior Oasis y el tobogán acuático están cerrados en invierno. Gorro y escarpines obligatorios (alquiler o compra); "
                                    "tumbonas y comidas se pagan aparte; la entrada All-Use exige pasar por el 4F Rental Shop antes de las 12:00."),
                           "cta": "Ver fechas y reservar"},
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
        "checked19": ("Harga dicek pada 19 Desember 2026 di Klook (USD, sebelum pajak per tanggal). "
                      "Jam buka, ketentuan pembatalan, dan atraksi yang tersedia bisa berubah."),
        "checked21": ("Harga dicek pada 21 Desember 2026 di Klook (USD, sebelum pajak per tanggal). "
                      "Jam buka, ketentuan pembatalan, dan atraksi yang tersedia bisa berubah."),
        "checked22": "Harga dicek pada 22 Desember 2026 di Klook (USD, sebelum pajak per tanggal). Jam, ketentuan pembatalan, dan ketersediaan atraksi bisa berubah.",
        "checked23": "Harga dicek pada 23 Desember 2026 di Klook (USD, sebelum pajak per tanggal). Jam, ketentuan pembatalan, dan ketersediaan atraksi bisa berubah.",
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
            "kps": {"name": "Klook Pass Seoul",
                    "line": "2 atraksi US$37,09 · 3 seharga US$47,45 · 6 seharga US$94,39 · 23 pilihan (4 upgrade premium), termasuk Seoul Sky dan COEX Aquarium · refund sebelum aktivasi.",
                    "priced": True, "warn": ("Hanya paspor asing. Reservasi pertama dalam 30 hari sejak pemesanan, lalu 30 hari lagi untuk sisanya; "
                             "sekali per atraksi; atraksi populer bisa dipesan hingga 60 hari sebelumnya."),
                    "cta": "Bandingkan pass"},
            "gyeongju": {"name": "Tur sehari Gyeongju dari Busan",
                         "line": "Rute Seokguram US$36,00 · rute Okt–Mar US$50,55 dewasa / US$49,05 anak · pemandu dan transportasi pulang-pergi dari Busan · pembatalan gratis hingga 24 jam sebelumnya.",
                         "priced": True, "warn": ("Untuk tanggal Desember–Maret pilih paket Okt–Mar (paket Apr–Sep tidak bisa dipesan saat itu). "
                                  "\"Busan Station Exit 2\" bukan exit stasiun KTX — cari papan Lecirt."),
                         "cta": "Pilih paket"},
            "blueline": {"name": "Haeundae Blueline Park: Sky Capsule & Beach Train",
                         "line": "Sky Capsule (sekali jalan, per kapsul) 2 orang US$37,25 · 3 orang US$40,95 · 4 orang US$44,65 · Beach Train 1 kali naik mulai US$7,45 · 2 kali US$10,45 · semua stasiun US$11,90 · pembatalan gratis hingga 24 jam sebelum.",
                         "priced": True, "on": "19",
                         "warn": ("Sky Capsule bulan Desember sudah habis (dicek 19 Des: hanya tersisa 11–17 Jan 2027). "
                                  "Sky Capsule dan Beach Train tiket terpisah; kapsul maksimal 4 orang, grup 5 orang harus terpisah 2+3. "
                                  "Terlambat 30 menit atau lebih bisa ditolak naik tanpa refund. "
                                  "Opsi 3/4 orang: masuk dalam 30 menit sebelum slot (opsi 2 orang: dalam 30 menit dari jam pilihan). Anak 3 tahun ke atas bayar tarif dewasa."),
                         "cta": "Cek tanggal"},
            "xthesky": {"name": "Busan X the Sky (Haeundae LCT)",
                        "line": "US$14,10 (harga normal US$21,59) · dewasa 13+ dan anak 3–12 harga sama · lantai 98–100 menara LCT 411,6 m · setiap hari 10:00–21:00, masuk terakhir 20:30 · refund penuh sebelum voucher ditukar.",
                        "priced": True, "on": "19",
                        "warn": ("X the Sky: hanya untuk paspor asing (paspor Korea tidak bisa). Semua tanggal 19–31 Des menampilkan US$14,10. "
                                 "Tanpa refund setelah ditukar atau kedaluwarsa; tukarkan voucher jadi tiket fisik di Busan X the Sky Ticket Counter. "
                                 "Makanan/minuman luar dan masuk kembali tidak diizinkan; di bawah 36 bulan gratis dengan dokumen."),
                        "cta": "Pilih tanggal"},
            "spaland": {"name": "Spa Land Centum City (Busan)",
                        "line": "US$14,99 (harga normal US$19,39) · tiket masuk 4 jam ke 18 kolam air panas dan 13 ruang jjimjil · voucher berlaku sampai 30 Sep 2027 · setiap hari 08:00–23:00, masuk terakhir 22:00 · tanpa pembatalan atau refund.",
                        "priced": True, "on": "21",
                        "warn": ("Harga sama untuk semua usia. Hanya kelahiran 2019 atau sebelumnya (7+ tahun); kelahiran 2014–2019 wajib dengan dewasa berbayar berjenis kelamin sama. "
                                 "Kunjungan dibatasi 4 jam; kelebihan KRW 5.000 per jam. Tanpa refund — voucher berlaku tanggal bebas. "
                                 "Exit 12 Stasiun Centum City, lantai 1 Shinsegae Centum City."),
                        "cta": "Lihat tiket"},
            "luge": {"name": "Skyline Luge Busan",
                     "line": "[Promo] paket 5 kali meluncur US$22,39 · 3 kali mulai US$26,85 · 4 mulai US$29,09 · 5 mulai US$31,29 · luncuran luge + Skyride (kursi gantung) termasuk · berlaku hanya tanggal yang dipilih · pembatalan gratis sebelum ditukar.",
                     "priced": True, "on": "21",
                     "warn": ("Tinggi 110 cm ke atas bayar tarif dewasa dan bisa meluncur sendiri; 85–110 cm harus dengan dewasa berbayar (di atas 150 cm; tiket pendamping hanya dijual di lokasi). "
                              "Tukarkan voucher Klook dengan tiket fisik; semua luncuran wajib dipakai di hari yang sama. "
                              "Setiap hari 10:00–18:00, entri terakhir 30 menit sebelum tutup (penjualan tiket tutup 45 menit sebelum). "
                              "Sebagian lintasan bisa ditutup; cek situs resmi pada hari kunjungan. Gijang, Busan timur."),
                     "cta": "Lihat tanggal & paket"},
            "ktour": {"name": "K-Tour Pass (Busan)",
                      "line": "US$11,25 untuk Busan 1 atau Busan 2 · 1 dari 35 atraksi Busan gratis + kupon AREX 50% (hingga KRW 6.000) + diskon 40% kereta atau bus ke Busan (hingga KRW 24.000), atau KRW 24.000 untuk Korail Pass + kartu WOWPASS + diskon 5–40% di 50 mitra · berlaku hingga 31 Des 2026 · pesan hanya lewat aplikasi Klook atau web mobile.",
                      "priced": True, "on": "22",
                      "warn": ("Hanya paspor non-Korea; harga sama untuk semua usia dan bayi dihitung. Tidak bisa dipesan lewat web desktop. Pembatalan gratis hanya sebelum manfaat apa pun ditukar atau dicek; setelahnya tidak ada refund. Tunjukkan barcode langsung (screenshot bisa ditolak); kartu WOWPASS terbit dengan saldo 0, top up dulu. Busan 1 dan Busan 2 harganya sama."),
                      "cta": "Lihat tanggal & pesan"},
            "xmas": {"name": "Christmas Village Busan 2026",
                     "line": "Tiket hari kerja US$5,19 (16:00–22:00) · tiket musim Natal US$11,95 (24–25 Des, 11:00–22:00) · acara 26 Nov–25 Des 2026 di Busan Cinema Center, Haeundae · pembatalan gratis 24 jam sebelumnya · hanya paspor non-Korea.",
                     "priced": True, "on": "22",
                     "warn": ("Berakhir 25 Des 2026. Opsi Weekday Klook hanya menampilkan 23 Des; 24–25 Des perlu Christmas Season. Tunjukkan nama pemesan di pintu masuk — tanpa tukar tiket atau cek paspor. Anak di bawah 36 bulan gratis dengan bukti usia. Berlaku hanya pada tanggal yang dipilih; perubahan tanggal atau opsi mungkin tidak bisa."),
                     "cta": "Lihat tanggal & pesan"},
            "lottebusan": {"name": "Tiket Busan Lotte World",
                           "line": "Day pass US$25,35 (retail US$35,15) · hanya paspor asing · tanpa pembatalan atau refund · acara musim dingin CookieRun hingga 1 Mar 2027 · Stasiun Osiria, Gijang.",
                           "priced": True, "on": "23",
                           "warn": ("Hanya pemegang paspor asing; pemegang paspor Korea ditolak masuk tanpa refund. Berlaku hanya pada tanggal terpilih; "
                                    "23–31 Des 2026 US$25,35 (Januari belum tersedia). Sen–Jum 10:00–19:00, Sab–Min 10:00–20:00; "
                                    "wahana berhenti di bawah 5 °C, hujan di atas 5 mm/jam, atau angin di atas 15 m/s. Anak 0–2 tahun gratis dengan paspor, 3 tahun ke atas tarif dewasa."),
                           "cta": "Lihat tanggal & pesan"},
            "clubdoasis": {"name": "CLUBD OASIS Busan",
                           "line": "Combo (spa + water park) US$24,60 · Spa 6 jam US$15,35 · Night Spa mulai 16:00 US$12,75 · gratis batal sebelum tanggal kunjungan · LCT Haeundae lantai 3–6.",
                           "priced": True, "on": "23",
                           "warn": ("Berlaku hanya pada tanggal yang dipilih; perubahan diizinkan sampai aktivitas mulai. Water park 10:00–18:00, infinity pool 12:00–17:00; "
                                    "kolam Oasis luar dan aqua slide tutup di musim dingin. Wajib topi dan sepatu air (sewa atau beli); "
                                    "sunbed dan makan dibayar terpisah; tiket All-Use harus ke 4F Rental Shop sebelum 12:00."),
                           "cta": "Lihat tanggal & pesan"},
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
        "checked19": ("価格は2026年12月19日に Klook で確認（USD・日付別税を除く表示価格）。"
                      "営業時間・キャンセル条件・対象施設は変わることがあります。"),
        "checked21": ("価格は2026年12月21日に Klook で確認（USD・日付別税を除く表示価格）。"
                      "営業時間・キャンセル条件・対象施設は変わることがあります。"),
        "checked22": "価格は2026年12月22日に Klook で確認（USD・日付別税を除く表示価格）。営業時間、キャンセル条件、施設の空き状況は変わることがあります。",
        "checked23": "価格は2026年12月23日に Klook で確認（USD・日付別税を除く表示価格）。営業時間、キャンセル条件、施設の空き状況は変わることがあります。",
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
            "kps": {"name": "Klook ソウルパス",
                    "line": "2施設 US$37.09・3施設 US$47.45・6施設 US$94.39・ソウルスカイやCOEXアクアリウムなど23施設から選択（プレミアム4種）・有効化前なら全額返金。",
                    "priced": True, "warn": ("韓国パスポート不可。購入から30日以内に初回予約、その後30日間で残りを予約。"
                             "1施設1回、人気施設は最大60日前までに予約。"),
                    "cta": "パスを比較"},
            "gyeongju": {"name": "釜山発 慶州日帰りツアー",
                         "line": "石窟庵コース US$36.00・10〜3月コース US$50.55（大人）／US$49.05（子ども）・ガイドと釜山からの往復送迎付き・24時間前まで無料キャンセル。",
                         "priced": True, "warn": ("12〜3月の日程は10〜3月パッケージを選択（4〜9月は予約不可）。"
                                  "「釜山駅2番出口」はKTX駅の出口ではありません。Lecirtの看板を探してください。"),
                         "cta": "コースを選ぶ"},
            "blueline": {"name": "海雲台ブルーラインパーク スカイカプセル＆ビーチトレイン",
                         "line": "スカイカプセル（片道・1カプセル）2人 US$37.25・3人 US$40.95・4人 US$44.65・ビーチトレイン1回 US$7.45〜・2回 US$10.45・全区間 US$11.90・24時間前まで無料キャンセル。",
                         "priced": True, "on": "19",
                         "warn": ("12月のスカイカプセルは完売（12月19日確認：残りは2027年1月11〜17日のみ）。"
                                  "スカイカプセルとビーチトレインは別チケット。1カプセル最大4人、5人なら2+3に分乗。"
                                  "30分以上遅れると乗車拒否・返金なし。"
                                  "3/4人用カプセルの入場は予約枠の30分前から（2人用は予約時刻から30分以内）。3歳以上は大人料金。"),
                         "cta": "日付と料金を見る"},
            "xthesky": {"name": "釜山 X the Sky（海雲台LCT）",
                        "line": "US$14.10（定価 US$21.59）・大人13歳以上と子ども3〜12歳が同額・高さ411.6m LCTタワーの98〜100階・毎日10:00〜21:00（最終入場20:30）・引換前なら全額返金。",
                        "priced": True, "on": "19",
                        "warn": ("X the Sky は韓国パスポート不可。12月19〜31日は毎日 US$14.10。"
                                 "引換後・有効期限切れは返金不可。Busan X the Sky Ticket Counter で実物チケットと交換。"
                                 "外部の飲食物の持ち込み・再入場は不可。36か月未満は書類提示で無料。"),
                        "cta": "日付を選ぶ"},
            "spaland": {"name": "スパランド センタムシティ（釜山）",
                        "line": "US$14.99（定価 US$19.39）・温泉18種とチムジルバン13室を4時間利用・バウチャー有効期限2027年9月30日・毎日08:00〜23:00（最終入場22:00）・キャンセル・返金不可。",
                        "priced": True, "on": "21",
                        "warn": ("年齢を問わず同額。2019年生まれ以前（7歳以上）のみ入場可、2014〜2019年生まれは同性の有料大人同伴。"
                                 "利用は4時間まで、超過は1時間KRW 5,000。返金不可（日付指定なしのオープンチケット）。"
                                 "地下鉄2号線センタムシティ駅12番出口、新世界百貨店センタムシティ1F。"),
                        "cta": "チケットを見る"},
            "luge": {"name": "スカイライン ルージュ 釜山",
                     "line": "[プロモーション] 5回券 US$22.39・3回券 US$26.85〜・4回券 US$29.09・5回券 US$31.29・ルージュ＋SKYRIDE（リフト）付き・選んだ日付のみ有効・引換前は無料キャンセル。",
                     "priced": True, "on": "21",
                     "warn": ("身長110cm以上は大人料金・1人で乗車可、85〜110cmは有料大人（150cm以上）同伴（同伴チケットは現地販売のみ）。"
                              "Klookのバウチャーを現地で実物チケットに交換、当日中にすべて乗車。"
                              "毎日10:00〜18:00、最終入場は閉園30分前（チケット販売は45分前まで）。"
                              "一部コースは休止の場合あり、当日に公式サイトを確認。釜山・機張。"),
                     "cta": "日付と券種を見る"},
            "ktour": {"name": "K-Tour Pass（釜山）",
                      "line": "Busan 1・Busan 2 とも US$11.25・釜山の35施設から1つ無料＋AREX 50%クーポン（最大KRW 6,000）＋釜山行き列車・バス40%割引（最大KRW 24,000）、またはKorail Pass KRW 24,000割引＋WOWPASSカード＋50店舗で5〜40%割引・2026年12月31日まで有効・予約はKlookアプリまたはモバイルウェブのみ。",
                      "priced": True, "on": "22",
                      "warn": ("韓国パスポート以外のみ。全年齢同額で乳幼児も人数に含む。デスクトップウェブでは予約不可。無料キャンセルは特典の利用・引換・照会前のみで、その後は返金不可。ライブのバーコード提示が必要（スクリーンショットは拒否される場合あり）。WOWPASSカードは残高0で発行、先にチャージ。Busan 1とBusan 2は同額。"),
                      "cta": "日付を見て予約"},
            "xmas": {"name": "Christmas Village Busan 2026",
                     "line": "平日券 US$5.19（16:00〜22:00）・クリスマスシーズン券 US$11.95（12月24〜25日、11:00〜22:00）・開催2026年11月26日〜12月25日、Busan Cinema Center（海雲台）・24時間前まで無料キャンセル・韓国パスポート以外のみ。",
                     "priced": True, "on": "22",
                     "warn": ("2026年12月25日終了。KlookのWeekdayは12月23日のみ表示、24〜25日はChristmas Season券が必要。入口で予約者名を提示（チケット交換・パスポート確認なし）。36か月未満は年齢証明で無料。選択した日付のみ有効で、日付・オプションの変更はできない場合あり。"),
                     "cta": "日付を見て予約"},
            "lottebusan": {"name": "釜山ロッテワールド 1デイパス",
                           "line": "1デイパス US$25.35（定価 US$35.15）・外国パスポートのみ・キャンセル不可・クッキーラン冬イベント2027年3月1日まで・東海線オシリア駅。",
                           "priced": True, "on": "23",
                           "warn": ("韓国パスポートでは入場不可（返金なし）。選択日のみ有効、12月23〜31日はすべてUS$25.35（1月は未表示）。月〜金10:00〜19:00、土日10:00〜20:00。"
                                    "5℃未満・降雨5mm/h以上・風速15m/s超で乗り物停止。0〜2歳はパスポート提示で無料、3歳以上は大人料金。"),
                           "cta": "日付を見て予約"},
            "clubdoasis": {"name": "CLUBD OASIS（釜山）",
                           "line": "統合券（スパ＋ウォーターパーク）US$24.60・スパ6時間 US$15.35・ナイトスパ（16:00〜）US$12.75・活動日の前まで無料キャンセル・海雲台LCT 3〜6階。",
                           "priced": True, "on": "23",
                           "warn": ("選択日のみ有効、変更は開始前まで。ウォーターパーク10:00〜18:00、インフィニティプール12:00〜17:00、屋外オアシスプールとウォータースライダーは冬季休業。"
                                    "帽子・アクアシューズ必須（レンタルまたは購入）、サンベッド・食事は別料金。All-Use券は4階レンタルショップへ12:00前に。"),
                           "cta": "日付を見て予約"},
        },
    },
    "zh-tw": {
        "head": "預訂夥伴",
        "note": ("【廣告】本頁含有聯盟行銷連結。K-TripKit 參與聯盟行銷，透過本頁連結完成的預訂或購買，"
                 "將由銷售方向 K-TripKit 支付佣金。您的支付金額不變。"),
        "top": "【廣告】本頁含有聯盟行銷連結，K-TripKit 會從中獲得佣金。",
        "checked": ("價格於 2026 年 12 月 18 日在 Klook 確認（USD，未含依日期加收的稅費）。"
                    "營業時間、取消條件與可用設施可能變動。"),
        "checked19": ("價格於 2026 年 12 月 19 日在 Klook 確認（USD，未含依日期加收的稅費）。"
                      "營業時間、取消條件與可用設施可能變動。"),
        "checked21": ("價格於 2026 年 12 月 21 日在 Klook 確認（USD，未含依日期加收的稅費）。"
                      "營業時間、取消條件與可用設施可能變動。"),
        "checked22": "價格於 2026 年 12 月 22 日在 Klook 確認（USD，未含依日期加收的稅費）。營業時間、取消條件與景點供應可能變動。",
        "checked23": "價格於 2026 年 12 月 23 日在 Klook 確認（USD，未含依日期加收的稅費）。營業時間、取消條件與景點供應可能變動。",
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
            "kps": {"name": "Klook Pass Seoul",
                    "line": "2 個景點 US$37.09・3 個 US$47.45・6 個 US$94.39・23 個景點可選（4 項升級），含首爾天空與 COEX 水族館・啟用前可全額退款。",
                    "priced": True, "warn": ("僅限外國護照。預訂後 30 天內完成第一次預約，之後 30 天內預約其餘景點；"
                             "每個景點限用一次，熱門景點最多可提前 60 天預約。"),
                    "cta": "比較票種"},
            "gyeongju": {"name": "釜山出發 慶州一日遊",
                         "line": "石窟庵路線 US$36.00・10–3 月路線 成人 US$50.55／兒童 US$49.05・含導遊與釜山往返接送・24 小時前免費取消。",
                         "priced": True, "warn": ("12–3 月請選 10–3 月方案（4–9 月方案此時無法預訂）。"
                                  "「釜山站 2 號出口」不是 KTX 站出口，請找 Lecirt 的牌子。"),
                         "cta": "選擇方案"},
            "blueline": {"name": "海雲台 Blueline Park 天空艙與海灘列車",
                         "line": "天空艙（單程・每艙）2 人 US$37.25・3 人 US$40.95・4 人 US$44.65・海灘列車 1 次 US$7.45 起・2 次 US$10.45・全區間 US$11.90・24 小時前免費取消。",
                         "priced": True, "on": "19",
                         "warn": ("12 月天空艙已售完（12 月 19 日確認：僅剩 2027 年 1 月 11–17 日）。"
                                  "天空艙與海灘列車是分開的票券。每艙最多 4 人，5 人需分成 2+3。"
                                  "遲到 30 分鐘以上可能拒絕搭乘且不退款。"
                                  "3/4 人天空艙的入場時間為預約時段前 30 分鐘（2 人方案為預約時間起 30 分鐘內）。3 歲以上付成人價。"),
                         "cta": "查看日期與價格"},
            "xthesky": {"name": "釜山 X the Sky（海雲台 LCT）",
                        "line": "US$14.10（原價 US$21.59）・成人 13 歲以上與兒童 3–12 歲同價・411.6 公尺 LCT 大樓 98–100 樓・每日 10:00–21:00（最後入場 20:30）・兌換前可全額退款。",
                        "priced": True, "on": "19",
                        "warn": ("X the Sky 僅限外國護照（韓國護照不可）。12 月 19–31 日皆為 US$14.10。"
                                 "兌換後或逾期不可退款；請在 Busan X the Sky Ticket Counter 換實體票。"
                                 "禁止外食與再次入場；36 個月以下出示證件免費。"),
                        "cta": "選擇日期"},
            "spaland": {"name": "釜山 Spa Land 新世界 Centum City 汗蒸幕",
                        "line": "US$14.99（原價 US$19.39）・18 種溫泉與 13 間汗蒸幕 4 小時入場・票券有效至 2027 年 9 月 30 日・每日 08:00–23:00（最後入場 22:00）・不可取消或退款。",
                        "priced": True, "on": "21",
                        "warn": ("全年齡同價。僅 2019 年以前出生（7 歲以上）可入場，2014–2019 年出生須由同性付費成人陪同。"
                                 "限用 4 小時，超時每小時 KRW 5,000。不可退款（未指定日期的開放票券）。"
                                 "地鐵 2 號線 Centum City 站 12 號出口，新世界百貨 Centum City 1 樓。"),
                        "cta": "查看票券"},
            "luge": {"name": "釜山 Skyline Luge 斜坡滑車",
                     "line": "[促銷] 5 趟 US$22.39・3 趟 US$26.85 起・4 趟 US$29.09・5 趟 US$31.29・含斜坡滑車與 SKYRIDE 纜椅・僅選定日期有效・兌換前可免費取消。",
                     "priced": True, "on": "21",
                     "warn": ("身高 110 公分以上付成人價、可單獨乘坐；85–110 公分須由付費成人（150 公分以上）陪同（陪同票僅現場販售）。"
                              "Klook 票券於現場兌換實體票，所有趟次須當日用完。"
                              "每日 10:00–18:00，最後入場為閉園前 30 分鐘（售票至閉園前 45 分鐘）。"
                              "部分賽道可能停用，當天請查官網。位於釜山機張。"),
                     "cta": "查看日期與票種"},
            "ktour": {"name": "K-Tour Pass（釜山）",
                      "line": "Busan 1 / Busan 2 同價 US$11.25・釜山 35 個景點擇 1 免費＋AREX 50% 優惠券（最高 KRW 6,000）＋往釜山火車或巴士 40% 折扣（最高 KRW 24,000），或 Korail Pass 折 KRW 24,000＋WOWPASS 卡＋50 家合作店家 5–40% 折扣・有效至 2026 年 12 月 31 日・僅限 Klook App 或手機網頁預訂。",
                      "priced": True, "on": "22",
                      "warn": ("僅限非韓國護照；全年齡同價，嬰幼兒計入人數。桌機網頁無法預訂。免費取消僅限任何福利使用、兌換或查詢前，之後不可退款。須出示即時條碼（截圖可能被拒）；WOWPASS 卡以 0 韓元餘額發行，請先儲值。Busan 1 與 Busan 2 價格相同。"),
                      "cta": "查看日期並預訂"},
            "xmas": {"name": "Christmas Village Busan 2026",
                     "line": "平日票 US$5.19（16:00–22:00）・聖誕季票 US$11.95（12 月 24–25 日，11:00–22:00）・活動 2026 年 11 月 26 日–12 月 25 日，海雲台 Busan Cinema Center・24 小時前可免費取消・僅限非韓國護照。",
                     "priced": True, "on": "22",
                     "warn": ("2026 年 12 月 25 日結束。Klook 的 Weekday 只顯示 12 月 23 日；12 月 24–25 日需買 Christmas Season 票。入場時出示預訂者姓名（不需換票、不查護照）。36 個月以下憑年齡證明免費。票券僅限所選日期，日期或選項可能無法更改。"),
                     "cta": "查看日期並預訂"},
            "lottebusan": {"name": "釜山樂天世界一日票",
                           "line": "一日票 US$25.35（原價 US$35.15）・僅限外國護照・不可取消退款・CookieRun 冬季活動至 2027 年 3 月 1 日・東海線奧西利亞站。",
                           "priced": True, "on": "23",
                           "warn": ("僅限外國護照，韓國護照不可入場且不退款。僅限所選日期，12 月 23–31 日皆為 US$25.35（1 月未開放）。週一至五 10:00–19:00、週六日 10:00–20:00。"
                                    "低於 5°C、雨量 5mm/h 以上或風速 15m/s 以上時設施停運。0–2 歲憑護照免費，3 歲以上按成人價。"),
                           "cta": "查看日期並預訂"},
            "clubdoasis": {"name": "CLUBD OASIS 釜山",
                           "line": "套票（汗蒸幕＋水上樂園）US$24.60・汗蒸幕 6 小時 US$15.35・夜間汗蒸幕（16:00 起）US$12.75・活動日前免費取消・海雲台 LCT 3–6 樓。",
                           "priced": True, "on": "23",
                           "warn": ("僅限所選日期，活動開始前可更改。水上樂園 10:00–18:00、無邊際泳池 12:00–17:00，戶外綠洲池與水滑梯冬季不開放。"
                                    "須戴帽子與穿水鞋（租借或購買），躺椅與餐飲另計。All-Use 票須在 12:00 前到 4 樓租借處。"),
                           "cta": "查看日期並預訂"},
        },
    },
    "zh-cn": {
        "head": "预订伙伴",
        "note": ("【广告】本页含有联盟营销链接。K-TripKit 参与联盟营销，通过本页链接完成的预订或购买，"
                 "将由销售方向 K-TripKit 支付佣金。您的支付金额不变。"),
        "top": "【广告】本页含有联盟营销链接，K-TripKit 会从中获得佣金。",
        "checked": ("价格于 2026 年 12 月 18 日在 Klook 确认（USD，未含按日期加收的税费）。"
                    "营业时间、取消条件与可用设施可能变动。"),
        "checked19": ("价格于 2026 年 12 月 19 日在 Klook 确认（USD，未含按日期加收的税费）。"
                      "营业时间、取消条件与可用设施可能变动。"),
        "checked21": ("价格于 2026 年 12 月 21 日在 Klook 确认（USD，未含按日期加收的税费）。"
                      "营业时间、取消条件与可用设施可能变动。"),
        "checked22": "价格于 2026 年 12 月 22 日在 Klook 确认（USD，未含按日期加收的税费）。营业时间、取消条件与景点供应可能变动。",
        "checked23": "价格于 2026 年 12 月 23 日在 Klook 确认（USD，未含按日期加收的税费）。营业时间、取消条件与景点供应可能变动。",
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
            "kps": {"name": "Klook Pass Seoul",
                    "line": "2 个景点 US$37.09・3 个 US$47.45・6 个 US$94.39・23 个景点可选（4 项升级），含首尔天空与 COEX 水族馆・启用前可全额退款。",
                    "priced": True, "warn": ("仅限外国护照。预订后 30 天内完成第一次预约，之后 30 天内预约其余景点；"
                             "每个景点限用一次，热门景点最多可提前 60 天预约。"),
                    "cta": "比较票种"},
            "gyeongju": {"name": "釜山出发 庆州一日游",
                         "line": "石窟庵路线 US$36.00・10–3 月路线 成人 US$50.55／儿童 US$49.05・含导游与釜山往返接送・24 小时前免费取消。",
                         "priced": True, "warn": ("12–3 月请选 10–3 月方案（4–9 月方案此时无法预订）。"
                                  "「釜山站 2 号出口」不是 KTX 站出口，请找 Lecirt 的牌子。"),
                         "cta": "选择方案"},
            "blueline": {"name": "海云台 Blueline Park 天空舱与海滩列车",
                         "line": "天空舱（单程・每舱）2 人 US$37.25・3 人 US$40.95・4 人 US$44.65・海滩列车 1 次 US$7.45 起・2 次 US$10.45・全区间 US$11.90・24 小时前免费取消。",
                         "priced": True, "on": "19",
                         "warn": ("12 月天空舱已售罄（12 月 19 日确认：仅剩 2027 年 1 月 11–17 日）。"
                                  "天空舱与海滩列车是分开的票券。每舱最多 4 人，5 人需分为 2+3。"
                                  "迟到 30 分钟以上可能拒绝登乘且不退款。"
                                  "3/4 人天空舱的入场时间为预约时段前 30 分钟（2 人方案为预约时间起 30 分钟内）。3 岁以上付成人价。"),
                         "cta": "查看日期与价格"},
            "xthesky": {"name": "釜山 X the Sky（海云台 LCT）",
                        "line": "US$14.10（原价 US$21.59）・成人 13 岁以上和儿童 3–12 岁同价・411.6 米 LCT 大厦 98–100 层・每日 10:00–21:00（最后入场 20:30）・兑换前可全额退款。",
                        "priced": True, "on": "19",
                        "warn": ("X the Sky 仅限外国护照（韩国护照不可）。12 月 19–31 日均为 US$14.10。"
                                 "兑换后或过期不可退款；请在 Busan X the Sky Ticket Counter 换实体票。"
                                 "禁止外带饮食和再次入场；36 个月以下出示证件免费。"),
                        "cta": "选择日期"},
            "spaland": {"name": "釜山 Spa Land 新世界 Centum City 汗蒸幕",
                        "line": "US$14.99（原价 US$19.39）・18 种温泉与 13 间汗蒸房 4 小时入场・票券有效至 2027 年 9 月 30 日・每日 08:00–23:00（最后入场 22:00）・不可取消或退款。",
                        "priced": True, "on": "21",
                        "warn": ("全年龄同价。仅 2019 年以前出生（7 岁以上）可入场，2014–2019 年出生须由同性付费成人陪同。"
                                 "限用 4 小时，超时每小时 KRW 5,000。不可退款（未指定日期的开放票券）。"
                                 "地铁 2 号线 Centum City 站 12 号出口，新世界百货 Centum City 1 楼。"),
                        "cta": "查看票券"},
            "luge": {"name": "釜山 Skyline Luge 斜坡滑车",
                     "line": "[促销] 5 趟 US$22.39・3 趟 US$26.85 起・4 趟 US$29.09・5 趟 US$31.29・含斜坡滑车与 SKYRIDE 缆椅・仅选定日期有效・兑换前可免费取消。",
                     "priced": True, "on": "21",
                     "warn": ("身高 110 厘米以上付成人价、可单独乘坐；85–110 厘米须由付费成人（150 厘米以上）陪同（陪同票仅现场出售）。"
                              "Klook 票券于现场兑换实体票，所有趟次须当日用完。"
                              "每日 10:00–18:00，最后入场为闭园前 30 分钟（售票至闭园前 45 分钟）。"
                              "部分赛道可能停用，当天请查官网。位于釜山机张。"),
                     "cta": "查看日期与票种"},
            "ktour": {"name": "K-Tour Pass（釜山）",
                      "line": "Busan 1 / Busan 2 同价 US$11.25·釜山 35 个景点任选 1 个免费＋AREX 50% 优惠券（最高 KRW 6,000）＋前往釜山火车或巴士 40% 折扣（最高 KRW 24,000），或 Korail Pass 减 KRW 24,000＋WOWPASS 卡＋50 家合作商家 5–40% 折扣·有效至 2026 年 12 月 31 日·仅限 Klook App 或手机网页预订。",
                      "priced": True, "on": "22",
                      "warn": ("仅限非韩国护照；全年龄同价，婴幼儿计入人数。桌面网页无法预订。免费取消仅限任何福利使用、兑换或查询前，之后不可退款。须出示实时条形码（截图可能被拒）；WOWPASS 卡以 0 韩元余额发行，请先充值。Busan 1 与 Busan 2 价格相同。"),
                      "cta": "查看日期并预订"},
            "xmas": {"name": "Christmas Village Busan 2026",
                     "line": "平日票 US$5.19（16:00–22:00）·圣诞季票 US$11.95（12 月 24–25 日，11:00–22:00）·活动 2026 年 11 月 26 日–12 月 25 日，海云台 Busan Cinema Center·24 小时前可免费取消·仅限非韩国护照。",
                     "priced": True, "on": "22",
                     "warn": ("2026 年 12 月 25 日结束。Klook 的 Weekday 只显示 12 月 23 日；12 月 24–25 日需买 Christmas Season 票。入场时出示预订者姓名（无需换票、不查护照）。36 个月以下凭年龄证明免费。票券仅限所选日期，日期或选项可能无法更改。"),
                     "cta": "查看日期并预订"},
            "lottebusan": {"name": "釜山乐天世界一日票",
                           "line": "一日票 US$25.35（原价 US$35.15）·仅限外国护照·不可取消退款·CookieRun 冬季活动至 2027 年 3 月 1 日·东海线奥西利亚站。",
                           "priced": True, "on": "23",
                           "warn": ("仅限外国护照，韩国护照无法入场且不退款。仅限所选日期，12 月 23–31 日均为 US$25.35（1 月未开放）。周一至五 10:00–19:00、周六日 10:00–20:00。"
                                    "低于 5°C、雨量 5mm/h 以上或风速 15m/s 以上时设施停运。0–2 岁凭护照免费，3 岁以上按成人价。"),
                           "cta": "查看日期并预订"},
            "clubdoasis": {"name": "CLUBD OASIS 釜山",
                           "line": "套票（汗蒸幕＋水上乐园）US$24.60·汗蒸幕 6 小时 US$15.35·夜间汗蒸幕（16:00 起）US$12.75·活动日前免费取消·海云台 LCT 3–6 层。",
                           "priced": True, "on": "23",
                           "warn": ("仅限所选日期，活动开始前可更改。水上乐园 10:00–18:00、无边泳池 12:00–17:00，户外绿洲池与水滑梯冬季不开放。"
                                    "须戴帽子和穿水鞋（租借或购买），躺椅与餐饮另计。All-Use 票须在 12:00 前到 4 楼租借处。"),
                           "cta": "查看日期并预订"},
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
        "checked19": ("가격은 2026년 12월 19일 Klook에서 확인한 USD 표시가(날짜별 세금 제외)입니다. "
                      "운영시간·취소 조건·운영 시설은 바뀔 수 있습니다."),
        "checked21": ("가격은 2026년 12월 21일 Klook에서 확인한 USD 표시가(날짜별 세금 제외)입니다. "
                      "운영시간·취소 조건·운영 시설은 바뀔 수 있습니다."),
        "checked22": "가격은 2026년 12월 22일 Klook에서 확인한 USD 표시가(날짜별 세금 제외)입니다. 운영 시간, 취소 조건, 명소 운영 여부는 달라질 수 있습니다.",
        "checked23": "가격은 2026년 12월 23일 Klook에서 확인한 USD 표시가(날짜별 세금 제외)입니다. 운영 시간, 취소 조건, 명소 운영 여부는 달라질 수 있습니다.",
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
            "kps": {"name": "클룩 패스 서울",
                    "line": "2개 어트랙션 US$37.09 · 3개 US$47.45 · 6개 US$94.39 · 서울스카이·코엑스 아쿠아리움 등 23곳 중 선택(프리미엄 4종) · 활성화 전 전액 환불.",
                    "priced": True, "warn": ("한국 여권 구매 불가. 예약 후 30일 안에 첫 예약(활성화), 이후 30일간 사용. "
                             "어트랙션 1곳 1회, 인기 곳은 최대 60일 전 예약."),
                    "cta": "패스 비교"},
            "gyeongju": {"name": "부산 출발 경주 1일 투어",
                         "line": "석굴암 패키지 US$36.00 · 10~3월 패키지 성인 US$50.55·아동 US$49.05 · 가이드·부산 왕복 차량 포함 · 24시간 전 전액 환불.",
                         "priced": True, "warn": ("12~3월 일정은 10~3월 패키지로 예약(4~9월 패키지는 예약 불가). "
                                  "'부산역 2번 출구'는 부산KTX역 2번 출구가 아니니 Lecirt 간판을 확인하세요."),
                         "cta": "패키지 고르기"},
            "blueline": {"name": "해운대 블루라인파크 스카이캡슐·해변열차",
                         "line": "스카이캡슐(편도·캡슐당) 2인 US$37.25 · 3인 US$40.95 · 4인 US$44.65 · 해변열차 1회 US$7.45부터 · 2회 US$10.45 · 전 구간 US$11.90 · 24시간 전 전액 환불.",
                         "priced": True, "on": "19",
                         "warn": ("12월 스카이캡슐은 매진(12월 19일 확인 기준 잔여는 2027년 1월 11~17일뿐). "
                                  "스카이캡슐과 해변열차는 서로 불포함인 별도 티켓. 캡슐은 최대 4인, 5인은 2+3으로 분리. "
                                  "30분 이상 지각하면 탑승 거절·환불 불가. "
                                  "3·4인 캡슐은 예약 시간 전 30분에 입장(2인은 선택 시각 기준 30분 이내). 3세 이상 성인 요금."),
                         "cta": "날짜·가격 보기"},
            "xthesky": {"name": "부산 엑스더스카이 (해운대 LCT)",
                        "line": "US$14.10 (정가 US$21.59) · 성인 13세 이상·아동 3~12세 동일가 · 411.6m LCT 타워 98~100층 · 매일 10:00~21:00(입장 마감 20:30) · 교환 전 전액 환불.",
                        "priced": True, "on": "19",
                        "warn": ("엑스더스카이는 한국 여권 사용 불가. 12월 19~31일 전일 US$14.10. "
                                 "교환 후·만료 후 환불 불가, Busan X the Sky Ticket Counter에서 실물 티켓으로 교환. "
                                 "외부 음식·음료 반입과 재입장 불가. 36개월 미만은 서류 지참 시 무료."),
                        "cta": "날짜 고르기"},
            "spaland": {"name": "부산 스파랜드 센텀시티",
                        "line": "US$14.99(정가 US$19.39) · 온천 18종·찜질방 13실 4시간 입장권 · 바우처 2027년 9월 30일까지 유효 · 매일 08:00~23:00(입장 마감 22:00) · 취소·환불 불가.",
                        "priced": True, "on": "21",
                        "warn": ("전 연령 동일가. 2019년생 이전(2026년 만 7세 이상)만 입장 가능, 2014~2019년생은 같은 성별 유료 성인 동반. "
                                 "4시간 이용, 초과 시 1시간당 KRW 5,000. 환불 불가(날짜 지정 없는 오픈형 바우처). "
                                 "지하철 2호선 센텀시티역 12번 출구, 신세계 센텀시티 1층."),
                        "cta": "입장권 보기"},
            "luge": {"name": "부산 스카이라인 루지",
                     "line": "[프로모션] 5회권 US$22.39 · 3회권 US$26.85부터 · 4회권 US$29.09 · 5회권 US$31.29 · 루지 + SKYRIDE(리프트) 포함 · 선택한 날짜에만 유효 · 교환 전 무료 취소.",
                     "priced": True, "on": "21",
                     "warn": ("키 110cm 이상은 성인 요금·단독 탑승, 85~110cm는 유료 성인(150cm 이상) 동반(동반권은 현장 판매만). "
                              "Klook 바우처를 현장에서 실물 티켓으로 교환, 모든 탑승은 당일 사용. "
                              "매일 10:00~18:00, 마지막 입장은 마감 30분 전(티켓 판매는 마감 45분 전). "
                              "일부 트랙은 휴장할 수 있으니 당일 공식 홈페이지 확인. 부산 기장."),
                     "cta": "날짜·권종 보기"},
            "ktour": {"name": "K-Tour Pass(부산)",
                      "line": "Busan 1·Busan 2 모두 US$11.25 · 부산 명소 35곳 중 1곳 무료 + AREX 50% 쿠폰(최대 KRW 6,000) + 부산행 기차·버스 40% 할인(최대 KRW 24,000) 또는 Korail Pass KRW 24,000 할인 + WOWPASS 카드 + 50곳 5~40% 할인 · 2026-12-31까지 유효 · Klook 앱 또는 모바일 웹에서만 예약.",
                      "priced": True, "on": "22",
                      "warn": ("한국 여권 불가, 전 연령 동일가(유아 포함 인원). 데스크톱 웹 예약 불가. 무료 취소는 혜택 사용·교환·조회 전까지만, 이후 환불 불가. 라이브 바코드 제시 필요(스크린샷 거부될 수 있음). WOWPASS 카드는 잔액 0원 발급, 먼저 충전. Busan 1과 Busan 2는 같은 가격."),
                      "cta": "날짜 보고 예약하기"},
            "xmas": {"name": "Christmas Village Busan 2026",
                     "line": "평일권 US$5.19(16:00~22:00) · 크리스마스 시즌권 US$11.95(12월 24~25일, 11:00~22:00) · 행사 2026-11-26~12-25, 해운대 Busan Cinema Center · 방문 24시간 전까지 무료 취소 · 한국 여권 불가.",
                     "priced": True, "on": "22",
                     "warn": ("2026-12-25 종료. Klook Weekday는 12월 23일만 표시, 24~25일은 Christmas Season권 필요. 입구에서 예약자 이름 제시(티켓 교환·여권 검사 없음). 36개월 미만은 나이 증빙 시 무료. 선택한 날짜에만 유효하며 날짜·옵션 변경은 안 될 수 있음."),
                     "cta": "날짜 보고 예약하기"},
            "lottebusan": {"name": "부산 롯데월드 어드벤처 1일권",
                           "line": "1일 패스 US$25.35(정가 US$35.15) · 외국 여권만 · 취소·환불 불가 · 쿠키런 겨울 이벤트 2027-03-01까지 · 기장 동해선 오시리아역.",
                           "priced": True, "on": "23",
                           "warn": ("외국 여권 소지자만 가능 — 한국 여권은 현장에서 입장 거부·환불 불가. 선택한 날짜에만 유효하며 12월 23~31일 모두 US$25.35(1월 달력 미노출). "
                                    "월~금 10:00~19:00, 토~일 10:00~20:00. 5℃ 미만·강우 5mm/h 이상·풍속 15m/s 초과 시 기구 운휴. 0~2세는 여권 증빙 시 무료, 3세 이상 성인 요금."),
                           "cta": "날짜 보고 예약하기"},
            "clubdoasis": {"name": "클럽디 오아시스 부산",
                           "line": "통합권(스파+워터파크) US$24.60 · 스파 6시간 US$15.35 · 나이트 스파(16:00~) US$12.75 · 활동일 전 무료 취소 · 해운대 LCT 3~6층.",
                           "priced": True, "on": "23",
                           "warn": ("선택한 날짜에만 유효, 변경은 활동 시작 전까지 가능. 워터파크 10:00~18:00, 인피니티풀 12:00~17:00, 야외 오아시스풀·아쿠아슬라이드는 겨울 미운영. "
                                    "모자·아쿠아슈즈 필수(대여·구매), 썬베드·식음료 별도. All-Use 티켓은 4층 렌탈숍에 12:00 전 방문."),
                           "cta": "날짜 보고 예약하기"},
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
    # The checked-date line sits only where a price is printed on the card: the
    # AREX and eSIM cards carry no figure, and those fares were checked on a
    # different day (content/booking.py CHECKED). An item can carry its own
    # check day ("on": "19" reads the `checked19` sentence), so a strip that
    # mixes 18 and 19 December cards prints one line per day it shows.
    lines: list[str] = []
    for k in keys:
        it = a["items"][k]
        if not it.get("priced"):
            continue
        sentence = a.get("checked" + it.get("on", "18")) or a.get("checked")
        if sentence and sentence not in lines:
            lines.append(sentence)
    warns = [a["items"][k].get("warn") for k in keys if a["items"][k].get("warn")]
    warn = f'<p class="tiny muted">{e(" ".join(warns))}</p>' if warns else ""
    src = "".join(f'<p class="tiny muted">{e(line)}</p>' for line in lines)
    return (f'<section class="{cls}" aria-label="{e(a["head"])}">'
            f'<p class="aff-h">{e(a["head"])}</p>'
            f'<div class="aff-grid">{"".join(cards)}</div>'
            f'{warn}'
            f'{src}'
            f'<p class="aff-note">{e(a["note"])}</p></section>')
