"""Booking blocks: a comparison table, the bookable link, and the disclosure.

Four gaps from the R16 audit (stay, shows, eSIM, airport transfer) are filled
here rather than with new pages. Every block carries the same four parts:

* a table with the numbers a traveller needs to choose (fares, minutes, plans)
* the link that actually books it (Travelpayouts marker 822742, site 617709)
* where the numbers came from, with the date they were checked
* the affiliate disclosure, in the page's language

Commission rates are our business terms, so they are never printed. Prices that
the partner controls carry a date and are re-checked before a rebuild; values we
could not verify are left out rather than guessed.

Checked 15 December 2026 against:
  AREX fares          https://www.airportrailroad.com/train/normal/fare
  AREX express        https://www.airportrailroad.com/train/express/introduce
  Airalo South Korea  https://www.airalo.com/south-korea-esim
  Klook AREX 1163     https://www.klook.com/en-US/activity/1163-…  US$8.59
  Klook NANTA 240     https://www.klook.com/en-US/activity/240-…   US$25.35
  Klook hotels        https://www.klook.com/en-US/destination/p50055701-hongdae/3-hotel/
                      https://www.klook.com/en-US/destination/p50001216-myeong-dong/3-hotel/
"""
from __future__ import annotations

import html
from urllib.parse import quote

from content import affiliate

CHECKED = "2026-12-15"

# Travelpayouts project "Ktripkit" (account 822742, site 617709).
# campaign 137 = Klook (p 4110), 541 = Airalo (p 8310).
def _tp(campaign: str, p: str, sub: str, target: str) -> str:
    return (f"https://tp.media/r?campaign_id={campaign}&marker=822742&p={p}"
            f"&sub_id={sub}&trs=617709&u={quote(target, safe='')}")


LINKS = {
    # Already issued in the Travelpayouts dashboard; kept as they are so the
    # existing click history stays on one sub_id.
    "esim": affiliate.LINKS["esim"],
    "arex": affiliate.LINKS["arex"],
    "seoul": affiliate.LINKS["seoul"],
    # New placements, one sub_id each (k1a/k1b stay, k2a/k2b shows, k5c bus).
    "hotels_hongdae": _tp("137", "4110", "k1a",
                          "https://www.klook.com/en-US/destination/p50055701-hongdae/3-hotel/"),
    "hotels_myeongdong": _tp("137", "4110", "k1b",
                             "https://www.klook.com/en-US/destination/p50001216-myeong-dong/3-hotel/"),
    "nanta": _tp("137", "4110", "k2a",
                 "https://www.klook.com/en-US/activity/240-nanta-show-seoul/"),
    "seoul_shows": _tp("137", "4110", "k2b",
                       "https://www.klook.com/en-US/destination/c13-seoul/1-things-to-do/"),
    "kal_bus": _tp("137", "4110", "k5c",
                   "https://www.klook.com/en-US/activity/1309-kal-limousine-bus-seoul/"),
    # R63 (K5 Variant B): the early button above the fold. Same product and same
    # campaign as "arex"; only the sub_id differs so both placements are
    # measured apart (Travelpayouts reports per sub_id).
    "arex_b": _tp("137", "4110", "arex_b",
                  "https://www.klook.com/en-US/activity/1163-airport-to-seoul-city-center-arex-train-incheon/"),
    # R85 (R84 A package, wave 1): the same Seoul shows product as k2b on the
    # four ticket-intent pages, moved up under the summary box. New sub_id so
    # the early position is measured against the k2b strip at the foot of the
    # K-POP hub (k2c is reserved by R61 and must not be reused).
    "seoul_shows_k2d": _tp("137", "4110", "k2d",
                           "https://www.klook.com/en-US/destination/c13-seoul/1-things-to-do/"),
}

# Not affiliate links: the seller (or operator) itself, and Korail.
URL_NOL = "https://world.nol.com/en"
URL_KORAIL = "https://www.korail.com/"
URL_AREX_FARE = "https://www.airportrailroad.com/train/normal/fare"
URL_AREX_EXPRESS = "https://www.airportrailroad.com/train/express/introduce"
URL_AIRALO = "https://www.airalo.com/south-korea-esim"
URL_KLOOK_HONGDAE = "https://www.klook.com/en-US/destination/p50055701-hongdae/3-hotel/"
URL_KLOOK_MYDONG = "https://www.klook.com/en-US/destination/p50001216-myeong-dong/3-hotel/"


def e(text: str) -> str:
    return html.escape(str(text), quote=True)


