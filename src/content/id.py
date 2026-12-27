# -*- coding: utf-8 -*-
"""Indonesian (id) copy for K-TripKit.

Written for Indonesian travellers and K-pop fans — not a word-for-word copy of
the English. Prices stay in won, station and venue names keep the Korean in
brackets, and the halal / no-pork side of the diet card is stated the way an
Indonesian reader expects to read it.

`T` is keyed by the dotted path of the English content tree (content/en.py
merged with additions / newtools / emergency_tool / numbers_tool / trim /
kpop_hub / slim), so a path that is not here falls back to English instead of
breaking the build. tests/test_tools.py fails when a path is missing.
"""

META = {"lang": "id", "html_lang": "id", "native": "Bahasa Indonesia", "short": "ID",
        "og_locale": "id_ID"}

T = {}

# @@blocks
T.update({
    # ---------------------------------------------------------------- chrome
    "nav.tools": "Alat",
    "nav.guides": "Panduan",
    "nav.about": "Tentang",
    "nav.home": "Beranda",
    "nav.courses": "Rute",

    "common.updated": "Data dicek Des 2026",
    "common.sources": "Sumber",
    "common.share": "Bagikan",
    "common.copy": "Salin",
    "common.copied": "Tersalin",
    "common.all_tools": "Semua alat",
    "common.all_guides": "Semua panduan",
    "common.related": "Baca berikutnya",
    "common.home": "Beranda",
    "common.min": "mnt",
    "common.free": "Gratis · tanpa pendaftaran",
    "common.open_tool": "Buka alat",
    "common.read_guide": "Baca panduan",
    "common.disclaimer": "Panduan independen. Tarif, tabel pengembalian pajak, dan jadwal bisa berubah — pastikan lagi ke operator pada hari itu.",
    "common.lang_switch": "Bahasa",
    "common.menu": "Menu",
    "common.skip": "Lompat ke isi",
    "common.footer_note": "K-TripKit adalah kumpulan alat gratis dan independen untuk orang yang berkunjung ke Korea. Tanpa akun: kalkulator dan kartu berjalan di peramban Anda. Beberapa iklan membuatnya tetap gratis.",
    "common.privacy": "Privasi",
    "common.about": "Tentang",
    "common.checked_short": "Dicek 2026-12-08",
    "common.sources_official": "Sumber resmi",
    "common.how_we_check": "Cara kami memeriksa",
    "common.korean": "Bahasa Korea",
    "common.faq": "Pertanyaan umum",
    "common.how_to": "Cara pakai",
    "common.summary_label": "Dalam 3 baris",
    "common.pwa.title": "Simpan K-TripKit ke layar utama",
    "common.pwa.body": "Satu ketuk dari layar utama, tanpa bilah peramban. Ini pintasan, bukan pemasangan dari toko aplikasi.",
    "common.pwa.body_prompt": "Ketuk tombolnya dan peramban menambahkannya. Tanpa toko aplikasi, tanpa akun.",
    "common.pwa.save": "Tambah ke layar utama",
    "common.pwa.add": "Tambah ke layar utama",
    "common.pwa.how": "Tunjukkan caranya",
    "common.pwa.later": "Nanti saja",
    "common.pwa.sheet_title": "Tambah pintasan ke layar utama",
    "common.pwa.confirm": "Mengerti",
    "common.pwa.menu": "Tambah ke layar utama",
    "common.pwa.devices.samsung.label": "Samsung Internet",
    "common.pwa.devices.samsung.kicker": "Samsung Internet · Android",
    "common.pwa.devices.samsung.steps": ["Ketuk <b>≡</b> (atau <b>⋮</b>) di kanan atas lalu pilih <b>Tambahkan halaman ke</b>.", "Pilih <b>Layar utama</b>, periksa namanya, lalu ketuk <b>Tambah</b>."],
    "common.pwa.devices.samsung.note": "Samsung Internet hanya membuat ikon. Tidak ada yang terpasang di ponsel.",
    "common.pwa.devices.android.label": "Android",
    "common.pwa.devices.android.kicker": "Android · Chrome",
    "common.pwa.devices.android.steps": ["Ketuk <b>⋮</b> di kanan bilah alamat lalu pilih <b>Tambahkan ke layar utama</b>.", "Periksa namanya lalu ketuk <b>Tambah</b>."],
    "common.pwa.devices.android.note": "“Tambah ke layar utama” membuat ikon pintasan, bukan memasang aplikasi.",
    "common.pwa.devices.ios.label": "iPhone · iPad",
    "common.pwa.devices.ios.kicker": "iPhone · iPad · Safari",
    "common.pwa.devices.ios.steps": ["Ketuk <b>Bagikan</b> di bawah layar (atau di samping bilah alamat).", "Pilih <b>Tambahkan ke Layar Utama</b>, lalu ketuk <b>Tambah</b>."],
    "common.pwa.devices.ios.note": "Harus lewat Safari: di dalam KakaoTalk atau Naver pilihan itu tidak ada.",
    "common.pwa.devices.inapp.label": "Di dalam aplikasi",
    "common.pwa.devices.inapp.kicker": "KakaoTalk · Naver · Instagram",
    "common.pwa.devices.inapp.steps": ["Ketuk <b>⋮</b> atau <b>⋯</b> di kanan atas lalu pilih <b>Buka di peramban</b>.", "Di peramban yang terbuka, ikuti langkah untuk perangkat itu."],
    "common.pwa.devices.inapp.note": "Peramban di dalam aplikasi tidak punya menu “Tambah ke layar utama”.",
    "common.pwa.devices.desktop.label": "Komputer",
    "common.pwa.devices.desktop.kicker": "Chrome · Edge di komputer",
    "common.pwa.devices.desktop.steps": ["Klik <b>⋮</b> di kanan bilah alamat, lalu <b>Cast, simpan, dan bagikan</b> → <b>Buat pintasan</b>.", "Periksa namanya lalu klik <b>Buat</b>."],
    "common.pwa.devices.desktop.note": "Ini menaruh pintasan di desktop atau taskbar.",
    "common.share_result": "Salin hasil",
    "common.share_copied": "Tautan tersalin",
    "common.tool_cta": "Buka alat",
    "common.guide_cta": "Baca panduan lengkap",
    "common.feedback": "Masukan",
    "common.sponsor.badge": "Partner Pick",
    "common.sponsor.sponsored": "Bersponsor",
    "common.sponsor.note": "Ruang berbayar, ditandai sebagai bersponsor.",

    # ---------------------------------------------------------------- home
    "airport_names.T1": "Incheon T1",
    "airport_names.T2": "Incheon T2",
    "airport_names.GMP": "Gimpo",

    "home.title": "K-TripKit — Korea tanpa menebak | Alat wisata dalam 7 bahasa",
    "home.kicker": "Perangkat wisata Korea",
    "home.desc": "Alat gratis untuk Korea: hitung mundur penjualan tiket waktu KST, rute ke venue dan kereta terakhir, kartu alergi bahasa Korea, kalkulator pengembalian pajak, dan Climate Card vs T-money.",
    "home.h1": "Korea, Unlocked.",
    "home.h1_local": "Korea tanpa spekulasi",
    "home.lede": "10 alat · 6 panduan · 7 bahasa.",
    "home.cta_primary": "Buka jam tiket",
    "home.cta_secondary": "Lihat kesepuluh alat",
    "home.stat1": "10 alat",
    "home.stat1_sub": "Dalam tujuh bahasa",
    "home.stat2": "₩1.550",
    "home.stat2_sub": "Tarif kereta bawah tanah Seoul, 2026",
    "home.stat3": "23:49",
    "home.stat3_sub": "Kereta terakhir akhir pekan, Olympic Park",
    "home.tools_title": "Sepuluh alat dalam lima kelompok jelas",
    "home.tools_sub": "Uang, transportasi, harian, K-pop, makanan — satu ketuk masing-masing.",
    "home.guides_title": "Enam panduan yang perlu dibaca sebelum terbang",
    "home.guides_sub": "Aturan, angka, sumber. Baca di pesawat.",
    "home.why_title": "Mengapa situs ini ada",
    "home.why_body": "Angka di blog lama sudah salah. Tiap halaman mencantumkan tanggal pemeriksaan dan sumbernya.",
    "home.why_1_title": "Disusun dengan aturan 2026",
    "home.why_1_body": "Batas minimum pengembalian ₩15.000, perubahan Climate Card 1 Oktober 2026, dan kenyataan Naver Map 2026 — bukan panduan lama.",
    "home.why_2_title": "Tanpa pendaftaran, tanpa aplikasi",
    "home.why_2_body": "Semua berjalan di peramban. Waktu dan nominal Anda tetap di perangkat; yang Anda ketik tidak dikirim ke mana pun.",
    "home.why_3_title": "Ditulis untuk ponsel di depan venue",
    "home.why_3_body": "Tombol besar, teks Korea besar untuk ditunjukkan ke petugas, dan layar yang tetap enak dibaca di peron yang penuh.",
    "home.start_title": "Mulai dari bagian yang paling merepotkan",
    "home.start_1_title": "Tiket dijual pukul 20:00 KST",
    "home.start_1_body": "Ubah ke waktu Anda dan biarkan hitung mundurnya terbuka.",
    "home.start_2_title": "Konser selesai pukul 22:30",
    "home.start_2_body": "Periksa kereta terakhir sebelum membeli tiket.",
    "home.start_3_title": "Belanja skincare ₩120.000",
    "home.start_3_body": "Lihat pengembalian sebenarnya, bukan 10% yang sering disebut orang.",
    "home.start_4_title": "Sopir taksi tidak bisa bahasa Inggris",
    "home.start_4_body": "Tunjukkan kartu alamat bahasa Korea layar penuh dan perkiraan tarifnya.",
    "home.fact_refund_label": "Batas minimum pengembalian per struk",
    "home.meta_line": "Tanpa pendaftaran · Sumber resmi · Tetap jalan tanpa internet setelah dibuka",
    "home.cta_courses": "Lihat rute",
    "home.courses_title": "Rute siap pakai, menurut durasi dan selera",
    "home.courses_sub": "Setengah hari atau empat hari, K-pop atau istana — tiap rute berisi urutan stasiun dengan waktu dan nama untuk peta.",
    "home.courses_cta": "Cari rute",
    "home.categories_summary": ["Sepuluh alat dalam lima kelompok: uang, transportasi, harian, K-pop, makanan dan keselamatan.", "Tiap kelompok menaruh panduannya di samping alat yang mengerjakan pekerjaannya.", "Semua berjalan di peramban, dalam tujuh bahasa."],
    "home.quick_title": "Langsung masuk",
    "home.quick_sub": "Bandara, venue, taksi, kasir — satu ketuk.",

    # ---------------------------------------------------------------- indexes
    "tools_index.title": "Alat wisata Korea — K-TripKit",
    "tools_index.desc": "Sepuluh alat K-TripKit: pengembalian pajak, angka dan harga bahasa Korea, kartu transportasi, transfer bandara, kartu taksi dan tarif, kurs dan cuaca langsung, hitung mundur tiket, venue, kartu diet Korea, dan kartu darurat.",
    "tools_index.h1": "Kesepuluh alat",
    "tools_index.lede": "Masing-masing menjawab satu pertanyaan dalam waktu kurang dari satu menit. Berjalan dalam tujuh bahasa dan menyimpan input Anda di perangkat.",

    "guides_index.title": "Panduan wisata Korea — K-TripKit",
    "guides_index.desc": "Enam panduan praktis: pengembalian pajak di Olive Young, uang dan pembayaran, Climate Card vs T-money, Google Maps di Korea, panduan konser K-pop Seoul, dan nomor darurat 1330.",
    "guides_index.h1": "Enam panduan, tanpa basa-basi",
    "guides_index.lede": "Tiap panduan menyebut aturannya, angkanya, dan sumbernya. Dicek Desember 2026.",

    "root.title": "K-TripKit — alat wisata Korea dalam 7 bahasa",
    "root.desc": "Pilih bahasa Anda: K-TripKit, alat wisata Korea gratis untuk konser K-pop, pengembalian pajak, dan transportasi Seoul.",
    "root.h1": "Korea, tanpa menebak.",
    "root.lede": "Pilih bahasa Anda. Sepuluh alat dan enam panduan untuk konser K-pop, pengembalian pajak, taksi, dan cuaca.",
    "root.note": "Bahasa Inggris adalah bawaan. Alat dan panduannya tersedia dalam tujuh bahasa.",

    # ---------------------------------------------------------------- groups
    "categories.money.name": "Uang dan belanja",
    "categories.money.desc": "Pengembalian pajak, harga, dan istilah untuk keduanya.",
    "categories.transit.name": "Transportasi dan kedatangan",
    "categories.transit.desc": "Bandara, kartu transportasi, taksi.",
    "categories.kpop.name": "K-Pop dan konser",
    "categories.kpop.desc": "Tiket, venue, kereta terakhir.",
    "categories.food.name": "Makanan dan darurat",
    "categories.food.desc": "Makan dengan aman, keadaan darurat.",
    "categories.daily.name": "Korea sehari-hari",
    "categories.daily.desc": "Kurs, cuaca, bahasa Korea untuk taksi.",

    # ---------------------------------------------------------------- bottom bar
    "slim.tabbar_label": "Navigasi bawah",
    "slim.tab_more": "Lainnya",
    "slim.more_title": "Semua halaman",
    "slim.more_install_note": "Buka tanpa bilah peramban",
    "slim.courses_slim_h": "Rute siap pakai",
    "slim.courses_all": "Lihat 9 rute",
    "slim.guides_card_cta": "Baca 6 panduan",
    "slim.feedback_card_title": "Ada yang kurang atau ada yang rusak?",
    "slim.feedback_card_body": "Laporkan pribadi — kami periksa dan perbaiki cepat.",

    # ---------------------------------------------------------------- feedback
    "feedback.title": "Minta fitur atau laporkan kesalahan | K-TripKit",
    "feedback.desc": "Butuh fitur atau menemukan kesalahan? Laporkan di sini: kami periksa dan perbarui situs dengan cepat. Kotak masuk pribadi 1:1, tidak dipublikasikan, email opsional.",
    "feedback.h1": "Minta fitur atau laporkan kesalahan",
    "feedback.lede": "Kalau ada yang kurang di sebuah alat atau Anda menemukan kesalahan, tulis di sini. Semua laporan diperiksa dan perbaikannya masuk ke situs dengan cepat. Ini kotak masuk pribadi 1:1 — yang Anda tulis tidak diterbitkan.",
    "feedback.promise_h": "Apa yang terjadi dengan laporan Anda",
    "feedback.promise": "Permintaan fitur dan laporan kesalahan kami baca dan periksa semua, dan yang bisa diperbaiki terbit di pembaruan berikutnya. Halaman tempat Anda berada dan apa yang sedang dilakukan sangat mempercepat penelusurannya.",
    "feedback.types.tool": "Permintaan fitur",
    "feedback.types.course": "Rute wisata",
    "feedback.types.correction": "Laporan kesalahan",
    "feedback.types.other": "Lainnya",
    "feedback.type": "Ini tentang apa?",
    "feedback.message": "Pesan Anda",
    "feedback.message_ph": "Fitur apa yang Anda butuhkan? Di halaman, kota, atau venue mana kesalahannya?",
    "feedback.email": "Email (opsional)",
    "feedback.email_hint": "Hanya jika ingin dibalas.",
    "feedback.submit": "Kirim",
    "feedback.sending": "Mengirim…",
    "feedback.success": "Terima kasih — sudah diterima. Kami periksa dan perbarui situsnya.",
    "feedback.fallback": "Formulir tidak bisa mengirim sekarang. Email kami langsung:",
    "feedback.mail": "Buka aplikasi email",
    "feedback.error": "Tambahkan sedikit detail lagi (minimal 10 karakter).",
    "feedback.error_email": "Alamat email itu tampak kurang lengkap. Perbaiki, atau kosongkan kolomnya.",
    "feedback.privacy": "Pesan Anda hanya kami pakai untuk membalas atau memperbaiki situs. Email Anda tidak pernah ditampilkan publik.",
    "feedback.email_alt": "Lebih suka email?",
    "feedback.lang_note": "Bahasa Anda ({lang}) ditambahkan otomatis.",
    "feedback.cta_home": "Minta fitur atau laporkan kesalahan",
})
T.update({
    # ---------------------------------------------------------------- ticketing
    "tools.ticketing-clock.name": "Jam tiket K-POP",
    "tools.ticketing-clock.oneline": "Waktu KST → zona waktu Anda",
    "tools.ticketing-clock.title": "Jam penjualan tiket K-POP: KST ke waktu Anda | K-TripKit",
    "tools.ticketing-clock.desc": "Ubah jam buka penjualan tiket Korea (KST) ke waktu lokal Anda dan hitung mundurnya langsung. Daftar periksa untuk Interpark/NOL, Melon, dan Yes24.",
    "tools.ticketing-clock.summary": ["Penjualan Korea dibuka dalam KST — konversi sebelum hari penjualan, bukan saat antre.", "Masuk 10 menit lebih awal; nomor antrean diberikan saat Anda masuk.", "Siapkan dua seksi cadangan dan kartu kedua."],
    "tools.ticketing-clock.h1": "Jangan lewatkan penjualan tiket lagi",
    "tools.ticketing-clock.lede": "Penjualan Korea dibuka tepat pada jamnya, dalam KST. Itu pukul 03:00 di Los Angeles, 11:00 di London, 18:00 di Jakarta, dan 20:00 di Tokyo. Masukkan jam penjualannya di sini, biarkan hitung mundurnya terbuka, dan pakai daftar periksa sambil menunggu.",
    "tools.ticketing-clock.ui.event": "Konser (opsional)",
    "tools.ticketing-clock.ui.event_ph": "mis. Seoul, hari kedua",
    "tools.ticketing-clock.ui.date": "Tanggal penjualan (KST)",
    "tools.ticketing-clock.ui.time": "Jam penjualan (KST)",
    "tools.ticketing-clock.ui.tz": "Zona waktu Anda",
    "tools.ticketing-clock.ui.detect": "Pakai zona waktu saya",
    "tools.ticketing-clock.ui.countdown": "Waktu sampai penjualan dibuka",
    "tools.ticketing-clock.ui.days": "hari",
    "tools.ticketing-clock.ui.hours": "jam",
    "tools.ticketing-clock.ui.minutes": "mnt",
    "tools.ticketing-clock.ui.seconds": "dtk",
    "tools.ticketing-clock.ui.opens_in": "Dibuka dalam",
    "tools.ticketing-clock.ui.opened": "Penjualan sudah dibuka",
    "tools.ticketing-clock.ui.ago": "lalu",
    "tools.ticketing-clock.ui.not_set": "Pilih tanggal dan jam untuk memulai hitung mundur.",
    "tools.ticketing-clock.ui.your_time": "Waktu lokal Anda",
    "tools.ticketing-clock.ui.kst_time": "Waktu Korea (KST)",
    "tools.ticketing-clock.ui.share": "Salin tautan",
    "tools.ticketing-clock.ui.add_cal": "Tambah ke kalender",
    "tools.ticketing-clock.ui.checklist": "Sebelum waktunya habis",
    "tools.ticketing-clock.ui.items": ["Buat akun beberapa hari sebelumnya — namanya harus sama dengan paspor.", "Masuk 10 menit sebelum jamnya; antrean sering dibuka lebih awal.", "Siapkan kartu kedua. Kartu asing gagal di sebagian situs Korea.", "Tulis dua seksi kursi cadangan sebelum masuk antrean.", "Cek apakah presale fan club butuh nomor keanggotaan.", "Screenshot nomor pemesanan dan posisi antrean begitu masuk."],
    "tools.ticketing-clock.ui.note": "Waktu memakai basis data zona waktu IANA di perangkat Anda. Korea tidak memakai daylight saving, jadi KST selalu UTC+9.",
    "tools.ticketing-clock.ui.invalid": "Tanggal itu sudah lewat — hitung mundur menunjukkan berapa lama penjualan sudah dibuka.",
    "tools.ticketing-clock.ui.sample": "Coba contoh",
    "tools.ticketing-clock.ui.preset_1": "Malam ini, 20:00 KST",
    "tools.ticketing-clock.ui.preset_2": "Sabtu depan, 20:00 KST",
    "tools.ticketing-clock.how": [["Masukkan jam penjualan Korea", "Halaman tiket menulis waktunya dalam KST (한국 표준시). Salin tanggal dan jamnya; menitnya penting untuk antrean."], ["Atur zona waktu Anda", "Kami mendeteksinya dari peramban. Ubah kalau Anda memakai VPN atau membeli untuk teman di luar negeri."], ["Biarkan halamannya terbuka", "Hitung mundur berjalan di perangkat Anda dan tetap jalan saat layar terkunci. Tautan bagikan memulihkan konser dan zona waktu yang sama."]],
    "tools.ticketing-clock.faq": [["Benar jam penjualannya KST?", "Ya untuk situs tiket Korea: Interpark/NOL, Melon Ticket, Yes24, dan Ticketlink semuanya menulis dalam KST. Halaman global kadang menampilkan waktu lokal Anda; cek label di sebelah jam."], ["Sebaiknya masuk jam berapa?", "Sepuluh menit lebih awal. Antrean biasanya dibuka beberapa menit sebelum jamnya dan posisi diberikan begitu Anda masuk."], ["Apakah jalan tanpa internet?", "Setelah halaman terbuka, ya. Daftar zona waktu berasal dari peramban Anda, bukan dari server."]],
    "tools.ticketing-clock.related": ["seoul-kpop-concert-survival", "concert-venues"],
    "tools.ticketing-clock.sources": [["Organisasi Pariwisata Korea — dasar tiket K-pop", "https://english.visitkorea.or.kr/"], ["Basis data zona waktu IANA", "https://www.iana.org/time-zones"]],

    # ---------------------------------------------------------------- venues
    "tools.concert-venues.name": "Venue dan kereta terakhir",
    "tools.concert-venues.oneline": "5 venue + kereta terakhir",
    "tools.concert-venues.title": "Venue konser Seoul, rute, dan kereta terakhir (2026) | K-TripKit",
    "tools.concert-venues.desc": "KSPO DOME, Gocheok Sky Dome, Inspire Arena, dan Seoul World Cup Stadium: stasiun terdekat, rute dari Myeongdong, Hongdae, atau Gangnam, loker, dan kereta terakhir. Jamsil Indoor Stadium tutup sejak 21 September 2026.",
    "tools.concert-venues.summary": ["Kereta terakhir akhir pekan berangkat 45–60 menit lebih awal daripada hari kerja.", "Inspire Arena ada di sebelah Bandara Incheon, bukan di Seoul; bus terakhirnya pukul 23:30.", "Ketahui nomor pintu keluar stasiun sebelum konser — itu 10 menit paling lambat."],
    "tools.concert-venues.h1": "Sampai ke konser — dan pulang",
    "tools.concert-venues.lede": "Empat venue yang masih dipakai, tiga pangkalan wisata, dan satu angka yang menentukan malam setelah encore: kereta terakhir Anda. Kereta akhir pekan berangkat sampai satu jam lebih awal.",
    "tools.concert-venues.ui.from": "Berangkat dari",
    "tools.concert-venues.ui.venue": "Venue",
    "tools.concert-venues.ui.route": "Rute",
    "tools.concert-venues.ui.station": "Stasiun terdekat",
    "tools.concert-venues.ui.walk": "Jalan kaki",
    "tools.concert-venues.ui.capacity": "Kapasitas",
    "tools.concert-venues.ui.area": "Kawasan",
    "tools.concert-venues.ui.last_train": "Kereta terakhir",
    "tools.concert-venues.ui.weekday": "Sen–Jum",
    "tools.concert-venues.ui.weekend": "Sab–Min & libur",
    "tools.concert-venues.ui.leave_by": "Tinggalkan venue paling lambat",
    "tools.concert-venues.ui.shuttle": "bus",
    "tools.concert-venues.ui.locker": "Loker",
    "tools.concert-venues.ui.convenience": "Minimarket 24 jam",
    "tools.concert-venues.ui.taxi": "Taksi",
    "tools.concert-venues.ui.warning": "Peringatan akhir pekan",
    "tools.concert-venues.ui.warning_body": "Kereta terakhir Sabtu dan Minggu berangkat sekitar 45–60 menit lebih awal daripada hari kerja. Konser yang selesai 22:30 masih aman; yang selesai lewat 23:00 di akhir pekan tidak.",
    "tools.concert-venues.ui.taxi_warning": "Setelah konser yang tiketnya habis, perkirakan 20–40 menit untuk taksi dengan tarif naik. Jalan satu stasiun sering lebih cepat daripada antre.",
    "tools.concert-venues.ui.map": "Buka di Naver Map",
    "tools.concert-venues.ui.minutes": "mnt",
    "tools.concert-venues.ui.note": "Waktu diambil dari jadwal resmi, dicek 8 Des 2026. Konser bisa molor dan ada gangguan — cek papan stasiun malam itu.",
    "tools.concert-venues.ui.advice": "Patokan: sudah di stasiun 15 menit sebelum kereta terakhir. Pintu keluar stasiun sudah padat sebelum pintu dibuka.",
    "tools.concert-venues.ui.route_tpl": "≈{m} mnt · {n}",
    "tools.concert-venues.ui.direct": "langsung",
    "tools.concert-venues.ui.change_one": "1 transit",
    "tools.concert-venues.ui.change_many": "{n} transit",
    "tools.concert-venues.ui.leave_by_tpl": "pukul {t}",
    "tools.concert-venues.ui.closed": "Tutup",
    "tools.concert-venues.how": [["Pilih pangkalan", "Myeongdong untuk yang baru pertama kali, Hongdae untuk kehidupan malam, Gangnam untuk sisi selatan. Waktunya dari pintu ke pintu dengan satu transit sebagai jeda."], ["Perhatikan kereta terakhir, bukan jam konser", "Konser pukul 19:00 biasanya selesai sekitar 21:30–22:00. Risikonya ada di encore, antrean merchandise, dan jalan ke stasiun."], ["Rencanakan pintu keluar", "Ketahui nomor pintu keluar sebelum tiba. Di Gocheok pintu 2; di KSPO DOME pintu 3."]],
    "tools.concert-venues.faq": [["Venue mana yang paling sulit ditinggalkan?", "Inspire Arena. Letaknya di sebelah Bandara Incheon, bukan Seoul, dan bus gratisnya hanya ke Terminal 2 — kereta terakhir ke Seoul dari T2 pukul 23:32, sebelum bus terakhir tiba."], ["Ada kereta bawah tanah lewat tengah malam?", "Hari kerja sebagian jalur lewat tengah malam; akhir pekan hampir semua berhenti sebelum 00:00. Angka di atas adalah keberangkatan terakhir, bukan kedatangan terakhir."], ["Boleh bawa tas?", "Aturan tas tergantung promotor. Tas kecil biasanya boleh; koper besar dan tripod tidak. Pakai loker stasiun sebelum konser."]],
    "tools.concert-venues.related": ["seoul-kpop-concert-survival", "climate-card-vs-tmoney"],
    "tools.concert-venues.sources": [["Data jadwal Seoul Metro (Kementerian Tanah, Infrastruktur, dan Transportasi)", "https://www.seoulmetro.co.kr/"], ["Inspire Resort — cara datang dan bus venue", "https://www.inspireresorts.com/ko/about-us/getting-here"], ["Kiwoom Heroes — petunjuk ke Gocheok Sky Dome", "https://heroesbaseball.co.kr/"]],

    # ---------------------------------------------------------------- diet card
    "tools.diet-card.name": "Kartu alergi dan diet",
    "tools.diet-card.oneline": "Kartu alergi bahasa Korea",
    "tools.diet-card.title": "Kartu alergi, vegan, dan halal bahasa Korea | K-TripKit",
    "tools.diet-card.desc": "Buat kartu bahasa Korea layar penuh untuk alergi kerang, kacang, babi, daging sapi, susu, telur, atau gluten, serta diet vegan dan halal. Salin teksnya atau tunjukkan di restoran.",
    "tools.diet-card.summary": ["Centang bahannya, lalu tunjukkan kartu bahasa Korea layar penuh sebelum memesan.", "Kartu menyebut bahannya dan meminta alat masak yang bersih.", "Untuk alergi berat, bawa obat — tidak ada kartu yang bisa menjamin dapur."],
    "tools.diet-card.h1": "Katakan dalam bahasa Korea tanpa bicara",
    "tools.diet-card.lede": "Pelayanan di restoran Korea cepat dan risikonya nyata. Centang yang tidak bisa Anda makan, lalu tunjukkan kartu layar penuh. Petugas membaca bahasa Korea; Anda tidak perlu melafalkan apa pun.",
    "tools.diet-card.ui.pick": "Apa yang tidak bisa Anda makan?",
    "tools.diet-card.ui.pick_hint": "Centang semua yang berlaku. Kartu hanya mencantumkan pilihan Anda.",
    "tools.diet-card.ui.allergy": "Alergi",
    "tools.diet-card.ui.diet": "Diet",
    "tools.diet-card.ui.severity": "Tambahkan peringatan alergi berat",
    "tools.diet-card.ui.show": "Tampilkan kartu",
    "tools.diet-card.ui.hide": "Tutup",
    "tools.diet-card.ui.copy": "Salin teks Korea",
    "tools.diet-card.ui.copied": "Teks Korea tersalin",
    "tools.diet-card.ui.share": "Bagikan",
    "tools.diet-card.ui.empty": "Pilih minimal satu item di atas.",
    "tools.diet-card.ui.count": "{n} dipilih",
    "tools.diet-card.ui.speak": "Putar dalam bahasa Korea",
    "tools.diet-card.ui.speak_fail": "Peramban ini tidak bisa memutar audio Korea",
    "tools.diet-card.ui.card_title": "Mohon baca ini",
    "tools.diet-card.ui.card_sub": "Saya tidak bisa makan yang berikut",
    "tools.diet-card.ui.card_footer": "감사합니다 · Terima kasih",
    "tools.diet-card.ui.note": "Teks Korea-nya sengaja dibuat lugas: menyebut bahan dan meminta alat makan yang bersih. Tunjukkan sebelum memesan, bukan setelah makanan datang.",
    "tools.diet-card.ui.print": "Kartu ini bukan saran medis. Untuk alergi berat, bawa pena adrenalin sendiri dan catatan medis terjemahan.",
    "tools.diet-card.ui.severe_add": "Ini alergi berat: jumlah sekecil apa pun berbahaya. Mohon periksa sebelum memasak.",
    "tools.diet-card.how": [["Centang bahannya", "Mulai dari alergi, lalu tambah aturan diet. “Tanpa saus ikan” penting untuk kimchi dan sup."], ["Tunjukkan kartunya", "Tampilan layar penuh memakai teks Korea besar dengan bahannya dicetak tebal. Arahkan ponsel ke pelayan."], ["Simpan di dekat Anda", "Pilihan Anda tersimpan di tautan bagikan, jadi kartu yang sama bisa dibuka di restoran berikutnya."]],
    "tools.diet-card.faq": [["Apakah petugasnya mengerti?", "Kartu ditulis dalam bahasa Korea sehari-hari yang dipakai di restoran: menanyakan apakah bahannya ada dan apakah bisa memakai alat masak terpisah."], ["Apakah aman untuk alergi berat?", "Tidak ada kartu yang bisa menjamin dapur. Ini menurunkan risiko, bukan menghilangkannya. Untuk anafilaksis, bawa obat dan makan di tempat yang dapurnya bisa Anda pastikan."], ["Apakah bisa untuk halal?", "Kartu menyebut hanya halal, tanpa babi dan tanpa alkohol, serta daging harus bersertifikat halal. Banyak restoran BBQ Korea tidak bisa memenuhi itu; cari restoran bersertifikat."]],
    "tools.diet-card.related": ["olive-young-tax-refund"],
    "tools.diet-card.sources": [["Organisasi Pariwisata Korea — makanan Korea dan kebutuhan diet", "https://english.visitkorea.or.kr/"]],

    # ---------------------------------------------------------------- tax refund
    "tools.tax-refund.name": "Kalkulator pengembalian pajak",
    "tools.tax-refund.oneline": "Tabel asli + batas langsung",
    "tools.tax-refund.title": "Kalkulator pengembalian pajak Korea 2026 (tabel asli) | K-TripKit",
    "tools.tax-refund.desc": "Hitung pengembalian PPN sebenarnya untuk struk belanja Korea memakai tabel 2026 Global Tax Free. Minimum ₩15.000, batas pengembalian langsung, dan tambahan belanja yang benar-benar berguna.",
    "tools.tax-refund.summary": ["Minimum ₩15.000 per struk; struk tidak bisa digabung.", "Pengembalian 3–8% dalam tingkatan tetap — ₩29.999 dan ₩15.000 sama-sama kembali ₩1.000.", "Pengembalian langsung: di bawah ₩1.000.000 per struk dan ₩5.000.000 per perjalanan."],
    "tools.tax-refund.h1": "Sebenarnya berapa uang yang kembali?",
    "tools.tax-refund.lede": "Bukan 10%. Tabel Korea membayar nominal tetap per tingkatan, jadi struk ₩29.999 dan struk ₩15.000 sama-sama kembali ₩1.000. Masukkan struk Anda dan lihat angka aslinya.",
    "tools.tax-refund.ui.amount": "Total struk (KRW, termasuk pajak)",
    "tools.tax-refund.ui.amount_ph": "mis. 120000",
    "tools.tax-refund.ui.trip": "Pengembalian langsung yang sudah dipakai di perjalanan ini (opsional)",
    "tools.tax-refund.ui.trip_ph": "mis. 0",
    "tools.tax-refund.ui.calc": "Hitung",
    "tools.tax-refund.ui.refund": "Perkiraan pengembalian",
    "tools.tax-refund.ui.rate": "dari yang Anda bayar",
    "tools.tax-refund.ui.vat": "PPN di dalam harga",
    "tools.tax-refund.ui.bracket": "Tingkatan",
    "tools.tax-refund.ui.instant": "Pengembalian langsung di kasir",
    "tools.tax-refund.ui.yes": "Bisa — di bawah ₩1.000.000",
    "tools.tax-refund.ui.no_min": "Tidak — di bawah minimum ₩15.000",
    "tools.tax-refund.ui.no_max": "Tidak — ₩1.000.000 ke atas: pakai konter pengembalian atau bandara",
    "tools.tax-refund.ui.no_cap": "Tidak — ini akan melewati batas ₩5.000.000 per perjalanan",
    "tools.tax-refund.ui.next": "Tingkatan berikutnya",
    "tools.tax-refund.ui.next_body": "Belanja ₩{amount} lagi dan pengembaliannya naik ke ₩{refund} (+₩{gain}). Hanya berguna kalau memang mau membelinya.",
    "tools.tax-refund.ui.next_none": "Ini tingkatan tertinggi. Mulai ₩6.000.000 Anda mendapat 90% dari PPN.",
    "tools.tax-refund.ui.big": "Mulai ₩6.000.000, pengembaliannya 90% dari PPN, dibulatkan ke bawah ke ₩100.",
    "tools.tax-refund.ui.table_title": "Tingkatan yang penting",
    "tools.tax-refund.ui.table_head": ["Total struk", "Pengembalian", "Persentase"],
    "tools.tax-refund.ui.empty": "Masukkan nominal untuk melihat pengembaliannya.",
    "tools.tax-refund.ui.low": "Di bawah ₩15.000 tidak ada pengembalian. Struk tidak bisa digabung — minta satu tagihan.",
    "tools.tax-refund.ui.customs": "Aturan bandara: pengembalian ₩75.000 atau lebih biasanya berarti pemeriksaan bea cukai sebelum konter.",
    "tools.tax-refund.ui.share": "Salin tautan",
    "tools.tax-refund.ui.disclaimer": "Hanya perkiraan. Tabel Global Tax Free, dicek 8 Des 2026; Global Blue dan operator lain sedikit berbeda. Slip Anda yang menentukan.",
    "tools.tax-refund.how": [["Masukkan satu struk", "Termasuk pajak. Minimumnya ₩15.000 per transaksi — dua struk ₩9.000 tidak dapat apa-apa."], ["Baca tingkatannya, lalu persentasenya", "Struk ₩29.999 kembali 3,3%; ₩30.000 kembali 6,7%. Satu won bisa menggandakan pengembalian."], ["Cek batas pengembalian langsung", "Di bawah ₩1.000.000 per struk dan ₩5.000.000 per perjalanan. Di atas itu, klaim di konter pusat kota atau bandara."]],
    "tools.tax-refund.faq": [["Kenapa bukan 10%?", "PPN 10% sudah termasuk di harga, jadi setara 9,1% dari yang Anda bayar. Operator pengembalian juga mengambil biaya."], ["Bisa menggabung struk?", "Tidak. Minimum dan tingkatannya berlaku per transaksi. Kalau belanja beberapa barang di satu toko, bayar sekali."], ["Perlu paspor?", "Ya, paspor fisik. Pengembalian langsung dilaporkan ke Bea Cukai Korea dengan nomor paspor Anda."]],
    "tools.tax-refund.related": ["olive-young-tax-refund"],
    "tools.tax-refund.sources": [["Global Tax Free — tabel pengembalian", "https://www.global-taxfree.com/"], ["VisitKorea — panduan pengembalian pajak", "https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=248765"], ["Bea Cukai Korea", "https://www.customs.go.kr/"]],
})
T.update({
    # ---------------------------------------------------------------- transit
    "tools.transit-card.name": "Climate Card vs T-money",
    "tools.transit-card.oneline": "Climate Card vs T-money",
    "tools.transit-card.title": "Climate Card vs T-money: kalkulator (Seoul 2026) | K-TripKit",
    "tools.transit-card.desc": "Bandingkan pase singkat Climate Card Seoul 2026 dengan T-money untuk 1–7 hari. Tarif asli, perubahan cakupan 1 Oktober 2026, harga kartu, dan kereta bandara.",
    "tools.transit-card.summary": ["Pase Climate Card: ₩5.000 untuk 1 hari sampai ₩20.000 untuk 7 hari, plus ₩3.000 untuk kartunya.", "Sejak 1 Oktober 2026 hanya mencakup Seoul — bukan Gyeonggi, Incheon, atau kereta bandara.", "Kalau naik kurang dari tiga kali sehari, T-money biasanya lebih murah."],
    "tools.transit-card.h1": "Climate Card atau T-money? Hitung dulu.",
    "tools.transit-card.lede": "Sejak 1 Oktober 2026 Climate Card adalah pase jangka pendek (1, 2, 3, 5, atau 7 hari) yang hanya mencakup Seoul. Untuk tiga perjalanan sehari, T-money bisa lebih murah. Masukkan hari dan jumlah naik Anda.",
    "tools.transit-card.ui.days": "Hari di Seoul",
    "tools.transit-card.ui.rides": "Naik berbayar per hari",
    "tools.transit-card.ui.rides_hint": "Satu kali masuk kereta atau bus; transit dalam 30 menit gratis.",
    "tools.transit-card.ui.airport": "Pulang-pergi kereta bandara",
    "tools.transit-card.ui.have_card": "Saya sudah punya kartu T-money",
    "tools.transit-card.ui.calc": "Bandingkan",
    "tools.transit-card.ui.climate": "Climate Card",
    "tools.transit-card.ui.tmoney": "T-money",
    "tools.transit-card.ui.total": "Total",
    "tools.transit-card.ui.pass": "Pase",
    "tools.transit-card.ui.card": "Kartu",
    "tools.transit-card.ui.airport_cost": "Bandara (tidak dicakup)",
    "tools.transit-card.ui.verdict": "Lebih murah",
    "tools.transit-card.ui.save": "Hemat ₩{n}",
    "tools.transit-card.ui.tie": "Seri",
    "tools.transit-card.ui.breakeven": "Titik impas",
    "tools.transit-card.ui.breakeven_body": "Pase impas pada {n} kali naik — sekitar {d} per hari selama {days} hari Anda.",
    "tools.transit-card.ui.per_day": "per hari",
    "tools.transit-card.ui.rides_included": "naik tanpa batas",
    "tools.transit-card.ui.note": "Climate Card tidak mencakup Jalur Shinbundang, GTX, bus berizin luar Seoul, atau kereta ekspres bandara. Anda hanya bisa keluar di Incheon T1/T2, tidak bisa naik di sana.",
    "tools.transit-card.ui.card_note": "Kartu fisik Climate Card ₩3.000 dan bisa diisi ulang. Ponsel Android bisa memakai kartu mobile (OS 12+); pengguna iPhone perlu kartu fisik.",
    "tools.transit-card.ui.tmoney_note": "Tarif yang dipakai: ₩1.550 kereta / ₩1.500 bus. Tiket sekali jalan ₩100 lebih mahal dan tidak bisa transit.",
    "tools.transit-card.ui.airport_note": "AREX berhenti semua: ₩4.750 dari T1 dan ₩5.350 dari T2 ke Seoul Station. Kereta ekspres ₩13.000 dan tidak pernah dicakup.",
    "tools.transit-card.ui.verdict_climate": "Beli Climate Card {n} hari. Anda naik cukup sering untuk mengalahkan T-money bahkan setelah kartu ₩3.000.",
    "tools.transit-card.ui.verdict_tmoney": "Pakai T-money. Dengan {r} kali naik sehari, pase lebih mahal daripada bayar per naik.",
    "tools.transit-card.ui.verdict_close": "Selisihnya tipis. Pilih Climate Card untuk kepraktisan (tanpa isi ulang), T-money kalau mungkin keluar Seoul.",
    "tools.transit-card.ui.share": "Salin tautan",
    "tools.transit-card.ui.days_unit": "hari",
    "tools.transit-card.how": [["Atur jumlah hari", "Pase tersedia 1, 2, 3, 5, dan 7 hari. Perjalanan 4 hari memakai pase 3 hari plus satu hari T-money, atau pase 5 hari."], ["Hitung naik berbayar", "Transit dalam 30 menit gratis, jadi kereta lalu bus dihitung satu kali naik. Kebanyakan wisatawan 3–6 kali sehari."], ["Tambahkan bandara", "Pase maupun tarif T-money biasa tidak mencakup ekspres bandara; keduanya perlu tarif AREX terpisah."]],
    "tools.transit-card.faq": [["Climate Card 30 hari sudah tidak ada?", "Untuk pembeli baru, ya: kartu 30 hari prabayar dan pascabayar berakhir 1 Oktober 2026. Warga beralih ke pase gaya pengembalian; wisatawan memakai pase 1/2/3/5/7 hari."], ["Apakah mencakup Gyeonggi atau Incheon?", "Tidak. Sejak 1 Oktober 2026 cakupannya hanya bus berizin Seoul dan ruas kereta Seoul. Anda bisa turun di Incheon T1/T2, tetapi tidak bisa naik di sana."], ["Bisa untuk ekspres bandara?", "Tidak. AREX langsung maupun yang berhenti semua ditagih terpisah. Climate Card hanya mengizinkan Anda keluar di stasiun bandara."]],
    "tools.transit-card.related": ["climate-card-vs-tmoney", "seoul-kpop-concert-survival"],
    "tools.transit-card.sources": [["Pemerintah Kota Seoul — pase singkat Climate Card", "https://news.seoul.go.kr/traffic/archives/510651"], ["Informasi tarif Seoul", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021"], ["Tarif AREX", "https://www.airportrailroad.com/train/normal/fare"]],

    # ---------------------------------------------------------------- airport
    "tools.airport-transfer.name": "Transfer bandara",
    "tools.airport-transfer.oneline": "Incheon atau Gimpo → Seoul",
    "tools.airport-transfer.title": "Dari Bandara Incheon ke Seoul: pembanding (2026) | K-TripKit",
    "tools.airport-transfer.desc": "Bandingkan AREX, bus limusin, dan taksi dari Incheon T1/T2 atau Gimpo ke Myeongdong, Hongdae, Gangnam, Jamsil, atau Seoul Station: biaya, waktu, dan kereta terakhir.",
    "tools.airport-transfer.summary": ["AREX berhenti semua ke Seoul Station ₩4.750 dari T1 dan ₩5.350 dari T2, 59–66 menit — pilihan termurah yang bisa diandalkan.", "Kereta berhenti semua terakhir berangkat dari T1 pukul 23:38 dan T2 pukul 23:32; setelah itu hanya taksi atau bus malam.", "Taksi ke Gangnam ₩75.000–90.000 dan 75 menit; bus bandara sekitar ₩17.000, lebih lambat tapi lebih mudah dengan koper."],
    "tools.airport-transfer.h1": "Dari bandara ke Seoul, tanpa menebak",
    "tools.airport-transfer.lede": "Tiga cara masuk, lima tempat menginap, dan satu batas yang menentukan semuanya: kereta terakhir. Pilih bandara, pangkalan, dan jam kedatangan.",
    "tools.airport-transfer.ui.airport": "Bandara kedatangan",
    "tools.airport-transfer.ui.area": "Tempat Anda menginap",
    "tools.airport-transfer.ui.party": "Jumlah orang",
    "tools.airport-transfer.ui.arrival": "Perkiraan jam tiba (KST)",
    "tools.airport-transfer.ui.compare": "Bandingkan pilihan",
    "tools.airport-transfer.ui.arex": "AREX + kereta bawah tanah",
    "tools.airport-transfer.ui.bus": "Bus bandara",
    "tools.airport-transfer.ui.taxi": "Taksi",
    "tools.airport-transfer.ui.fare": "Biaya",
    "tools.airport-transfer.ui.time": "Pintu ke pintu",
    "tools.airport-transfer.ui.recommend": "Terbaik untuk Anda",
    "tools.airport-transfer.ui.last": "Kereta terakhir",
    "tools.airport-transfer.ui.late": "Tiba setelah kereta terakhir — hanya taksi atau bus malam.",
    "tools.airport-transfer.ui.per_person": "per orang",
    "tools.airport-transfer.ui.for_party": "untuk {n}",
    "tools.airport-transfer.ui.note": "Perkiraan, dicek 8 Des 2026. Tarif taksi termasuk tol dan berubah mengikuti lalu lintas.",
    "tools.airport-transfer.ui.bus_note": "Bus limusin beroperasi kira-kira 05:30–22:00 tergantung rute.",
    "tools.airport-transfer.ui.arex_note": "Kereta berhenti semua; ekspres ₩13.000 dan 43 menit tetapi hanya berhenti di Seoul Station.",
    "tools.airport-transfer.ui.gmp": "Gimpo sudah di dalam Seoul: jalur 5/9 atau AREX, ₩1.550–1.750, 30–40 menit.",
    "tools.airport-transfer.ui.share": "Salin tautan",
    "tools.airport-transfer.ui.walk": "jalan kaki",
    "tools.airport-transfer.ui.best": "Disarankan",
    "tools.airport-transfer.how": [["Pilih bandara dan pangkalan", "Incheon punya dua terminal dan halte kereta dan busnya berbeda. Gimpo ada di dalam Seoul dan jauh lebih dekat."], ["Cocokkan jam tiba dengan kereta terakhir", "Kereta berhenti semua ke Seoul berangkat dari T1 pukul 23:38 dan T2 pukul 23:32. Mendarat larut berarti taksi atau bus malam."], ["Pilih menurut bagasi", "AREX paling cepat dan murah; limusin menurunkan Anda lebih dekat ke hotel; taksi satu-satunya pilihan pintu ke pintu."]],
    "tools.airport-transfer.faq": [["Apakah ekspres bandara layak?", "Hanya kalau Anda ke Seoul Station dan ingin menghemat 16 menit: ₩13.000 dibanding ₩4.750. Kereta ini tidak berhenti di Hongdae atau Bandara Gimpo."], ["Bisa pakai Climate Card dari bandara?", "Tidak. Anda hanya bisa keluar di Incheon T1/T2 dengan kartu itu, tidak bisa masuk. Bayar tarif AREX terpisah."], ["Bus bandara sampai jam berapa?", "Sebagian besar rute limusin berhenti sekitar pukul 22:00. Setelah itu, pakai kereta kalau masih jalan, lalu taksi."], ["Taksi ke Seoul berapa?", "₩55.000–95.000 tergantung kawasan, termasuk tol; taksi jumbo untuk 5 orang atau lebih lebih mahal."]],
    "tools.airport-transfer.related": ["climate-card-vs-tmoney", "google-maps-korea"],
    "tools.airport-transfer.sources": [["AREX — tarif dan jadwal", "https://www.airportrailroad.com/train/normal/fare"], ["Bandara Incheon — transportasi darat", "https://www.airport.kr/"], ["Pemerintah Kota Seoul — tarif transportasi", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021"]],

    # ---------------------------------------------------------------- taxi card
    "tools.taxi-card.name": "Kartu taksi dan tarif",
    "tools.taxi-card.oneline": "Kartu sopir + tarif",
    "tools.taxi-card.title": "Kartu alamat taksi bahasa Korea + perkiraan tarif (2026) | K-TripKit",
    "tools.taxi-card.desc": "Tunjukkan nama dan alamat bahasa Korea layar penuh untuk 50 tempat di Seoul, Busan, Jeju, dan Incheon, lalu lihat perkiraan tarif argo 2026 menurut jarak dan jam malam.",
    "tools.taxi-card.summary": ["Pilih tempatnya dan putar ponsel: nama dan alamat bahasa Korea memenuhi layar dan terbaca dari kursi depan.", "Argo Seoul mulai ₩4.800 untuk 1,6 km, lalu ₩100 tiap 131 m; tambahan malam 20% pukul 22:00–23:00 dan 02:00–04:00, serta 40% pukul 23:00–02:00.", "Tarif di sini hanya perkiraan jarak tanpa tol dan waktu tunggu — argo di mobil yang menentukan."],
    "tools.taxi-card.h1": "Kartu yang Anda sodorkan ke sopir",
    "tools.taxi-card.lede": "Pilih tujuan, tunjukkan nama dan alamat bahasa Korea, dan ketahui kira-kira berapa argo yang akan muncul.",
    "tools.taxi-card.ui.from": "Titik jemput",
    "tools.taxi-card.ui.to": "Tujuan",
    "tools.taxi-card.ui.choose": "Pilih tempat",
    "tools.taxi-card.ui.time": "Jam jemput",
    "tools.taxi-card.ui.now": "Sekarang",
    "tools.taxi-card.ui.estimate": "Hitung tarif",
    "tools.taxi-card.ui.card_kicker": "Tunjukkan ini ke sopir",
    "tools.taxi-card.ui.card_take": "Antar saya ke sini",
    "tools.taxi-card.ui.card_stop": "Berhenti di sini",
    "tools.taxi-card.ui.card_take_ko": "기사님, 여기로 가주세요",
    "tools.taxi-card.ui.card_stop_ko": "여기서 세워 주세요",
    "tools.taxi-card.ui.card_close": "Tutup",
    "tools.taxi-card.ui.copy_addr": "Salin alamat",
    "tools.taxi-card.ui.copied": "Tersalin",
    "tools.taxi-card.ui.open_naver": "Naver Map",
    "tools.taxi-card.ui.open_kakao": "Kakao Map",
    "tools.taxi-card.ui.custom_label": "Atau ketik tempat atau alamat bahasa Korea",
    "tools.taxi-card.ui.custom_ph": "mis. 서울 중구 명동길 53",
    "tools.taxi-card.ui.custom_hint": "Apa pun yang Anda ketik muncul di kartu persis seperti itu.",
    "tools.taxi-card.ui.fare_title": "Kira-kira argo akan menunjukkan",
    "tools.taxi-card.ui.distance": "Jarak (perkiraan)",
    "tools.taxi-card.ui.range": "Perkiraan tarif",
    "tools.taxi-card.ui.base_line": "Dasar {base} untuk {km} km, lalu {per} tiap {m} m",
    "tools.taxi-card.ui.night_line": "Tambahan malam {pct}",
    "tools.taxi-card.ui.night_off": "Tarif siang",
    "tools.taxi-card.ui.city_tariff": "Argo {city}",
    "tools.taxi-card.ui.note": "Jarak adalah garis lurus × 1,3. Tanpa tol, biaya panggil, atau waktu tunggu; argo yang menentukan.",
    "tools.taxi-card.ui.same": "Pilih dua tempat yang berbeda.",
    "tools.taxi-card.ui.custom_no_fare": "Alamat yang diketik tidak punya koordinat, jadi tidak ada perkiraan tarif — pakai tombol peta.",
    "tools.taxi-card.ui.hint": "50 tempat: Seoul, Incheon, Busan, dan Jeju.",
    "tools.taxi-card.ui.cities.seoul": "Seoul",
    "tools.taxi-card.ui.cities.incheon": "Incheon",
    "tools.taxi-card.ui.cities.busan": "Busan",
    "tools.taxi-card.ui.cities.jeju": "Jeju",
    "tools.taxi-card.ui.night_note": "Pita malam: Seoul dan Incheon 20% pukul 22:00–23:00 dan 02:00–04:00, 40% pukul 23:00–02:00; Busan 20% pukul 23:00–00:00, 30% pukul 00:00–02:00, 20% pukul 02:00–04:00; Jeju 20% pukul 23:00–04:00. Di Seoul argo beralih ke tarif malam sendiri (40%: dasar ₩6.700, ₩140 tiap 131 m).",
    "tools.taxi-card.how": [["Pilih tujuan", "Stasiun, istana, pasar, mal, pantai, dan venue konser di Seoul, Incheon, Busan, dan Jeju. Kalau tempat Anda tidak ada, ketik alamat bahasa Korea."], ["Putar ponsel", "Kartu memenuhi layar dalam bahasa Korea dengan “Antar saya ke sini” atau “Berhenti di sini”. Sopir membacanya dari kursi depan; tidak ada yang perlu dilafalkan."], ["Cek perkiraan tarif", "Pilih titik jemput dan jamnya. Rentangnya memakai tarif argo resmi kota itu dengan tambahan malam."]],
    "tools.taxi-card.faq": [["Ada tambahan untuk orang asing?", "Tidak. Argo di empat kota ini tidak menambah biaya untuk orang asing. Tambahan 20–30% hanya berlaku kalau perjalanan keluar dari wilayah layanan kota, dan total tambahannya dibatasi."], ["Kenapa rentang, bukan satu angka?", "Jarak adalah perkiraan garis lurus × 1,3 dan lalu lintas mengubah argo. Batas bawah untuk jalan lancar; batas atas menambah 15% biaya jarak untuk lampu merah dan antrean."], ["Bisa bayar dengan kartu?", "Hampir semua taksi di kota ini menerima kartu, tapi bawa tunai ₩20.000–30.000 untuk mobil lama dan malam hari."], ["Sebaiknya naik taksi ke Bandara Incheon?", "Hanya untuk dua orang atau lebih dengan bagasi. Tol dihitung terpisah dan tidak termasuk di sini; AREX ₩4.750–5.350 dan bus bandara sekitar ₩17.000 per orang."]],
    "tools.taxi-card.related": ["google-maps-korea", "airport-transfer"],
    "tools.taxi-card.sources": [["Pemerintah Kota Seoul — tarif taksi", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200023"], ["Asosiasi taksi Busan — tarif", "https://www.bstaxi.co.kr/?mid=fee"], ["Kota Incheon — tarif taksi", "https://www.incheon.go.kr/traffic/TR010201"], ["Provinsi Jeju — tabel tarif taksi", "http://www.jeju.go.kr/traffic/bus/taxifee.htm"], ["OpenStreetMap — koordinat tempat (ODbL)", "https://www.openstreetmap.org/copyright"]],
})
T.update({
    # ---------------------------------------------------------------- live korea
    "tools.live-korea.name": "Kurs dan cuaca langsung",
    "tools.live-korea.oneline": "Kurs, harga, cuaca, PM2.5",
    "tools.live-korea.title": "Korea: kurs hari ini, harga belanja, dan cuaca | K-TripKit",
    "tools.live-korea.desc": "Konversi KRW ke USD, IDR memakai kurs acuan hari ini, lihat harga barang sehari-hari, dan cek cuaca serta PM2.5 di Seoul, Busan, Jeju, dan Incheon.",
    "tools.live-korea.summary": ["Kartu kurs menampilkan kurs acuan dari open.er-api.com dan jam pembaruannya.", "Cuaca dan PM2.5 dari Open-Meteo; kalau permintaan gagal, kartu mengatakannya dan membiarkan angkanya kosong daripada menebak.", "Korea menandai PM2.5 di atas 36 ㎍/m³ sebagai buruk — pada tingkat itu masker membantu di luar ruangan."],
    "tools.live-korea.h1": "Kurs hari ini, cuaca hari ini",
    "tools.live-korea.lede": "Nilai won hari ini, harga sehari-hari, dan langit di empat kota.",
    "tools.live-korea.ui.amount": "Nominal",
    "tools.live-korea.ui.convert": "Konversi",
    "tools.live-korea.ui.from": "Dari",
    "tools.live-korea.ui.swap": "Tukar",
    "tools.live-korea.ui.to": "Ke",
    "tools.live-korea.ui.quick": "Nominal cepat",
    "tools.live-korea.ui.rate": "1 {cur} = ₩{krw}",
    "tools.live-korea.ui.updated": "Kurs diperbarui {time}",
    "tools.live-korea.ui.source": "Sumber",
    "tools.live-korea.ui.loading": "Memuat data hari ini…",
    "tools.live-korea.ui.error": "Data langsung tidak bisa dimuat. Kami tidak mengisi angka karangan — periksa koneksi lalu coba lagi.",
    "tools.live-korea.ui.retry": "Coba lagi",
    "tools.live-korea.ui.shop_title": "Harga barang di sini",
    "tools.live-korea.ui.shop_note": "Harga umum di Seoul, dicek 8 Des 2026, termasuk pajak.",
    "tools.live-korea.ui.items.coffee": "Americano",
    "tools.live-korea.ui.items.mask": "Sheet mask",
    "tools.live-korea.ui.items.taxi_base": "Tarif dasar taksi",
    "tools.live-korea.ui.items.convenience_lunch": "Makan siang minimarket",
    "tools.live-korea.ui.weather_title": "Hari ini di Korea",
    "tools.live-korea.ui.weather_sub": "Sekarang: suhu, hujan, dan debu halus",
    "tools.live-korea.ui.feels": "Terasa",
    "tools.live-korea.ui.rain": "Hujan sekarang",
    "tools.live-korea.ui.rain_chance": "Peluang hujan",
    "tools.live-korea.ui.high_low": "Tertinggi / terendah",
    "tools.live-korea.ui.dust": "PM2.5",
    "tools.live-korea.ui.dust_unit": "㎍/m³",
    "tools.live-korea.ui.grade.good": "Baik",
    "tools.live-korea.ui.grade.moderate": "Sedang",
    "tools.live-korea.ui.grade.bad": "Buruk",
    "tools.live-korea.ui.grade.very_bad": "Sangat buruk",
    "tools.live-korea.ui.outfit": "Pakaian",
    "tools.live-korea.ui.a_very_hot": "Pakaian tipis dan air",
    "tools.live-korea.ui.a_hot": "Cukup kaus",
    "tools.live-korea.ui.a_mild": "Jaket tipis",
    "tools.live-korea.ui.a_cool": "Jaket atau mantel",
    "tools.live-korea.ui.a_cold": "Mantel tebal dan sarung tangan",
    "tools.live-korea.ui.a_umbrella": "Bawa payung",
    "tools.live-korea.ui.a_mask": "Pakai masker di luar",
    "tools.live-korea.ui.cities.seoul": "Seoul",
    "tools.live-korea.ui.cities.busan": "Busan",
    "tools.live-korea.ui.cities.jeju": "Jeju",
    "tools.live-korea.ui.cities.incheon": "Incheon",
    "tools.live-korea.ui.wcode.0": "Cerah",
    "tools.live-korea.ui.wcode.1": "Sebagian besar cerah",
    "tools.live-korea.ui.wcode.2": "Berawan sebagian",
    "tools.live-korea.ui.wcode.3": "Berawan",
    "tools.live-korea.ui.wcode.45": "Kabut",
    "tools.live-korea.ui.wcode.48": "Kabut",
    "tools.live-korea.ui.wcode.51": "Gerimis",
    "tools.live-korea.ui.wcode.53": "Gerimis",
    "tools.live-korea.ui.wcode.55": "Gerimis",
    "tools.live-korea.ui.wcode.61": "Hujan",
    "tools.live-korea.ui.wcode.63": "Hujan",
    "tools.live-korea.ui.wcode.65": "Hujan lebat",
    "tools.live-korea.ui.wcode.66": "Hujan beku",
    "tools.live-korea.ui.wcode.67": "Hujan beku",
    "tools.live-korea.ui.wcode.71": "Salju",
    "tools.live-korea.ui.wcode.73": "Salju",
    "tools.live-korea.ui.wcode.75": "Salju lebat",
    "tools.live-korea.ui.wcode.77": "Butiran salju",
    "tools.live-korea.ui.wcode.80": "Hujan singkat",
    "tools.live-korea.ui.wcode.81": "Hujan singkat",
    "tools.live-korea.ui.wcode.82": "Hujan singkat lebat",
    "tools.live-korea.ui.wcode.85": "Hujan salju",
    "tools.live-korea.ui.wcode.86": "Hujan salju",
    "tools.live-korea.ui.wcode.95": "Badai petir",
    "tools.live-korea.ui.wcode.96": "Badai petir",
    "tools.live-korea.ui.wcode.99": "Badai petir",
    "tools.live-korea.ui.asof": "per pukul {time}",
    "tools.live-korea.ui.obs_note": "Cuaca dan kualitas udara dari Open-Meteo (data KMA dan CAMS). Waktunya KST.",
    "tools.live-korea.how": [["Konversi sambil belanja", "Ketik harganya, pilih mata uang Anda, dan nominal won berubah jadi rupiah. Tombol cepat mencakup jajan, belanja kecil, dan belanja lebih besar."], ["Lihat harga sehari-hari", "Americano, sheet mask, tarif dasar taksi, dan makan siang minimarket, dikonversi dengan kurs yang sama supaya Anda tahu harganya wajar atau tidak."], ["Lihat langit sebelum berpakaian", "Empat kota dengan suhu hari ini, peluang hujan, dan PM2.5, plus satu baris jawaban: jaket, payung, atau masker."]],
    "tools.live-korea.faq": [["Kursnya dari mana?", "open.er-api.com menerbitkan satu kurs acuan per hari untuk KRW. Kartu menampilkan jam pembaruannya. Ini bukan kurs bank atau kartu, jadi kartu Anda bisa beda 1–3%."], ["Cuacanya ramalan?", "Baris atas adalah pengamatan saat ini, ditambah suhu tertinggi, terendah, dan peluang hujan hari ini. Bukan ramalan per jam."], ["Apa arti PM2.5 buruk?", "Skala Korea: baik sampai 15 ㎍/m³, sedang sampai 35, buruk sampai 75, sangat buruk di atasnya. Pada buruk atau lebih, masker membantu di luar ruangan."], ["Apakah memakai lokasi saya?", "Tidak. Empat kotanya tetap, dan yang Anda ketik tidak keluar dari halaman."]],
    "tools.live-korea.related": ["money-payments-korea", "google-maps-korea"],
    "tools.live-korea.sources": [["ExchangeRate-API — kurs acuan harian", "https://www.exchangerate-api.com/docs/free"], ["Open-Meteo — API cuaca", "https://open-meteo.com/"], ["Open-Meteo — API kualitas udara", "https://open-meteo.com/en/docs/air-quality-api"], ["AirKorea — tingkat PM2.5", "https://www.airkorea.or.kr/"]],

    # ---------------------------------------------------------------- emergency
    "tools.emergency.name": "Darurat dan apotek",
    "tools.emergency.oneline": "119, 112, 1330 satu ketuk",
    "tools.emergency.title": "Nomor darurat dan kartu apotek bahasa Korea | K-TripKit",
    "tools.emergency.checked": "Dicek 12 Desember 2026",
    "tools.emergency.desc": "Telepon 119, 112, 1330, atau 1345 dengan satu ketuk, temukan apotek atau IGD terdekat yang buka, dan tunjukkan dua belas kalimat bahasa Korea ke apoteker, dokter, atau polisi.",
    "tools.emergency.summary": ["119 untuk pemadam dan ambulans, 112 untuk polisi, keduanya menjawab 24 jam tanpa perlu bahasa Korea.", "1330 adalah hotline wisata: Inggris, Jepang, dan Tionghoa 24 jam, dan bisa menyambungkan ke 119 atau 1345.", "Apotek tutup sekitar pukul 19:00 dan hampir semua tutup hari Minggu; apotek malam buka 22:00–01:00."],
    "tools.emergency.h1": "Siapa yang ditelepon dan apa yang ditunjukkan",
    "tools.emergency.lede": "Empat nomor, apotek terdekat yang masih buka, dan kata-kata Korea untuk mengatakan bagian mana yang sakit.",
    "tools.emergency.ui.call_head": "Telepon sekarang",
    "tools.emergency.ui.numbers.119.label": "Ambulans · Pemadam",
    "tools.emergency.ui.numbers.119.note": "24 jam · ada penerjemah di sambungan",
    "tools.emergency.ui.numbers.112.label": "Polisi",
    "tools.emergency.ui.numbers.112.note": "24 jam",
    "tools.emergency.ui.numbers.1330.label": "Hotline wisata",
    "tools.emergency.ui.numbers.1330.note": "24 jam · EN JA ZH · dari luar negeri +82-2-1330",
    "tools.emergency.ui.numbers.1345.label": "Bantuan imigrasi",
    "tools.emergency.ui.numbers.1345.note": "Sen–Jum 09–22",
    "tools.emergency.ui.call_note": "Semuanya bisa dari ponsel Korea tanpa kode area. 1330 menjawab dalam bahasa Inggris, Jepang, dan Tionghoa siang malam, dan bisa menyambungkan Anda ke 119 atau 1345.",
    "tools.emergency.ui.sms_head": "Tidak bisa bicara? Tulis saja",
    "tools.emergency.ui.sms_body": "Sejak 10 Desember 2026, situs dan aplikasi 119 menerima laporan tertulis dalam bahasa Inggris, Jepang, atau Tionghoa dan menerjemahkannya ke bahasa Korea.",
    "tools.emergency.ui.sms_link": "Halaman laporan 119",
    "tools.emergency.ui.map_head": "Cari yang masih buka",
    "tools.emergency.ui.map_pharmacy": "Apotek",
    "tools.emergency.ui.map_night": "Apotek malam",
    "tools.emergency.ui.map_er": "IGD",
    "tools.emergency.ui.map_egen": "E-gen · status IGD",
    "tools.emergency.ui.map_note": "Tiga yang pertama membuka Naver Map di lokasi Anda. E-gen adalah halaman pemerintah yang menunjukkan IGD mana yang kosong sekarang.",
    "tools.emergency.ui.show_head": "Tunjukkan dalam bahasa Korea",
    "tools.emergency.ui.show_sub": "Ketuk kalimatnya, lalu putar ponselnya.",
    "tools.emergency.ui.group_pharmacy": "Di apotek",
    "tools.emergency.ui.group_help": "Dalam keadaan darurat",
    "tools.emergency.ui.lines.fever": "Demam",
    "tools.emergency.ui.lines.stomach": "Perut",
    "tools.emergency.ui.lines.cold": "Pilek",
    "tools.emergency.ui.lines.rash": "Ruam",
    "tools.emergency.ui.lines.injury": "Cedera",
    "tools.emergency.ui.lines.tooth": "Sakit gigi",
    "tools.emergency.ui.lines.ambulance": "Ambulans",
    "tools.emergency.ui.lines.er": "IGD",
    "tools.emergency.ui.lines.nokorean": "Tidak bisa bahasa Korea",
    "tools.emergency.ui.lines.theft": "Lapor pencurian",
    "tools.emergency.ui.lines.lost": "Saya tersesat",
    "tools.emergency.ui.lines.chest": "Nyeri dada",
    "tools.emergency.ui.hotel_label": "Hotel Anda (opsional)",
    "tools.emergency.ui.hotel_ph": "Nama atau alamat hotel",
    "tools.emergency.ui.hotel_note": "Hanya disimpan di ponsel ini, jadi kartu berikutnya sudah membawanya.",
    "tools.emergency.ui.card_title": "Tunjukkan layar ini",
    "tools.emergency.ui.card_sub": "Bahasa Korea untuk konter",
    "tools.emergency.ui.close": "Tutup",
    "tools.emergency.ui.copy": "Salin bahasa Korea",
    "tools.emergency.ui.share": "Bagikan",
    "tools.emergency.ui.speak": "Putar dalam bahasa Korea",
    "tools.emergency.ui.speak_fail": "Peramban ini tidak bisa memutar audio Korea",
    "tools.emergency.ui.copied": "Tersalin",
    "tools.emergency.ui.empty": "Pilih kalimat dulu",
    "tools.emergency.ui.note": "Ini bukan saran medis: obat yang Anda minum adalah keputusan apoteker atau dokter.",
    "tools.emergency.ui.pharm_note": "Jam hari kerja sekitar 09:00–19:00, hampir semua apotek tutup hari Minggu, dan apotek 24 jam jarang. Apotek malam publik buka 22:00–01:00: Seoul punya 39, dan 28 di antaranya buka setiap hari sepanjang tahun.",
    "tools.emergency.ui.conv_note": "Minimarket yang terdaftar di kantor kecamatan menjual 13 obat dasar menurut daftar pemerintah: demam dan nyeri, obat pilek, tablet dan plester pencernaan, satu bungkus per orang dan tidak untuk anak di bawah 12 tahun.",
    "tools.emergency.how": [["Ketuk nomornya", "Keempatnya bisa dari ponsel Korea mana pun. 1330 dan 1345 juga menerima panggilan +82-2- dari SIM asing."], ["Cari yang buka", "Naver Map terbuka di lokasi Anda untuk apotek, apotek malam, atau IGD; E-gen menunjukkan IGD mana yang menerima pasien."], ["Pilih kalimatnya", "Demam, perut, batuk, ruam, cedera, sakit gigi, ambulans, IGD, pencurian, tersesat, nyeri dada."], ["Serahkan ponselnya", "Baris Korea besar itulah yang dibaca apoteker, dokter, atau polisi. Putar suaranya kalau konter lebih suka mendengar."]],
    "tools.emergency.faq": [["Apakah mereka bisa bahasa Inggris kalau saya telepon 119?", "Pusat panggilan 119 menyambungkan penerjemah untuk bahasa Inggris dan bahasa lain yang umum. Sejak 10 Desember 2026, situs dan aplikasinya juga menerima laporan tertulis dalam bahasa Inggris, Jepang, atau Tionghoa dan menerjemahkannya ke bahasa Korea."], ["Beli obat jam 1 pagi di mana?", "Apotek malam publik (simya-yakguk) buka 22:00–01:00; Seoul punya 39. Setelah itu apotek 24 jam jarang, jadi pilihan nyatanya minimarket terdaftar yang menjual 13 obat dasar."], ["Perlu KTP atau asuransi di apotek?", "Tidak. Obat bebas tidak perlu identitas, asuransi, atau alamat Korea. Resep hanya untuk obat yang memang wajib resep, dan itu ditulis dokter, bukan Anda."], ["Apakah rumah sakit menerima saya kalau tidak bisa bahasa Korea?", "Rumah sakit universitas punya klinik internasional dengan staf berbahasa Inggris. Di tempat lain, tunjukkan kartu di halaman ini dan telepon 1330 untuk penerjemahan."]],
    "tools.emergency.related": ["diet-card", "korea-essentials-1330"],
    "tools.emergency.sources": [["Organisasi Pariwisata Korea — hotline 1330", "https://english1.visitkorea.or.kr/enu/TRV/TV_ENG_3_1.jsp"], ["Kementerian Kehakiman — pusat kontak imigrasi 1345", "https://immigration.go.kr/immigration/1530/subview.do"], ["Badan Nasional Pemadam Kebakaran — pusat laporan 119", "https://www.119.go.kr/Center119/"], ["Kementerian Kesehatan — obat yang dijual di luar apotek", "https://www.mohw.go.kr/menu.es?mid=a10702040200"], ["Pemerintah Kota Seoul — 39 apotek malam, 22:00–01:00", "https://news.seoul.go.kr/welfare/archives/567003"], ["Pusat Medis Darurat Nasional — pencarian IGD E-gen", "https://www.e-gen.or.kr/egen/search_emergency_room.do"]],

    # ---------------------------------------------------------------- numbers
    "tools.korean-numbers.name": "Angka dan uang Korea",
    "tools.korean-numbers.oneline": "Baca harga dalam bahasa Korea",
    "tools.korean-numbers.title": "Angka dan harga bahasa Korea, dibaca keras (2026) | K-TripKit",
    "tools.korean-numbers.checked": "Dicek 14 Desember 2026",
    "tools.korean-numbers.desc": "Ketik nominal apa pun dan lihat bagaimana kasir mengatakannya dalam bahasa Korea —25.000 adalah 이만 오천 원— lengkap dengan kata satuannya, kartu untuk diangkat, dan audio Korea.",
    "tools.korean-numbers.summary": ["Orang Korea membaca harga dengan angka Sino-Korea —일, 이, 삼— dan tidak pernah 하나, 둘.", "십 10, 백 100, 천 1.000, 만 10.000: 25.000 adalah 이만 오천, bukan 이십오천.", "Nominal besar dihitung dalam 만: 100.000 adalah 십만 dan 1.000.000 adalah 백만."],
    "tools.korean-numbers.h1": "Setiap harga, seperti kata kasir",
    "tools.korean-numbers.lede": "Ketik apa yang tertera di struk atau argo, lalu dapatkan bahasa Koreanya, potongan-potongannya, dan kartu untuk diangkat.",
    "tools.korean-numbers.ui.amount": "Nominal dalam won",
    "tools.korean-numbers.ui.amount_hint": "Hanya angka, sampai 999.999.999",
    "tools.korean-numbers.ui.said": "Cara mengatakannya",
    "tools.korean-numbers.ui.parts": "Per potongan",
    "tools.korean-numbers.ui.empty": "Ketik nominal dulu",
    "tools.korean-numbers.ui.speak": "Putar dalam bahasa Korea",
    "tools.korean-numbers.ui.speak_fail": "Peramban ini tidak bisa memutar audio Korea",
    "tools.korean-numbers.ui.show": "Tampilkan kartu",
    "tools.korean-numbers.ui.copy": "Salin bahasa Korea",
    "tools.korean-numbers.ui.copied": "Tersalin",
    "tools.korean-numbers.ui.card_title": "Apakah ini harganya?",
    "tools.korean-numbers.ui.card_foot": "Angkat kartunya, atau ketuk putar dan biarkan dia mendengar.",
    "tools.korean-numbers.ui.close": "Tutup",
    "tools.korean-numbers.how": [["Ketik nominalnya", "Seperti di struk, argo, atau menu: 4800 atau 25.000. Titik dan koma tidak masalah."], ["Baca potongannya", "Tiap chip adalah satu kata satuan. 이만 adalah 20.000 dan 오천 adalah 5.000, jadi bunyinya menempel pada harganya."], ["Ucapkan atau tunjukkan", "Putar bahasa Koreanya, atau putar ponselnya: kartu menanyakan apakah itu harganya."]],
    "tools.korean-numbers.faq": [["Kenapa 25.000 jadi 이만 오천, bukan 이십오천?", "Bahasa Korea mengelompokkan angka per empat digit, jadi 만 adalah 10.000. Harga dibaca sebagai sekian 만 ditambah sisanya: 이(2)만 오천(5.000). 이십오천 dimengerti, tetapi kasir mengatakan 이만 오천."], ["Sino-Korea atau asli, mana yang dipakai toko?", "Uang, harga, nomor telepon, tanggal, dan menit memakai deret Sino-Korea: 일, 이, 삼. Angka asli (하나, 둘) hanya di depan kata hitung —한 개, 두 명, 세 시— dan tidak lagi wajar di atas 99."], ["Sopir bilang 십오천 — itu 15.000?", "Ya. Sebagian orang membaca 15.000 sebagai 십오천 (sepuluh ribu, lima ribu) alih-alih 만 오천. Keduanya 15.000 won, jadi dengarkan 만 sebagai penanda 10.000."], ["Apakah jalan tanpa sinyal?", "Semuanya ada di halaman: konversinya berjalan di peramban dan audionya memakai suara Korea yang sudah ada di ponsel Anda. Sekali dibuka, tetap jalan di dalam terowongan kereta."]],
    "tools.korean-numbers.related": ["taxi-card", "live-korea"],
    "tools.korean-numbers.sources": [["Institut Nasional Bahasa Korea — angka dan cara menggabungkannya", "https://korean.go.kr/nkview/nknews/200408/73_5.html"], ["Kamus Standar Bahasa Korea — entri 수사", "https://kdict.korean.go.kr/standard/main/main.do"], ["Bank of Korea — uang kertas dan logam yang berlaku", "https://www.bok.or.kr/portal/main/contents.do?menuNo=200738"]],
    "tools.korean-numbers.tables.units_head": "Lima kata di balik setiap harga",
    "tools.korean-numbers.tables.units_cols": ["Korea", "Nilai", "Kedengarannya"],
    "tools.korean-numbers.tables.prices_head": "Harga yang akan Anda dengar minggu ini",
    "tools.korean-numbers.tables.prices_cols": ["Apa", "Korea", "Nominal"],
    "tools.korean-numbers.tables.count_head": "Menghitung benda memakai deret lain",
    "tools.korean-numbers.tables.count_body": "Di depan kata hitung, angka asli kembali dipakai: 한 개 (satu benda), 두 명 (dua orang), 세 시 (pukul tiga). Mulai lima ke atas bentuk biasa sudah wajar — 다섯, 열, 스무.",
    "tools.korean-numbers.tables.labels.subway": "Satu kali naik kereta",
    "tools.korean-numbers.tables.labels.tmoney": "Kartu T-money, kosong",
    "tools.korean-numbers.tables.labels.arex": "Kereta AREX, T1 → Seoul",
    "tools.korean-numbers.tables.labels.taxi": "Taksi Seoul, tarif buka",
    "tools.korean-numbers.tables.labels.climate1": "Climate Card, 1 hari",
    "tools.korean-numbers.tables.labels.refund_min": "Minimum pengembalian pajak per struk",
    "tools.korean-numbers.tables.labels.bus": "Bus limusin bandara",
    "tools.korean-numbers.tables.labels.climate7": "Climate Card, 7 hari",
})
T.update({
    # ---------------------------------------------------------------- guide: olive young
    "guides.olive-young-tax-refund.name": "Pengembalian pajak Olive Young",
    "guides.olive-young-tax-refund.oneline": "Pengembalian di Olive Young",
    "guides.olive-young-tax-refund.title": "Olive Young: pengembalian pajak dan panduan belanja (2026) | K-TripKit",
    "guides.olive-young-tax-refund.desc": "Cara mendapat pengembalian pajak langsung di Olive Young 2026: paspor, minimum ₩15.000, batas ₩1.000.000, nominal asli, dan trik tingkatannya.",
    "guides.olive-young-tax-refund.summary": ["Tunjukkan paspor fisik di kasir dengan petugas sebelum membayar; minimum ₩15.000 per struk.", "Uang kembali 5–8%, bukan 10% — ₩100.000 kembali ₩7.000.", "Di bawah ₩1.000.000 per struk; ₩5.000.000 total per perjalanan."],
    "guides.olive-young-tax-refund.h1": "Pengembalian pajak di Olive Young: versi 5 menit",
    "guides.olive-young-tax-refund.lede": "Tunjukkan paspor sebelum membayar, jaga tiap struk minimal ₩15.000, dan Anda keluar dengan 5–8% kembali. Ini panduan untuk konter, angka aslinya, dan kesalahan yang membuat pengembalian hangus.",
    "guides.olive-young-tax-refund.body": """
<div class="keybox">
  <p class="keybox-title">Jawaban singkat</p>
  <ul>
    <li><strong>Minimum ₩15.000 per struk</strong>, termasuk pajak. Dua struk ₩9.000 tidak dapat apa-apa.</li>
    <li><strong>Di bawah ₩1.000.000 per struk</strong> untuk pengembalian langsung di kasir; <strong>₩5.000.000 total per perjalanan</strong>.</li>
    <li><strong>Kembali 5–8%</strong>, bukan 10%. Angka tepatnya dari tabel tingkatan operator.</li>
    <li><strong>Bawa paspor fisik.</strong> Foto di ponsel tidak berlaku.</li>
    <li><strong>Bayar di kasir dengan petugas</strong>, bukan di mesin kasir mandiri.</li>
  </ul>
</div>

<p>Olive Young adalah tempat termudah di Korea untuk mencoba sistem pengembalian pajak, karena hampir semua cabang di kawasan wisata melakukannya di kasir. Aturannya berlaku nasional; tabel pengembalian milik operator yang tercetak di slip Anda — biasanya Global Tax Free atau Global Blue.</p>

<h2>Uang yang benar-benar kembali</h2>
<p>Belanja ₩100.000 kembali ₩7.000, yaitu 7,0%. Belanja ₩120.000 juga kembali ₩7.000 — 5,8%. Tabelnya seperti tangga, bukan persentase, jadi nominalnya melonjak di titik tertentu.</p>
<table class="tbl">
  <thead><tr><th>Satu struk</th><th>Pengembalian</th><th>Persentase harga</th></tr></thead>
  <tbody>
    <tr><td>₩15.000–29.999</td><td>₩1.000</td><td>3,3–6,7%</td></tr>
    <tr><td>₩30.000–49.999</td><td>₩2.000</td><td>4,0–6,7%</td></tr>
    <tr><td>₩50.000–74.999</td><td>₩3.000</td><td>4,0–6,0%</td></tr>
    <tr><td>₩75.000–99.999</td><td>₩5.000</td><td>5,0–6,7%</td></tr>
    <tr><td>₩100.000–124.999</td><td>₩7.000</td><td>5,6–7,0%</td></tr>
    <tr><td>₩200.000–224.999</td><td>₩12.000</td><td>5,3–6,0%</td></tr>
    <tr><td>₩500.000–549.999</td><td>₩35.000</td><td>6,4–7,0%</td></tr>
    <tr><td>₩1.000.000 ke atas</td><td colspan="2">Tidak ada pengembalian langsung — lihat jalur bandara di bawah</td></tr>
  </tbody>
</table>

<h2>Di konter, berurutan</h2>
<ol class="steps">
  <li><strong>Pilih kasir dengan petugas.</strong> Mesin kasir mandiri tidak bisa memeriksa paspor, dan kupon global Olive Young juga tidak berlaku di sana.</li>
  <li><strong>Katakan “tax refund” dan serahkan paspor</strong> sebelum kasir memindai apa pun. Toko melaporkan penjualannya ke Bea Cukai Korea secara elektronik.</li>
  <li><strong>Bayar harga yang sudah dipotong.</strong> Untuk pengembalian langsung tidak ada langkah di bandara.</li>
  <li><strong>Simpan struknya</strong> sampai Anda keluar dari Korea. Bea Cukai bisa memintanya.</li>
  <li><strong>Keluar dari Korea dalam tiga bulan</strong> dengan barangnya — itu syarat pengembaliannya.</li>
</ol>

<h2>Trik tingkatan yang benar-benar berguna</h2>
<p>Karena pengembaliannya tetap di dalam tiap rentang, won terakhir sebelum batas adalah tawaran terburuk. Belanja ₩29.999 dapat ₩1.000; belanja ₩30.000 dapat ₩2.000. Batas yang berguna adalah ₩30.000, ₩75.000, dan ₩100.000.</p>
<p>Kalau Anda sudah membeli ₩95.000 dan ada sheet mask ₩5.000 yang toh akan dipakai, menambahkannya membawa Anda ke ₩100.000 dan pengembaliannya dari ₩5.000 ke ₩7.000. Itu ₩2.000 nyata. Jangan mengarang belanja demi melewati batas — keuntungannya hanya beberapa ribu won.</p>

<h2>Kalau belanja Anda ₩1.000.000 atau lebih</h2>
<p>Tepat ₩1.000.000 tidak dapat pengembalian langsung; aturannya <em>di bawah</em> ₩1.000.000 per struk. Bayar penuh, minta dokumen pengembalian, dan klaim di konter pusat kota atau di bandara. Di bandara urutannya: check-in dan cap bea cukai dulu kalau pengembaliannya ₩75.000 atau lebih, lalu ke konter pengembalian setelah pemeriksaan. Barangnya mungkin perlu ditunjukkan.</p>

<h2>Lima cara orang kehilangan pengembalian</h2>
<ul>
  <li><strong>Kasir mandiri.</strong> Tanpa pemeriksaan paspor, tanpa pengembalian.</li>
  <li><strong>Foto paspor.</strong> Toko harus melihat buku fisiknya.</li>
  <li><strong>Memecah belanja ke beberapa struk</strong> supaya di bawah batas. Tiap struk dinilai terpisah dan toko bisa kehilangan izin kalau melakukannya sengaja.</li>
  <li><strong>Membuka produk</strong> sebelum bea cukai melihatnya, di jalur bandara.</li>
  <li><strong>Lupa batas ₩5.000.000 per perjalanan.</strong> Batas itu menghitung semua toko, bukan hanya Olive Young.</li>
</ul>

<h2>Catatan khusus Olive Young</h2>
<p>Tidak semua cabang menyediakan layanan ini. Di halaman toko dalam aplikasi Olive Young, cari <strong>택스리펀드 (즉시환급)</strong> — pengembalian langsung — beda dengan 택스리펀드 biasa. Cabang wisata di Myeongdong, Gangnam, Hongdae, dan Incheon T1 hampir selalu punya; cabang di permukiman kadang hanya menerbitkan bono bandara.</p>
<p>Barang higienis, kantong belanja, dan buah kering dikecualikan di sebagian cabang, jadi total yang bisa dikembalikan bisa lebih kecil dari belanja Anda. Kupon global Olive Young dan pengembalian pajak biasanya bisa digabung, tetapi kupon dipakai dulu dan pengembalian dihitung dari yang benar-benar Anda bayar.</p>

<p>Tabel lengkap dan tebing 1 won-nya ada di <a href='/id/blog/korea-tax-refund-brackets-thresholds-2026/'>tabel pengembalian dengan tebing</a>. Untuk menghitung satu struk, pakai <a href='/id/tools/tax-refund/'>kalkulator pengembalian pajak Korea</a>. Jam dan batas di kedua bandara ada di panduan <a href='/id/blog/korea-tax-refund-gimpo-vs-incheon-2026/'>loket pengembalian pajak bandara Gimpo</a>.</p>

<p class="note">Aturan dicek 8 Desember 2026 dari panduan VisitKorea dan Bea Cukai Korea. Tiap operator menerbitkan tabelnya sendiri; slip Anda yang menentukan.</p>
""",
    "guides.olive-young-tax-refund.sources": [["VisitKorea — panduan lengkap pengembalian pajak", "https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=248765"], ["Bea Cukai Korea — pengembalian pajak wisatawan", "https://www.customs.go.kr/"], ["Olive Young Global", "https://global.oliveyoung.com/"]],

    # ---------------------------------------------------------------- guide: google maps
    "guides.google-maps-korea.name": "Google Maps di Korea",
    "guides.google-maps-korea.oneline": "Kenapa Google Maps gagal",
    "guides.google-maps-korea.title": "Kenapa Google Maps gagal di Korea: Naver Map dan Kakao T | K-TripKit",
    "guides.google-maps-korea.desc": "Google Maps masih tidak bisa memberi rute jalan kaki atau berkendara di Korea pada 2026. Atur Naver Map dan Kakao T: bahasa, pembayaran taksi, dan kebiasaan menghafal nomor pintu keluar.",
    "guides.google-maps-korea.summary": ["Google Maps tidak punya rute jalan kaki atau berkendara di Korea per Desember 2026.", "Pakai Naver Map untuk jalan kaki, transportasi, dan nomor pintu keluar; KakaoMap sebagai cadangan.", "Untuk taksi, pakai Kakao T, dengan “bayar ke sopir” kalau kartu Anda gagal."],
    "guides.google-maps-korea.h1": "Kenapa Google Maps gagal di Korea",
    "guides.google-maps-korea.lede": "Google Maps akan menemukan restorannya lalu menolak mengantar Anda ke sana dengan jalan kaki. Ini bukan bug dan belum diperbaiki. Ini yang berubah pada 2026, dan pengaturan sepuluh menit sebagai penggantinya.",
    "guides.google-maps-korea.body": """
<div class="keybox">
  <p class="keybox-title">Jawaban singkat</p>
  <ul>
    <li><strong>Google Maps tidak punya rute jalan kaki atau berkendara di Korea</strong> (dicek Desember 2026). Pencarian tempat, ulasan, dan rute kereta/bus tetap jalan.</li>
    <li><strong>Pakai Naver Map</strong> untuk jalan kaki, transportasi, dan nomor pintu keluar; <strong>KakaoMap</strong> sebagai cadangan.</li>
    <li><strong>Pakai Kakao T</strong> untuk taksi, dengan “bayar ke sopir” kalau kartu Anda gagal.</li>
    <li><strong>Salin alamat dalam bahasa Korea.</strong> Alamat bahasa Inggris sering berakhir di cabang yang salah.</li>
  </ul>
</div>

<h2>Kenapa tidak jalan</h2>
<p>Korea membatasi pengiriman peta dasarnya berskala 1:5.000 ke luar negeri. Google menghitung rute di server di luar Korea, jadi bertahun-tahun tidak punya peta rinci untuk dipakai. Pada 27 Februari 2026 pemerintah menyetujui ekspor itu dengan syarat; pada 13 November 2026 pemerintah memastikan Google memenuhi syarat keamanan, termasuk mengaburkan lokasi militer dan memproses data di server mitra Korea. Google mengatakan akan meluncurkan navigasi penuh, dan media Korea memperkirakannya pada 2027 — tetapi per Desember 2026 tab jalan kaki dan berkendara masih tidak memberi rute.</p>
<p>Persetujuan bukan peluncuran. Sampai fiturnya muncul di ponsel Anda, andalkan Naver Map.</p>

<h2>Yang masih bagus di Google</h2>
<p>Pakai Google untuk mencari: ulasan berbahasa Inggris, foto, jam buka, dan menyimpan daftar sebelum terbang. Lalu pindahkan tempatnya ke Naver Map, yang membaca data peta Korea dan memberi 200 meter terakhir — bagian yang benar-benar penting.</p>

<h2>Atur Naver Map (10 menit)</h2>
<ol class="steps">
  <li><strong>Pasang Naver Map</strong> (네이버 지도). Tersedia dalam bahasa Inggris, Jepang, Tionghoa tradisional dan sederhana — satu-satunya aplikasi peta Korea dengan keempatnya.</li>
  <li><strong>Ganti bahasanya</strong> di Pengaturan → Bahasa. Menu dan nama tempat ikut berubah.</li>
  <li><strong>Pakai tab transportasi</strong> untuk kereta dan bus. Menampilkan kedatangan langsung, rute termurah, dan pintu keluar yang harus diambil.</li>
  <li><strong>Simpan hotel dan venue</strong> sebagai favorit, dengan alamat bahasa Korea. Tekan lama peta untuk menaruh pin kalau pencarian gagal.</li>
  <li><strong>Nyalakan rute jalan kaki</strong> untuk bagian terakhir; Google berhenti di pintu keluar stasiun.</li>
</ol>

<h2>Atur Kakao T untuk taksi</h2>
<p>Kakao T butuh akun Kakao, dan pendaftarannya minta kode SMS. SIM wisata dengan telepon dan SMS lebih baik daripada eSIM data saja. Aplikasinya tersedia dalam bahasa Inggris, Jepang, dan Korea.</p>
<ul>
  <li><strong>Pembayaran:</strong> Visa, Mastercard, JCB, dan Amex asing terdaftar untuk taksi. Tambahkan kartunya di Info Saya → Kelola pembayaran; namanya harus sama dengan akun.</li>
  <li><strong>Kalau pendaftaran gagal:</strong> pilih “bayar ke sopir” lalu bayar dengan kartu atau tunai di mobil.</li>
  <li><strong>Biaya:</strong> panggilan biasa tanpa biaya platform; Blue/Deluxe menambah ₩0–5.000 tergantung permintaan, dan membatalkan lebih dari semenit setelah sopir menerima dikenai ₩2.000.</li>
</ul>

<h2>Kebiasaan yang menyelamatkan Anda</h2>
<ul>
  <li><strong>Nomor pintu keluar.</strong> “Pintu 2” lebih berguna daripada pin. Naver Map menunjukkannya; rambu stasiun bernomor.</li>
  <li><strong>Alamat nama jalan.</strong> Alamat Korea seperti “서울특별시 마포구 양화로 45”. Salin seluruhnya, termasuk kota dan kecamatan.</li>
  <li><strong>Nama cabang.</strong> Jaringan punya puluhan cabang bernama sama. Cek kecamatannya di daftar sebelum berjalan.</li>
  <li><strong>Tanjakan dan terowongan.</strong> 300 m garis lurus bisa jadi 15 menit mendaki. Percayai rute jalan kaki, bukan pinnya.</li>
  <li><strong>Data.</strong> Unduh peta luring atau beli SIM di bandara; navigasi tanpa data tidak berguna.</li>
</ul>

<h2>Datang dari Bandara Incheon</h2>
<p>Naik AREX berhenti semua (₩4.750 ke Seoul Station dari T1, ₩5.350 dari T2) daripada ekspres ₩13.000, kecuali Anda terburu-buru. Lalu pindah ke Naver Map untuk kereta dan jalannya. Google bisa menunjukkan jalur rel bandara, tetapi tidak akan memandu dari pintu keluar stasiun ke pintu hotel.</p>

<p class="note">Persetujuan ekspor peta dikonfirmasi pada 13 November 2026; belum ada tanggal peluncuran navigasinya. Dicek 8 Desember 2026.</p>
""",
    "guides.google-maps-korea.sources": [["Kementerian Tanah, Infrastruktur, dan Transportasi — keputusan ekspor data peta", "https://www.molit.go.kr/"], ["Naver Map", "https://map.naver.com/"], ["Kakao T", "https://www.kakaomobility.com/"], ["VisitKorea — aplikasi transportasi", "https://english.visitkorea.or.kr/"]],
})
T.update({
    # ---------------------------------------------------------------- guide: climate card
    "guides.climate-card-vs-tmoney.name": "Climate Card vs T-money",
    "guides.climate-card-vs-tmoney.oneline": "Pase mana yang menang 2026",
    "guides.climate-card-vs-tmoney.title": "Climate Card vs T-money 2026: panduan lengkap | K-TripKit",
    "guides.climate-card-vs-tmoney.desc": "Climate Card Seoul berubah pada 1 Oktober 2026: pase 30 hari berakhir dan pase wisata kini hanya mencakup Seoul. Harga, hitungan impas, dan kartu mana yang dibeli.",
    "guides.climate-card-vs-tmoney.summary": ["Climate Card 30 hari berakhir 1 Oktober 2026; wisatawan memakai pase 1/2/3/5/7 hari.", "Pase wisata kini hanya mencakup Seoul — bukan Gyeonggi, Incheon, atau kereta bandara.", "7 hari dengan 4+ naik sehari: pase menang. Dua hari santai: T-money menang."],
    "guides.climate-card-vs-tmoney.h1": "Climate Card vs T-money pada 2026",
    "guides.climate-card-vs-tmoney.lede": "Climate Card 30 hari sudah tidak dijual, pase wisata berhenti di batas Seoul, dan tarif kereta ₩1.550. Kartu yang tepat tergantung berapa kali Anda benar-benar naik sehari.",
    "guides.climate-card-vs-tmoney.body": """
<div class="keybox">
  <p class="keybox-title">Jawaban singkat</p>
  <ul>
    <li><strong>1–2 hari:</strong> T-money, kecuali Anda naik 4 kali atau lebih sehari.</li>
    <li><strong>3 hari:</strong> pase ₩10.000 impas pada sekitar 6–7 kali naik total.</li>
    <li><strong>5–7 hari:</strong> biasanya pase menang; pase 7 hari ₩20.000 untuk naik tanpa batas.</li>
    <li><strong>Perjalanan ke Gyeonggi, Incheon, atau kereta bandara:</strong> tetap bawa T-money.</li>
  </ul>
</div>

<h2>Yang berubah pada 1 Oktober 2026</h2>
<p>Seoul mengakhiri Climate Card 30 hari prabayar dan pascabayar pada 30 September 2026. Warga beralih ke pase gaya pengembalian (기후동행패스) sejak 1 September. Wisatawan masih punya <strong>pase jangka pendek</strong>: 1, 2, 3, 5, dan 7 hari.</p>
<p>Perubahan besarnya ada di peta. Sejak 1 Oktober 2026 pase pendek hanya mencakup <strong>bus berizin Seoul dan ruas kereta Seoul</strong>. Anda bisa naik sampai Incheon T1/T2 dan keluar di sana, tetapi tidak bisa naik di sana. Jalur Shinbundang, GTX, kereta di luar Seoul, bus antarkota, dan bus bandara tidak dicakup. Kalau melewati batas, petugas menagih tarif penuh dari tempat Anda naik.</p>

<h2>Harga</h2>
<table class="tbl">
  <thead><tr><th>Pase</th><th>Harga</th><th>Impas pada ₩1.550 per naik</th></tr></thead>
  <tbody>
    <tr><td>1 hari</td><td>₩5.000</td><td>4 kali naik</td></tr>
    <tr><td>2 hari</td><td>₩8.000</td><td>6 kali naik</td></tr>
    <tr><td>3 hari</td><td>₩10.000</td><td>7 kali naik</td></tr>
    <tr><td>5 hari</td><td>₩15.000</td><td>10 kali naik</td></tr>
    <tr><td>7 hari</td><td>₩20.000</td><td>13 kali naik</td></tr>
  </tbody>
</table>
<p>Tambahkan <strong>₩3.000</strong> untuk kartu fisik kalau belum punya. Pase mulai pada hari Anda mengisinya — tidak ada pengisian di muka — dan berlaku sampai kereta terakhir hari terakhir (sekitar pukul 04:00 pagi berikutnya). Sepeda Ttareungi dan bus Hangang tidak termasuk.</p>

<h2>Sisi T-money</h2>
<p>Kereta Seoul <strong>₩1.550</strong> dengan kartu (₩1.650 untuk tiket sekali jalan, plus deposit ₩500 yang kembali). Bus kota <strong>₩1.500</strong>; bus lingkungan ₩1.200. Transit dalam 30 menit gratis, dan kereta lalu bus dihitung satu kali naik. Itu sebabnya “naik per hari” lebih sedikit dari yang orang kira.</p>
<p>Kartu T-money ₩2.500–4.000 dan bisa dibeli di minimarket mana pun. Anda juga bisa menempelkan kartu asing tanpa kontak, tetapi kartu terbitan luar kadang gagal di pembaca Korea.</p>

<h2>Contoh: 4 hari, 4 kali naik sehari</h2>
<p>Enam belas kali naik berbayar pada ₩1.550 adalah ₩24.800. Pase 3 hari (₩10.000) plus satu hari T-money (₩6.200) adalah ₩16.200 — tetapi Anda perlu kartu fisik (₩3.000), jadi ₩19.200. Pase 5 hari ₩15.000 plus kartu adalah ₩18.000. Keduanya mengalahkan T-money; pase 5 hari lebih sederhana dan sedikit lebih murah. <a href="/id/tools/transit-card/">Kalkulatornya</a> menghitung dengan angka Anda sendiri.</p>

<h2>Kapan T-money jawabannya</h2>
<ul>
  <li><strong>Perjalanan pendek dengan sedikit naik.</strong> Tiga kali naik sehari selama dua hari ₩9.300; pase 2 hari ₩8.000 plus kartu ₩3.000.</li>
  <li><strong>Anda akan keluar Seoul.</strong> Pase berhenti di batas; T-money tidak.</li>
  <li><strong>Anda mau ekspres bandara.</strong> Kedua kartu tidak mencakup kereta langsung ₩13.000 maupun yang berhenti semua ₩4.750; tarif AREX tetap dibayar terpisah.</li>
  <li><strong>Anda sudah punya T-money.</strong> Maka perbandingannya hanya harga pase lawan jumlah naik, tanpa biaya kartu.</li>
</ul>

<h2>Beli dan isi di mana</h2>
<p>Climate Card fisik dijual di mesin kartu baru di dalam jalur 1–8 kereta Seoul, dan di minimarket dekat jalur 9, Ui-Sinseol, dan Sillim. Isi di mesin stasiun atau lewat aplikasi T-money. Ponsel Android (OS 12+) bisa memakai kartu mobile lewat Mobile T-money atau Samsung Wallet; pengguna iPhone perlu kartu fisik.</p>

<p class="note">Tarif Seoul dan detail Climate Card dicek 8 Desember 2026. Kenaikan tarif bus dan kereta sedang dibahas untuk musim panas 2027; belum ada yang pasti.</p>
""",
    "guides.climate-card-vs-tmoney.sources": [["Pemerintah Kota Seoul — Climate Card (pase jangka pendek)", "https://news.seoul.go.kr/traffic/archives/510651"], ["Informasi harga Seoul — tarif kereta dan bus", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021"], ["AREX — tarif", "https://www.airportrailroad.com/train/normal/fare"]],

    # ---------------------------------------------------------------- guide: kpop survival
    "guides.seoul-kpop-concert-survival.name": "Bertahan di konser K-pop",
    "guides.seoul-kpop-concert-survival.oneline": "Malam konser, langkah demi langkah",
    "guides.seoul-kpop-concert-survival.title": "Panduan bertahan di konser K-POP Seoul (2026) | K-TripKit",
    "guides.seoul-kpop-concert-survival.desc": "Cara membeli tiket di situs Korea, menjalani hari konser di KSPO DOME atau Gocheok, dan pulang setelah encore. Waktu, venue, dan kereta terakhir.",
    "guides.seoul-kpop-concert-survival.summary": ["Beli di situs global; halaman Korea biasanya minta nomor telepon Korea.", "Datang 3 jam lebih awal untuk merchandise, 90 menit kalau melewatinya.", "Cek kereta terakhir sebelum membeli tiket — akhir pekan berhenti dekat tengah malam."],
    "guides.seoul-kpop-concert-survival.h1": "Panduan bertahan di konser K-POP Seoul",
    "guides.seoul-kpop-concert-survival.lede": "Tiketnya bagian yang mudah. Hari konser adalah rangkaian antrean, dan kereta terakhir tidak menunggu encore. Ini seluruh harinya, berurutan, dengan angka yang menentukannya.",
    "guides.seoul-kpop-concert-survival.body": """
<div class="keybox">
  <p class="keybox-title">Jawaban singkat</p>
  <ul>
    <li><strong>Beli di situs global</strong> (NOL World/Interpark Global, Melon Global, Yes24 Global) — situs Korea biasanya minta nomor telepon Korea.</li>
    <li><strong>Datang 3 jam sebelum pintu buka</strong> kalau mau merchandise; 90 menit kalau tidak.</li>
    <li><strong>Cek kereta terakhir sebelum membeli tiket</strong>, terutama untuk konser Sabtu.</li>
    <li><strong>Inspire Arena bukan di Seoul.</strong> Bus terakhir ke bandara pukul 23:30, dan kereta terakhir ke Seoul berangkat sebelum bus itu tiba.</li>
    <li><strong>Jamsil Indoor Stadium tutup</strong> sejak 21 September 2026; konsernya pindah ke Jamsil Students' Gymnasium.</li>
  </ul>
</div>

<h2>H-30 hari: membeli tiket</h2>
<p>Penjualan Korea berjalan di Interpark/NOL, Melon Ticket, Yes24, dan Ticketlink. Masing-masing punya halaman global berbahasa Inggris; presale fan club biasanya di Weverse atau fan café Korea artisnya dan memberi kode serta jendela waktu.</p>
<ul>
  <li><strong>Buat akunnya lebih dulu.</strong> Nama harus sama dengan paspor, karena banyak konser memeriksa identitas saat pengambilan.</li>
  <li><strong>Uji kartu Anda.</strong> Kartu asing lebih sering ditolak dari yang Anda kira. Siapkan kartu kedua dan, kalau tersedia, PayPal.</li>
  <li><strong>Pelajari peta kursi.</strong> Berdiri di lantai, duduk di lantai, dan tribun punya pandangan yang sangat beda. Pilih dua seksi cadangan.</li>
  <li><strong>Kode presale ada batasnya.</strong> Kalau lewat, Anda masuk penjualan umum bersama semua orang.</li>
  <li><strong>Simpan konfirmasi pesanan</strong> sebagai screenshot dan PDF. Aplikasinya bisa mengeluarkan Anda.</li>
</ul>

<h2>H-7 hari: pemeriksaan yang membosankan</h2>
<p>Pastikan venue, jam buka pintu (bukan jam konser), aturan tas, dan aturan identitas. Kalau konser selesai larut, pesan hotel dalam dua stasiun dari venue. Cek apakah promotor menyediakan bus: untuk Inspire Arena, bus itu beda antara berangkat 23:30 dan taksi ₩80.000.</p>

<h2>Hari konser, jam demi jam (konser 19:00)</h2>
<ol class="steps">
  <li><strong>14:00 — merchandise.</strong> Antrean merchandise resmi buka beberapa jam lebih awal dan cepat habis. Bawa tote ringan; tas diperiksa.</li>
  <li><strong>16:00 — makan dan loker.</strong> Makan sebelum kawasan venue, taruh tas belanja di loker stasiun, dan beli air.</li>
  <li><strong>17:30 — pintu.</strong> Gelang, pemeriksaan tas, lalu cari seksi Anda. Antrean berdiri di lantai terpisah.</li>
  <li><strong>18:40 — di kursi.</strong> Lightstick menyala, power bank penuh, aturan merekam sudah dicek.</li>
  <li><strong>19:00 — konser.</strong> Biasanya dua jam plus encore 20–30 menit.</li>
  <li><strong>21:30–22:00 — keluar.</strong> Pergi saat lagu terakhir kalau kereta terakhir Anda mepet.</li>
</ol>

<h2>Venue dan cara pulang</h2>
<table class="tbl">
  <thead><tr><th>Venue</th><th>Stasiun</th><th>Kereta terakhir akhir pekan</th></tr></thead>
  <tbody>
    <tr><td>KSPO DOME</td><td>Olympic Park (jalur 5/9), pintu 3</td><td>23:49</td></tr>
    <tr><td>Gocheok Sky Dome</td><td>Guil (jalur 1), pintu 2</td><td>23:10–00:19</td></tr>
    <tr><td>Jamsil Indoor Stadium (tutup sejak 21/9/2026)</td><td>Jamsil (jalur 2/8), pintu 7 · konser di Jamsil Students' Gymnasium (Sports Complex, 2/9)</td><td>23:50–23:54</td></tr>
    <tr><td>Seoul World Cup Stadium</td><td>World Cup Stadium (jalur 6), pintu 1</td><td>23:49–23:57</td></tr>
    <tr><td>Inspire Arena</td><td>AREX Cargo Terminal + bus</td><td>Bus 23:30 ke T2</td></tr>
  </tbody>
</table>
<p>Hari kerja kereta terakhir sekitar satu jam lebih lambat — Olympic Park pukul 00:38, Jamsil pukul 00:54. Jangan mengandalkan itu untuk konser Sabtu.</p>

<h2>Kalau ketinggalan kereta terakhir</h2>
<ul>
  <li><strong>Bus malam.</strong> Bus seri N Seoul berjalan sepanjang malam di koridor utama; Naver Map menampilkannya setelah tengah malam.</li>
  <li><strong>Taksi.</strong> Pakai Kakao T dan isi tujuannya dalam bahasa Korea. Perkirakan tarif naik dan tunggu 20–40 menit di luar venue yang penuh.</li>
  <li><strong>Jalan satu stasiun.</strong> Di Gocheok, jalan ke Gaebong atau Guro sering lebih cepat daripada antrean Guil; di Jamsil, jalan ke Samjeon atau Songpa.</li>
  <li><strong>Menginap dekat.</strong> Untuk Inspire Arena, hotel bandara lebih murah daripada taksi ke Seoul lewat tengah malam.</li>
</ul>

<h2>Yang perlu dibawa</h2>
<p>Paspor (untuk mengambil tiket), konfirmasi pesanan, lightstick dan baterai cadangan, power bank, tas kecil, air, dan kartu yang berfungsi. Tripod, kamera profesional, dan tas besar biasanya ditolak. Aturan makanan berbeda per venue; Gocheok mengizinkan makanan dan minuman di bawah 1 liter untuk bisbol, tetapi aturan konser bisa lebih ketat.</p>

<h2>Di dalam venue</h2>
<p>Aturan merekam ditetapkan per konser dan ditegakkan. Zona berdiri benar-benar berdiri — pakai sepatu yang nyaman untuk tiga jam. Chant penggemar biasanya dipandu dari lantai; tidak wajib tahu, tapi reffnya lebih seru kalau tahu. Air dijual di dalam; antreannya paling pendek sebelum konser mulai.</p>

<p>Jadwal konser yang dijual, antrean tiket NOL World, dan pop-up yang buka sekarang ada di hub <a href='/id/kpop/'>K-pop di Seoul</a>.</p>

<p class="note">Detail venue dan kereta terakhir dicek 8 Desember 2026 dari data jadwal resmi dan pengumuman venue. Konser bisa molor dan jadwal berubah — cek papan stasiun malam itu.</p>
""",
    "guides.seoul-kpop-concert-survival.sources": [["Data jadwal Seoul Metro", "https://www.seoulmetro.co.kr/"], ["Inspire Arena — informasi bus", "https://www.inspireresorts.com/ko/about-us/getting-here"], ["Organisasi Pariwisata Korea — wisata K-pop", "https://english.visitkorea.or.kr/"]],
})
T.update({
    # ---------------------------------------------------------------- guide: money
    "guides.money-payments-korea.name": "Uang, tip, dan pembayaran",
    "guides.money-payments-korea.oneline": "Kartu, tunai, tip",
    "guides.money-payments-korea.title": "Uang di Korea: kartu, tunai, tip, dan pembayaran (2026) | K-TripKit",
    "guides.money-payments-korea.desc": "Cara kerja uang di Korea: kartu hampir di mana-mana, tanpa tip, tunai untuk pasar, biaya ATM, batas Kakao Pay, dan bedanya dengan pengembalian pajak.",
    "guides.money-payments-korea.summary": ["Kartu jalan hampir di mana-mana; bawa tunai ₩50.000–100.000 untuk pasar dan restoran kecil.", "Tip tidak diharapkan. Sebagian restoran menambah layanan 10% — cek tagihannya.", "Selalu bayar dalam KRW saat mesin memberi pilihan; tolak konversi ke mata uang Anda."],
    "guides.money-payments-korea.h1": "Uang di Korea: versi lima menit",
    "guides.money-payments-korea.lede": "Korea nyaris tanpa tunai, tapi belum sepenuhnya. Ini yang perlu dibawa, apa yang terjadi kalau kartu gagal, kenapa tidak ada yang mengharapkan tip, dan satu pilihan mata uang yang memakan 3–5%.",
    "guides.money-payments-korea.body": """
<div class="keybox">
  <p class="keybox-title">Jawaban singkat</p>
  <ul>
    <li><strong>Kartu:</strong> Visa dan Mastercard asing jalan hampir di mana-mana. Amex kurang bisa diandalkan.</li>
    <li><strong>Tunai:</strong> simpan ₩50.000–100.000 untuk pasar, restoran kecil, dan sebagian taksi.</li>
    <li><strong>Tip:</strong> tidak diharapkan. Biaya layanan 10% mungkin sudah ada di tagihan.</li>
    <li><strong>Bayar dalam KRW</strong> — jangan pernah menerima “bayar dalam mata uang Anda” di mesin.</li>
  </ul>
</div>

<h2>Kartu, tunai, dan di mana masing-masing gagal</h2>
<p>Seoul berjalan dengan kartu: minimarket, kafe, mesin tiket kereta, dan hampir semua taksi menerimanya. Pengecualiannya justru tempat yang paling butuh tunai: lapak Pasar Gwangjang, kedai mi kecil, sebagian bus lingkungan, dan taksi dengan pembaca kartu rusak.</p>
<p>Kartu terbitan luar kadang gagal di halaman pembayaran situs Korea, bukan di toko. Kalau situs tiket menolak kartu Anda, coba kartu lain atau PayPal; jangan langsung menyimpulkan bank Anda memblokirnya.</p>

<h2>Tip dan biaya layanan</h2>
<p>Tidak ada yang mengharapkan tip di Korea. Restoran, taksi, dan hotel tidak menambahkannya. Beberapa restoran kelas atas menambahkan <strong>biaya layanan 10%</strong> ke tagihan, dan sebagian tempat di kawasan wisata memasukkannya diam-diam — baca struknya. Membulatkan tarif taksi opsional dan tidak lazim.</p>

<h2>Jebakan mata uang di mesin kartu</h2>
<p>Sebagian mesin menawarkan penagihan dalam mata uang Anda (“IDR 1.050.000” alih-alih “₩92.000”). Itu konversi dinamis, dan kursnya biasanya 3–5% lebih buruk. Pilih <strong>KRW</strong> setiap kali. Hal yang sama berlaku di ATM.</p>

<h2>Ambil tunai dan biayanya</h2>
<p>ATM di Bandara Incheon dan di minimarket menerima kartu asing; cari label “Global” atau “Foreign card”. Bank Korea mengenakan sekitar ₩3.000–4.000 per penarikan plus biaya bank Anda, jadi ambil nominal lebih besar dengan frekuensi lebih jarang. Penukaran uang di Myeongdong dan bandara bersaing untuk USD, JPY, dan CNY; menukar di hotel praktis tetapi biasanya lebih buruk.</p>

<h2>Aplikasi pembayaran</h2>
<p>Kakao Pay dan Naver Pay umumnya butuh rekening atau kartu Korea, jadi hampir semua wisatawan tidak bisa memakainya. Apple Pay jalan di mesin yang mendukung, tetapi banyak toko kecil masih menggesek kartu. Kartu fisik Anda pilihan yang aman.</p>

<h2>Harga barang (2026)</h2>
<table class="tbl">
  <thead><tr><th>Barang</th><th>Harga umum</th></tr></thead>
  <tbody>
    <tr><td>Naik kereta</td><td>₩1.550</td></tr>
    <tr><td>Bus kota</td><td>₩1.500</td></tr>
    <tr><td>Kopi</td><td>₩4.500–6.500</td></tr>
    <tr><td>Makan sederhana</td><td>₩9.000–15.000</td></tr>
    <tr><td>Makan siang minimarket</td><td>₩5.000–8.000</td></tr>
    <tr><td>Tarif dasar taksi (Seoul)</td><td>₩4.800</td></tr>
    <tr><td>Kereta bandara ke Seoul Station</td><td>₩4.750</td></tr>
  </tbody>
</table>

<h2>Pengembalian pajak bukan bebas pajak</h2>
<p>Toko duty free menjual tanpa pajak sejak awal. Toko pengembalian pajak menagih dengan pajak lalu mengembalikan 5–8% di kasir atau bandara, dengan minimum ₩15.000 per struk. Keduanya sistem berbeda — jangan mengharapkan keduanya pada belanja yang sama.</p>

<h2>Tiga kebiasaan yang menghemat</h2>
<ul>
  <li><strong>Pakai T-money atau Climate Card</strong> daripada tiket sekali jalan: ₩100 lebih murah per naik dan transit gratis.</li>
  <li><strong>Bayar sekali per toko</strong> saat berburu pengembalian pajak: minimum ₩15.000 dihitung per struk.</li>
  <li><strong>Cek argo taksi</strong> di awal. Tambahan malam berlaku kira-kira 22:00–04:00.</li>
</ul>

<p class="note">Harga dan penerimaan kartu dicek 8 Desember 2026 dari operator dan panduan VisitKorea. Biaya bank berbeda-beda — cek ketentuan kartu Anda.</p>
""",
    "guides.money-payments-korea.sources": [["VisitKorea — uang dan pembayaran", "https://english.visitkorea.or.kr/"], ["Bea Cukai Korea — pengembalian pajak", "https://www.customs.go.kr/"], ["Informasi harga Seoul", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021"]],

    # ---------------------------------------------------------------- guide: 1330
    "guides.korea-essentials-1330.name": "1330 dan darurat",
    "guides.korea-essentials-1330.oneline": "1330, 112, 119: nomornya",
    "guides.korea-essentials-1330.title": "Nomor darurat Korea, hotline 1330, dan aplikasi wajib (2026) | K-TripKit",
    "guides.korea-essentials-1330.desc": "Darurat saat wisata di Korea: hotline 1330, polisi 112, ambulans 119, imigrasi 1345, barang hilang, apotek, dan lima aplikasi yang perlu dipasang sebelum terbang.",
    "guides.korea-essentials-1330.summary": ["1330 adalah hotline wisata Korea 24 jam — penerjemahan dan bantuan wisata gratis dalam bahasa Inggris, Jepang, dan Tionghoa.", "112 polisi, 119 pemadam dan ambulans; keduanya jalan dari ponsel apa pun, termasuk SIM asing.", "Pasang Naver Map, Kakao T, Papago, dan KakaoTalk sebelum mendarat; itu menutup 90% masalah sehari-hari."],
    "guides.korea-essentials-1330.h1": "Kalau ada yang salah di Korea",
    "guides.korea-essentials-1330.lede": "Hampir semua perjalanan lancar. Yang tidak lancar biasanya butuh satu nomor telepon dan satu aplikasi. Simpan ini sebelum terbang.",
    "guides.korea-essentials-1330.body": """
<div class="keybox">
  <p class="keybox-title">Jawaban singkat</p>
  <ul>
    <li><strong>1330</strong> — hotline wisata Korea, 24 jam, penerjemahan dan bantuan wisata gratis.</li>
    <li><strong>112</strong> polisi · <strong>119</strong> pemadam dan ambulans · <strong>1345</strong> imigrasi.</li>
    <li><strong>Barang hilang?</strong> Portal barang hilang polisi, lost112.go.kr, atau kantor stasiun untuk barang di kereta.</li>
    <li><strong>Apotek</strong> bertanda 약국 dan tutup sekitar pukul 19:00; minimarket menjual obat dasar sepanjang malam.</li>
  </ul>
</div>

<h2>Nomor yang perlu disimpan sekarang</h2>
<table class="tbl">
  <thead><tr><th>Nomor</th><th>Apa itu</th><th>Bahasa</th></tr></thead>
  <tbody>
    <tr><td>1330</td><td>Hotline wisata Korea — penerjemahan, transportasi, keluhan</td><td>EN, JA, ZH, RU, VI, TH</td></tr>
    <tr><td>112</td><td>Polisi</td><td>Penerjemah atas permintaan</td></tr>
    <tr><td>119</td><td>Pemadam, ambulans, penyelamatan</td><td>Penerjemah atas permintaan</td></tr>
    <tr><td>1345</td><td>Pusat kontak imigrasi</td><td>EN, JA, ZH, dan lainnya</td></tr>
    <tr><td>1339</td><td>Informasi medis darurat (berbahasa Korea)</td><td>Hampir semua bahasa Korea</td></tr>
  </tbody>
</table>
<p>Dari ponsel asing, tekan <strong>+82-2-1330</strong> untuk hotline. 112 dan 119 langsung tersambung; kalau tidak bisa bahasa Korea, katakan “English” lalu tunggu — penerjemahnya tersedia.</p>

<h2>1330 yang sering terlupakan</h2>
<p>Hotline wisata ini dikelola Organisasi Pariwisata Korea dan menjawab 24 jam sehari. Mereka menerjemahkan untuk sopir taksi, menelepon restoran untuk Anda, menjelaskan rute bus, dan menerima keluhan soal tarif yang berlebihan. Gratis dari hampir semua ponsel dan cara tercepat menyelesaikan masalah bahasa tanpa aplikasi penerjemah.</p>

<h2>Perawatan medis</h2>
<p>Untuk darurat serius telepon 119. Untuk klinik tanpa janji, cari “klinik internasional” rumah sakit universitas — Seoul punya beberapa dengan staf berbahasa Inggris. Apotek (약국) menangani masalah ringan; tunjukkan catatan terjemahan atau foto obat yang Anda butuhkan. Asuransi perjalanan yang membayar dulu lalu klaim belakangan adalah hal biasa; simpan semua struk.</p>

<h2>Paspor, ponsel, dan tas hilang</h2>
<ul>
  <li><strong>Paspor:</strong> lapor ke polisi, lalu ke kedutaan atau konsulat untuk dokumen perjalanan darurat.</li>
  <li><strong>Ponsel:</strong> lapor ke polisi dan operator Anda; asuransi biasanya minta laporan polisi.</li>
  <li><strong>Tas di kereta:</strong> hubungi kantor stasiun dulu; barang disimpan di kantor barang hilang jalur itu.</li>
  <li><strong>Taksi:</strong> simpan struknya — ada nomor mobilnya. Bayar dengan kartu membuat perjalanan bisa dilacak.</li>
</ul>

<h2>Lima aplikasi sebelum terbang</h2>
<ol class="steps">
  <li><strong>Naver Map</strong> — satu-satunya peta dengan rute jalan kaki dan bahasa Inggris, Jepang, serta Tionghoa.</li>
  <li><strong>Kakao T</strong> — taksi; pendaftaran butuh kode SMS, jadi lakukan sebelum Anda membutuhkannya.</li>
  <li><strong>Papago</strong> — terjemahan kamera untuk menu dan papan; lebih baik daripada penerjemah umum untuk bahasa Korea.</li>
  <li><strong>KakaoTalk</strong> — semua orang memakainya; juga jalur masuk ke Kakao T.</li>
  <li><strong>T-money atau Mobile T-money</strong> — cek saldo dan isi ulang tanpa mesin.</li>
</ol>

<h2>Catatan keamanan kecil</h2>
<p>Seoul aman malam hari, tetapi tarif taksi adalah perselisihan paling umum: minta argo dinyalakan dan pakai Kakao T supaya rutenya tercatat. Peringatan darurat dikirim lewat SMS berbahasa Korea — abaikan teksnya, tetapi cek Naver Map untuk penutupan jalan kalau banyak orang bergerak. Tip tidak diharapkan, dan tidak ada pihak resmi yang meminta nomor kartu Anda lewat telepon.</p>

<p class="note">Nomor dan layanan dicek 8 Desember 2026 dari VisitKorea dan panduan pemerintah Korea. Jamnya bisa berubah; telepon 1330 untuk memastikan.</p>
""",
    "guides.korea-essentials-1330.sources": [["VisitKorea — hotline 1330", "https://english.visitkorea.or.kr/"], ["Kepolisian Nasional Korea — lost112", "https://www.lost112.go.kr/"], ["Organisasi Pariwisata Korea", "https://kto.visitkorea.or.kr/"]],
})
T.update({
    # ---------------------------------------------------------------- labels
    "diet_labels.shellfish": "Kerang dan udang",
    "diet_labels.peanut": "Kacang tanah dan kacang-kacangan",
    "diet_labels.pork": "Babi",
    "diet_labels.beef": "Daging sapi",
    "diet_labels.dairy": "Susu dan olahan susu",
    "diet_labels.egg": "Telur",
    "diet_labels.gluten": "Gluten (gandum)",
    "diet_labels.vegan": "Vegan",
    "diet_labels.halal": "Halal",
    "diet_labels.nofish": "Ikan dan saus ikan",
    "diet_labels.spicy": "Makanan pedas",
    "diet_labels.severe": "Alergi berat",
    "from_labels.myeongdong": "Myeongdong",
    "from_labels.hongdae": "Hongdae",
    "from_labels.gangnam": "Gangnam",
    "airport_areas.myeongdong": "Myeongdong",
    "airport_areas.hongdae": "Hongdae",
    "airport_areas.gangnam": "Gangnam",
    "airport_areas.jamsil": "Jamsil",
    "airport_areas.seoul-station": "Seoul Station",

    # ---------------------------------------------------------------- venues
    "venues.kspo.name": "KSPO DOME",
    "venues.kspo.station": "Stasiun Olympic Park (jalur 5 & 9), pintu 3",
    "venues.kspo.area": "Olympic Park, Songpa-gu",
    "venues.kspo.note": "Kereta terakhir adalah jalur 5 ke arah Wangsimni; akhir pekan berangkat sekitar 49 menit lebih awal.",
    "venues.kspo.tip": "Loker di stasiun Olympic Park dan Mongchontoseong; minimarket di setiap pintu keluar.",
    "venues.kspo.taxi": "Jalan ke stasiun Olympic Park atau Bangi-dong; tempat tunggu taksi di venue kacau setelah konser penuh.",
    "venues.gocheok.name": "Gocheok Sky Dome",
    "venues.gocheok.station": "Stasiun Guil (jalur 1), pintu 2",
    "venues.gocheok.area": "Guro-gu",
    "venues.gocheok.note": "Tergantung arah; kereta ekspres tidak berhenti di Guil.",
    "venues.gocheok.tip": "Loker di Guil, Gaebong, dan Guro; loker di dalam dome tidak bisa diandalkan.",
    "venues.gocheok.taxi": "Jalan 15 menit ke Gaebong daripada antre di Guil.",
    "venues.inspire.name": "Inspire Arena",
    "venues.inspire.station": "Stasiun AREX Cargo Terminal → bus gratis ke venue (hari konser)",
    "venues.inspire.area": "Yeongjongdo, Incheon (di sebelah Bandara Incheon)",
    "venues.inspire.note": "Bus berakhir di T2 pukul 23:30; AREX terakhir ke Seoul berangkat dari T2 pukul 23:32 — Anda ketinggalan.",
    "venues.inspire.tip": "Loker 24 jam di Bandara Incheon T1/T2; minimarket di dalam resor.",
    "venues.inspire.taxi": "₩70.000–90.000 ke Seoul dan 60–80 menit; sewa call van untuk 3–4 orang.",
    "venues.jamsil.name": "Jamsil Indoor Stadium (tutup)",
    "venues.jamsil.station": "Stasiun Jamsil (jalur 2 & 8), pintu 7 · konser di Jamsil Students' Gymnasium",
    "venues.jamsil.area": "Songpa-gu",
    "venues.jamsil.note": "Berhenti menerima sewa dan penggunaan sejak 21 September 2026 (renovasi). Konser pindah ke Jamsil Students' Gymnasium (5.400 kursi, stasiun Sports Complex, jalur 2 dan 9, 8 menit jalan kaki).",
    "venues.jamsil.tip": "Loker stasiun cepat penuh; Lotte World Mall punya loker berbayar.",
    "venues.jamsil.taxi": "Jalan ke Samjeon atau Songpa; tempat tunggu di pintu 7 paling buruk.",
    "venues.worldcup.name": "Seoul World Cup Stadium",
    "venues.worldcup.station": "Stasiun World Cup Stadium (jalur 6), pintu 1",
    "venues.worldcup.area": "Mapo-gu",
    "venues.worldcup.note": "Hanya jalur 6 — tidak ada jalur alternatif dekat pada malam hari.",
    "venues.worldcup.tip": "Loker stadion terbatas; pakai loker stasiun Hongdae atau Digital Media City.",
    "venues.worldcup.taxi": "₩10.000 ke Hongdae dalam 15 menit — sering lebih cepat daripada jalur 6 setelah konser.",

    # ---------------------------------------------------------------- about / privacy
    "about.title": "Tentang K-TripKit",
    "about.desc": "Siapa yang membuat K-TripKit, bagaimana angkanya dicek, dan apa yang tidak dilakukan situs ini.",
    "about.h1": "Tentang K-TripKit",
    "about.body": """
<p>K-TripKit adalah kumpulan alat dan panduan gratis untuk orang yang berkunjung ke Korea — terutama untuk konser K-pop, ketika penjualan tiket, pengembalian pajak, dan kereta terakhir bisa merusak akhir pekan yang sama.</p>
<h2>Bagaimana angkanya dicek</h2>
<p>Setiap tarif, rentang pengembalian, dan jadwal di situs ini mencantumkan tanggal pemeriksaan dan tautan ke sumber resminya: Pemerintah Kota Seoul, VisitKorea, Bea Cukai Korea, AREX, data jadwal transportasi publik Korea, dan operator venue. Kalau aturannya berubah — seperti Climate Card pada 1 Oktober 2026 — halamannya ditulis ulang, bukan ditambal.</p>
<h2>Yang tidak dilakukan situs ini</h2>
<p>Tidak menjual tiket, tidak menerima pemesanan, dan tidak memproses pengembalian pajak. Tidak menyimpan apa yang Anda ketik: kalkulatornya berjalan di peramban Anda. Tidak ada akun dan tidak ada buletin.</p>
<h2>Menemukan yang sudah usang?</h2>
<p>Tarif dan jadwal berubah. Kalau angka di sini tidak cocok dengan yang Anda lihat di stasiun atau konter, percayai konternya. Situs ini dicek sebelum tiap musim perjalanan.</p>
""",
    "privacy.title": "Privasi — K-TripKit",
    "privacy.desc": "K-TripKit berjalan di peramban Anda. Apa yang disimpan, apa yang tidak, dan bagaimana tautan bagikan bekerja.",
    "privacy.h1": "Privasi",
    "privacy.body": """
<p>K-TripKit adalah situs statis. Tidak ada login, tidak ada akun, dan tidak ada basis data pengunjung di server.</p>
<h2>Yang tetap di perangkat Anda</h2>
<p>Jam tiket, kalkulator pengembalian pajak, kalkulator transportasi, dan kartu diet berjalan sepenuhnya di peramban Anda. Nilai yang Anda masukkan disimpan di memori halaman dan, saat dibagikan, disandikan ke URL. Tidak dikirim ke kami.</p>
<h2>Analitik dan iklan</h2>
<p>Setiap halaman memuat Google Analytics 4 (G-T8WM301EVT), yang memasang cookie pihak pertama untuk menghitung kunjungan dan melihat halaman serta alat yang dipakai. Nilai yang Anda ketik di alat tidak dikirim. Halaman juga memuat Google AdSense (ca-pub-2105760660800495), yang bisa memasang cookie atau pengenal perangkat untuk menayangkan dan mengukur iklan; Google dan mitranya bisa memakainya untuk mempersonalisasi iklan dari aktivitas Anda di situs lain. Anda bisa mematikan iklan yang dipersonalisasi di <a href="https://adssettings.google.com/" rel="noopener">setelan iklan Google</a>, dan alatnya tetap berjalan saat skrip diblokir.</p>
<h2>Log server</h2>
<p>Penyedia hosting menyimpan log web standar (alamat IP, halaman yang diminta, waktu) untuk keamanan dan keandalan.</p>
<h2>Tautan bagikan</h2>
<p>Tautan bagikan berisi nilai yang dibutuhkan untuk mengulang perhitungan — misalnya tanggal, zona waktu, dan nominal struk. Siapa pun dengan tautannya bisa melihat nilai itu. Jangan menaruh informasi pribadi di kolom nama konser.</p>
<h2>Tautan keluar</h2>
<p>Tautan ke sumber resmi membuka situs lain dengan kebijakan privasinya sendiri.</p>
""",

    # ---------------------------------------------------------------- courses
    "courses.title": "Rute wisata Korea menurut durasi, wilayah, dan tema | K-TripKit",
    "courses.desc": "Temukan itinerary Korea yang pas: setengah hari sampai 4 hari lebih, Seoul, Busan, Jeju, atau Gyeongju, K-pop, kuliner, istana, atau belanja. Tiap rute mencantumkan stasiun, waktu, dan tips peta.",
    "courses.h1": "Temukan rute yang pas dengan perjalanan Anda",
    "courses.lede": "Saring menurut waktu yang Anda punya, tempat Anda berada, dan alasan Anda datang. Tiap rute adalah urutan stasiun sungguhan, dengan waktu jalan kaki dan nama bahasa Korea untuk ditempel di Naver Map.",
    "courses.filters.duration": "Durasi",
    "courses.filters.region": "Wilayah",
    "courses.filters.theme": "Tema",
    "courses.filters.search": "Cari",
    "courses.filters.search_ph": "istana, kafe, konser, pasar…",
    "courses.filters.reset": "Atur ulang",
    "courses.filters.all": "Semua",
    "courses.duration.half": "Setengah hari",
    "courses.duration.1d": "1 hari",
    "courses.duration.2-3d": "2–3 hari",
    "courses.duration.4d": "4 hari atau lebih",
    "courses.region.seoul": "Seoul",
    "courses.region.busan": "Busan",
    "courses.region.jeju": "Jeju",
    "courses.region.gyeongju": "Gyeongju",
    "courses.theme.kpop": "K-POP",
    "courses.theme.food": "Kuliner dan kafe",
    "courses.theme.palace": "Istana dan tradisi",
    "courses.theme.shopping": "Belanja dan K-beauty",
    "courses.results": "{n} rute",
    "courses.no_results": "Tidak ada rute yang cocok dengan saringan itu. Coba hapus satu.",
    "courses.stops": "{n} titik",
    "courses.total": "≈ {h} jam",
    "courses.view": "Lihat rute",
    "courses.hide": "Sembunyikan rute",
    "courses.station": "Stasiun",
    "courses.line": "Jalur {n}",
    "courses.min": "mnt",
    "courses.map_tip": "Tempel nama bahasa Koreanya di Naver Map — nama bahasa Inggris sering berakhir di cabang lain.",
    "courses.search_tip": "Tips: kotak pencarian juga mencocokkan nama stasiun.",
    "courses.saved": "Saringan Anda ada di URL — bagikan untuk mengirim daftar yang persis ini.",
    "courses.items.seoul-kpop-day.title": "Sehari K-POP di Seoul: HYBE, Hongdae, lalu Jamsil",
    "courses.items.seoul-kpop-day.summary": "Kantor agensi, COEX, jalan busking, merchandise, dan venue konser di akhir — sehari menyusuri geografi K-pop Seoul.",
    "courses.items.seoul-palace-half.title": "Setengah hari istana: Gyeongbokgung sampai Cheonggyecheon",
    "courses.items.seoul-palace-half.summary": "Empat jam, satu kampung hanok, dan jalan menyusuri kali — rute pagi pertama yang klasik, tanpa balik arah.",
    "courses.items.seoul-food-day.title": "Sehari kuliner Seoul: pasar, gang, dan Seongsu",
    "courses.items.seoul-food-day.summary": "Gwangjang untuk sarapan, Ikseon-dong untuk makan siang, kafe Seongsu, Noryangjin untuk makan malam.",
    "courses.items.seoul-beauty-day.title": "Sehari kecantikan Seoul: Myeongdong sampai Seongsu",
    "courses.items.seoul-beauty-day.summary": "Belanja skincare, desain DDP, toko konsep, dan mal sebagai penutup — dengan pengembalian pajak di tengahnya.",
    "courses.items.seoul-night-half.title": "Seoul malam hari: Hongdae, Mangwon, Hangang",
    "courses.items.seoul-night-half.summary": "Jajanan jalanan, pasar warga, dan taman sungai — empat jam tanpa kerumunan istana.",
    "courses.items.busan-food-2d.title": "Busan dalam dua hari: kampung, pasar, dan pantai",
    "courses.items.busan-food-2d.summary": "Gamcheon, Jagalchi, Gwangalli, dan Haeundae, dengan sky capsule sebagai penutup.",
    "courses.items.jeju-3d.title": "Jeju dalam tiga hari: pantai, puncak, dan hasil laut",
    "courses.items.jeju-3d.summary": "Hamdeok, Seongsan, pasar Seogwipo, dan kebun teh — keliling pulau dengan mobil atau bus.",
    "courses.items.gyeongju-palace-day.title": "Sehari di Gyeongju: candi, makam, dan Hwangnidan",
    "courses.items.gyeongju-palace-day.summary": "KTX dari Seoul, Bulguksa pagi hari, makam ibu kota lama saat matahari terbenam.",
    "courses.items.seoul-4day-first.title": "Seoul dalam empat hari: rute pertama kali",
    "courses.items.seoul-4day-first.summary": "Istana, K-pop, belanja, dan sungai — satu kota, empat hari, tanpa transit yang sia-sia.",
})
T.update({
    # ---------------------------------------------------------------- k-pop hub
    "kpop.title": "K-pop di Seoul: panggung, penjualan tiket, dan kartu D-day",
    "kpop.desc": "Konser K-pop yang sedang dijual di Seoul, cara antrean NOL World bekerja, pop-up yang buka minggu ini, dan kartu gratis yang mengubah waktu Korea ke waktu Anda.",
    "kpop.kicker": "K-POP · Seoul",
    "kpop.h1": "K-pop di Seoul, dengan waktu yang tepat",
    "kpop.lede": "Panggung yang sedang dijual, antreannya dalam langkah sederhana, pop-up yang masih buka minggu ini — dan kartu D-day yang bisa langsung Anda unggah begitu tiketnya jadi milik Anda.",
    "kpop.summary": ["Setiap panggung di bawah diambil dari kalender venue itu sendiri, dicek 14 Des 2026.", "Tiket untuk penggemar di luar Korea dijual di world.nol.com: kartu asing, nama sesuai paspor, satu nomor antrean.", "Jamsil Indoor Gymnasium tidak menggelar acara sejak 21 Sep 2026; gedung siswa di sebelahnya masih berjalan."],
    "kpop.card_h": "Buat kartu D-day",
    "kpop.card_sub": "Dua waktu Korea masuk, satu kartu keluar: jam mulai versi Anda, hitung mundurnya, dan takarir untuk X atau Instagram.",
    "kpop.ui.group": "Grup atau artis",
    "kpop.ui.group_ph": "DAY6",
    "kpop.ui.show": "Nama konser (opsional)",
    "kpop.ui.show_ph": "The Present",
    "kpop.ui.venue": "Venue (opsional)",
    "kpop.ui.venue_ph": "KSPO DOME",
    "kpop.ui.show_date": "Tanggal konser (KST)",
    "kpop.ui.show_time": "Mulai (KST)",
    "kpop.ui.ticket_date": "Penjualan tiket dibuka (KST)",
    "kpop.ui.ticket_time": "Dibuka (KST)",
    "kpop.ui.tz": "Zona waktu Anda",
    "kpop.ui.detect": "Pakai zona waktu saya",
    "kpop.ui.sample": "Coba contoh",
    "kpop.ui.dday": "D-day",
    "kpop.ui.until_show": "Menuju konser",
    "kpop.ui.until_ticket": "Menuju penjualan",
    "kpop.ui.your_time": "Waktu Anda",
    "kpop.ui.kst_time": "Korea (KST)",
    "kpop.ui.copy": "Salin takarir",
    "kpop.ui.share": "Bagikan",
    "kpop.ui.download": "Simpan gambar",
    "kpop.ui.link": "Salin tautan",
    "kpop.ui.ics": "Tambah ke kalender",
    "kpop.ui.opened": "Penjualan tiket sudah dibuka",
    "kpop.ui.not_set": "Pilih tanggal untuk mulai",
    "kpop.ui.caption": "Takarir",
    "kpop.ui.note": "Berjalan di peramban Anda. Tidak ada yang diunggah, tidak ada yang disimpan.",
    "kpop.ui.share_copied": "Tautan tersalin",
    "kpop.ui.copied": "Tersalin",
    "kpop.ui.days": "hari",
    "kpop.ui.hours": "jam",
    "kpop.ui.minutes": "mnt",
    "kpop.ui.seconds": "dtk",
    "kpop.ui.tba": "Belum pasti",
    "kpop.stages_h": "Panggung yang dijual sekarang",
    "kpop.stages_sub": "Seoul dan Incheon. Waktunya waktu Korea; tanda hubung berarti venue belum mengumumkan jam mulai saat kami cek.",
    "kpop.stage_cols": ["Tanggal", "Konser", "Venue", "Mulai (KST)", "Sumber"],
    "kpop.alert_title": "Perubahan venue",
    "kpop.jamsil_alert": "Jamsil Indoor Gymnasium tidak menerima pemesanan sejak 21 September 2026 (renovasi). Konser pindah ke Jamsil Students' Gymnasium, 5.400 kursi, atau ke gedung lain — cek pengumuman konsernya sebelum memesan hotel di sekitarnya.",
    "kpop.venue_notes.kspo": "KSPO DOME — stasiun Olympic Park (jalur 5 & 9) pintu 3, 10 menit jalan kaki. Kereta jalur 5 terakhir pukul 00:38 hari kerja, pukul 23:49 akhir pekan.",
    "kpop.venue_notes.gocheok": "Gocheok Sky Dome — stasiun Guil (jalur 1) pintu 2, 3 menit jalan kaki. Kereta ekspres tidak berhenti di Guil; naik yang lokal.",
    "kpop.venue_notes.inspire": "Inspire Arena — AREX ke Cargo Terminal, lalu bus gratis hari konser ke T2; AREX terakhir ke Seoul dari T2 pukul 23:32.",
    "kpop.venue_notes.jamsil-students": "Jamsil Students' Gymnasium — stasiun Sports Complex (jalur 2 & 9), sekitar 8 menit jalan kaki.",
    "kpop.ticket_h": "Cara penjualan tiket Korea bekerja",
    "kpop.ticket_sub": "Langkah yang menentukan Anda dapat kursi atau tidak. Baca sekali sebelum penjualan, bukan saat sedang berlangsung.",
    "kpop.tickets": [["Fan club dulu", "Grup membuka presale fan club satu atau dua hari lebih awal, di Weverse atau aplikasi mereka sendiri. Pengumumannya memberi waktu KST — biasanya 20:00."], ["Halaman globalnya NOL World", "world.nol.com (dulu Interpark Global) tersedia dalam bahasa Inggris, Jepang, dan Tionghoa. Kartu terbitan Korea tidak berlaku di sana; Visa, Mastercard, AMEX, JCB, dan UnionPay terbitan luar berlaku. Biaya konser ₩8.000 per tiket."], ["Verifikasi paspor, sehari sebelumnya", "Konser bertanda Verified Member Only minta foto paspor dan pemindaian wajah, sekali per akun. Peninjauan bisa 24 jam, jadi jangan mulai pukul 19:55."], ["Satu nomor antrean per akun", "Memuat ulang antrean atau membuka perangkat kedua mengirim Anda ke belakang. Peta kursi ditahan 10 menit, pembayaran 7 menit."], ["Namanya harus sama", "Pembeli dan penonton adalah orang yang sama; tiket dan paspor diperiksa di pintu. QR di ponsel, atau loket dari satu jam sebelumnya."], ["Hitung dengan jam Anda", "20:00 KST adalah 03:00 di Los Angeles, 11:00 di London, 18:00 di Jakarta — dan 20:00 di Tokyo, yang jamnya sama. Atur jam penjualannya di kartu di atas."]],
    "kpop.ticket_note": "Aturan berbeda per konser. Pengumuman di halaman konsernya selalu menang atas daftar ini.",
    "kpop.popup_h": "Pop-up yang buka minggu ini",
    "kpop.popup_sub": "Hampir semua pop-up K-pop hanya dengan reservasi, dan reservasinya ada di aplikasi lain. Bawa paspor untuk pengembalian pajak.",
    "kpop.popup_cols": ["Pop-up", "Di mana", "Tanggal", "Masuk"],
    "kpop.entry.weverse": "Reservasi Weverse, QR di pintu",
    "kpop.entry.booking_only": "Hanya reservasi, identitas diperiksa",
    "kpop.entry.both": "Reservasi atau antre di tempat",
    "kpop.entry.app": "Reservasi aplikasi atau QR di tempat",
    "kpop.entry.listing": "Lihat daftarnya",
    "kpop.note.booking_60": "Telat 20 menit = tidak hadir, 1 jam di dalam",
    "kpop.note.closed_jan1": "Tutup 1 Jan (libur toko)",
    "kpop.note.detail_tba": "Detail reservasi belum diumumkan",
    "kpop.note.closed_dec18": "Tidak buka 18 Des",
    "kpop.note.dept": "Sen–Kam 10:30–20:00, Jum–Min 10:30–20:30",
    "kpop.popup_note": "Pop-up berganti tiap minggu. Tiga di atas adalah yang bisa kami pastikan pada 23 Des dan masih buka minggu ini; kalender di bawah memuat sisanya.",
    "kpop.calendars_h": "Cek daftar hari ini",
    "kpop.guides_h": "Alat yang menemani konser",
    "kpop.guides_sub": "Jamnya, pintu keluar venue, dan panduan di balik halaman ini.",
    "kpop.posts_h": "Bacaan K-POP terbaru",
    "kpop.faq": [["Perlu nomor telepon Korea untuk membeli tiket?", "Di NOL World tidak: email, Google, Apple, atau LINE cukup. Penjual yang mengutamakan Korea seperti Melon Ticket dan YES24 sering minta identitas atau nomor Korea, jadi baca pengumumannya sebelum penjualan dibuka."], ["Bisa pengembalian pajak untuk merchandise?", "Bisa. Satu struk minimal ₩15.000 dan paspor ditunjukkan di konter. Meja pop-up menerbitkan slip pengembalian; mesin di bandara yang membayarnya."], ["Bagaimana ke KSPO DOME?", "Stasiun Olympic Park, jalur 5 atau 9, pintu 3, lalu sekitar 10 menit jalan kaki. Kereta jalur 5 terakhir berangkat pukul 00:38 hari kerja dan pukul 23:49 akhir pekan."], ["Sebaiknya datang jam berapa?", "Pintu biasanya buka dua jam sebelumnya. Antrean merchandise dan acara penggemar mulai lebih awal, dan tiket sound check dibeli terpisah."], ["Kartu D-day benar-benar gratis?", "Ya. Tanpa akun, tanpa email. Digambar di peramban Anda dan gambarnya langsung tersimpan di ponsel."]],
    "kpop.checked": "Dicek 14 Desember 2026 · kereta terakhir: nilai yang dicetak alat venue.",
    "kpop.checked_short": "Dicek 14 Des 2026",
    "kpop.sources_h": "Sumber",
    "kpop.home_kpop_title": "K-POP di Seoul",
    "kpop.home_kpop_line": "Panggung yang dijual, antrean tiket, pop-up minggu ini, dan kartu D-day.",
    "kpop.hub_card_title": "Pusat K-POP",
    "kpop.hub_card_line": "Konser, penjualan tiket, dan pop-up dalam satu tempat.",
    "kpop.hub_cta": "Buka pusat K-POP",
    "kpop.weekdays": ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"],

    # --- trust pages (Terms / Contact / Editorial / expanded About) ---
    'common.terms': 'Ketentuan Penggunaan',
    'common.contact': 'Kontak',
    'common.editorial': 'Kebijakan Editorial & Data',
    'about.body': '\n<p>K-TripKit adalah kumpulan alat dan panduan gratis untuk orang yang berkunjung ke Korea — terutama untuk konser K-pop, di mana penjualan tiket, pengembalian pajak, dan kereta terakhir bisa merusak akhir pekan yang sama. Situs ini dikelola oleh <b>ClayWorks</b>, tim independen di Seoul yang membuat alat perjalanan dan keuangan kecil yang fokus dengan merek K-TripKit.</p>\n<h2>Untuk siapa</h2>\n<p>Untuk wisatawan yang merencanakan sendiri perjalanannya: penonton konser, pengunjung jangka pendek, dan pendatang pertama yang butuh jawaban langsung soal tarif, kisaran pengembalian pajak, atau kereta terakhir — dalam bahasa Inggris, Spanyol, Indonesia, Jepang, Mandarin Tradisional, Mandarin Sederhana, atau Korea. Tanpa akun, tanpa buletin, tanpa perlu memasang aplikasi.</p>\n<h2>Apa yang disediakan situs</h2>\n<p>Sepuluh alat yang berjalan di peramban (kalkulator pengembalian pajak, jam penjualan tiket, kartu transportasi dan taksi, nomor darurat, angka bahasa Korea, dan lainnya) serta panduan berbasis data. Semua kalkulator berjalan di peramban Anda: yang Anda ketik tidak dikirim kepada kami.</p>\n<h2>Bagaimana angkanya dicek</h2>\n<p>Setiap tarif, kisaran pengembalian, dan jadwal mencantumkan tanggal pengecekan dan tautan ke sumber resmi: Pemerintah Seoul, VisitKorea, Bea Cukai Korea, Direktorat Pajak Nasional, AREX, data jadwal angkutan umum Korea, dan pengelola venue. Jika loket di lapangan berbeda dari tabel resmi, halaman mencantumkan angka loket dan tanggal pengamatannya. Saat aturan berubah — seperti Climate Card pada 1 Oktober 2026 — halaman ditulis ulang, bukan ditambal. Aturan lengkapnya ada di halaman <a href="/{{LANG}}/editorial/">Kebijakan Editorial &amp; Data</a>.</p>\n<h2>Dari mana pembiayaan situs</h2>\n<p>K-TripKit gratis. Biayanya berasal dari iklan Google AdSense dan tautan afiliasi ke mitra pemesanan seperti Klook dan Airalo. Tautan afiliasi diberi label, ditandai <code>rel="sponsored"</code>, dan tidak pernah mengubah urutan atau angka hasil alat. Rinciannya ada di <a href="/{{LANG}}/editorial/">Kebijakan Editorial &amp; Data</a>.</p>\n<h2>Yang tidak dilakukan situs ini</h2>\n<p>Situs ini tidak menjual tiket, tidak menerima pemesanan, dan tidak memproses pengembalian pajak. Situs juga tidak menyimpan yang Anda ketik: kalkulator berjalan di peramban Anda. Tidak ada akun dan tidak ada buletin.</p>\n<h2>Menemukan informasi usang?</h2>\n<p>Tarif dan jadwal berubah. Jika angka di sini tidak cocok dengan yang Anda lihat di stasiun atau loket, percayai loket. Beri tahu kami lewat halaman <a href="/{{LANG}}/contact/">Kontak</a> atau <a href="/{{LANG}}/feedback/">formulir masukan</a>, dan kami akan mengecek sumbernya lalu memperbaiki halaman.</p>\n',
    'terms.title': 'Ketentuan Penggunaan — K-TripKit',
    'terms.desc': 'Aturan penggunaan K-TripKit: informasi saja, tanpa pemesanan, tautan afiliasi, dan cara perubahan ditangani.',
    'terms.h1': 'Ketentuan Penggunaan',
    'terms.body': '\n<p class="tiny muted">Terakhir diperbarui: 23 Desember 2026</p>\n<p>Ketentuan ini berlaku saat Anda menggunakan K-TripKit (ktripkit.com), yang dikelola ClayWorks, Seoul, Republik Korea. Dengan menggunakan situs ini Anda menyetujuinya. Jika tidak setuju, mohon jangan gunakan situs ini.</p>\n<h2>Apa itu K-TripKit</h2>\n<p>K-TripKit adalah layanan informasi gratis dan independen: kalkulator di peramban, kartu referensi, dan panduan untuk orang yang bepergian di Korea. Situs ini bukan layanan resmi pemerintah atau operator, dan bukan penjual tiket, agen perjalanan, perusahaan asuransi, atau penasihat keuangan.</p>\n<h2>Hanya informasi — cek sumber resmi pada hari itu</h2>\n<p>Tarif, kisaran pengembalian, jadwal, jam buka, dan tanggal acara bisa berubah. Kami mengecek setiap halaman dengan sumber resmi dan mencetak tanggal pengecekannya, tetapi tidak bisa menjamin angkanya masih sama saat Anda membacanya. Jika papan di stasiun, mesin tiket, atau loket menyebut angka lain, angka operator yang berlaku. Tidak ada isi situs ini yang merupakan nasihat hukum, pajak, atau keuangan.</p>\n<h2>Tanpa pemesanan, tanpa akun</h2>\n<p>Kami tidak menjual tiket, tidak menerima pemesanan, tidak memproses pembayaran, dan tidak mengurus pengembalian pajak. Tautan pembelian yang keluar dari K-TripKit — misalnya ke mitra pemesanan atau operator resmi — tunduk pada ketentuan penyedia tersebut.</p>\n<h2>Iklan dan tautan afiliasi</h2>\n<p>Situs ini gratis dan dibiayai iklan Google AdSense serta tautan afiliasi ke mitra seperti Klook dan Airalo. Tautan afiliasi diberi label dan ditandai <code>rel="sponsored"</code>. Jika Anda membeli lewat tautan itu, kami mungkin mendapat komisi tanpa biaya tambahan bagi Anda. Mitra tidak pernah membayar untuk mengubah tarif, urutan, atau hasil perhitungan. Rinciannya ada di <a href="/{{LANG}}/editorial/">Kebijakan Editorial &amp; Data</a>.</p>\n<h2>Penggunaan yang wajar</h2>\n<p>Anda boleh memakai alat dan membagikan tautan hasil Anda sendiri untuk keperluan pribadi dan nonkomersial. Jangan mengambil isi situs dengan beban yang mengganggu, menyalin panduan seluruhnya, atau memakai situs untuk hal yang melanggar hukum. Teks, alat, ilustrasi, dan desain adalah karya kami atau dipakai dengan izin.</p>\n<h2>Tautan dan layanan pihak ketiga</h2>\n<p>Tautan ke situs lain disediakan untuk kemudahan. Kami tidak bertanggung jawab atas isi, ketersediaan, atau praktik privasi mereka.</p>\n<h2>Batasan tanggung jawab</h2>\n<p>Situs disediakan apa adanya. Sejauh diizinkan hukum, ClayWorks tidak bertanggung jawab atas kerugian akibat penggunaan situs atau ketergantungan pada angka sebelum dikonfirmasi ke operator. Tidak ada ketentuan yang membatasi hak yang tidak dapat dibatasi menurut hukum Korea.</p>\n<h2>Perubahan dan hukum yang berlaku</h2>\n<p>Kami dapat memperbarui ketentuan ini saat situs atau hukum berubah; tanggal di atas menunjukkan versi terkini. Ketentuan ini tunduk pada hukum Republik Korea, dengan pengadilan Seoul sebagai forum yang disepakati. Pertanyaan: <a href="/{{LANG}}/contact/">Kontak</a> atau email <a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a>.</p>\n',
    'contact.title': 'Kontak — K-TripKit',
    'contact.desc': 'Hubungi tim K-TripKit: koreksi, tarif usang, masukan, pers, dan kemitraan. Email: hsangwoo84@gmail.com.',
    'contact.h1': 'Kontak',
    'contact.body': '\n<p>K-TripKit dikelola tim independen kecil di ClayWorks, Seoul. Kami membaca setiap pesan dan mengutamakan jawaban untuk koreksi.</p>\n<h2>Cara tercepat menghubungi kami</h2>\n<ul>\n<li><b>Email:</b> <a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a></li>\n<li><b>Formulir masukan:</b> <a href="/{{LANG}}/feedback/">/{{LANG}}/feedback/</a> — laporkan tarif yang salah, alat yang rusak, atau konser yang belum ada.</li>\n</ul>\n<p>Biasanya kami membalas dalam 2 hari kerja (Waktu Standar Korea, UTC+9).</p>\n<h2>Melaporkan kesalahan</h2>\n<p>Jika tarif, kisaran pengembalian, jadwal, atau harga di halaman tidak cocok dengan yang Anda lihat, kirim alamat halaman, angka di halaman, angka yang Anda lihat, dan — jika ada — foto papan atau struk. Kami mengecek sumber resmi, memperbaiki halaman, lalu mencatat tanggal revisinya.</p>\n<h2>Pertanyaan lain</h2>\n<p>Pers, kemitraan, koreksi terjemahan, dan pertanyaan iklan diterima di alamat yang sama. Kami tidak menerima penempatan berbayar di hasil alat atau peringkat; lihat <a href="/{{LANG}}/editorial/">Kebijakan Editorial &amp; Data</a>.</p>\n<h2>Siapa yang menjawab</h2>\n<p>ClayWorks · K-TripKit · Seoul, Republik Korea. Untuk permintaan privasi, lihat <a href="/{{LANG}}/privacy/">Kebijakan Privasi</a>.</p>\n',
    'editorial.title': 'Kebijakan Editorial & Data — K-TripKit',
    'editorial.desc': 'Dari mana tarif, tabel pengembalian, dan jadwal K-TripKit berasal, seberapa sering dicek, dan bagaimana iklan serta tautan afiliasi ditangani.',
    'editorial.h1': 'Kebijakan Editorial & Data',
    'editorial.body': '\n<p class="tiny muted">Terakhir diperbarui: 23 Desember 2026</p>\n<p>Halaman ini menjelaskan siapa yang menulis K-TripKit, dari mana angkanya berasal, seberapa sering dicek, dan bagaimana situs ini dibiayai.</p>\n<h2>Siapa yang bertanggung jawab</h2>\n<p>K-TripKit diterbitkan oleh ClayWorks, tim independen di Seoul. Setiap halaman disiapkan dan ditinjau di internal; tidak ada yang diterbitkan tanpa dicocokkan dengan nilai sumber yang dipakai alat.</p>\n<h2>Sumber resmi didahulukan</h2>\n<p>Tarif, kisaran pengembalian, jadwal, jam buka, dan nomor darurat diambil dari sumber primer: Pemerintah Seoul, VisitKorea (Organisasi Pariwisata Korea), Bea Cukai Korea dan Direktorat Pajak Nasional, AREX, data jadwal angkutan umum Korea, pengelola venue, dan halaman penjualan tiket resmi tiap acara. Setiap alat dan panduan mencantumkan sumbernya dengan tautan dan tanggal pengecekan.</p>\n<p>Jika loket atau mesin di lapangan berbeda dari tabel resmi — misalnya harga loker venue atau argo taksi — halaman mencantumkan angka loket dan tanggal pengamatannya, serta angka resminya di sampingnya.</p>\n<h2>Seberapa sering data dicek</h2>\n<p>Setiap halaman menampilkan tanggal "Dicek" miliknya sendiri. Halaman yang sering berubah (tarif, kartu transportasi, jadwal konser dan tiket, nomor darurat) ditinjau sebelum setiap musim perjalanan dan setiap kali operator mengumumkan perubahan. Saat aturan berubah, halaman ditulis ulang, bukan ditambal baris demi baris, dan tanggalnya diperbarui. Koreksi yang masuk lewat halaman <a href="/{{LANG}}/contact/">Kontak</a> dicek ke sumbernya sebelum apa pun diubah.</p>\n<h2>Bahasa</h2>\n<p>Alat dan panduan diterbitkan dalam bahasa Inggris, Spanyol, Indonesia, Jepang, Mandarin Tradisional, Mandarin Sederhana, dan Korea. Terjemahan mengikuti aslinya berbahasa Inggris dan memakai angka dasar yang sama; bila nama lokal atau catatan penting bagi wisatawan, versi bahasa itu dapat menambah satu baris penjelasan.</p>\n<h2>Iklan dan tautan afiliasi</h2>\n<p>K-TripKit gratis dan dibiayai iklan Google AdSense serta tautan afiliasi ke mitra pemesanan seperti Klook dan Airalo. Tautan afiliasi diberi label, ditandai <code>rel="sponsored"</code>, dan hanya muncul di tempat pengunjung akan memesan layanan terkait. Tautan itu tidak pernah memengaruhi urutan perbandingan, jumlah perhitungan, atau pilihan sumber. Kami tidak menerima pembayaran untuk menempatkan artikel, hasil alat, atau peringkat.</p>\n<h2>Koreksi</h2>\n<p>Jika angka di sini tidak cocok dengan yang Anda lihat di stasiun atau loket, percayai loket dan beri tahu kami lewat halaman <a href="/{{LANG}}/contact/">Kontak</a>. Lihat juga <a href="/{{LANG}}/about/">Tentang</a> dan <a href="/{{LANG}}/terms/">Ketentuan Penggunaan</a>.</p>\n',
})
# END