COPY = {
    "en": {
        "checked": "Checked 15 Dec 2026",
        "sources": "Sources",
        # --- stay (K1) ---
        "stay_h": "Where to stay — book it while you decide",
        "stay_sub": ("Both bases are on the airport line. These are the numbers that separate them; "
                     "nightly rates are live on Klook and change daily."),
        "stay_cols": ["Base", "Airport train", "Taxi (incl. tolls)", "Closer venues", "Hotels"],
        "stay_cta": "See hotels",
        "stay_note": ("Nightly rates seen on 15 Dec 2026: about US$90 for a 4.5-rated hotel near Hongdae "
                      "(US$90.28, Shilla Stay Mapo Hongdae) and US$93 near Myeongdong "
                      "(US$93.44, Travelodge Myeongdong City Hall). Most rooms can be cancelled free of charge — "
                      "check the rate's own terms before you pay."),
        # --- shows (K2) ---
        "shows_h": "Where to book the ticket",
        "shows_sub": ("Tickets sell on the show's own seller. Klook is for the nights you could not get one — "
                      "same week, instant confirmation, mobile voucher."),
        "shows_cols": ["Where", "Works from abroad", "Needs", "Fee"],
        "shows_note": ("NOL World is the seller itself: we do not sell tickets and take nothing on those links. "
                       "The Klook links here are affiliate links."),
        "shows_cta_nol": "Tickets on NOL World",
        "shows_cta_klook": "No ticket? NANTA in Myeongdong — US$25.35",
        "shows_cta_seoul": "Browse Seoul shows & tours",
        # --- eSIM (K3) ---
        "esim_h": "Stay connected — install the eSIM before you fly",
        "esim_sub": ("Airalo's Korea eSIM runs on SK's network. Install it at home, switch it on after landing, "
                     "and skip the SIM queue at the airport."),
        "esim_cols": ["Plan", "Data", "Price", "Per day*"],
        "esim_cta": "Get a Korea eSIM — from €10.50",
        "esim_note": ("*Per-day prices are ours (price ÷ days, rounded). 3-day plans start at €4.00 for data-only. "
                      "Check that your phone supports eSIM before buying; the price you pay is Airalo's own, "
                      "set in euros and converted by your card."),
        # --- airport (K5) ---
        "air_h": "Book the ride before you land",
        "air_sub": ("The express ticket is cheaper online than at the machine. The all-stop train needs no booking "
                    "at all — just tap a card."),
        "air_cols": ["Option", "Fare (adult)", "To Seoul Station", "Seat", "Booking"],
        "air_cta": "AREX Express ticket — US$8.59",
        "air_cta_bus": "Airport bus (KAL) — Klook",
        "air_cta_korail": "KTX · Korail Pass — official",
        "air_note": ("Klook's US$8.59 (15 Dec 2026) against ₩13,000 at the station — about ₩1,600 less, "
                     "same train and same 43 minutes; your card's exchange rate decides the exact figure. "
                     "The Climate Card cannot be used to board at the airport (you can only exit there with it)."),
        "air_line": "Airport leg is separate — the express needs a seat reservation, the all-stop just a tap.",
        "air_line_cta": "Book the airport express",
        "esim_line": "Landing without data? Install an eSIM before you fly.",
        "esim_line_cta": "See eSIM plans",
        # --- after the drop (K2-B) ---
        "drop_h": "After the drop",
        "drop_lines": ["Got a seat? A mobile QR or a ticket collected on site from one hour before the show — "
                       "the name must match your passport.",
                       "Missed it? Switch to the same week: NANTA runs daily in Myeongdong (90 min, no language barrier).",
                       "Check the last train for the venue in Concert venues before the show, not after it."],
        "drop_cta": "Open the booking page",
        "drop_cta2": "Or book tonight's show",
    },
    "es": {
        "checked": "Revisado el 15 dic 2026",
        "sources": "Fuentes",
        "stay_h": "Dónde dormir: reserva mientras decides",
        "stay_sub": ("Las dos zonas están en la línea del aeropuerto. Estos son los números que las separan; "
                     "las tarifas por noche están en vivo en Klook y cambian cada día."),
        "stay_cols": ["Zona", "Tren del aeropuerto", "Taxi (con peajes)", "Salas más cerca", "Hoteles"],
        "stay_cta": "Ver hoteles",
        "stay_note": ("Tarifas vistas el 15 dic 2026: unos US$90 por un hotel de 4,5 cerca de Hongdae "
                      "(US$90,28, Shilla Stay Mapo Hongdae) y US$93 en Myeongdong "
                      "(US$93,44, Travelodge Myeongdong City Hall). La mayoría se cancela gratis: "
                      "revisa las condiciones de tu tarifa antes de pagar."),
        "shows_h": "Dónde comprar la entrada",
        "shows_sub": ("Las entradas se venden en el vendedor oficial del concierto. Klook es para las noches en que "
                      "no conseguiste entrada: misma semana, confirmación inmediata, bono móvil."),
        "shows_cols": ["Dónde", "Sirve desde el extranjero", "Necesita", "Comisión"],
        "shows_note": ("NOL World es el propio vendedor: no vendemos entradas ni cobramos por esos enlaces. "
                       "Los enlaces a Klook de esta página son de afiliado."),
        "shows_cta_nol": "Entradas en NOL World",
        "shows_cta_klook": "¿Sin entrada? NANTA en Myeongdong — US$25,35",
        "shows_cta_seoul": "Ver espectáculos y tours en Seúl",
        "esim_h": "Conéctate: instala la eSIM antes de volar",
        "esim_sub": ("La eSIM de Corea de Airalo usa la red de SK. Instálala en casa, actívala al aterrizar "
                     "y sáltate la cola de SIM del aeropuerto."),
        "esim_cols": ["Plan", "Datos", "Precio", "Por día*"],
        "esim_cta": "eSIM de Corea — desde 10,50 €",
        "esim_note": ("*El precio por día es nuestro (precio ÷ días, redondeado). Hay planes solo de datos desde 4,00 €. "
                      "Comprueba que tu móvil admite eSIM antes de comprar; el precio es el de Airalo, en euros, "
                      "y tu tarjeta aplica el cambio."),
        "air_h": "Reserva el trayecto antes de aterrizar",
        "air_sub": ("El billete del exprés es más barato online que en la máquina. El tren con paradas no necesita "
                    "reserva: solo pasa la tarjeta."),
        "air_cols": ["Opción", "Tarifa (adulto)", "A Seoul Station", "Asiento", "Reserva"],
        "air_cta": "Billete AREX exprés — US$8,59",
        "air_cta_bus": "Bus del aeropuerto (KAL) — Klook",
        "air_cta_korail": "KTX · Korail Pass — oficial",
        "air_note": ("US$8,59 en Klook (15 dic 2026) frente a ₩13.000 en la estación: unos ₩1.600 menos, "
                     "mismo tren y mismos 43 minutos; el cambio de tu tarjeta decide la cifra exacta. "
                     "La Climate Card no sirve para subir en el aeropuerto (solo para salir allí)."),
        "air_line": ("El tramo del aeropuerto va aparte: el exprés necesita asiento reservado, "
                     "el tren con paradas solo un toque."),
        "air_line_cta": "Reservar el exprés",
        "esim_line": "¿Aterrizas sin datos? Instala una eSIM antes de volar.",
        "esim_line_cta": "Ver planes eSIM",
        "drop_h": "Después de la venta",
        "drop_lines": ["¿Tienes asiento? QR móvil o recogida en taquilla desde una hora antes: "
                       "el nombre debe coincidir con el pasaporte.",
                       "¿No lo conseguiste? Cambia a la misma semana: NANTA actúa a diario en Myeongdong "
                       "(90 min, sin barrera de idioma).",
                       "Mira el último tren de la sala en Concert venues antes del concierto, no después."],
        "drop_cta": "Abrir la página de venta",
        "drop_cta2": "O reserva el show de esta noche",
    },
    "id": {
        "checked": "Diperiksa 15 Des 2026",
        "sources": "Sumber",
        "stay_h": "Mau menginap di mana — pesan sambil memutuskan",
        "stay_sub": ("Kedua area ada di jalur bandara. Ini angka yang membedakannya; tarif per malam "
                     "tampil langsung di Klook dan berubah tiap hari."),
        "stay_cols": ["Area", "Kereta bandara", "Taksi (termasuk tol)", "Venue terdekat", "Hotel"],
        "stay_cta": "Lihat hotel",
        "stay_note": ("Tarif yang terlihat pada 15 Des 2026: sekitar US$90 untuk hotel rating 4,5 dekat Hongdae "
                      "(US$90,28, Shilla Stay Mapo Hongdae) dan US$93 di Myeongdong "
                      "(US$93,44, Travelodge Myeongdong City Hall). Sebagian besar bisa dibatalkan gratis — "
                      "periksa ketentuan tarifnya sebelum membayar."),
        "shows_h": "Di mana membeli tiket",
        "shows_sub": ("Tiket dijual oleh penjual resmi konsernya. Klook untuk malam ketika tiket tidak dapat — "
                      "minggu yang sama, konfirmasi instan, voucher seluler."),
        "shows_cols": ["Di mana", "Bisa dari luar negeri", "Perlu", "Biaya"],
        "shows_note": ("NOL World adalah penjualnya sendiri: kami tidak menjual tiket dan tidak mengambil apa pun "
                       "dari tautan itu. Tautan Klook di halaman ini adalah tautan afiliasi."),
        "shows_cta_nol": "Tiket di NOL World",
        "shows_cta_klook": "Tidak dapat tiket? NANTA di Myeongdong — US$25,35",
        "shows_cta_seoul": "Lihat pertunjukan & tur Seoul",
        "esim_h": "Tetap terhubung — pasang eSIM sebelum terbang",
        "esim_sub": ("eSIM Korea dari Airalo memakai jaringan SK. Pasang di rumah, aktifkan setelah mendarat, "
                     "dan lewati antrean SIM di bandara."),
        "esim_cols": ["Paket", "Data", "Harga", "Per hari*"],
        "esim_cta": "eSIM Korea — mulai €10,50",
        "esim_note": ("*Harga per hari kami hitung sendiri (harga ÷ hari, dibulatkan). Paket data saja mulai €4,00. "
                      "Pastikan ponselmu mendukung eSIM sebelum membeli; harga mengikuti Airalo dalam euro "
                      "dan kartumu yang mengonversi."),
        "air_h": "Pesan perjalanan sebelum mendarat",
        "air_sub": ("Tiket ekspres lebih murah online daripada di mesin. Kereta biasa tidak perlu dipesan: "
                    "cukup tap kartu."),
        "air_cols": ["Pilihan", "Tarif (dewasa)", "Ke Seoul Station", "Kursi", "Pemesanan"],
        "air_cta": "Tiket AREX Ekspres — US$8,59",
        "air_cta_bus": "Bus bandara (KAL) — Klook",
        "air_cta_korail": "KTX · Korail Pass — resmi",
        "air_note": ("US$8,59 di Klook (15 Des 2026) dibanding ₩13.000 di stasiun — sekitar ₩1.600 lebih murah, "
                     "kereta dan 43 menit yang sama; kurs kartumu menentukan angka pastinya. "
                     "Climate Card tidak bisa dipakai naik di bandara (hanya untuk keluar di sana)."),
        "air_line": ("Segmen bandara terpisah: ekspres perlu kursi dipesan, kereta biasa cukup tap."),
        "air_line_cta": "Pesan ekspres bandara",
        "esim_line": "Mendarat tanpa data? Pasang eSIM sebelum terbang.",
        "esim_line_cta": "Lihat paket eSIM",
        "drop_h": "Setelah penjualan dibuka",
        "drop_lines": ["Dapat kursi? QR seluler atau tiket diambil di lokasi mulai satu jam sebelum acara — "
                       "nama harus sama dengan paspor.",
                       "Tidak dapat? Pindah ke minggu yang sama: NANTA tampil tiap hari di Myeongdong "
                       "(90 menit, tanpa hambatan bahasa).",
                       "Cek kereta terakhir ke venue di Concert venues sebelum acara, bukan sesudahnya."],
        "drop_cta": "Buka halaman pemesanan",
        "drop_cta2": "Atau pesan pertunjukan malam ini",
    },
    "ja": {
        "checked": "2026年12月15日確認",
        "sources": "出典",
        "stay_h": "泊まる場所 — 決めながら予約",
        "stay_sub": ("どちらも空港線沿いです。両者を分ける数字はこれで、1泊料金はKlookで最新のものが表示され毎日変わります。"),
        "stay_cols": ["拠点", "空港鉄道", "タクシー（通行料込）", "近い会場", "ホテル"],
        "stay_cta": "ホテルを見る",
        "stay_note": ("2026年12月15日に確認した1泊料金の例：弘大そばの4.5評価ホテルが約US$90"
                      "（US$90.28、Shilla Stay Mapo Hongdae）、明洞がUS$93"
                      "（US$93.44、Travelodge Myeongdong City Hall）。多くは無料キャンセル可ですが、"
                      "支払い前に料金プラン自体の条件をご確認ください。"),
        "shows_h": "チケットはどこで買うか",
        "shows_sub": ("チケットは公演の正規販売元で売ります。Klookは取れなかった夜のため——同じ週、即時確定、"
                      "モバイルバウチャー。"),
        "shows_cols": ["販売元", "海外から可", "必要なもの", "手数料"],
        "shows_note": ("NOL Worldは販売元そのものです。当サイトはチケットを販売せず、このリンクから手数料も受け取りません。"
                       "このページのKlookリンクはアフィリエイトリンクです。"),
        "shows_cta_nol": "NOL Worldでチケット",
        "shows_cta_klook": "取れなかったら NANTA 明洞 — US$25.35",
        "shows_cta_seoul": "ソウルの公演・ツアーを見る",
        "esim_h": "つながる準備 — 出発前にeSIMを設定",
        "esim_sub": ("Airaloの韓国eSIMはSKのネットワーク。自宅で設定し、着陸後にオンにすれば、"
                     "空港のSIMカウンターに並ばずに済みます。"),
        "esim_cols": ["プラン", "データ", "料金", "1日あたり*"],
        "esim_cta": "韓国eSIM — €10.50から",
        "esim_note": ("*1日あたりは当サイトの計算（料金÷日数、四捨五入）。データ専用プランは€4.00から。"
                      "購入前に端末がeSIM対応かご確認ください。料金はAiraloのユーロ建てで、"
                      "換算はカード会社によります。"),
        "air_h": "着陸前に移動手段を予約",
        "air_sub": ("直通列車の切符は券売機よりオンラインが安い。一般列車は予約不要——カードをタッチするだけです。"),
        "air_cols": ["手段", "運賃（大人）", "ソウル駅まで", "座席", "予約"],
        "air_cta": "AREX直通チケット — US$8.59",
        "air_cta_bus": "空港バス（KAL）— Klook",
        "air_cta_korail": "KTX・Korail Pass — 公式",
        "air_note": ("KlookのUS$8.59（2026年12月15日）に対し駅では₩13,000——約₩1,600安く、列車も43分も同じです。"
                     "実際の金額はカードの換算レートで決まります。Climate Cardは空港では乗車に使えません"
                     "（空港では降車のみ）。"),
        "air_line": "空港区間は別扱い——直通は座席予約が必要、一般列車はタッチのみ。",
        "air_line_cta": "空港直通を予約",
        "esim_line": "データなしで到着？ 出発前にeSIMを設定。",
        "esim_line_cta": "eSIMプランを見る",
        "drop_h": "発売後どうするか",
        "drop_lines": ["席が取れたら：モバイルQR、または公演1時間前から現地発券。氏名はパスポートと一致が必要です。",
                       "取れなかったら：同じ週に切り替え。NANTAは明洞で毎日上演（90分、言葉の壁なし）。",
                       "会場の終電は公演前にConcert venuesで確認を。終演後では遅いです。"],
        "drop_cta": "予約ページを開く",
        "drop_cta2": "今夜の公演を予約する",
    },
    "zh-tw": {
        "checked": "2026年12月15日確認",
        "sources": "來源",
        "stay_h": "住哪裡 — 一邊決定一邊訂房",
        "stay_sub": ("兩個地區都在機場線上。以下是分開兩者的數字；每晚房價由 Klook 即時顯示，每天變動。"),
        "stay_cols": ["地區", "機場鐵道", "計程車（含過路費）", "較近場館", "飯店"],
        "stay_cta": "查看飯店",
        "stay_note": ("2026 年 12 月 15 日看到的房價：弘大附近 4.5 評分飯店約 US$90"
                      "（US$90.28，Shilla Stay Mapo Hongdae），明洞 US$93"
                      "（US$93.44，Travelodge Myeongdong City Hall）。多數可免費取消，"
                      "付款前請確認該房價方案本身的條件。"),
        "shows_h": "票在哪裡買",
        "shows_sub": ("門票由演出官方售票方販售。Klook 是給買不到票的晚上——同一週、即時確認、電子憑證。"),
        "shows_cols": ["通路", "海外可用", "需要", "手續費"],
        "shows_note": ("NOL World 本身就是售票方：我們不賣票，也不從這些連結收取任何費用。"
                       "本頁的 Klook 連結為聯盟連結。"),
        "shows_cta_nol": "在 NOL World 購票",
        "shows_cta_klook": "買不到票？明洞 NANTA — US$25.35",
        "shows_cta_seoul": "瀏覽首爾演出與行程",
        "esim_h": "保持連線 — 出發前先裝好 eSIM",
        "esim_sub": ("Airalo 的韓國 eSIM 使用 SK 網路。在家安裝、落地後開啟，就不必在機場排 SIM 卡。"),
        "esim_cols": ["方案", "流量", "價格", "每日*"],
        "esim_cta": "韓國 eSIM — €10.50 起",
        "esim_note": ("*每日價格為本站計算（價格 ÷ 天數，四捨五入）。純上網方案 €4.00 起。"
                      "購買前請確認手機支援 eSIM；價格為 Airalo 的歐元定價，換算依你的卡片。"),
        "air_h": "落地前先訂好交通",
        "air_sub": ("直達列車票在線上比售票機便宜。一般列車完全不必預訂——刷卡即可。"),
        "air_cols": ["方式", "票價（成人）", "到首爾站", "座位", "預訂"],
        "air_cta": "AREX 直達票 — US$8.59",
        "air_cta_bus": "機場巴士（KAL）— Klook",
        "air_cta_korail": "KTX・Korail Pass — 官方",
        "air_note": ("Klook 的 US$8.59（2026-12-15）對比車站 ₩13,000——便宜約 ₩1,600，同一班車、同樣 43 分鐘；"
                     "實際金額依你的卡片匯率。Climate Card 不能在機場上車（只能在機場下車）。"),
        "air_line": "機場這一段獨立處理——直達需訂位，一般列車刷卡即可。",
        "air_line_cta": "預訂機場直達",
        "esim_line": "落地沒網路？出發前先裝 eSIM。",
        "esim_line_cta": "查看 eSIM 方案",
        "drop_h": "開賣之後",
        "drop_lines": ["買到座位？演出前一小時起可用手機 QR 或現場取票，姓名須與護照一致。",
                       "沒買到？改到同一週：NANTA 在明洞每天演出（90 分鐘，無語言障礙）。",
                       "場館末班車請在演出前用 Concert venues 查，不要等散場才查。"],
        "drop_cta": "開啟購票頁",
        "drop_cta2": "或預訂今晚的演出",
    },
    "zh-cn": {
        "checked": "2026年12月15日确认",
        "sources": "来源",
        "stay_h": "住哪里 — 一边决定一边订房",
        "stay_sub": ("两个区域都在机场线上。以下是区分两者的数字；每晚房价由 Klook 实时显示，每天变动。"),
        "stay_cols": ["区域", "机场铁道", "出租车（含过路费）", "较近场馆", "酒店"],
        "stay_cta": "查看酒店",
        "stay_note": ("2026 年 12 月 15 日看到的房价：弘大附近 4.5 分酒店约 US$90"
                      "（US$90.28，Shilla Stay Mapo Hongdae），明洞 US$93"
                      "（US$93.44，Travelodge Myeongdong City Hall）。多数可免费取消，"
                      "付款前请确认该房价方案本身的条件。"),
        "shows_h": "票在哪里买",
        "shows_sub": ("门票由演出官方售票方销售。Klook 是买不到票时的选择——同一周、即时确认、电子凭证。"),
        "shows_cols": ["渠道", "海外可用", "需要", "手续费"],
        "shows_note": ("NOL World 本身就是售票方：我们不售票，也不从这些链接取得任何费用。"
                       "本页的 Klook 链接为联盟链接。"),
        "shows_cta_nol": "在 NOL World 购票",
        "shows_cta_klook": "买不到票？明洞 NANTA — US$25.35",
        "shows_cta_seoul": "浏览首尔演出与行程",
        "esim_h": "保持联网 — 出发前装好 eSIM",
        "esim_sub": ("Airalo 的韩国 eSIM 使用 SK 网络。在家安装、落地后开启，就不必在机场排 SIM 卡。"),
        "esim_cols": ["套餐", "流量", "价格", "每日*"],
        "esim_cta": "韩国 eSIM — €10.50 起",
        "esim_note": ("*每日价格由本站计算（价格 ÷ 天数，四舍五入）。纯流量套餐 €4.00 起。"
                      "购买前请确认手机支持 eSIM；价格为 Airalo 的欧元定价，换算取决于你的银行卡。"),
        "air_h": "落地前先订好交通",
        "air_sub": ("直达列车票在线比售票机便宜。普通列车完全不用预订——刷卡即可。"),
        "air_cols": ["方式", "票价（成人）", "到首尔站", "座位", "预订"],
        "air_cta": "AREX 直达票 — US$8.59",
        "air_cta_bus": "机场巴士（KAL）— Klook",
        "air_cta_korail": "KTX・Korail Pass — 官方",
        "air_note": ("Klook 的 US$8.59（2026-12-15）对比车站 ₩13,000——便宜约 ₩1,600，同一班车、同样 43 分钟；"
                     "实际金额取决于你的银行卡汇率。Climate Card 不能在机场上车（只能在机场下车）。"),
        "air_line": "机场这一段单独处理——直达需订座，普通列车刷卡即可。",
        "air_line_cta": "预订机场直达",
        "esim_line": "落地没网络？出发前先装 eSIM。",
        "esim_line_cta": "查看 eSIM 套餐",
        "drop_h": "开票之后",
        "drop_lines": ["买到座位？演出前一小时起可用手机 QR 或现场取票，姓名须与护照一致。",
                       "没买到？改到同一周：NANTA 在明洞每天演出（90 分钟，无语言障碍）。",
                       "场馆末班车请在演出前用 Concert venues 查，不要等散场才查。"],
        "drop_cta": "打开购票页",
        "drop_cta2": "或预订今晚的演出",
    },
    "ko": {
        "checked": "2026년 12월 15일 확인",
        "sources": "출처",
        "stay_h": "어디에 묵을까 — 정하는 동안 바로 예약",
        "stay_sub": ("두 지역 모두 공항철도 노선 위에 있습니다. 둘을 가르는 숫자는 아래와 같고, 1박 요금은 Klook에서 "
                     "실시간으로 보이며 매일 바뀝니다."),
        "stay_cols": ["지역", "공항철도", "택시(통행료 포함)", "가까운 공연장", "호텔"],
        "stay_cta": "호텔 보기",
        "stay_note": ("2026년 12월 15일에 확인한 1박 요금 예: 홍대 인근 4.5점 호텔 약 US$90"
                      "(US$90.28, Shilla Stay Mapo Hongdae), 명동 US$93"
                      "(US$93.44, Travelodge Myeongdong City Hall). 대부분 무료 취소가 되지만 결제 전에 "
                      "해당 요금제 자체의 조건을 확인하세요."),
        "shows_h": "티켓은 어디서 사나",
        "shows_sub": ("티켓은 공연의 공식 판매처에서 팝니다. Klook은 티켓을 못 잡았을 때 쓰는 쪽입니다 — 같은 주, "
                      "즉시 확정, 모바일 바우처."),
        "shows_cols": ["판매처", "해외에서 가능", "필요한 것", "수수료"],
        "shows_note": ("NOL World는 판매처 자체입니다. K-TripKit은 티켓을 팔지 않고 그 링크에서 아무것도 받지 않습니다. "
                       "이 페이지의 Klook 링크는 제휴 링크입니다."),
        "shows_cta_nol": "NOL World에서 티켓",
        "shows_cta_klook": "티켓 못 잡았으면 명동 NANTA — US$25.35",
        "shows_cta_seoul": "서울 공연·투어 보기",
        "esim_h": "연결 준비 — 출발 전에 eSIM 설치",
        "esim_sub": ("Airalo의 한국 eSIM은 SK 네트워크를 씁니다. 집에서 설치하고 도착 후 켜면 공항 SIM 줄을 "
                     "서지 않아도 됩니다."),
        "esim_cols": ["요금제", "데이터", "가격", "1일*"],
        "esim_cta": "한국 eSIM — €10.50부터",
        "esim_note": ("*1일 가격은 저희가 계산한 값(가격 ÷ 일수, 반올림)입니다. 데이터 전용 요금제는 €4.00부터. "
                      "구매 전 기기가 eSIM을 지원하는지 확인하세요. 가격은 Airalo의 유로 기준이며 환산은 카드사가 합니다."),
        "air_h": "착륙 전에 이동 수단을 예약하세요",
        "air_sub": ("직통열차 승차권은 발매기보다 온라인이 쌉니다. 일반열차는 예약이 아예 필요 없습니다 — "
                    "카드만 태그하면 됩니다."),
        "air_cols": ["수단", "운임(성인)", "서울역까지", "좌석", "예약"],
        "air_cta": "AREX 직통권 — US$8.59",
        "air_cta_bus": "공항버스(KAL) — Klook",
        "air_cta_korail": "KTX·Korail Pass — 공식",
        "air_note": ("Klook US$8.59(2026-12-15) 대비 역 판매 ₩13,000 — 약 ₩1,600 싸고, 같은 열차에 43분도 같습니다. "
                     "실제 금액은 카드 환율에 따라 달라집니다. Climate Card는 공항에서 탑승할 수 없습니다"
                     "(공항에서는 하차만 가능)."),
        "air_line": "공항 구간은 따로 챙기세요 — 직통은 좌석 예약이 필요하고, 일반열차는 태그만 하면 됩니다.",
        "air_line_cta": "공항 직통 예약",
        "esim_line": "데이터 없이 도착하나요? 출발 전에 eSIM을 설치하세요.",
        "esim_line_cta": "eSIM 요금 보기",
        "drop_h": "티켓 오픈 이후",
        "drop_lines": ["좌석을 잡았으면 모바일 QR 또는 공연 1시간 전부터 현장 발권. 이름이 여권과 같아야 합니다.",
                       "못 잡았으면 같은 주로 바꾸세요. NANTA는 명동에서 매일 공연합니다(90분, 언어 장벽 없음).",
                       "공연장 막차는 공연 전에 Concert venues에서 확인하세요. 끝난 뒤에는 늦습니다."],
        "drop_cta": "예매 페이지 열기",
        "drop_cta2": "오늘 밤 공연 예약",
    },
}

# Table rows keep the measured values in one place. Strings that carry a
# district or product name are swapped per language by the *_ROWS builders.
STAY_ROWS = [
    # (base key, train, taxi, venues)
    ("hongdae", "55 min", "₩55,000–65,000", "Gocheok 35 · World Cup 25"),
    ("myeongdong", "70 min", "₩65,000–75,000", "Jamsil 40 · KSPO 50"),
]
BASE_NAMES = {
    "en": {"hongdae": "Hongdae", "myeongdong": "Myeongdong"},
    "es": {"hongdae": "Hongdae", "myeongdong": "Myeongdong"},
    "id": {"hongdae": "Hongdae", "myeongdong": "Myeongdong"},
    "ja": {"hongdae": "弘大", "myeongdong": "明洞"},
    "zh-tw": {"hongdae": "弘大", "myeongdong": "明洞"},
    "zh-cn": {"hongdae": "弘大", "myeongdong": "明洞"},
    "ko": {"hongdae": "홍대", "myeongdong": "명동"},
}
VENUE_NAMES = {
    "en": {"hongdae": "Gocheok 35 · World Cup 25", "myeongdong": "Jamsil 40 · KSPO 50"},
    "es": {"hongdae": "Gocheok 35 · World Cup 25", "myeongdong": "Jamsil 40 · KSPO 50"},
    "id": {"hongdae": "Gocheok 35 · World Cup 25", "myeongdong": "Jamsil 40 · KSPO 50"},
    "ja": {"hongdae": "高尺 35 · W杯 25", "myeongdong": "蠶室 40 · KSPO 50"},
    "zh-tw": {"hongdae": "高尺 35 · 世界盃 25", "myeongdong": "蠶室 40 · KSPO 50"},
    "zh-cn": {"hongdae": "高尺 35 · 世界杯 25", "myeongdong": "蚕室 40 · KSPO 50"},
    "ko": {"hongdae": "고척 35 · 월드컵 25", "myeongdong": "잠실 40 · KSPO 50"},
}

ESIM_PLANS = [
    ("3", "€10.50", "€3.50"),
    ("5", "€16.50", "€3.30"),
    ("7", "€21.00", "€3.00"),
    ("10", "€28.00", "€2.80"),
    ("15", "€37.50", "€2.50"),
    ("30", "€56.50", "€1.88"),
]

AIRPORT_ROWS = {
    "en": [
        ("AREX Express", "₩13,000 <span class=\"muted\">(child ₩9,500)</span>", "43 min <span class=\"muted\">(T2 51)</span>", "Reserved", "Klook US$8.59"),
        ("AREX all-stop", "₩4,750 <span class=\"muted\">T1</span> / ₩5,350 <span class=\"muted\">T2</span>", "59–66 min", "Free seating", "No booking — tap a card"),
        ("Limousine bus (6015)", "≈₩17,000", "≈80 min", "Seat", "Klook (KAL)"),
        ("Taxi (to Myeongdong)", "₩65,000–75,000", "≈65 min", "—", "Meter"),
    ],
    "es": [
        ("AREX exprés", "₩13.000 <span class=\"muted\">(niño ₩9.500)</span>", "43 min <span class=\"muted\">(T2 51)</span>", "Reservado", "Klook US$8,59"),
        ("AREX con paradas", "₩4.750 <span class=\"muted\">T1</span> / ₩5.350 <span class=\"muted\">T2</span>", "59–66 min", "Libre", "Sin reserva: pasa la tarjeta"),
        ("Bus lanzadera (6015)", "≈₩17.000", "≈80 min", "Asiento", "Klook (KAL)"),
        ("Taxi (a Myeongdong)", "₩65.000–75.000", "≈65 min", "—", "Taxímetro"),
    ],
    "id": [
        ("AREX Ekspres", "₩13.000 <span class=\"muted\">(anak ₩9.500)</span>", "43 mnt <span class=\"muted\">(T2 51)</span>", "Dipesan", "Klook US$8,59"),
        ("AREX biasa", "₩4.750 <span class=\"muted\">T1</span> / ₩5.350 <span class=\"muted\">T2</span>", "59–66 mnt", "Bebas", "Tanpa pesan — tap kartu"),
        ("Bus limusin (6015)", "≈₩17.000", "≈80 mnt", "Kursi", "Klook (KAL)"),
        ("Taksi (ke Myeongdong)", "₩65.000–75.000", "≈65 mnt", "—", "Argo"),
    ],
    "ja": [
        ("AREX 直通", "₩13,000 <span class=\"muted\">(子ども ₩9,500)</span>", "43分 <span class=\"muted\">(T2 51)</span>", "全席指定", "Klook US$8.59"),
        ("AREX 一般", "₩4,750 <span class=\"muted\">T1</span> / ₩5,350 <span class=\"muted\">T2</span>", "59–66分", "自由席", "予約不要 — タッチのみ"),
        ("リムジンバス (6015)", "≈₩17,000", "≈80分", "座席", "Klook (KAL)"),
        ("タクシー（明洞まで）", "₩65,000–75,000", "≈65分", "—", "メーター"),
    ],
    "zh-tw": [
        ("AREX 直達", "₩13,000 <span class=\"muted\">（兒童 ₩9,500）</span>", "43 分 <span class=\"muted\">(T2 51)</span>", "全車對號", "Klook US$8.59"),
        ("AREX 一般", "₩4,750 <span class=\"muted\">T1</span> / ₩5,350 <span class=\"muted\">T2</span>", "59–66 分", "自由座", "免預訂 — 刷卡即可"),
        ("利木津巴士 (6015)", "≈₩17,000", "≈80 分", "座位", "Klook (KAL)"),
        ("計程車（到明洞）", "₩65,000–75,000", "≈65 分", "—", "跳表"),
    ],
    "zh-cn": [
        ("AREX 直达", "₩13,000 <span class=\"muted\">（儿童 ₩9,500）</span>", "43 分 <span class=\"muted\">(T2 51)</span>", "全车对号", "Klook US$8.59"),
        ("AREX 普通", "₩4,750 <span class=\"muted\">T1</span> / ₩5,350 <span class=\"muted\">T2</span>", "59–66 分", "自由座", "无需预订 — 刷卡即可"),
        ("机场巴士 (6015)", "≈₩17,000", "≈80 分", "座位", "Klook (KAL)"),
        ("出租车（到明洞）", "₩65,000–75,000", "≈65 分", "—", "打表"),
    ],
    "ko": [
        ("AREX 직통", "₩13,000 <span class=\"muted\">(어린이 ₩9,500)</span>", "43분 <span class=\"muted\">(T2 51)</span>", "전 좌석 지정", "Klook US$8.59"),
        ("AREX 일반", "₩4,750 <span class=\"muted\">T1</span> / ₩5,350 <span class=\"muted\">T2</span>", "59–66분", "자유석", "예약 없음 — 카드 태그"),
        ("리무진버스 (6015)", "≈₩17,000", "≈80분", "좌석", "Klook (KAL)"),
        ("택시 (명동까지)", "₩65,000–75,000", "≈65분", "—", "미터"),
    ],
}

SHOWS_ROWS = {
    "en": [
        ("NOL World", "Yes — Visa/Mastercard/AMEX/JCB/UnionPay issued abroad", "Passport name, one queue number per account", "₩8,000 a ticket"),
        ("Melon Ticket · YES24", "Sometimes — Korean ID or number is often required", "Korean account", "—"),
        ("Klook shows & tours", "Yes — instant confirmation", "Card; mobile voucher", "—"),
    ],
    "es": [
        ("NOL World", "Sí — Visa/Mastercard/AMEX/JCB/UnionPay emitidas fuera", "Nombre del pasaporte, un número de cola por cuenta", "₩8.000 por entrada"),
        ("Melon Ticket · YES24", "A veces — suele pedir identificación o número coreano", "Cuenta coreana", "—"),
        ("Espectáculos en Klook", "Sí — confirmación inmediata", "Tarjeta; bono móvil", "—"),
    ],
    "id": [
        ("NOL World", "Ya — Visa/Mastercard/AMEX/JCB/UnionPay terbitan luar", "Nama paspor, satu nomor antre per akun", "₩8.000 per tiket"),
        ("Melon Ticket · YES24", "Kadang — sering minta ID atau nomor Korea", "Akun Korea", "—"),
        ("Pertunjukan di Klook", "Ya — konfirmasi instan", "Kartu; voucher seluler", "—"),
    ],
    "ja": [
        ("NOL World", "可 — 海外発行のVisa/Mastercard/AMEX/JCB/UnionPay", "パスポート氏名、待機番号は1アカウント1つ", "1枚 ₩8,000"),
        ("Melon Ticket・YES24", "場合による — 韓国の本人確認や番号が必要なことが多い", "韓国のアカウント", "—"),
        ("Klook の公演・ツアー", "可 — 即時確定", "カード、モバイルバウチャー", "—"),
    ],
    "zh-tw": [
        ("NOL World", "可以 — 海外發行的 Visa/Mastercard/AMEX/JCB/UnionPay", "護照姓名，一個帳號一個排隊號碼", "每張 ₩8,000"),
        ("Melon Ticket・YES24", "視情況 — 常需韓國身分認證或號碼", "韓國帳號", "—"),
        ("Klook 演出與行程", "可以 — 即時確認", "信用卡、電子憑證", "—"),
    ],
    "zh-cn": [
        ("NOL World", "可以 — 境外发行的 Visa/Mastercard/AMEX/JCB/UnionPay", "护照姓名，一个账号一个排队号", "每张 ₩8,000"),
        ("Melon Ticket・YES24", "视情况 — 常需韩国实名认证或号码", "韩国账号", "—"),
        ("Klook 演出与行程", "可以 — 即时确认", "银行卡、电子凭证", "—"),
    ],
    "ko": [
        ("NOL World", "가능 — 해외 발급 Visa/Mastercard/AMEX/JCB/UnionPay", "여권 이름, 대기 번호는 계정당 하나", "장당 ₩8,000"),
        ("멜론티켓·YES24", "경우에 따라 — 한국 본인인증·번호 요구가 많음", "한국 계정", "—"),
        ("Klook 공연·투어", "가능 — 즉시 확정", "카드, 모바일 바우처", "—"),
    ],
}


def _c(lang: str) -> dict:
    return COPY.get(lang) or COPY["en"]


def _table(headers, rows, first_is_link: bool = False) -> str:
    head = "".join(f'<th scope="col">{h}</th>' if not h.startswith("_num:") else
                   f'<th scope="col" class="num">{h[5:]}</th>' for h in headers)
    body = []
    for row in rows:
        cells = "".join(f"<td>{c}</td>" for c in row)
        body.append(f"<tr>{cells}</tr>")
    return (f'<div class="table-wrap"><table class="data book-tbl">'
            f"<thead><tr>{head}</tr></thead><tbody>{''.join(body)}</tbody></table></div>")


def _btn(label: str, href: str, kind: str = "primary", sponsored: bool = True) -> str:
    rel = "sponsored nofollow noopener" if sponsored else "noopener"
    cls = "btn btn-primary btn-sm" if kind == "primary" else "btn btn-ghost btn-sm"
    return (f'<a class="{cls}" href="{e(href)}" target="_blank" rel="{rel}" '
            f'data-aff="{e(href.split("sub_id=")[-1].split("&")[0]) if sponsored else "none"}">{label}'
            f'<span aria-hidden="true"> →</span></a>')


def _src(lang: str, items) -> str:
    c = _c(lang)
    links = " · ".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' for t, u in items)
    return f'<p class="book-src">{e(c["sources"])}: {links}</p>'


def _wrap(block_id: str, head: str, badge: str, sub: str, inner: str, disclosure: str) -> str:
    return (f'<section class="book" id="{e(block_id)}" aria-label="{e(head)}">'
            f'<div class="book-top"><h2 class="book-h">{e(head)}</h2>'
            f'<span class="book-badge">{e(badge)}</span></div>'
            f'<p class="book-sub">{e(sub)}</p>{inner}'
            f'<p class="aff-note">{disclosure}</p></section>')


def _disc(lang: str) -> str:
    return e((affiliate.AFF.get(lang) or affiliate.AFF["en"])["note"])


# --------------------------------------------------------------------- stay
def stay(lang: str) -> str:
    c = _c(lang)
    names, venues = BASE_NAMES[lang], VENUE_NAMES[lang]
    rows = []
    for key, train, taxi, _unused in STAY_ROWS:
        link = LINKS["hotels_hongdae" if key == "hongdae" else "hotels_myeongdong"]
        rows.append((f"<b>{e(names[key])}</b>", train, taxi, venues[key],
                     _btn(e(c["stay_cta"]), link, "ghost").replace("btn btn-ghost", "book-mini")))
    inner = (_table(c["stay_cols"], rows) +
             f'<p class="book-note">{e(c["stay_note"])}</p>' +
             _src(lang, [("Klook — Hongdae hotels", URL_KLOOK_HONGDAE),
                         ("Klook — Myeongdong hotels", URL_KLOOK_MYDONG)]))
    return _wrap("where-to-stay", c["stay_h"], c["checked"], c["stay_sub"], inner, _disc(lang))


# -------------------------------------------------------------------- shows
def shows(lang: str, checked: str | None = None) -> str:
    c = _c(lang)
    inner = (_table(c["shows_cols"], SHOWS_ROWS[lang]) +
             f'<p class="book-cta-row">'
             f'{_btn(e(c["shows_cta_nol"]), URL_NOL, "primary", sponsored=False)}'
             f'{_btn(e(c["shows_cta_klook"]), LINKS["nanta"])}'
             f'{_btn(e(c["shows_cta_seoul"]), LINKS["seoul_shows"], "ghost")}'
             f'</p>'
             f'<p class="book-note">{e(c["shows_note"])}</p>' +
             _src(lang, [("NOL World", URL_NOL),
                         ("Klook — NANTA Myeongdong", "https://www.klook.com/en-US/activity/240-nanta-show-seoul/")]))
    return _wrap("where-to-book", c["shows_h"], checked or c["checked"], c["shows_sub"], inner, _disc(lang))


# --------------------------------------------------------------------- eSIM
PLAN_UNIT = {"en": "{n} days", "es": "{n} días", "id": "{n} hari",
             "ja": "{n}日", "zh-tw": "{n} 天", "zh-cn": "{n} 天", "ko": "{n}일"}


def esim(lang: str) -> str:
    c = _c(lang)
    unit = PLAN_UNIT.get(lang, PLAN_UNIT["en"])
    rows = []
    for days, price, per_day in ESIM_PLANS:
        rows.append((f'<b>{e(unit.format(n=days))}</b>', "Unlimited", price, per_day))
    inner = (_table(c["esim_cols"], rows) +
             f'<p class="book-cta-row">{_btn(e(c["esim_cta"]), LINKS["esim"])}</p>'
             f'<p class="book-note">{e(c["esim_note"])}</p>' +
             _src(lang, [("Airalo — South Korea eSIM", URL_AIRALO)]))
    return _wrap("stay-connected", c["esim_h"], c["checked"], c["esim_sub"], inner, _disc(lang))


# ------------------------------------------------------------------ airport
def airport(lang: str) -> str:
    c = _c(lang)
    inner = (_table(c["air_cols"], AIRPORT_ROWS[lang]) +
             f'<p class="book-cta-row">'
             f'{_btn(e(c["air_cta"]), LINKS["arex"])}'
             f'{_btn(e(c["air_cta_bus"]), LINKS["kal_bus"], "ghost")}'
             f'{_btn(e(c["air_cta_korail"]), URL_KORAIL, "ghost", sponsored=False)}'
             f'</p>'
             f'<p class="book-note">{e(c["air_note"])}</p>' +
             _src(lang, [("AREX — fares", URL_AREX_FARE),
                         ("AREX — express train", URL_AREX_EXPRESS),
                         ("Klook — AREX express voucher",
                          "https://www.klook.com/en-US/activity/1163-airport-to-seoul-city-center-arex-train-incheon/")]))
    return _wrap("book-the-ride", c["air_h"], c["checked"], c["air_sub"], inner, _disc(lang))


# ----------------------------------------------------------- one-line strips
# R63 (K5 Variant B): one early CTA under the "In 3 lines" summary. English
# airport-transfer page only — the rest of the page (table, existing button,
# price note, sources) stays as it is, so position is the only variable.
# US$8.59 is the figure already printed further down this page (checked 15 Dec
# 2026); the station fare in the micro line was re-checked on 16 Dec 2026.
EARLY = {
    "en": {
        "label": "AREX Express ticket — book early",
        "cta": "AREX Express · US$8.59 — reserved seat",
        "micro": "Station price ₩13,000 · same train · 43 min · checked 16 Dec 2026",
    },
}


def airport_early(lang: str) -> str:
    """K5-B: the booking CTA directly under the summary box (EN airport page)."""
    c = EARLY.get(lang)
    if not c:
        return ""
    return (f'<div class="tldr-cta" aria-label="{e(c["label"])}">'
            f'{_btn(e(c["cta"]), LINKS["arex_b"])}'
            f'<p class="tldr-micro">{e(c["micro"])}</p>'
            f'<p class="aff-note">{_disc(lang)}</p></div>')


# ------------------------------------------------------- shows, early slot
# R85 (R84 A package, wave 1): the shows link where the ticket decision is made
# — the four ticket-intent pages, directly under the "In 3 lines" summary.
# Button text is the k2b label on the K-POP hub unchanged; the micro line only
# repeats what that hub's table already prints (card issued abroad, mobile
# voucher). No new claim, no price. The disclosure is the page's existing
# definitive sentence, so nothing new is asserted here either.
SHOWS_EARLY = {
    "ko": {"label": "서울 공연·투어", "micro": "Klook 예약 · 해외 카드 · 모바일 바우처"},
    "en": {"label": "Seoul shows & tours",
           "micro": "Booked on Klook · card issued abroad · mobile voucher"},
    "ja": {"label": "ソウルの公演・ツアー", "micro": "Klook 予約 · 海外カード · モバイルバウチャー"},
    "zh-cn": {"label": "首尔演出与行程", "micro": "Klook 预订 · 境外银行卡 · 电子凭证"},
    "zh-tw": {"label": "首爾演出與行程", "micro": "Klook 預訂 · 境外信用卡 · 電子憑證"},
    "es": {"label": "Espectáculos y tours en Seúl",
           "micro": "Reserva en Klook · tarjeta extranjera · bono móvil"},
    "id": {"label": "Pertunjukan & tur Seoul",
           "micro": "Pesan di Klook · kartu luar negeri · voucher seluler"},
}


def shows_early(lang: str) -> str:
    """R85: the shows link under the summary box on the ticket-intent pages."""
    c = _c(lang)
    b = SHOWS_EARLY.get(lang) or SHOWS_EARLY["en"]
    return (f'<div class="tldr-cta" aria-label="{e(b["label"])}">'
            f'{_btn(e(c["shows_cta_seoul"]), LINKS["seoul_shows_k2d"])}'
            f'<p class="tldr-micro">{e(b["micro"])}</p>'
            f'<p class="aff-note">{_disc(lang)}</p></div>')


def airport_line(lang: str) -> str:
    """K5-B: the airport leg on the transit-card page."""
    c = _c(lang)
    return (f'<section class="book book-line" aria-label="{e(c["air_line"])}">'
            f'<p class="book-line-text">{e(c["air_line"])}</p>'
            f'<p class="book-cta-row">{_btn(e(c["air_line_cta"]), LINKS["arex"])}</p>'
            f'<p class="aff-note">{_disc(lang)}</p></section>')


def esim_line(lang: str) -> str:
    """K3-B: the eSIM line on the airport-transfer page."""
    c = _c(lang)
    return (f'<section class="book book-line" aria-label="{e(c["esim_line"])}">'
            f'<p class="book-line-text">{e(c["esim_line"])}</p>'
            f'<p class="book-cta-row">{_btn(e(c["esim_line_cta"]), LINKS["esim"], "ghost")}</p>'
            f'<p class="aff-note">{_disc(lang)}</p></section>')


def stay_line(lang: str) -> str:
    """K1-B: one line on the courses page, after the route list."""
    c = _c(lang)
    names = BASE_NAMES[lang]
    return (f'<section class="book book-line" aria-label="{e(c["stay_h"])}">'
            f'<p class="book-line-text">{e(c["stay_sub"])}</p>'
            f'<p class="book-cta-row">{_btn(e(c["stay_cta"]) + " · " + e(names["hongdae"]), LINKS["hotels_hongdae"])}'
            f'{_btn(e(c["stay_cta"]) + " · " + e(names["myeongdong"]), LINKS["hotels_myeongdong"], "ghost")}</p>'
            f'<p class="aff-note">{_disc(lang)}</p></section>')


def shows_after(lang: str) -> str:
    """K2-B: what to do after the ticket drop, on the ticketing-clock page."""
    c = _c(lang)
    items = "".join(f"<li>{e(x)}</li>" for x in c["drop_lines"])
    inner = (f'<ol class="book-steps">{items}</ol>'
             f'<p class="book-cta-row">{_btn(e(c["drop_cta"]), URL_NOL, "ghost", sponsored=False)}'
             f'{_btn(e(c["drop_cta2"]), LINKS["nanta"])}</p>')
    return _wrap("after-the-drop", c["drop_h"], c["checked"], c["shows_sub"], inner, _disc(lang))
