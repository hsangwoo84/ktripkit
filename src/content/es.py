# -*- coding: utf-8 -*-
"""Spanish (es) copy for K-TripKit.

Written for K-pop fans and travellers from Spain and Latin America — not a
word-for-word copy of the English. Prices stay in won, station and venue names
keep the Korean in brackets, and the tone is the one a reader in Madrid or
Mexico City expects.

`T` is keyed by the dotted path of the English content tree (content/en.py
merged with additions / newtools / emergency_tool / numbers_tool / trim /
kpop_hub / slim), so a path that is not here falls back to English instead of
breaking the build. tests/test_tools.py fails when a path is missing.
"""

META = {"lang": "es", "html_lang": "es", "native": "Español", "short": "ES",
        "og_locale": "es_ES"}

T = {}

T.update({
    # ---------------------------------------------------------------- chrome
    "nav.tools": "Herramientas",
    "nav.guides": "Guías",
    "nav.about": "Acerca de",
    "nav.home": "Inicio",
    "nav.courses": "Rutas",

    "common.updated": "Datos revisados en dic 2026",
    "common.sources": "Fuentes",
    "common.share": "Compartir",
    "common.copy": "Copiar",
    "common.copied": "Copiado",
    "common.all_tools": "Todas las herramientas",
    "common.all_guides": "Todas las guías",
    "common.related": "Sigue leyendo",
    "common.home": "Inicio",
    "common.min": "min",
    "common.free": "Gratis · sin registro",
    "common.open_tool": "Abrir la herramienta",
    "common.read_guide": "Leer la guía",
    "common.disclaimer": "Guía independiente. Las tarifas, las tablas de devolución y los horarios cambian: confírmalo con el operador el mismo día.",
    "common.lang_switch": "Idioma",
    "common.menu": "Menú",
    "common.skip": "Ir al contenido",
    "common.footer_note": "K-TripKit es un kit de herramientas gratuito e independiente para quien visita Corea. No hace falta cuenta: las calculadoras y las tarjetas funcionan en tu navegador. Unos pocos anuncios lo mantienen gratis.",
    "common.privacy": "Privacidad",
    "common.about": "Acerca de",
    "common.checked_short": "Revisado el 2026-12-08",
    "common.sources_official": "Fuentes oficiales",
    "common.how_we_check": "Cómo lo comprobamos",
    "common.korean": "Coreano",
    "common.faq": "Preguntas frecuentes",
    "common.how_to": "Cómo se usa",
    "common.summary_label": "En 3 líneas",
    "common.pwa.title": "Guarda K-TripKit en tu pantalla de inicio",
    "common.pwa.body": "Un toque desde la pantalla de inicio, sin la barra del navegador. Es un acceso directo, no una instalación de tienda de apps.",
    "common.pwa.body_prompt": "Toca el botón y tu navegador la añade. Sin tienda de apps, sin cuenta.",
    "common.pwa.save": "Añadir a la pantalla de inicio",
    "common.pwa.add": "Añadir a la pantalla de inicio",
    "common.pwa.how": "Enséñame cómo",
    "common.pwa.later": "Ahora no",
    "common.pwa.sheet_title": "Añade el acceso directo a la pantalla de inicio",
    "common.pwa.confirm": "Entendido",
    "common.pwa.menu": "Añadir a la pantalla de inicio",
    "common.pwa.devices.samsung.label": "Samsung Internet",
    "common.pwa.devices.samsung.kicker": "Samsung Internet · Android",
    "common.pwa.devices.samsung.steps": ["Toca <b>≡</b> (o <b>⋮</b>) arriba a la derecha y elige <b>Añadir página a</b>.", "Elige <b>Pantalla de inicio</b>, revisa el nombre y toca <b>Añadir</b>."],
    "common.pwa.devices.samsung.note": "Samsung Internet solo crea un icono. No se instala nada en el teléfono.",
    "common.pwa.devices.android.label": "Android",
    "common.pwa.devices.android.kicker": "Android · Chrome",
    "common.pwa.devices.android.steps": ["Toca <b>⋮</b> a la derecha de la barra de direcciones y elige <b>Añadir a la pantalla de inicio</b>.", "Revisa el nombre y toca <b>Añadir</b>."],
    "common.pwa.devices.android.note": "“Añadir a la pantalla de inicio” crea un icono de acceso directo, no instala una app.",
    "common.pwa.devices.ios.label": "iPhone · iPad",
    "common.pwa.devices.ios.kicker": "iPhone · iPad · Safari",
    "common.pwa.devices.ios.steps": ["Toca <b>Compartir</b> abajo en la pantalla (o al lado de la barra de direcciones).", "Elige <b>Añadir a pantalla de inicio</b> y toca <b>Añadir</b>."],
    "common.pwa.devices.ios.note": "Tiene que ser Safari: dentro de KakaoTalk o Naver esa opción no aparece.",
    "common.pwa.devices.inapp.label": "Dentro de una app",
    "common.pwa.devices.inapp.kicker": "KakaoTalk · Naver · Instagram",
    "common.pwa.devices.inapp.steps": ["Toca <b>⋮</b> o <b>⋯</b> arriba a la derecha y elige <b>Abrir en el navegador</b>.", "En el navegador que se abra, sigue los pasos de ese dispositivo."],
    "common.pwa.devices.inapp.note": "Los navegadores dentro de las apps no tienen el menú “Añadir a la pantalla de inicio”.",
    "common.pwa.devices.desktop.label": "Ordenador",
    "common.pwa.devices.desktop.kicker": "Chrome · Edge en un ordenador",
    "common.pwa.devices.desktop.steps": ["Haz clic en <b>⋮</b> a la derecha de la barra de direcciones y luego en <b>Emitir, guardar y compartir</b> → <b>Crear acceso directo</b>.", "Revisa el nombre y haz clic en <b>Crear</b>."],
    "common.pwa.devices.desktop.note": "Esto pone un acceso directo en el escritorio o en la barra de tareas.",
    "common.share_result": "Copiar resultado",
    "common.share_copied": "Enlace copiado",
    "common.tool_cta": "Abrir la herramienta",
    "common.guide_cta": "Leer la guía completa",
    "common.feedback": "Sugerencias",
    "common.sponsor.badge": "Partner Pick",
    "common.sponsor.sponsored": "Patrocinado",
    "common.sponsor.note": "Espacio pagado, marcado como patrocinado.",

    # ---------------------------------------------------------------- home
    "airport_names.T1": "Incheon T1",
    "airport_names.T2": "Incheon T2",
    "airport_names.GMP": "Gimpo",

    "home.title": "K-TripKit — Corea sin adivinar | Herramientas de viaje en 7 idiomas",
    "home.kicker": "Kit de viaje por Corea",
    "home.desc": "Herramientas gratis para Corea: cuenta atrás de entradas en hora coreana, rutas a los recintos y últimos trenes, tarjetas de alergias en coreano, calculadora de devolución de IVA y Climate Card frente a T-money.",
    "home.h1": "Korea, Unlocked.",
    "home.h1_local": "Corea sin incógnitas",
    "home.lede": "10 herramientas · 6 guías · 7 idiomas.",
    "home.cta_primary": "Abrir el reloj de entradas",
    "home.cta_secondary": "Ver las diez herramientas",
    "home.stat1": "10 herramientas",
    "home.stat1_sub": "En los siete idiomas",
    "home.stat2": "₩1.550",
    "home.stat2_sub": "Billete de metro en Seúl, 2026",
    "home.stat3": "23:49",
    "home.stat3_sub": "Último tren del fin de semana, Olympic Park",
    "home.tools_title": "Diez herramientas en cinco grupos claros",
    "home.tools_sub": "Dinero, transporte, día a día, K-pop y comida: un toque cada una.",
    "home.guides_title": "Seis guías que merece la pena leer antes de volar",
    "home.guides_sub": "Reglas, números y fuentes. Para leer en el avión.",
    "home.why_title": "Por qué existe esto",
    "home.why_body": "Los números de los blogs viejos están mal. Cada página muestra su fecha de revisión y su fuente.",
    "home.why_1_title": "Hecho con las reglas de 2026",
    "home.why_1_body": "El mínimo de ₩15.000 por recibo, el cambio de la Climate Card del 1 de octubre de 2026 y la realidad de Naver Map en 2026: no guías antiguas.",
    "home.why_2_title": "Sin registro y sin app",
    "home.why_2_body": "Todo funciona en el navegador. Tus horas y tus importes se quedan en tu dispositivo; nada de lo que escribes se envía a ningún sitio.",
    "home.why_3_title": "Pensado para el móvil en la puerta del recinto",
    "home.why_3_body": "Botones grandes, texto coreano grande para enseñar y pantallas que funcionan en un andén lleno.",
    "home.start_title": "Empieza por donde te duele el viaje",
    "home.start_1_title": "Entradas a la venta a las 20:00 KST",
    "home.start_1_body": "Pásalo a tu hora y deja la cuenta atrás abierta.",
    "home.start_2_title": "El concierto acaba a las 22:30",
    "home.start_2_body": "Mira el último tren antes de comprar la entrada.",
    "home.start_3_title": "Compraste ₩120.000 en cosmética",
    "home.start_3_body": "Mira la devolución real, no el 10% que todo el mundo repite.",
    "home.start_4_title": "El taxista no habla inglés",
    "home.start_4_body": "Enseña la tarjeta de dirección en coreano a pantalla completa y la tarifa estimada.",
    "home.fact_refund_label": "Mínimo de devolución por recibo",
    "home.meta_line": "Sin registro · Fuentes oficiales · Funciona sin conexión al abrirla",
    "home.cta_courses": "Ver rutas",
    "home.courses_title": "Rutas listas, por duración y por gusto",
    "home.courses_sub": "Medio día o cuatro, K-pop o palacios: cada ruta va parada por parada, con tiempos y el nombre para el mapa.",
    "home.courses_cta": "Buscar una ruta",
    "home.categories_summary": ["Diez herramientas en cinco grupos: dinero, transporte, día a día, K-pop, comida y seguridad.", "Cada grupo lleva sus guías junto a la herramienta que hace el trabajo.", "Todo funciona en el navegador, en los siete idiomas."],
    "home.quick_title": "Entra directo",
    "home.quick_sub": "Aeropuerto, recinto, taxi, caja: un toque.",

    # ---------------------------------------------------------------- indexes
    "tools_index.title": "Herramientas para Corea — K-TripKit",
    "tools_index.desc": "Las diez herramientas de K-TripKit: devolución de IVA, números en coreano, tarjetas de transporte, traslado desde el aeropuerto, tarjeta de taxi, cambio y clima en vivo, entradas, recintos, dieta en coreano y emergencia.",
    "tools_index.h1": "Las diez herramientas",
    "tools_index.lede": "Cada una responde a una sola pregunta en menos de un minuto. Funcionan en los siete idiomas y guardan lo que escribes en tu dispositivo.",

    "guides_index.title": "Guías de viaje por Corea — K-TripKit",
    "guides_index.desc": "Seis guías prácticas: devolución en Olive Young, dinero y pagos, Climate Card frente a T-money, Google Maps en Corea, guía de supervivencia para un concierto de K-pop en Seúl y los teléfonos de emergencia 1330.",
    "guides_index.h1": "Seis guías, sin relleno",
    "guides_index.lede": "Cada guía da la regla, el número y la fuente. Revisadas en diciembre de 2026.",

    "root.title": "K-TripKit — herramientas de viaje por Corea en 7 idiomas",
    "root.desc": "Elige tu idioma: K-TripKit, herramientas gratuitas para viajar por Corea, conciertos de K-pop, devolución de IVA y transporte en Seúl.",
    "root.h1": "Corea, sin adivinar.",
    "root.lede": "Elige tu idioma. Diez herramientas y seis guías para conciertos de K-pop, devolución de IVA, taxis y el clima.",
    "root.note": "El inglés es el idioma por defecto. Las herramientas y las guías están en los siete idiomas.",

    # ---------------------------------------------------------------- groups
    "categories.money.name": "Dinero y compras",
    "categories.money.desc": "Devoluciones, precios y las palabras para las dos cosas.",
    "categories.transit.name": "Transporte y llegada",
    "categories.transit.desc": "Aeropuerto, tarjetas de transporte, taxis.",
    "categories.kpop.name": "K-Pop y conciertos",
    "categories.kpop.desc": "Entradas, recintos, último tren.",
    "categories.food.name": "Comida y emergencias",
    "categories.food.desc": "Comer sin riesgo, urgencias.",
    "categories.daily.name": "Corea del día a día",
    "categories.daily.desc": "Cambio, clima, el coreano del taxi.",

    # ---------------------------------------------------------------- bottom bar
    "slim.tabbar_label": "Navegación inferior",
    "slim.tab_more": "Más",
    "slim.more_title": "Todas las páginas",
    "slim.more_install_note": "Ábrela sin la barra del navegador",
    "slim.courses_slim_h": "Rutas listas",
    "slim.courses_all": "Ver las 9 rutas",
    "slim.guides_card_cta": "Leer las 6 guías",
    "slim.feedback_card_title": "¿Falta algo o algo está roto?",
    "slim.feedback_card_body": "Cuéntanoslo en privado: lo revisamos y lo arreglamos rápido.",

    # ---------------------------------------------------------------- feedback
    "feedback.title": "Pide una función o informa de un error | K-TripKit",
    "feedback.desc": "¿Necesitas una función o has encontrado un error? Cuéntanoslo: lo revisamos y actualizamos el sitio rápido. Buzón privado 1:1, nada público, el correo es opcional.",
    "feedback.h1": "Pide una función o informa de un error",
    "feedback.lede": "Si a una herramienta le falta algo o has topado con un error, escríbenos aquí. Leemos cada aviso y el arreglo entra rápido en el sitio. Es un buzón privado 1:1: lo que escribes no se publica.",
    "feedback.promise_h": "Qué pasa con tu aviso",
    "feedback.promise": "Leemos y comprobamos todas las peticiones y los errores, y lo que se puede arreglar sale en la siguiente actualización. Saber en qué página estabas y qué hacías hace mucho más rápido reproducirlo.",
    "feedback.types.tool": "Función nueva",
    "feedback.types.course": "Ruta de viaje",
    "feedback.types.correction": "Error",
    "feedback.types.other": "Otro",
    "feedback.type": "¿Qué es?",
    "feedback.message": "Tu mensaje",
    "feedback.message_ph": "¿Qué función necesitas? ¿En qué página, ciudad o recinto estaba el error?",
    "feedback.email": "Correo (opcional)",
    "feedback.email_hint": "Solo si quieres respuesta.",
    "feedback.submit": "Enviar",
    "feedback.sending": "Enviando…",
    "feedback.success": "Gracias: recibido. Lo revisamos y actualizamos el sitio.",
    "feedback.fallback": "Ahora mismo el formulario no puede enviar. Escríbenos directamente:",
    "feedback.mail": "Abrir la app de correo",
    "feedback.error": "Añade algo más de detalle (al menos 10 caracteres).",
    "feedback.error_email": "Esa dirección parece incompleta. Corrígela o deja el campo vacío.",
    "feedback.privacy": "Usamos tu mensaje solo para responderte o mejorar el sitio. Tu correo nunca se muestra en público.",
    "feedback.email_alt": "¿Prefieres el correo?",
    "feedback.lang_note": "Tu idioma ({lang}) se añade automáticamente.",
    "feedback.cta_home": "Pide una función o informa de un error",
}
)
T.update({
    # ---------------------------------------------------------------- ticketing
    "tools.ticketing-clock.name": "Reloj de entradas K-POP",
    "tools.ticketing-clock.oneline": "Hora coreana → tu hora",
    "tools.ticketing-clock.title": "Reloj para la venta de entradas K-POP: KST a tu hora | K-TripKit",
    "tools.ticketing-clock.desc": "Convierte la hora de apertura de una venta coreana (KST) a tu hora local y cuenta atrás en directo. Lista de comprobación para Interpark/NOL, Melon y Yes24.",
    "tools.ticketing-clock.summary": ["Las ventas coreanas abren en KST: haz la conversión antes del día de la venta, no en mitad de la cola.", "Entra diez minutos antes; el número de cola se asigna al entrar.", "Ten dos sectores de respaldo y una segunda tarjeta listos."],
    "tools.ticketing-clock.h1": "Que no se te escape otra venta",
    "tools.ticketing-clock.lede": "Las ventas coreanas abren en punto, en KST. Eso son las 03:00 en Los Ángeles, las 11:00 en Madrid y las 19:00 en Berlín. Pon aquí la hora de la venta, deja la cuenta atrás abierta y usa la lista mientras esperas.",
    "tools.ticketing-clock.ui.event": "Concierto (opcional)",
    "tools.ticketing-clock.ui.event_ph": "p. ej. Seúl, segunda fecha",
    "tools.ticketing-clock.ui.date": "Fecha de la venta (KST)",
    "tools.ticketing-clock.ui.time": "Hora de la venta (KST)",
    "tools.ticketing-clock.ui.tz": "Tu zona horaria",
    "tools.ticketing-clock.ui.detect": "Usar mi zona horaria",
    "tools.ticketing-clock.ui.countdown": "Tiempo hasta la apertura",
    "tools.ticketing-clock.ui.days": "días",
    "tools.ticketing-clock.ui.hours": "h",
    "tools.ticketing-clock.ui.minutes": "min",
    "tools.ticketing-clock.ui.seconds": "s",
    "tools.ticketing-clock.ui.opens_in": "Abre en",
    "tools.ticketing-clock.ui.opened": "La venta está abierta",
    "tools.ticketing-clock.ui.ago": "atrás",
    "tools.ticketing-clock.ui.not_set": "Elige una fecha y una hora para arrancar la cuenta atrás.",
    "tools.ticketing-clock.ui.your_time": "Tu hora local",
    "tools.ticketing-clock.ui.kst_time": "Hora de Corea (KST)",
    "tools.ticketing-clock.ui.share": "Copiar enlace",
    "tools.ticketing-clock.ui.add_cal": "Añadir al calendario",
    "tools.ticketing-clock.ui.checklist": "Antes de que llegue a cero",
    "tools.ticketing-clock.ui.items": ["Crea la cuenta con días de antelación: el nombre tiene que coincidir con tu pasaporte.", "Entra diez minutos antes de la hora; la cola suele abrirse antes.", "Ten una segunda tarjeta lista. Algunas webs coreanas rechazan tarjetas extranjeras.", "Apunta dos sectores de respaldo antes de entrar en la cola.", "Comprueba si la preventa del fan club pide número de socio.", "Haz captura del número de reserva y de la posición en la cola al entrar."],
    "tools.ticketing-clock.ui.note": "Las horas usan la base de datos de zonas horarias IANA de tu dispositivo. Corea no cambia la hora, así que KST es siempre UTC+9.",
    "tools.ticketing-clock.ui.invalid": "Esa fecha ya pasó: la cuenta atrás muestra cuánto tiempo hace que abrió la venta.",
    "tools.ticketing-clock.ui.sample": "Probar un ejemplo",
    "tools.ticketing-clock.ui.preset_1": "Hoy, 20:00 KST",
    "tools.ticketing-clock.ui.preset_2": "El sábado, 20:00 KST",
    "tools.ticketing-clock.how": [["Escribe la hora coreana de la venta", "Las páginas de entradas la dan en KST (한국 표준시). Copia la fecha y la hora: los minutos importan para la cola."], ["Pon tu zona horaria", "La detectamos en tu navegador. Cámbiala si usas una VPN o compras para alguien en otro país."], ["Deja la página abierta", "La cuenta atrás corre en tu dispositivo y sigue con la pantalla bloqueada. El enlace compartido recupera el mismo concierto y la misma zona."]],
    "tools.ticketing-clock.faq": [["¿La hora de venta es de verdad KST?", "Sí en las webs coreanas: Interpark/NOL, Melon Ticket, Yes24 y Ticketlink publican en KST. Las páginas globales a veces muestran tu hora local; mira la etiqueta junto al reloj."], ["¿A qué hora conviene entrar?", "Diez minutos antes. Las colas suelen abrirse unos minutos antes de la hora y la posición se asigna en el momento de entrar."], ["¿Funciona sin conexión?", "Una vez cargada la página, sí. La lista de zonas horarias viene de tu navegador, no de un servidor."]],
    "tools.ticketing-clock.related": ["seoul-kpop-concert-survival", "concert-venues"],
    "tools.ticketing-clock.sources": [["Organización de Turismo de Corea — cómo se compran entradas de K-pop", "https://english.visitkorea.or.kr/"], ["Base de datos de zonas horarias IANA", "https://www.iana.org/time-zones"]],

    # ---------------------------------------------------------------- venues
    "tools.concert-venues.name": "Recinto y último tren",
    "tools.concert-venues.oneline": "5 recintos + últimos trenes",
    "tools.concert-venues.title": "Recintos de conciertos en Seúl, rutas y últimos trenes (2026) | K-TripKit",
    "tools.concert-venues.desc": "KSPO DOME, Gocheok Sky Dome, Inspire Arena y Seoul World Cup Stadium: estación más cercana, ruta desde Myeongdong, Hongdae o Gangnam, taquillas y últimos trenes. Jamsil Indoor Stadium cerró el 21 de septiembre de 2026.",
    "tools.concert-venues.summary": ["Los últimos trenes del fin de semana salen 45–60 minutos antes que los de día laborable.", "Inspire Arena está junto al aeropuerto de Incheon, no en Seúl; su último autobús es a las 23:30.", "Antes del concierto, mira tu salida de estación: son los diez minutos más lentos."],
    "tools.concert-venues.h1": "Llega al concierto, y vuelve a casa",
    "tools.concert-venues.lede": "Cuatro recintos en servicio, tres bases turísticas y un número que decide la noche después del bis: tu último tren. Los trenes del fin de semana salen hasta una hora antes.",
    "tools.concert-venues.ui.from": "Sales de",
    "tools.concert-venues.ui.venue": "Recinto",
    "tools.concert-venues.ui.route": "Ruta",
    "tools.concert-venues.ui.station": "Estación más cercana",
    "tools.concert-venues.ui.walk": "A pie",
    "tools.concert-venues.ui.capacity": "Aforo",
    "tools.concert-venues.ui.area": "Zona",
    "tools.concert-venues.ui.last_train": "Último tren",
    "tools.concert-venues.ui.weekday": "Lun–vie",
    "tools.concert-venues.ui.weekend": "Sáb, dom y festivos",
    "tools.concert-venues.ui.leave_by": "Sal del recinto antes de",
    "tools.concert-venues.ui.shuttle": "autobús",
    "tools.concert-venues.ui.locker": "Taquillas",
    "tools.concert-venues.ui.convenience": "Tiendas 24 h",
    "tools.concert-venues.ui.taxi": "Taxi",
    "tools.concert-venues.ui.warning": "Aviso de fin de semana",
    "tools.concert-venues.ui.warning_body": "Los últimos trenes del sábado y el domingo salen unos 45–60 minutos antes que entre semana. Un concierto que acaba a las 22:30 llega; uno que acaba después de las 23:00 en fin de semana, no.",
    "tools.concert-venues.ui.taxi_warning": "Después de un concierto con todas las entradas vendidas, cuenta 20–40 minutos para un taxi y tarifas altas por demanda. Caminar una parada suele ganarle a la cola.",
    "tools.concert-venues.ui.map": "Abrir en Naver Map",
    "tools.concert-venues.ui.minutes": "min",
    "tools.concert-venues.ui.note": "Las horas son las de los horarios oficiales, revisadas el 8 dic 2026. Los conciertos se retrasan y hay incidencias: mira el panel de la estación esa noche.",
    "tools.concert-venues.ui.advice": "Regla práctica: estar en la estación 15 minutos antes del último tren. Las salidas se llenan antes de que abran las puertas.",
    "tools.concert-venues.ui.route_tpl": "≈{m} min · {n}",
    "tools.concert-venues.ui.direct": "directo",
    "tools.concert-venues.ui.change_one": "1 transbordo",
    "tools.concert-venues.ui.change_many": "{n} transbordos",
    "tools.concert-venues.ui.leave_by_tpl": "a las {t}",
    "tools.concert-venues.ui.closed": "Cerrado",
    "tools.concert-venues.how": [["Elige tu base", "Myeongdong para la primera vez, Hongdae para la noche, Gangnam para el sur. Los tiempos son puerta a puerta con un transbordo de margen."], ["Mira el último tren, no la hora del concierto", "Un concierto de las 19:00 suele acabar hacia las 21:30–22:00. El riesgo es el bis, la cola de merchandising y el paseo hasta la estación."], ["Planifica la salida", "Llega sabiendo tu número de salida. En Gocheok es la salida 2; en KSPO DOME, la 3."]],
    "tools.concert-venues.faq": [["¿Qué recinto es el más difícil de abandonar?", "Inspire Arena. Está junto al aeropuerto de Incheon, no en Seúl, y su autobús gratuito solo va a la T2, cuyo último tren a Seúl sale a las 23:32, antes de que llegue el último autobús."], ["¿Hay metro después de medianoche?", "Entre semana algunas líneas pasan de medianoche; el fin de semana casi todas paran antes de las 00:00. Las horas de arriba son las últimas salidas, no las últimas llegadas."], ["¿Puedo llevar mochila?", "Depende del promotor. Las mochilas pequeñas suelen pasar; el equipaje grande y los trípodes, no. Usa las taquillas de la estación antes del concierto."]],
    "tools.concert-venues.related": ["seoul-kpop-concert-survival", "climate-card-vs-tmoney"],
    "tools.concert-venues.sources": [["Horarios de Seoul Metro (Ministerio de Tierra, Infraestructura y Transporte)", "https://www.seoulmetro.co.kr/"], ["Inspire Resort — cómo llegar y autobús al recinto", "https://www.inspireresorts.com/ko/about-us/getting-here"], ["Kiwoom Heroes — cómo llegar a Gocheok Sky Dome", "https://heroesbaseball.co.kr/"]],

    # ---------------------------------------------------------------- diet card
    "tools.diet-card.name": "Tarjeta de alergias y dieta",
    "tools.diet-card.oneline": "Tarjeta de alergias en coreano",
    "tools.diet-card.title": "Tarjeta coreana de alergias, vegana y halal | K-TripKit",
    "tools.diet-card.desc": "Crea una tarjeta en coreano a pantalla completa para alergia al marisco, cacahuete, cerdo, ternera, lactosa, huevo o gluten, y para dietas veganas y halal. Copia el texto o enséñala en el restaurante.",
    "tools.diet-card.summary": ["Marca el ingrediente y enseña la tarjeta en coreano a pantalla completa antes de pedir.", "La tarjeta nombra el ingrediente y pide un utensilio limpio.", "Si la alergia es grave, lleva medicación: ninguna tarjeta garantiza una cocina."],
    "tools.diet-card.h1": "Dilo en coreano sin decir una palabra",
    "tools.diet-card.lede": "En un restaurante coreano todo va rápido y lo que se juega es mucho. Marca lo que no puedes comer y enseña la tarjeta a pantalla completa. El personal lee coreano; tú no tienes que pronunciar nada.",
    "tools.diet-card.ui.pick": "¿Qué no puedes comer?",
    "tools.diet-card.ui.pick_hint": "Marca todo lo que corresponda. La tarjeta solo lista lo que elijas.",
    "tools.diet-card.ui.allergy": "Alergias",
    "tools.diet-card.ui.diet": "Dieta",
    "tools.diet-card.ui.severity": "Añadir aviso de alergia grave",
    "tools.diet-card.ui.show": "Ver la tarjeta",
    "tools.diet-card.ui.hide": "Cerrar",
    "tools.diet-card.ui.copy": "Copiar el texto en coreano",
    "tools.diet-card.ui.copied": "Texto coreano copiado",
    "tools.diet-card.ui.share": "Compartir",
    "tools.diet-card.ui.empty": "Marca al menos un elemento.",
    "tools.diet-card.ui.count": "{n} seleccionados",
    "tools.diet-card.ui.speak": "Escuchar en coreano",
    "tools.diet-card.ui.speak_fail": "Este navegador no puede reproducir audio en coreano",
    "tools.diet-card.ui.card_title": "Lea esto, por favor",
    "tools.diet-card.ui.card_sub": "No puedo comer lo siguiente",
    "tools.diet-card.ui.card_footer": "감사합니다 · Gracias",
    "tools.diet-card.ui.note": "El coreano es deliberadamente directo: nombra el ingrediente y pide un utensilio limpio. Enséñalo antes de pedir, no cuando llega la comida.",
    "tools.diet-card.ui.print": "Esta tarjeta no es consejo médico. Si la alergia es grave, lleva tu autoinyector y una nota médica traducida.",
    "tools.diet-card.ui.severe_add": "Es una alergia grave: incluso una cantidad minima es peligrosa. Por favor, compruébelo antes de cocinar.",
    "tools.diet-card.how": [["Marca los ingredientes", "Empieza por la alergia y luego añade reglas de dieta. “Sin salsa de pescado” importa para el kimchi y las sopas."], ["Enseña la tarjeta", "La vista a pantalla completa usa texto coreano grande con el ingrediente en negrita. Gira el teléfono hacia el camarero."], ["Tenla a mano", "Tu selección va en el enlace, así que puedes abrir la misma tarjeta en el siguiente restaurante."]],
    "tools.diet-card.faq": [["¿Me va a entender el personal?", "La tarjeta está escrita en el coreano llano que se usa en los restaurantes: pregunta si lleva el ingrediente y si se puede usar un utensilio aparte."], ["¿Es seguro con una alergia grave?", "Ninguna tarjeta garantiza una cocina. Reduce el riesgo; no lo elimina. Si hay riesgo de anafilaxia, lleva medicación y come donde puedas comprobar la cocina."], ["¿Sirve para halal?", "La tarjeta dice solo halal, sin cerdo y sin alcohol, y que la carne debe estar certificada. Muchos asadores coreanos no pueden cumplirlo; busca restaurantes certificados."]],
    "tools.diet-card.related": ["olive-young-tax-refund"],
    "tools.diet-card.sources": [["Organización de Turismo de Corea — comida coreana y dietas especiales", "https://english.visitkorea.or.kr/"]],
}
)
T.update({
    # ---------------------------------------------------------------- tax refund
    "tools.tax-refund.name": "Calculadora de devolución",
    "tools.tax-refund.oneline": "Tramos reales + límites",
    "tools.tax-refund.title": "Calculadora de devolución de IVA en Corea 2026 (tramos reales) | K-TripKit",
    "tools.tax-refund.desc": "Calcula la devolución real de IVA de un recibo coreano con la tabla de tramos 2026 de Global Tax Free. Mínimo de ₩15.000, límites del reembolso instantáneo y cuánto falta para el siguiente tramo.",
    "tools.tax-refund.summary": ["Mínimo de ₩15.000 por recibo; los recibos no se pueden sumar.", "La devolución es del 3–8% en tramos fijos: ₩29.999 y ₩15.000 devuelven los dos ₩1.000.", "Instantáneo: menos de ₩1.000.000 por recibo y ₩5.000.000 por viaje."],
    "tools.tax-refund.h1": "¿Cuánto te van a devolver de verdad?",
    "tools.tax-refund.lede": "No es el 10%. La tabla coreana paga una cantidad fija por tramo, así que un recibo de ₩29.999 y uno de ₩15.000 devuelven los dos ₩1.000. Escribe tu recibo y mira el número real.",
    "tools.tax-refund.ui.amount": "Total del recibo (KRW, IVA incluido)",
    "tools.tax-refund.ui.amount_ph": "p. ej. 120000",
    "tools.tax-refund.ui.trip": "Devoluciones instantáneas ya usadas en este viaje (opcional)",
    "tools.tax-refund.ui.trip_ph": "p. ej. 0",
    "tools.tax-refund.ui.calc": "Calcular",
    "tools.tax-refund.ui.refund": "Devolución estimada",
    "tools.tax-refund.ui.rate": "de lo que pagaste",
    "tools.tax-refund.ui.vat": "IVA incluido en el precio",
    "tools.tax-refund.ui.bracket": "Tramo",
    "tools.tax-refund.ui.instant": "Devolución instantánea en caja",
    "tools.tax-refund.ui.yes": "Sí: menos de ₩1.000.000",
    "tools.tax-refund.ui.no_min": "No: por debajo del mínimo de ₩15.000",
    "tools.tax-refund.ui.no_max": "No: ₩1.000.000 o más, usa un mostrador de devolución o el aeropuerto",
    "tools.tax-refund.ui.no_cap": "No: pasarías el límite de ₩5.000.000 por viaje",
    "tools.tax-refund.ui.next": "Siguiente tramo",
    "tools.tax-refund.ui.next_body": "Gasta ₩{amount} más y la devolución sube a ₩{refund} (+₩{gain}). Solo vale la pena si lo ibas a comprar igual.",
    "tools.tax-refund.ui.next_none": "Ese es el último tramo. Desde ₩6.000.000 te devuelven el 90% del IVA.",
    "tools.tax-refund.ui.big": "Desde ₩6.000.000, la devolución es el 90% del IVA, redondeado a la baja a ₩100.",
    "tools.tax-refund.ui.table_title": "Los tramos que importan",
    "tools.tax-refund.ui.table_head": ["Total del recibo", "Devolución", "Porcentaje"],
    "tools.tax-refund.ui.empty": "Escribe un importe para ver la devolución.",
    "tools.tax-refund.ui.low": "Por debajo de ₩15.000 no hay devolución. Los recibos no se suman: pide una sola cuenta.",
    "tools.tax-refund.ui.customs": "En el aeropuerto, una devolución de ₩75.000 o más suele implicar control de aduana antes del mostrador.",
    "tools.tax-refund.ui.share": "Copiar enlace",
    "tools.tax-refund.ui.disclaimer": "Solo una estimación. Tabla de Global Tax Free revisada el 8 dic 2026; Global Blue y otros operadores varían un poco. Tu resguardo manda.",
    "tools.tax-refund.how": [["Escribe un recibo", "Con IVA incluido. El mínimo es de ₩15.000 por operación: dos recibos de ₩9.000 no dan nada."], ["Mira el tramo y luego el porcentaje", "Un recibo de ₩29.999 devuelve el 3,3%; uno de ₩30.000, el 6,7%. Un won puede doblar la devolución."], ["Comprueba el límite del instantáneo", "Menos de ₩1.000.000 por recibo y ₩5.000.000 por viaje. Por encima, se pide en un mostrador del centro o en el aeropuerto."]],
    "tools.tax-refund.faq": [["¿Por qué no es el 10%?", "El IVA del 10% ya está dentro del precio, así que es el 9,1% de lo que pagaste. Además el operador se queda una comisión."], ["¿Puedo juntar recibos?", "No. El mínimo y el tramo se aplican por operación. Si compras varias cosas en la misma tienda, paga de una vez."], ["¿Hace falta el pasaporte?", "Sí, el pasaporte físico. Las devoluciones instantáneas se declaran a la Aduana coreana con tu número de pasaporte."]],
    "tools.tax-refund.related": ["olive-young-tax-refund"],
    "tools.tax-refund.sources": [["Global Tax Free — tabla de devoluciones", "https://www.global-taxfree.com/"], ["VisitKorea — guía de devolución de IVA", "https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=248765"], ["Servicio de Aduanas de Corea", "https://www.customs.go.kr/"]],

    # ---------------------------------------------------------------- transit
    "tools.transit-card.name": "Climate Card o T-money",
    "tools.transit-card.oneline": "Climate Card o T-money",
    "tools.transit-card.title": "Climate Card o T-money: calculadora (Seúl 2026) | K-TripKit",
    "tools.transit-card.desc": "Compara el pase corto de la Climate Card de Seúl 2026 con T-money para 1–7 días. Tarifas reales, el cambio de alcance del 1 de octubre de 2026, el precio de la tarjeta y el tren al aeropuerto.",
    "tools.transit-card.summary": ["Pases Climate Card: de ₩5.000 por 1 día a ₩20.000 por 7 días, más ₩3.000 de la tarjeta.", "Desde el 1 de octubre de 2026 solo cubre Seúl: ni Gyeonggi, ni Incheon, ni el tren al aeropuerto.", "Con menos de tres viajes al día, T-money suele salir más barato."],
    "tools.transit-card.h1": "¿Climate Card o T-money? Haz la cuenta.",
    "tools.transit-card.lede": "Desde el 1 de octubre de 2026 la Climate Card es un pase de corta duración (1, 2, 3, 5 o 7 días) que solo cubre Seúl. Con tres viajes al día, T-money puede salir más barato. Pon tus días y tus viajes.",
    "tools.transit-card.ui.days": "Días en Seúl",
    "tools.transit-card.ui.rides": "Viajes pagados al día",
    "tools.transit-card.ui.rides_hint": "Una entrada al metro o al bus; un transbordo en 30 minutos es gratis.",
    "tools.transit-card.ui.airport": "Ida y vuelta al aeropuerto en tren",
    "tools.transit-card.ui.have_card": "Ya tengo una tarjeta T-money",
    "tools.transit-card.ui.calc": "Comparar",
    "tools.transit-card.ui.climate": "Climate Card",
    "tools.transit-card.ui.tmoney": "T-money",
    "tools.transit-card.ui.total": "Total",
    "tools.transit-card.ui.pass": "Pase",
    "tools.transit-card.ui.card": "Tarjeta",
    "tools.transit-card.ui.airport_cost": "Aeropuerto (no cubierto)",
    "tools.transit-card.ui.verdict": "Más barato por",
    "tools.transit-card.ui.save": "Ahorras ₩{n}",
    "tools.transit-card.ui.tie": "Empate",
    "tools.transit-card.ui.breakeven": "Punto de equilibrio",
    "tools.transit-card.ui.breakeven_body": "El pase se paga solo a partir de {n} viajes, unos {d} al día en tus {days} días.",
    "tools.transit-card.ui.per_day": "al día",
    "tools.transit-card.ui.rides_included": "viajes ilimitados",
    "tools.transit-card.ui.note": "La Climate Card no cubre la línea Shinbundang, GTX, buses con licencia fuera de Seúl ni el expreso del aeropuerto. En el aeropuerto solo puedes salir en la T1/T2, no entrar.",
    "tools.transit-card.ui.card_note": "La tarjeta física cuesta ₩3.000 y se puede recargar. Los Android pueden usar la tarjeta móvil (OS 12+); en iPhone hace falta la física.",
    "tools.transit-card.ui.tmoney_note": "Tarifa usada: ₩1.550 metro / ₩1.500 bus. El billete sencillo cuesta ₩100 más y no permite transbordo.",
    "tools.transit-card.ui.airport_note": "AREX con paradas: ₩4.750 desde la T1 y ₩5.350 desde la T2 hasta Seoul Station. El expreso cuesta ₩13.000 y nunca está cubierto.",
    "tools.transit-card.ui.verdict_climate": "Compra la Climate Card de {n} días. Viajas lo suficiente para ganar a T-money incluso con los ₩3.000 de la tarjeta.",
    "tools.transit-card.ui.verdict_tmoney": "Usa T-money. Con {r} viajes al día, el pase cuesta más que pagar cada viaje.",
    "tools.transit-card.ui.verdict_close": "Está igualado. Elige la Climate Card por comodidad (sin recargar) y T-money si vas a salir de Seúl.",
    "tools.transit-card.ui.share": "Copiar enlace",
    "tools.transit-card.ui.days_unit": "días",
    "tools.transit-card.how": [["Pon tus días", "El pase existe de 1, 2, 3, 5 y 7 días. Un viaje de 4 días se hace con un pase de 3 días más un día de T-money, o con uno de 5."], ["Cuenta las entradas pagadas", "Los transbordos en 30 minutos son gratis, así que metro más bus es un solo viaje. La mayoría de turistas hace 3–6."], ["Añade el aeropuerto", "Ni el pase ni una tarifa T-money normal incluyen el expreso del aeropuerto: los dos necesitan la tarifa de AREX aparte."]],
    "tools.transit-card.faq": [["¿Desapareció la Climate Card de 30 días?", "Para quien la compra nueva, sí: las de 30 días de prepago y pospago terminaron el 1 de octubre de 2026. Los residentes pasaron a un pase con devolución; los visitantes usan los de 1/2/3/5/7 días."], ["¿Cubre Gyeonggi o Incheon?", "No. Desde el 1 de octubre de 2026 solo cubre buses con licencia de Seúl y tramos del metro de Seúl. Puedes bajar en la T1/T2 del aeropuerto de Incheon, pero no subir allí."], ["¿Sirve para el expreso del aeropuerto?", "No. El AREX directo y el de paradas se cobran aparte. La Climate Card solo te deja salir en las estaciones del aeropuerto."]],
    "tools.transit-card.related": ["climate-card-vs-tmoney", "seoul-kpop-concert-survival"],
    "tools.transit-card.sources": [["Ayuntamiento de Seúl — pase corto de la Climate Card", "https://news.seoul.go.kr/traffic/archives/510651"], ["Información de tarifas de Seúl", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021"], ["Tarifas de AREX", "https://www.airportrailroad.com/train/normal/fare"]],

    # ---------------------------------------------------------------- airport
    "tools.airport-transfer.name": "Traslado desde el aeropuerto",
    "tools.airport-transfer.oneline": "Incheon o Gimpo → Seúl",
    "tools.airport-transfer.title": "Del aeropuerto de Incheon a Seúl: comparador (2026) | K-TripKit",
    "tools.airport-transfer.desc": "Compara AREX, bus limusina y taxi desde Incheon T1/T2 o Gimpo hasta Myeongdong, Hongdae, Gangnam, Jamsil o Seoul Station: precio, tiempo y último tren.",
    "tools.airport-transfer.summary": ["El AREX con paradas hasta Seoul Station cuesta ₩4.750 desde la T1 y ₩5.350 desde la T2, 59–66 minutos: la opción más barata y fiable.", "El último tren con paradas sale de la T1 a las 23:38 y de la T2 a las 23:32; después solo queda taxi o bus nocturno.", "Un taxi a Gangnam cuesta ₩75.000–90.000 y 75 minutos; el bus del aeropuerto ronda los ₩17.000 y es más lento pero más cómodo con maletas."],
    "tools.airport-transfer.h1": "Del aeropuerto a Seúl, sin adivinar",
    "tools.airport-transfer.lede": "Tres formas de entrar, cinco zonas donde dormir y un corte que lo decide todo: el último tren. Elige aeropuerto, zona y hora de llegada.",
    "tools.airport-transfer.ui.airport": "Aeropuerto de llegada",
    "tools.airport-transfer.ui.area": "Dónde te alojas",
    "tools.airport-transfer.ui.party": "Viajeros",
    "tools.airport-transfer.ui.arrival": "Hora de llegada prevista (KST)",
    "tools.airport-transfer.ui.compare": "Comparar opciones",
    "tools.airport-transfer.ui.arex": "AREX + metro",
    "tools.airport-transfer.ui.bus": "Bus del aeropuerto",
    "tools.airport-transfer.ui.taxi": "Taxi",
    "tools.airport-transfer.ui.fare": "Precio",
    "tools.airport-transfer.ui.time": "Puerta a puerta",
    "tools.airport-transfer.ui.recommend": "Lo mejor para ti",
    "tools.airport-transfer.ui.last": "Último tren",
    "tools.airport-transfer.ui.late": "Llegada después del último tren: solo taxi o bus nocturno.",
    "tools.airport-transfer.ui.per_person": "por persona",
    "tools.airport-transfer.ui.for_party": "para {n}",
    "tools.airport-transfer.ui.note": "Estimaciones revisadas el 8 dic 2026. Los taxis incluyen peajes y varían según el tráfico.",
    "tools.airport-transfer.ui.bus_note": "Los buses limusina funcionan más o menos de 05:30 a 22:00 según la ruta.",
    "tools.airport-transfer.ui.arex_note": "Tren con paradas; el expreso cuesta ₩13.000 y tarda 43 minutos, pero solo para en Seoul Station.",
    "tools.airport-transfer.ui.gmp": "Gimpo ya está en Seúl: metro línea 5/9 o AREX, ₩1.550–1.750, 30–40 minutos.",
    "tools.airport-transfer.ui.share": "Copiar enlace",
    "tools.airport-transfer.ui.walk": "a pie",
    "tools.airport-transfer.ui.best": "Recomendado",
    "tools.airport-transfer.how": [["Elige aeropuerto y zona", "Incheon tiene dos terminales y las paradas del tren y del bus no son las mismas. Gimpo está dentro de Seúl y mucho más cerca."], ["Mira tu llegada frente al último tren", "El tren con paradas hacia Seúl sale de la T1 a las 23:38 y de la T2 a las 23:32. Si aterrizas tarde, taxi o bus nocturno."], ["Escoge según el equipaje", "El AREX es lo más rápido y barato; la limusina te deja más cerca del hotel; el taxi es la única opción puerta a puerta."]],
    "tools.airport-transfer.faq": [["¿Vale la pena el expreso del aeropuerto?", "Solo si vas a Seoul Station y quieres ganar 16 minutos: ₩13.000 contra ₩4.750. No para en Hongdae ni en el aeropuerto de Gimpo."], ["¿Puedo usar la Climate Card desde el aeropuerto?", "No. Con ella solo puedes salir en la T1/T2 del aeropuerto de Incheon, no entrar. Paga la tarifa de AREX aparte."], ["¿Hasta qué hora hay buses del aeropuerto?", "La mayoría de rutas de limusina acaban hacia las 22:00. Después, usa el tren si aún pasa y luego un taxi."], ["¿Cuánto cuesta un taxi a Seúl?", "₩55.000–95.000 según la zona, peajes incluidos; un taxi grande para 5 o más cuesta más."]],
    "tools.airport-transfer.related": ["climate-card-vs-tmoney", "google-maps-korea"],
    "tools.airport-transfer.sources": [["AREX — tarifas y horarios", "https://www.airportrailroad.com/train/normal/fare"], ["Aeropuerto de Incheon — transporte terrestre", "https://www.airport.kr/"], ["Ayuntamiento de Seúl — tarifas de transporte", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021"]],
}
)
T.update({
    # ---------------------------------------------------------------- taxi card
    "tools.taxi-card.name": "Tarjeta de taxi y tarifa",
    "tools.taxi-card.oneline": "Tarjeta en coreano + tarifa",
    "tools.taxi-card.title": "Tarjeta de dirección en coreano y tarifa de taxi (2026) | K-TripKit",
    "tools.taxi-card.desc": "Enseña al taxista una tarjeta a pantalla completa con el nombre y la dirección en coreano de 50 sitios en Seúl, Busan, Jeju e Incheon, y mira la tarifa del taxímetro de 2026 según la distancia y la hora.",
    "tools.taxi-card.summary": ["Elige el sitio y gira el teléfono: el nombre y la dirección en coreano llenan la pantalla y se leen desde el asiento delantero.", "En Seúl el taxímetro arranca en ₩4.800 por 1,6 km y luego suma ₩100 cada 131 m; el suplemento nocturno es del 20% de 22:00 a 23:00 y de 02:00 a 04:00, y del 40% de 23:00 a 02:00.", "La tarifa de aquí es una estimación por distancia, sin peajes ni espera: manda el taxímetro del coche."],
    "tools.taxi-card.h1": "La tarjeta que le das al taxista",
    "tools.taxi-card.lede": "Elige adónde vas, enseña el nombre y la dirección en coreano y anticipa lo que va a marcar el taxímetro.",
    "tools.taxi-card.ui.from": "Punto de recogida",
    "tools.taxi-card.ui.to": "Destino",
    "tools.taxi-card.ui.choose": "Elige un sitio",
    "tools.taxi-card.ui.time": "Hora de recogida",
    "tools.taxi-card.ui.now": "Ahora",
    "tools.taxi-card.ui.estimate": "Calcular tarifa",
    "tools.taxi-card.ui.card_kicker": "Enséñale esto al taxista",
    "tools.taxi-card.ui.card_take": "Lléveme aquí",
    "tools.taxi-card.ui.card_stop": "Pare aquí, por favor",
    "tools.taxi-card.ui.card_take_ko": "기사님, 여기로 가주세요",
    "tools.taxi-card.ui.card_stop_ko": "여기서 세워 주세요",
    "tools.taxi-card.ui.card_close": "Cerrar",
    "tools.taxi-card.ui.copy_addr": "Copiar dirección",
    "tools.taxi-card.ui.copied": "Copiado",
    "tools.taxi-card.ui.open_naver": "Naver Map",
    "tools.taxi-card.ui.open_kakao": "Kakao Map",
    "tools.taxi-card.ui.custom_label": "O escribe un sitio o una dirección en coreano",
    "tools.taxi-card.ui.custom_ph": "p. ej. 서울 중구 명동길 53",
    "tools.taxi-card.ui.custom_hint": "Lo que escribas sale en la tarjeta tal cual.",
    "tools.taxi-card.ui.fare_title": "Lo que debería marcar el taxímetro",
    "tools.taxi-card.ui.distance": "Distancia (estimada)",
    "tools.taxi-card.ui.range": "Tarifa prevista",
    "tools.taxi-card.ui.base_line": "Base {base} por {km} km, luego {per} cada {m} m",
    "tools.taxi-card.ui.night_line": "Suplemento nocturno {pct}",
    "tools.taxi-card.ui.night_off": "Tarifa diurna",
    "tools.taxi-card.ui.city_tariff": "Taxímetro de {city}",
    "tools.taxi-card.ui.note": "La distancia es la línea recta × 1,3. Sin peajes, bajada de bandera ni espera; el taxímetro manda.",
    "tools.taxi-card.ui.same": "Elige dos sitios distintos.",
    "tools.taxi-card.ui.custom_no_fare": "Una dirección escrita a mano no tiene coordenadas, así que no hay tarifa: usa los botones del mapa.",
    "tools.taxi-card.ui.hint": "50 sitios: Seúl, Incheon, Busan y Jeju.",
    "tools.taxi-card.ui.cities.seoul": "Seúl",
    "tools.taxi-card.ui.cities.incheon": "Incheon",
    "tools.taxi-card.ui.cities.busan": "Busan",
    "tools.taxi-card.ui.cities.jeju": "Jeju",
    "tools.taxi-card.ui.night_note": "Franjas nocturnas: Seúl e Incheon 20% de 22:00 a 23:00 y de 02:00 a 04:00, 40% de 23:00 a 02:00; Busan 20% de 23:00 a 00:00, 30% de 00:00 a 02:00 y 20% de 02:00 a 04:00; Jeju 20% de 23:00 a 04:00. En Seúl el taxímetro cambia a tarifas nocturnas propias (40%: base ₩6.700, ₩140 cada 131 m).",
    "tools.taxi-card.how": [["Elige el destino", "Estaciones, palacios, mercados, centros comerciales, playas y recintos de conciertos en Seúl, Incheon, Busan y Jeju. Si falta el tuyo, escribe la dirección en coreano."], ["Gira el teléfono", "La tarjeta llena la pantalla en coreano con “Lléveme aquí” o “Pare aquí”. El taxista la lee desde delante; no hay nada que pronunciar."], ["Mira la tarifa prevista", "Elige el punto de recogida y la hora. El margen usa la tarifa oficial de esa ciudad con el suplemento nocturno aplicado."]],
    "tools.taxi-card.faq": [["¿Hay suplemento para extranjeros?", "No. Los taxímetros de estas cuatro ciudades no cobran suplemento por ser extranjero. El suplemento del 20–30% por salir de la zona de servicio solo se aplica cuando el viaje sale del área de la ciudad, y los suplementos tienen un tope conjunto."], ["¿Por qué un margen y no un solo número?", "La distancia es una estimación de línea recta × 1,3 y el tráfico mueve el taxímetro. El extremo bajo es un trayecto fluido; el alto añade un 15% más de distancia por semáforos y atascos."], ["¿Puedo pagar con tarjeta?", "Casi todos los taxis de estas ciudades aceptan tarjeta, pero lleva ₩20.000–30.000 en efectivo para coches viejos y para la noche."], ["¿Vale la pena un taxi al aeropuerto de Incheon?", "Solo para dos o más personas con maletas. Los peajes van aparte y no están incluidos; el AREX cuesta ₩4.750–5.350 y el bus del aeropuerto unos ₩17.000 por persona."]],
    "tools.taxi-card.related": ["google-maps-korea", "airport-transfer"],
    "tools.taxi-card.sources": [["Ayuntamiento de Seúl — tarifas de taxi", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200023"], ["Asociación de taxis de Busan — tarifas", "https://www.bstaxi.co.kr/?mid=fee"], ["Ciudad de Incheon — tarifas de taxi", "https://www.incheon.go.kr/traffic/TR010201"], ["Provincia de Jeju — tabla de tarifas de taxi", "http://www.jeju.go.kr/traffic/bus/taxifee.htm"], ["OpenStreetMap — coordenadas de los sitios (ODbL)", "https://www.openstreetmap.org/copyright"]],

    # ---------------------------------------------------------------- live korea
    "tools.live-korea.name": "Cambio y clima en vivo",
    "tools.live-korea.oneline": "Cambio, precios, clima, PM2.5",
    "tools.live-korea.title": "Corea: cambio del día, precios y clima | K-TripKit",
    "tools.live-korea.desc": "Convierte KRW a USD, EUR, JPY, TWD, CNY, THB y VND al cambio de referencia de hoy, mira cuánto cuestan las cosas del día a día y revisa el clima y las PM2.5 en Seúl, Busan, Jeju e Incheon.",
    "tools.live-korea.summary": ["La tarjeta muestra el cambio de referencia de open.er-api.com y la hora exacta de actualización.", "El clima y las PM2.5 vienen de Open-Meteo; si la petición falla, la tarjeta lo dice y deja el número en blanco en vez de inventarlo.", "Corea marca las PM2.5 por encima de 36 ㎍/m³ como malas: ahí la mascarilla ayuda en la calle."],
    "tools.live-korea.h1": "El cambio de hoy, el clima de hoy",
    "tools.live-korea.lede": "El valor del won hoy, los precios de cada día y el cielo de cuatro ciudades.",
    "tools.live-korea.ui.amount": "Importe",
    "tools.live-korea.ui.convert": "Convertir",
    "tools.live-korea.ui.from": "De",
    "tools.live-korea.ui.swap": "Invertir",
    "tools.live-korea.ui.to": "A",
    "tools.live-korea.ui.quick": "Importes rápidos",
    "tools.live-korea.ui.rate": "1 {cur} = ₩{krw}",
    "tools.live-korea.ui.updated": "Cambio actualizado {time}",
    "tools.live-korea.ui.source": "Fuente",
    "tools.live-korea.ui.loading": "Cargando los datos de hoy…",
    "tools.live-korea.ui.error": "No se han podido cargar los datos en vivo. No rellenamos nada con números inventados: revisa la conexión e inténtalo otra vez.",
    "tools.live-korea.ui.retry": "Reintentar",
    "tools.live-korea.ui.shop_title": "Cuánto cuestan las cosas aquí",
    "tools.live-korea.ui.shop_note": "Precios típicos en Seúl, revisados el 8 dic 2026, IVA incluido.",
    "tools.live-korea.ui.items.coffee": "Americano",
    "tools.live-korea.ui.items.mask": "Mascarilla de tela",
    "tools.live-korea.ui.items.taxi_base": "Tarifa mínima de taxi",
    "tools.live-korea.ui.items.convenience_lunch": "Comida de tienda 24 h",
    "tools.live-korea.ui.weather_title": "Hoy en Corea",
    "tools.live-korea.ui.weather_sub": "Ahora mismo: temperatura, lluvia y partículas",
    "tools.live-korea.ui.feels": "Sensación",
    "tools.live-korea.ui.rain": "Lluvia ahora",
    "tools.live-korea.ui.rain_chance": "Probabilidad de lluvia",
    "tools.live-korea.ui.high_low": "Máx. / mín.",
    "tools.live-korea.ui.dust": "PM2.5",
    "tools.live-korea.ui.dust_unit": "㎍/m³",
    "tools.live-korea.ui.grade.good": "Bueno",
    "tools.live-korea.ui.grade.moderate": "Moderado",
    "tools.live-korea.ui.grade.bad": "Malo",
    "tools.live-korea.ui.grade.very_bad": "Muy malo",
    "tools.live-korea.ui.outfit": "Ropa",
    "tools.live-korea.ui.a_very_hot": "Ropa ligera y agua",
    "tools.live-korea.ui.a_hot": "Camiseta",
    "tools.live-korea.ui.a_mild": "Una chaqueta fina",
    "tools.live-korea.ui.a_cool": "Chaqueta o abrigo",
    "tools.live-korea.ui.a_cold": "Abrigo de invierno y guantes",
    "tools.live-korea.ui.a_umbrella": "Lleva paraguas",
    "tools.live-korea.ui.a_mask": "Mascarilla en la calle",
    "tools.live-korea.ui.cities.seoul": "Seúl",
    "tools.live-korea.ui.cities.busan": "Busan",
    "tools.live-korea.ui.cities.jeju": "Jeju",
    "tools.live-korea.ui.cities.incheon": "Incheon",
    "tools.live-korea.ui.wcode.0": "Despejado",
    "tools.live-korea.ui.wcode.1": "Casi despejado",
    "tools.live-korea.ui.wcode.2": "Parcialmente nublado",
    "tools.live-korea.ui.wcode.3": "Nublado",
    "tools.live-korea.ui.wcode.45": "Niebla",
    "tools.live-korea.ui.wcode.48": "Niebla",
    "tools.live-korea.ui.wcode.51": "Llovizna",
    "tools.live-korea.ui.wcode.53": "Llovizna",
    "tools.live-korea.ui.wcode.55": "Llovizna",
    "tools.live-korea.ui.wcode.61": "Lluvia",
    "tools.live-korea.ui.wcode.63": "Lluvia",
    "tools.live-korea.ui.wcode.65": "Lluvia fuerte",
    "tools.live-korea.ui.wcode.66": "Lluvia helada",
    "tools.live-korea.ui.wcode.67": "Lluvia helada",
    "tools.live-korea.ui.wcode.71": "Nieve",
    "tools.live-korea.ui.wcode.73": "Nieve",
    "tools.live-korea.ui.wcode.75": "Nevada fuerte",
    "tools.live-korea.ui.wcode.77": "Granos de nieve",
    "tools.live-korea.ui.wcode.80": "Chubascos",
    "tools.live-korea.ui.wcode.81": "Chubascos",
    "tools.live-korea.ui.wcode.82": "Chubascos fuertes",
    "tools.live-korea.ui.wcode.85": "Chubascos de nieve",
    "tools.live-korea.ui.wcode.86": "Chubascos de nieve",
    "tools.live-korea.ui.wcode.95": "Tormenta",
    "tools.live-korea.ui.wcode.96": "Tormenta",
    "tools.live-korea.ui.wcode.99": "Tormenta",
    "tools.live-korea.ui.asof": "a las {time}",
    "tools.live-korea.ui.obs_note": "Clima y calidad del aire de Open-Meteo (datos de KMA y CAMS). Las horas son KST.",
    "tools.live-korea.how": [["Convierte mientras compras", "Escribe el precio, elige tu moneda y los wones se vuelven euros o pesos. Los botones rápidos cubren un snack, una compra pequeña y una más grande."], ["Mira los precios de cada día", "Americano, mascarilla de tela, tarifa mínima de taxi y comida de tienda 24 h, al mismo cambio, para saber si un precio es normal."], ["Mira el cielo antes de vestirte", "Cuatro ciudades con la temperatura de hoy, la probabilidad de lluvia y las PM2.5, y una respuesta de una línea: chaqueta, paraguas o mascarilla."]],
    "tools.live-korea.faq": [["¿De dónde sale el cambio?", "open.er-api.com publica un cambio de referencia diario para el KRW. La tarjeta muestra la hora de actualización. No es el cambio de un banco o de una tarjeta, así que tu entidad puede aplicar un 1–3% distinto."], ["¿El clima es un pronóstico?", "La línea de arriba es la observación actual, más la máxima, la mínima y la probabilidad de lluvia de hoy. No es un pronóstico por horas."], ["¿Qué significa PM2.5 malo?", "Escala coreana: bueno hasta 15 ㎍/m³, moderado hasta 35, malo hasta 75, muy malo por encima. Con malo o peor, la mascarilla ayuda en la calle."], ["¿Usa mi ubicación?", "No. Las cuatro ciudades son fijas y nada de lo que escribes sale de la página."]],
    "tools.live-korea.related": ["money-payments-korea", "google-maps-korea"],
    "tools.live-korea.sources": [["ExchangeRate-API — cambio de referencia diario", "https://www.exchangerate-api.com/docs/free"], ["Open-Meteo — API de clima", "https://open-meteo.com/"], ["Open-Meteo — API de calidad del aire", "https://open-meteo.com/en/docs/air-quality-api"], ["AirKorea — niveles de PM2.5", "https://www.airkorea.or.kr/"]],
}
)
T.update({
    # ---------------------------------------------------------------- emergency
    "tools.emergency.name": "Emergencias y farmacia",
    "tools.emergency.oneline": "119, 112, 1330 a un toque",
    "tools.emergency.title": "Teléfonos de emergencia y tarjeta de farmacia en coreano | K-TripKit",
    "tools.emergency.checked": "Revisado el 12 dic 2026",
    "tools.emergency.desc": "Llama al 119, 112, 1330 o 1345 con un toque, encuentra la farmacia o la urgencia más cercana que esté abierta y enseña doce frases en coreano a un farmacéutico, un médico o un policía.",
    "tools.emergency.summary": ["El 119 es bomberos y ambulancia, el 112 es policía, y los dos responden a cualquier hora sin saber coreano.", "El 1330 es la línea turística: inglés, japonés y chino 24 h, y puede conectarte con el 119 o el 1345.", "Las farmacias cierran hacia las 19:00 y casi todas descansan el domingo; las de guardia nocturna abren 22:00-01:00."],
    "tools.emergency.h1": "A quién llamar y qué enseñar",
    "tools.emergency.lede": "Cuatro números, la farmacia abierta más cercana y las palabras en coreano para decir qué te duele.",
    "tools.emergency.ui.call_head": "Llamar ahora",
    "tools.emergency.ui.numbers.119.label": "Ambulancia · Bomberos",
    "tools.emergency.ui.numbers.119.note": "24 h · intérprete en la llamada",
    "tools.emergency.ui.numbers.112.label": "Policía",
    "tools.emergency.ui.numbers.112.note": "24 h",
    "tools.emergency.ui.numbers.1330.label": "Línea turística",
    "tools.emergency.ui.numbers.1330.note": "24 h · EN JA ZH · desde el extranjero +82-2-1330",
    "tools.emergency.ui.numbers.1345.label": "Ayuda de inmigración",
    "tools.emergency.ui.numbers.1345.note": "Lun-vie 09-22",
    "tools.emergency.ui.call_note": "Todos funcionan desde un teléfono coreano sin prefijo. El 1330 contesta en inglés, japonés y chino de día y de noche, y puede pasarte al 119 o al 1345.",
    "tools.emergency.ui.sms_head": "¿No puedes hablar? Escríbelo",
    "tools.emergency.ui.sms_body": "Desde el 10 de diciembre de 2026, la web y la app del 119 reciben avisos escritos en inglés, japonés o chino y los traducen al coreano.",
    "tools.emergency.ui.sms_link": "Página de aviso del 119",
    "tools.emergency.ui.map_head": "Encuentra una abierta",
    "tools.emergency.ui.map_pharmacy": "Farmacia",
    "tools.emergency.ui.map_night": "Farmacia nocturna",
    "tools.emergency.ui.map_er": "Urgencias",
    "tools.emergency.ui.map_egen": "E-gen · estado de urgencias",
    "tools.emergency.ui.map_note": "Los tres primeros abren Naver Map en tu ubicación. E-gen es la página del gobierno que dice qué urgencias están libres ahora mismo.",
    "tools.emergency.ui.show_head": "Enséñalo en coreano",
    "tools.emergency.ui.show_sub": "Toca la frase y gira el teléfono.",
    "tools.emergency.ui.group_pharmacy": "En la farmacia",
    "tools.emergency.ui.group_help": "En una urgencia",
    "tools.emergency.ui.lines.fever": "Fiebre",
    "tools.emergency.ui.lines.stomach": "Estómago",
    "tools.emergency.ui.lines.cold": "Resfriado",
    "tools.emergency.ui.lines.rash": "Sarpullido",
    "tools.emergency.ui.lines.injury": "Golpe o caída",
    "tools.emergency.ui.lines.tooth": "Dolor de muelas",
    "tools.emergency.ui.lines.ambulance": "Ambulancia",
    "tools.emergency.ui.lines.er": "Urgencias",
    "tools.emergency.ui.lines.nokorean": "No hablo coreano",
    "tools.emergency.ui.lines.theft": "Denunciar un robo",
    "tools.emergency.ui.lines.lost": "Estoy perdido",
    "tools.emergency.ui.lines.chest": "Dolor en el pecho",
    "tools.emergency.ui.hotel_label": "Tu hotel (opcional)",
    "tools.emergency.ui.hotel_ph": "Nombre o dirección del hotel",
    "tools.emergency.ui.hotel_note": "Se queda solo en este teléfono, así la siguiente tarjeta ya lo lleva.",
    "tools.emergency.ui.card_title": "Enseñe esta pantalla",
    "tools.emergency.ui.card_sub": "Coreano para el mostrador",
    "tools.emergency.ui.close": "Cerrar",
    "tools.emergency.ui.copy": "Copiar el coreano",
    "tools.emergency.ui.share": "Compartir",
    "tools.emergency.ui.speak": "Escuchar en coreano",
    "tools.emergency.ui.speak_fail": "Este navegador no puede reproducir audio en coreano",
    "tools.emergency.ui.copied": "Copiado",
    "tools.emergency.ui.empty": "Elige antes una frase",
    "tools.emergency.ui.note": "Esto no es consejo médico: lo que tomes lo decide el farmacéutico o el médico.",
    "tools.emergency.ui.pharm_note": "Entre semana abren más o menos de 09:00 a 19:00, casi todas descansan el domingo y una farmacia de 24 h es rara. Las farmacias nocturnas públicas abren 22:00-01:00: Seúl tiene 39 y 28 de ellas todos los días del año.",
    "tools.emergency.ui.conv_note": "Las tiendas 24 h registradas en la oficina del distrito venden 13 productos básicos de la lista oficial: fiebre y dolor, resfriado, digestivos y parches, un paquete por persona y nunca a menores de 12 años.",
    "tools.emergency.how": [["Toca un número", "Los cuatro funcionan desde cualquier teléfono coreano. El 1330 y el 1345 también aceptan llamadas +82-2- desde una SIM extranjera."], ["Encuentra algo abierto", "Naver Map se abre en tu ubicación para una farmacia, una farmacia nocturna o urgencias; E-gen dice qué urgencias están atendiendo."], ["Elige la frase", "Fiebre, estómago, tos, sarpullido, golpe, muelas, ambulancia, urgencias, robo, perdido, dolor en el pecho."], ["Pasa el teléfono", "La línea grande en coreano es lo que lee el farmacéutico, el médico o el policía. Reprodúcela en voz alta si en el mostrador prefieren oírla."]],
    "tools.emergency.faq": [["¿Hablan inglés si llamo al 119?", "La central del 119 mete un intérprete en la llamada para el inglés y otros idiomas habituales. Desde el 10 de diciembre de 2026, su web y su app también aceptan avisos escritos en inglés, japonés o chino y los traducen al coreano."], ["¿Dónde compro medicina a la una de la mañana?", "Una farmacia nocturna pública (simya-yakguk) abre 22:00-01:00; en Seúl hay 39. Después de esa hora una farmacia de 24 h es rara, así que la opción real es una tienda registrada que vende los 13 básicos de la lista."], ["¿Hace falta identificación o seguro en la farmacia?", "No. La medicina sin receta no pide identificación, ni seguro, ni dirección coreana. La receta solo hace falta para medicamentos que la exigen, y la escribe el médico, no tú."], ["¿Me atienden en un hospital si no hablo coreano?", "Los hospitales universitarios tienen clínicas internacionales con personal que habla inglés. En otros sitios, enseña la tarjeta de esta página y llama al 1330 para que interpreten."]],
    "tools.emergency.related": ["diet-card", "korea-essentials-1330"],
    "tools.emergency.sources": [["Organización de Turismo de Corea — línea 1330", "https://english1.visitkorea.or.kr/enu/TRV/TV_ENG_3_1.jsp"], ["Ministerio de Justicia — centro de contacto de inmigración 1345", "https://immigration.go.kr/immigration/1530/subview.do"], ["Agencia Nacional de Bomberos — centro de avisos 119", "https://www.119.go.kr/Center119/"], ["Ministerio de Salud y Bienestar — medicamentos fuera de farmacia", "https://www.mohw.go.kr/menu.es?mid=a10702040200"], ["Ayuntamiento de Seúl — 39 farmacias nocturnas, 22:00-01:00", "https://news.seoul.go.kr/welfare/archives/567003"], ["Centro Nacional de Emergencias Médicas — buscador de urgencias E-gen", "https://www.e-gen.or.kr/egen/search_emergency_room.do"]],

    # ---------------------------------------------------------------- numbers
    "tools.korean-numbers.name": "Números y dinero en coreano",
    "tools.korean-numbers.oneline": "Lee cualquier precio en coreano",
    "tools.korean-numbers.title": "Números y precios en coreano, en voz alta (2026) | K-TripKit",
    "tools.korean-numbers.checked": "Revisado el 14 dic 2026",
    "tools.korean-numbers.desc": "Escribe un importe y mira cómo lo dice la caja en coreano —25.000 es 이만 오천 원— con las palabras de unidad explicadas, una tarjeta para levantar y audio en coreano.",
    "tools.korean-numbers.summary": ["Los coreanos leen los precios con numerales sino-coreanos —일, 이, 삼— y nunca con 하나, 둘.", "십 10, 백 100, 천 1.000, 만 10.000: 25.000 es 이만 오천, no 이십오천.", "Los importes grandes se cuentan en 만: 100.000 es 십만 y 1.000.000 es 백만."],
    "tools.korean-numbers.h1": "Cada precio, como lo dice la caja",
    "tools.korean-numbers.lede": "Escribe lo que marca el recibo o el taxímetro y te damos el coreano, las piezas de las que sale y una tarjeta para levantar.",
    "tools.korean-numbers.ui.amount": "Importe en wones",
    "tools.korean-numbers.ui.amount_hint": "Solo cifras, hasta 999.999.999",
    "tools.korean-numbers.ui.said": "Cómo se dice",
    "tools.korean-numbers.ui.parts": "Por piezas",
    "tools.korean-numbers.ui.empty": "Escribe primero un importe",
    "tools.korean-numbers.ui.speak": "Escuchar en coreano",
    "tools.korean-numbers.ui.speak_fail": "Este navegador no puede reproducir audio en coreano",
    "tools.korean-numbers.ui.show": "Ver la tarjeta",
    "tools.korean-numbers.ui.copy": "Copiar el coreano",
    "tools.korean-numbers.ui.copied": "Copiado",
    "tools.korean-numbers.ui.card_title": "¿Es este el precio?",
    "tools.korean-numbers.ui.card_foot": "Levántalo, o toca reproducir y que lo oiga.",
    "tools.korean-numbers.ui.close": "Cerrar",
    "tools.korean-numbers.how": [["Escribe el importe", "Lo que diga el recibo, el taxímetro o la carta: 4800 o 25.000. Los puntos y las comas no importan."], ["Lee las piezas", "Cada chip es una palabra de unidad. 이만 son 20.000 y 오천 son 5.000, así el sonido se pega al precio."], ["Dilo o enséñalo", "Reproduce el coreano o gira el teléfono: la tarjeta pregunta si ese es el precio."]],
    "tools.korean-numbers.faq": [["¿Por qué 25.000 es 이만 오천 y no 이십오천?", "El coreano agrupa las cifras de cuatro en cuatro, así que 만 son 10.000. Un precio se lee como tantos 만 más lo que sobra: 이(2)만 오천(5.000). 이십오천 se entiende, pero la caja dice 이만 오천."], ["¿Sino-coreanos o nativos: cuáles usan las tiendas?", "Dinero, precios, teléfonos, fechas y minutos usan la serie sino-coreana: 일, 이, 삼. Los nativos (하나, 둘) van delante de un contador —한 개, 두 명, 세 시— y dejan de ser naturales por encima de 99."], ["El taxista dijo 십오천, ¿son 15.000?", "Sí. Hay quien lee 15.000 como 십오천 (diez mil, cinco mil) en vez de 만 오천. Son los mismos 15.000 wones; escucha 만 como la marca de los 10.000."], ["¿Funciona sin conexión?", "Todo está en la página: la conversión corre en tu navegador y el audio usa la voz coreana que ya tiene tu teléfono. Abierta una vez, sigue funcionando en el metro."]],
    "tools.korean-numbers.related": ["taxi-card", "live-korea"],
    "tools.korean-numbers.sources": [["Instituto Nacional de la Lengua Coreana — numerales y cómo se combinan", "https://korean.go.kr/nkview/nknews/200408/73_5.html"], ["Diccionario estándar de la lengua coreana — entradas 수사", "https://kdict.korean.go.kr/standard/main/main.do"], ["Banco de Corea — billetes y monedas en uso", "https://www.bok.or.kr/portal/main/contents.do?menuNo=200738"]],
    "tools.korean-numbers.tables.units_head": "Las cinco palabras detrás de cada precio",
    "tools.korean-numbers.tables.units_cols": ["Coreano", "Vale", "Suena como"],
    "tools.korean-numbers.tables.prices_head": "Precios que oirás esta semana",
    "tools.korean-numbers.tables.prices_cols": ["Qué", "Coreano", "Importe"],
    "tools.korean-numbers.tables.count_head": "Contar cosas usa otra serie",
    "tools.korean-numbers.tables.count_body": "Delante de un contador vuelven los nativos: 한 개 (un objeto), 두 명 (dos personas), 세 시 (las tres). A partir de cinco vale la forma normal: 다섯, 열, 스무.",
    "tools.korean-numbers.tables.labels.subway": "Un viaje en metro",
    "tools.korean-numbers.tables.labels.tmoney": "Tarjeta T-money, vacía",
    "tools.korean-numbers.tables.labels.arex": "Tren AREX, T1 → Seúl",
    "tools.korean-numbers.tables.labels.taxi": "Taxi en Seúl, bajada de bandera",
    "tools.korean-numbers.tables.labels.climate1": "Climate Card, 1 día",
    "tools.korean-numbers.tables.labels.refund_min": "Mínimo de devolución por recibo",
    "tools.korean-numbers.tables.labels.bus": "Bus limusina del aeropuerto",
    "tools.korean-numbers.tables.labels.climate7": "Climate Card, 7 días",
}
)
T.update({
    # ---------------------------------------------------------------- guide: olive young
    "guides.olive-young-tax-refund.name": "Devolución en Olive Young",
    "guides.olive-young-tax-refund.oneline": "Devolución en Olive Young",
    "guides.olive-young-tax-refund.title": "Olive Young: cómo funciona la devolución de IVA (2026) | K-TripKit",
    "guides.olive-young-tax-refund.desc": "Cómo pedir la devolución instantánea de IVA en Olive Young en 2026: pasaporte, mínimo de ₩15.000, límite de ₩1.000.000, importes reales y el truco de los tramos.",
    "guides.olive-young-tax-refund.summary": ["Enseña el pasaporte físico en una caja con persona antes de pagar; mínimo ₩15.000 por recibo.", "Te devuelven un 5–8%, no el 10%: ₩100.000 devuelven ₩7.000.", "Menos de ₩1.000.000 por recibo; ₩5.000.000 en total por viaje."],
    "guides.olive-young-tax-refund.h1": "Devolución en Olive Young: la versión de 5 minutos",
    "guides.olive-young-tax-refund.lede": "Enseña el pasaporte antes de pagar, deja cada recibo en ₩15.000 o más y sal con un 5–8% de vuelta. Aquí tienes el guion para el mostrador, los números reales y los errores que te cuestan la devolución.",
    "guides.olive-young-tax-refund.body": """
<div class="keybox">
  <p class="keybox-title">La respuesta corta</p>
  <ul>
    <li><strong>Mínimo ₩15.000 por recibo</strong>, IVA incluido. Dos recibos de ₩9.000 no dan nada.</li>
    <li><strong>Menos de ₩1.000.000 por recibo</strong> para la devolución instantánea en caja; <strong>₩5.000.000 en total por viaje</strong>.</li>
    <li><strong>Te devuelven un 5–8%</strong>, no el 10%. La cifra exacta sale de la tabla de tramos del operador.</li>
    <li><strong>Lleva el pasaporte físico.</strong> Una foto en el móvil no vale.</li>
    <li><strong>Paga en una caja con persona</strong>, no en la caja automática.</li>
  </ul>
</div>

<p>Olive Young es el sitio más fácil de Corea para probar el sistema de devoluciones, porque la mayoría de las sucursales turísticas lo hacen en la caja. Las reglas son nacionales; la tabla de devolución es del operador que aparece en tu resguardo, normalmente Global Tax Free o Global Blue.</p>

<h2>Lo que te devuelven de verdad</h2>
<p>Una compra de ₩100.000 devuelve ₩7.000, un 7,0%. Una de ₩120.000 también devuelve ₩7.000, un 5,8%. La tabla es una escalera, no un porcentaje, así que el importe salta en puntos fijos.</p>
<table class="tbl">
  <thead><tr><th>Un recibo</th><th>Devolución</th><th>Sobre el precio</th></tr></thead>
  <tbody>
    <tr><td>₩15.000–29.999</td><td>₩1.000</td><td>3,3–6,7%</td></tr>
    <tr><td>₩30.000–49.999</td><td>₩2.000</td><td>4,0–6,7%</td></tr>
    <tr><td>₩50.000–74.999</td><td>₩3.000</td><td>4,0–6,0%</td></tr>
    <tr><td>₩75.000–99.999</td><td>₩5.000</td><td>5,0–6,7%</td></tr>
    <tr><td>₩100.000–124.999</td><td>₩7.000</td><td>5,6–7,0%</td></tr>
    <tr><td>₩200.000–224.999</td><td>₩12.000</td><td>5,3–6,0%</td></tr>
    <tr><td>₩500.000–549.999</td><td>₩35.000</td><td>6,4–7,0%</td></tr>
    <tr><td>₩1.000.000 y más</td><td colspan="2">Sin devolución instantánea: mira la vía del aeropuerto más abajo</td></tr>
  </tbody>
</table>

<h2>En el mostrador, en orden</h2>
<ol class="steps">
  <li><strong>Elige una caja con persona.</strong> Las cajas automáticas no comprueban pasaportes, y el cupón global de Olive Young tampoco vale ahí.</li>
  <li><strong>Di “tax refund” y da el pasaporte</strong> antes de que el cajero escanee nada. La tienda declara la venta a la Aduana coreana por vía electrónica.</li>
  <li><strong>Paga el precio rebajado.</strong> Con la devolución instantánea no hay paso en el aeropuerto.</li>
  <li><strong>Guarda el recibo</strong> hasta salir de Corea. La Aduana puede pedírtelo.</li>
  <li><strong>Sal del país en tres meses</strong> con la compra: es la condición de la devolución.</li>
</ol>

<h2>El truco de los tramos que sí paga</h2>
<p>Como la devolución es fija dentro de cada tramo, el último won antes del límite es el peor negocio. Gasta ₩29.999 y te dan ₩1.000; gasta ₩30.000 y te dan ₩2.000. Los saltos útiles son ₩30.000, ₩75.000 y ₩100.000.</p>
<p>Si ya llevas ₩95.000 y hay una mascarilla de tela de ₩5.000 que ibas a usar igual, añadirla te lleva a ₩100.000 y la devolución de ₩5.000 a ₩7.000. Son ₩2.000 reales. No inventes compras para cruzar un límite: la ganancia son unos miles de wones.</p>

<h2>Si tu compra pasa de ₩1.000.000</h2>
<p>Exactamente ₩1.000.000 no entra en la devolución instantánea; la regla es <em>menos de</em> ₩1.000.000 por recibo. Paga completo, pide el documento de devolución y reclámalo en un mostrador del centro o en el aeropuerto. En el aeropuerto el orden es: facturar y conseguir el sello de aduana primero si la devolución es de ₩75.000 o más, y luego ir al mostrador de devoluciones tras el control. Puede que te pidan ver la compra.</p>

<h2>Cinco formas de perder la devolución</h2>
<ul>
  <li><strong>La caja automática.</strong> Sin control de pasaporte no hay devolución.</li>
  <li><strong>Una foto del pasaporte.</strong> La tienda tiene que ver el librito físico.</li>
  <li><strong>Partir la compra en varios recibos</strong> para no pasar un límite. Cada recibo se juzga por separado y una tienda puede perder la licencia por hacerlo a propósito.</li>
  <li><strong>Abrir los productos</strong> antes de que los vea la aduana, en la vía del aeropuerto.</li>
  <li><strong>Olvidar el tope de ₩5.000.000 por viaje.</strong> Cuenta todas las tiendas, no solo Olive Young.</li>
</ul>

<h2>Notas propias de Olive Young</h2>
<p>No todas las sucursales ofrecen el servicio. En la ficha de la tienda en la app de Olive Young busca <strong>택스리펀드 (즉시환급)</strong> —devolución instantánea— frente al simple 택스리펀드. Las sucursales turísticas de Myeongdong, Gangnam, Hongdae y la T1 del aeropuerto de Incheon casi siempre lo tienen; las de barrio a veces solo emiten el bono para el aeropuerto.</p>
<p>Algunos productos de higiene, las bolsas y la fruta seca quedan fuera en ciertas sucursales, así que el total con derecho a devolución puede ser menor que tu compra. Los cupones globales de Olive Young y la devolución de IVA suelen combinarse, pero el cupón se aplica primero y la devolución se calcula sobre lo que pagas de verdad.</p>

<p>La tabla completa y sus acantilados de 1 won están en <a href='/es/blog/korea-tax-refund-brackets-thresholds-2026/'>la tabla de devolución con acantilados</a>. Para calcular un solo recibo, usa la <a href='/es/tools/tax-refund/'>calculadora de devolución de IVA en Corea</a>. Los horarios y límites en ambos aeropuertos están en la guía de la <a href='/es/blog/korea-tax-refund-gimpo-vs-incheon-2026/'>ventanilla de devolución de impuestos en Gimpo</a>.</p>

<p class="note">Reglas revisadas el 8 de diciembre de 2026 con la guía de VisitKorea y del Servicio de Aduanas de Corea. Cada operador publica su tabla; tu resguardo manda.</p>
""",
    "guides.olive-young-tax-refund.sources": [["VisitKorea — guía completa de la devolución de IVA", "https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=248765"], ["Servicio de Aduanas de Corea — devolución para turistas", "https://www.customs.go.kr/"], ["Olive Young Global", "https://global.oliveyoung.com/"]],

    # ---------------------------------------------------------------- guide: google maps
    "guides.google-maps-korea.name": "Google Maps en Corea",
    "guides.google-maps-korea.oneline": "Por qué falla Google Maps",
    "guides.google-maps-korea.title": "Por qué Google Maps no funciona en Corea: Naver Map y Kakao T | K-TripKit",
    "guides.google-maps-korea.desc": "Google Maps sigue sin dar rutas a pie o en coche en Corea en 2026. Configura Naver Map y Kakao T: idioma, pago del taxi y la costumbre de mirar el número de salida.",
    "guides.google-maps-korea.summary": ["Google Maps no da rutas a pie ni en coche en Corea a fecha de diciembre de 2026.", "Usa Naver Map para caminar, transporte y números de salida; KakaoMap como respaldo.", "Para taxis, Kakao T, con “pagar al conductor” si tu tarjeta falla."],
    "guides.google-maps-korea.h1": "Por qué Google Maps falla en Corea",
    "guides.google-maps-korea.lede": "Google Maps encuentra el restaurante y luego se niega a llevarte andando. No es un fallo y aún no está resuelto. Esto es lo que cambió en 2026 y la configuración de diez minutos que lo sustituye.",
    "guides.google-maps-korea.body": """
<div class="keybox">
  <p class="keybox-title">La respuesta corta</p>
  <ul>
    <li><strong>Google Maps no tiene rutas a pie ni en coche en Corea</strong> (revisado en diciembre de 2026). La búsqueda de sitios, las reseñas y las rutas de metro y bus sí funcionan.</li>
    <li><strong>Usa Naver Map</strong> para caminar, transporte y números de salida; <strong>KakaoMap</strong> como respaldo.</li>
    <li><strong>Usa Kakao T</strong> para taxis, con “pagar al conductor” si tu tarjeta falla.</li>
    <li><strong>Copia las direcciones en coreano.</strong> Las direcciones en inglés muchas veces acaban en otra sucursal.</li>
  </ul>
</div>

<h2>Por qué no funciona</h2>
<p>Corea restringe la salida del país de su mapa base a escala 1:5.000. Google calcula rutas en servidores fuera de Corea, así que durante años no tuvo un mapa detallado con el que trabajar. El 27 de febrero de 2026 el gobierno aprobó la exportación con condiciones; el 13 de noviembre de 2026 confirmó que Google había cumplido las condiciones de seguridad, incluido difuminar instalaciones militares y tratar los datos en servidores de un socio coreano. Google dice que planea lanzar la navegación completa y la prensa coreana la espera para 2027, pero a diciembre de 2026 las pestañas de a pie y en coche siguen sin dar ruta.</p>
<p>Una aprobación no es un lanzamiento. Hasta que la función aparezca en tu teléfono, cuenta con Naver Map.</p>

<h2>Lo que Google sigue haciendo bien</h2>
<p>Usa Google para descubrir: reseñas en inglés, fotos, horarios y guardar una lista antes de volar. Luego pasa los sitios a Naver Map, que lee los datos coreanos y te da los últimos 200 metros, la parte que de verdad importa.</p>

<h2>Configura Naver Map (10 minutos)</h2>
<ol class="steps">
  <li><strong>Instala Naver Map</strong> (네이버 지도). Funciona en inglés, japonés, chino tradicional y simplificado: la única app de mapas coreana con los cuatro.</li>
  <li><strong>Cambia el idioma</strong> en Ajustes → Idioma. Los menús y los nombres de sitios lo siguen.</li>
  <li><strong>Usa la pestaña de transporte</strong> para metro y bus. Muestra llegadas en tiempo real, la ruta más barata y por qué salida ir.</li>
  <li><strong>Guarda tu hotel y el recinto</strong> como favoritos, con la dirección en coreano. Mantén pulsado el mapa para poner un chincheta cuando la búsqueda falle.</li>
  <li><strong>Activa la ruta a pie</strong> para el último tramo; Google te deja en la salida de la estación.</li>
</ol>

<h2>Configura Kakao T para taxis</h2>
<p>Kakao T necesita una cuenta de Kakao, y el registro pide un código por SMS. Una SIM de turista con llamadas y SMS funciona mejor que una eSIM solo de datos. La app está en inglés, japonés y coreano.</p>
<ul>
  <li><strong>Pago:</strong> las Visa, Mastercard, JCB y Amex extranjeras aparecen para taxis. Añade la tarjeta en Mi información → Gestión de pagos; el nombre tiene que coincidir con la cuenta.</li>
  <li><strong>Si el registro falla:</strong> elige “pagar al conductor” y paga con tarjeta o en efectivo en el coche.</li>
  <li><strong>Tarifas:</strong> una llamada normal no tiene comisión de plataforma; Blue/Deluxe suman ₩0–5.000 según la demanda, y cancelar más de un minuto después de que un conductor acepte cuesta ₩2.000.</li>
</ul>

<h2>Las costumbres que te salvan</h2>
<ul>
  <li><strong>Números de salida.</strong> “Salida 2” es más útil que una chincheta. Naver Map lo muestra; las señales de la estación van numeradas.</li>
  <li><strong>Direcciones de calle.</strong> Una dirección coreana se parece a “서울특별시 마포구 양화로 45”. Copia la cadena completa, con ciudad y distrito.</li>
  <li><strong>Nombres de sucursal.</strong> Las cadenas tienen decenas de sucursales con el mismo nombre. Mira el distrito en la ficha antes de caminar.</li>
  <li><strong>Cuestas y pasos subterráneos.</strong> 300 m en línea recta pueden ser 15 minutos de subida. Fíate de la ruta a pie, no de la chincheta.</li>
  <li><strong>Datos.</strong> Descarga un mapa sin conexión o compra una SIM en el aeropuerto; sin datos no hay navegación.</li>
</ul>

<h2>Llegando desde el aeropuerto de Incheon</h2>
<p>Toma el AREX con paradas (₩4.750 hasta Seoul Station desde la T1 y ₩5.350 desde la T2) en vez del expreso de ₩13.000, salvo que tengas prisa. Luego cambia a Naver Map para el metro y el paseo. Google puede mostrar la línea del aeropuerto, pero no te lleva de la salida de la estación a la puerta del hotel.</p>

<p class="note">La aprobación de exportación del mapa se confirmó el 13 de noviembre de 2026; no hay fecha anunciada para la navegación. Revisado el 8 de diciembre de 2026.</p>
""",
    "guides.google-maps-korea.sources": [["Ministerio de Tierra, Infraestructura y Transporte — decisión sobre la exportación de mapas", "https://www.molit.go.kr/"], ["Naver Map", "https://map.naver.com/"], ["Kakao T", "https://www.kakaomobility.com/"], ["VisitKorea — apps de transporte", "https://english.visitkorea.or.kr/"]],
}
)
T.update({
    # ---------------------------------------------------------------- guide: climate card
    "guides.climate-card-vs-tmoney.name": "Climate Card o T-money",
    "guides.climate-card-vs-tmoney.oneline": "Qué pase gana en 2026",
    "guides.climate-card-vs-tmoney.title": "Climate Card o T-money en 2026: guía completa | K-TripKit",
    "guides.climate-card-vs-tmoney.desc": "La Climate Card de Seúl cambió el 1 de octubre de 2026: el pase de 30 días terminó y el pase turístico ahora solo cubre Seúl. Precios, punto de equilibrio y qué tarjeta comprar.",
    "guides.climate-card-vs-tmoney.summary": ["La Climate Card de 30 días terminó el 1 de octubre de 2026; los visitantes usan pases de 1/2/3/5/7 días.", "El pase turístico ahora solo cubre Seúl: ni Gyeonggi, ni Incheon, ni el tren al aeropuerto.", "7 días con 4 o más viajes al día: gana el pase. Dos días ligeros: gana T-money."],
    "guides.climate-card-vs-tmoney.h1": "Climate Card o T-money en 2026",
    "guides.climate-card-vs-tmoney.lede": "La Climate Card de 30 días ya no se vende, el pase turístico se para en el límite de Seúl y el metro cuesta ₩1.550. La tarjeta correcta depende de cuántos viajes hagas de verdad al día.",
    "guides.climate-card-vs-tmoney.body": """
<div class="keybox">
  <p class="keybox-title">La respuesta corta</p>
  <ul>
    <li><strong>1–2 días:</strong> T-money, salvo que hagas 4 o más viajes al día.</li>
    <li><strong>3 días:</strong> el pase de ₩10.000 se paga solo con unos 6–7 viajes en total.</li>
    <li><strong>5–7 días:</strong> normalmente gana el pase; el de 7 días son ₩20.000 por viajes ilimitados.</li>
    <li><strong>Cualquier salida a Gyeonggi, Incheon o el tren al aeropuerto:</strong> lleva T-money también.</li>
  </ul>
</div>

<h2>Qué cambió el 1 de octubre de 2026</h2>
<p>Seúl puso fin a la Climate Card de 30 días, de prepago y pospago, el 30 de septiembre de 2026. Los residentes pasaron a un pase con devolución (기후동행패스) desde el 1 de septiembre. Para los visitantes queda el <strong>pase de corta duración</strong>: 1, 2, 3, 5 y 7 días.</p>
<p>El cambio grande es el mapa. Desde el 1 de octubre de 2026 el pase corto cubre <strong>solo buses con licencia de Seúl y tramos del metro de Seúl</strong>. Puedes ir hasta la T1/T2 del aeropuerto de Incheon y salir allí, pero no entrar allí. La línea Shinbundang, GTX, el metro fuera de Seúl, los buses de área metropolitana y los del aeropuerto quedan fuera. Si pasas el límite, el personal cobra la tarifa completa desde donde subiste.</p>

<h2>Precios</h2>
<table class="tbl">
  <thead><tr><th>Pase</th><th>Precio</th><th>Equilibrio a ₩1.550 por viaje</th></tr></thead>
  <tbody>
    <tr><td>1 día</td><td>₩5.000</td><td>4 viajes</td></tr>
    <tr><td>2 días</td><td>₩8.000</td><td>6 viajes</td></tr>
    <tr><td>3 días</td><td>₩10.000</td><td>7 viajes</td></tr>
    <tr><td>5 días</td><td>₩15.000</td><td>10 viajes</td></tr>
    <tr><td>7 días</td><td>₩20.000</td><td>13 viajes</td></tr>
  </tbody>
</table>
<p>Si no tienes tarjeta, suma <strong>₩3.000</strong> por la física. El pase empieza el día que lo cargas —no se puede cargar por adelantado— y corre hasta el último tren del último día (hacia las 04:00 de la mañana siguiente). Las bicis Ttareungi y el bus del Han no están incluidos.</p>

<h2>El lado de T-money</h2>
<p>El metro de Seúl cuesta <strong>₩1.550</strong> con tarjeta (₩1.650 el billete sencillo, más ₩500 de fianza que recuperas). El bus urbano cuesta <strong>₩1.500</strong>; el bus de barrio, ₩1.200. Los transbordos en 30 minutos son gratis, y metro más bus cuenta como un viaje. Por eso “viajes al día” sale más bajo de lo que la gente espera.</p>
<p>Una tarjeta T-money cuesta ₩2.500–4.000 y se compra en cualquier tienda 24 h. También puedes acercar una tarjeta extranjera sin contacto, pero a veces falla en los lectores coreanos.</p>

<h2>Un ejemplo: 4 días, 4 viajes al día</h2>
<p>Dieciséis viajes pagados a ₩1.550 son ₩24.800. Un pase de 3 días (₩10.000) más un día de T-money (₩6.200) son ₩16.200, pero necesitas la tarjeta física (₩3.000), así que ₩19.200. Un pase de 5 días a ₩15.000 más la tarjeta son ₩18.000. Los dos ganan a T-money; el de 5 días es más simple y algo más barato. La <a href="/es/tools/transit-card/">calculadora</a> lo hace con tus números.</p>

<h2>Cuándo T-money es la respuesta</h2>
<ul>
  <li><strong>Viajes cortos con pocos trayectos.</strong> Tres viajes al día durante dos días son ₩9.300; el pase de 2 días son ₩8.000 más ₩3.000 de tarjeta.</li>
  <li><strong>Vas a salir de Seúl.</strong> El pase se para en el límite; T-money no.</li>
  <li><strong>Quieres el expreso del aeropuerto.</strong> Ninguna de las dos cubre el directo de ₩13.000 ni el de paradas de ₩4.750; pagas el AREX aparte igual.</li>
  <li><strong>Ya tienes una T-money.</strong> Entonces solo comparas el precio del pase con los viajes, sin coste de tarjeta.</li>
</ul>

<h2>Dónde comprar y cargar</h2>
<p>Las Climate Card físicas se venden en las nuevas máquinas de tarjeta dentro de las líneas 1–8 del metro de Seúl, y en tiendas 24 h cerca de la línea 9, Ui-Sinseol y Sillim. Carga en las máquinas de la estación o en la app T-money. Los Android (OS 12+) pueden usar la tarjeta móvil en Mobile T-money o Samsung Wallet; en iPhone hace falta la física.</p>

<p class="note">Tarifas de Seúl y detalles de la Climate Card revisados el 8 de diciembre de 2026. Se habla de una subida de bus y metro para el verano de 2027; nada confirmado.</p>
""",
    "guides.climate-card-vs-tmoney.sources": [["Ayuntamiento de Seúl — Climate Card (pase corto)", "https://news.seoul.go.kr/traffic/archives/510651"], ["Información de precios de Seúl — tarifas de metro y bus", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021"], ["AREX — tarifas", "https://www.airportrailroad.com/train/normal/fare"]],

    # ---------------------------------------------------------------- guide: kpop survival
    "guides.seoul-kpop-concert-survival.name": "Supervivencia en un concierto de K-pop",
    "guides.seoul-kpop-concert-survival.oneline": "La noche del concierto, en orden",
    "guides.seoul-kpop-concert-survival.title": "Guía de supervivencia para un concierto de K-POP en Seúl | K-TripKit",
    "guides.seoul-kpop-concert-survival.desc": "Cómo comprar entradas en webs coreanas, sobrevivir al día del concierto en KSPO DOME o Gocheok y volver a casa después del bis. Horarios, recintos y últimos trenes.",
    "guides.seoul-kpop-concert-survival.summary": ["Compra en la web global; las coreanas suelen pedir un número de teléfono coreano.", "Llega 3 horas antes si quieres merchandising; 90 minutos si pasas de él.", "Mira el último tren antes de comprar la entrada: el fin de semana corta cerca de medianoche."],
    "guides.seoul-kpop-concert-survival.h1": "Guía de supervivencia para un concierto de K-POP en Seúl",
    "guides.seoul-kpop-concert-survival.lede": "La entrada es la parte fácil. El día del concierto es una sucesión de colas y el último tren no espera al bis. Aquí está todo el día, en orden, con los números que lo deciden.",
    "guides.seoul-kpop-concert-survival.body": """
<div class="keybox">
  <p class="keybox-title">La respuesta corta</p>
  <ul>
    <li><strong>Compra en la web global</strong> (NOL World/Interpark Global, Melon Global, Yes24 Global): las coreanas suelen pedir un número de teléfono coreano.</li>
    <li><strong>Llega 3 horas antes de la apertura</strong> si quieres merchandising; 90 minutos si no.</li>
    <li><strong>Mira el último tren antes de comprar la entrada</strong>, sobre todo para los conciertos del sábado.</li>
    <li><strong>Inspire Arena no está en Seúl.</strong> El último autobús al aeropuerto sale a las 23:30, y el último tren a Seúl sale antes de que llegue.</li>
    <li><strong>Jamsil Indoor Stadium está cerrado</strong> desde el 21 de septiembre de 2026; los conciertos se han mudado al Jamsil Students' Gymnasium.</li>
  </ul>
</div>

<h2>T-30 días: comprar la entrada</h2>
<p>Las ventas coreanas van por Interpark/NOL, Melon Ticket, Yes24 y Ticketlink. Cada una tiene una página global en inglés; las preventas de fan club suelen ocurrir en Weverse o en el fan café coreano del artista y te dan un código y una franja horaria.</p>
<ul>
  <li><strong>Crea la cuenta primero.</strong> El nombre tiene que coincidir con tu pasaporte, porque muchos conciertos comprueban la identidad al recoger.</li>
  <li><strong>Prueba tu tarjeta.</strong> Las tarjetas extranjeras se rechazan más de lo que crees. Ten una segunda tarjeta y, si la ofrecen, PayPal.</li>
  <li><strong>Conoce el mapa de asientos.</strong> Pista de pie, pista con silla y grada tienen visiones muy distintas. Elige dos sectores de respaldo.</li>
  <li><strong>Los códigos de preventa caducan.</strong> Si pierdes la ventana, entras en la venta general con todos.</li>
  <li><strong>Guarda la confirmación</strong> en captura y en PDF. La app puede cerrarte la sesión.</li>
</ul>

<h2>T-7 días: las comprobaciones aburridas</h2>
<p>Confirma el recinto, la hora de apertura de puertas (no la del concierto), la política de mochilas y la norma de identidad. Si el concierto acaba tarde, reserva hotel a dos estaciones del recinto. Mira si el promotor pone autobús: en Inspire Arena, ese autobús es la diferencia entre salir a las 23:30 o pagar un taxi de ₩80.000.</p>

<h2>El día del concierto, hora a hora (concierto a las 19:00)</h2>
<ol class="steps">
  <li><strong>14:00 — merchandising.</strong> Las colas del merchandising oficial abren horas antes y se agota. Lleva una tote ligera; registran las mochilas.</li>
  <li><strong>16:00 — comida y taquillas.</strong> Come antes de llegar al recinto, deja las bolsas de compras en una taquilla de estación y compra agua.</li>
  <li><strong>17:30 — puertas.</strong> Pulseras, revisión de mochilas y a buscar tu sector. La cola de pista de pie es aparte.</li>
  <li><strong>18:40 — en tu asiento.</strong> Lightstick encendido, batería cargada, normas de grabación revisadas.</li>
  <li><strong>19:00 — concierto.</strong> Normalmente dos horas más un bis de 20–30 minutos.</li>
  <li><strong>21:30–22:00 — salida.</strong> Vete en la última canción si vas justo de último tren.</li>
</ol>

<h2>Los recintos y cómo volver a casa</h2>
<table class="tbl">
  <thead><tr><th>Recinto</th><th>Estación</th><th>Último tren en fin de semana</th></tr></thead>
  <tbody>
    <tr><td>KSPO DOME</td><td>Olympic Park (línea 5/9), salida 3</td><td>23:49</td></tr>
    <tr><td>Gocheok Sky Dome</td><td>Guil (línea 1), salida 2</td><td>23:10–00:19</td></tr>
    <tr><td>Jamsil Indoor Stadium (cerrado desde el 21/9/2026)</td><td>Jamsil (línea 2/8), salida 7 · conciertos en Jamsil Students' Gymnasium (Sports Complex, 2/9)</td><td>23:50–23:54</td></tr>
    <tr><td>Seoul World Cup Stadium</td><td>World Cup Stadium (línea 6), salida 1</td><td>23:49–23:57</td></tr>
    <tr><td>Inspire Arena</td><td>AREX Cargo Terminal + autobús</td><td>Autobús 23:30 a la T2</td></tr>
  </tbody>
</table>
<p>Entre semana los últimos trenes salen una hora más tarde: Olympic Park a las 00:38, Jamsil a las 00:54. No cuentes con eso para un concierto del sábado.</p>

<h2>Si pierdes el último tren</h2>
<ul>
  <li><strong>Buses nocturnos.</strong> Los buses N de Seúl funcionan toda la noche en los corredores principales; Naver Map los muestra después de medianoche.</li>
  <li><strong>Taxi.</strong> Usa Kakao T y pon el destino en coreano. Cuenta con tarifas por demanda y 20–40 minutos de espera a la salida de un recinto lleno.</li>
  <li><strong>Camina una parada.</strong> En Gocheok, ir andando a Gaebong o Guro suele ser más rápido que la cola de Guil; en Jamsil, camina a Samjeon o Songpa.</li>
  <li><strong>Duerme cerca.</strong> Para Inspire Arena, un hotel del aeropuerto es más barato que un taxi a Seúl de madrugada.</li>
</ul>

<h2>Qué llevar</h2>
<p>Pasaporte (para recoger entradas), confirmación de la reserva, lightstick y pilas de repuesto, una batería portátil, una bolsa pequeña, agua y una tarjeta que funcione. Los trípodes, las cámaras profesionales y las bolsas grandes suelen quedar fuera. Las normas de comida cambian por recinto; Gocheok permite comida y bebida de menos de un litro en el béisbol, pero en conciertos pueden ser más estrictas.</p>

<h2>Dentro del recinto</h2>
<p>Las normas de grabación se fijan por concierto y se aplican. Las zonas de pie son de pie de verdad: lleva zapatos para tres horas. Los cánticos suelen salir de la pista; no hace falta saberlos, pero el estribillo se disfruta más si los sabes. Dentro se vende agua; las colas son más cortas antes de que empiece.</p>

<p>Las fechas de conciertos a la venta, la cola de NOL World y las tiendas efímeras abiertas están en el hub <a href='/es/kpop/'>K-pop en Seúl</a>.</p>

<p class="note">Recintos y últimos trenes revisados el 8 de diciembre de 2026 con datos de horarios públicos y avisos de los recintos. Los conciertos se retrasan y los horarios cambian: mira el panel de la estación esa noche.</p>
""",
    "guides.seoul-kpop-concert-survival.sources": [["Horarios de Seoul Metro", "https://www.seoulmetro.co.kr/"], ["Inspire Arena — información del autobús", "https://www.inspireresorts.com/ko/about-us/getting-here"], ["Organización de Turismo de Corea — viajar por K-pop", "https://english.visitkorea.or.kr/"]],
}
)
T.update({
    # ---------------------------------------------------------------- guide: money
    "guides.money-payments-korea.name": "Dinero, propinas y pagos",
    "guides.money-payments-korea.oneline": "Tarjetas, efectivo, propinas",
    "guides.money-payments-korea.title": "Dinero en Corea: tarjetas, efectivo, propinas y pagos (2026) | K-TripKit",
    "guides.money-payments-korea.desc": "Cómo funciona el dinero en Corea: tarjetas en casi todas partes, sin propinas, efectivo para mercados, comisiones de cajero, límites de Kakao Pay y la diferencia con la devolución de IVA.",
    "guides.money-payments-korea.summary": ["La tarjeta funciona en casi todas partes; lleva ₩50.000–100.000 en efectivo para mercados y restaurantes pequeños.", "No se esperan propinas. Algunos restaurantes suman un 10% de servicio: mira la cuenta.", "Paga siempre en KRW cuando el terminal dé a elegir; rechaza la conversión a tu moneda."],
    "guides.money-payments-korea.h1": "El dinero en Corea: la versión de cinco minutos",
    "guides.money-payments-korea.lede": "Corea es casi un país sin efectivo, pero no del todo. Esto es lo que conviene llevar, qué pasa cuando falla la tarjeta, por qué nadie espera propina y la única elección de moneda que te cuesta un 3–5%.",
    "guides.money-payments-korea.body": """
<div class="keybox">
  <p class="keybox-title">La respuesta corta</p>
  <ul>
    <li><strong>Tarjetas:</strong> las Visa y Mastercard extranjeras funcionan casi en todas partes. Amex es menos fiable.</li>
    <li><strong>Efectivo:</strong> guarda ₩50.000–100.000 para mercados, restaurantes pequeños y algunos taxis.</li>
    <li><strong>Propinas:</strong> no se esperan. Puede que la cuenta ya incluya un 10% de servicio.</li>
    <li><strong>Paga en KRW</strong>: nunca aceptes “pagar en tu moneda” en un terminal.</li>
  </ul>
</div>

<h2>Tarjetas, efectivo y dónde falla cada uno</h2>
<p>Seúl va con tarjeta: tiendas 24 h, cafeterías, máquinas de billetes de metro y casi todos los taxis la aceptan. Las excepciones son justo los sitios donde quieres efectivo: los puestos de Gwangjang, las casas de noodles minúsculas, algunos buses de barrio y algún taxi con el lector roto.</p>
<p>Las tarjetas extranjeras a veces fallan en las webs coreanas, no en las tiendas. Si una web de entradas rechaza tu tarjeta, prueba otra o PayPal; no des por hecho que tu banco la ha bloqueado.</p>

<h2>Propinas y servicio</h2>
<p>En Corea nadie espera propina. Ni restaurantes, ni taxis, ni hoteles. Algunos restaurantes de gama alta suman un <strong>10% de servicio</strong> a la cuenta, y en zonas turísticas hay quien lo incluye sin decirlo: lee el recibo. Redondear la tarifa de un taxi es opcional y poco habitual.</p>

<h2>La trampa de la moneda en el terminal</h2>
<p>Algunos terminales ofrecen cobrarte en tu moneda (“EUR 62,10” en vez de “₩92.000”). Es conversión dinámica y el cambio suele ser un 3–5% peor. Elige <strong>KRW</strong> siempre. En los cajeros pasa lo mismo.</p>

<h2>Sacar efectivo y lo que cuesta</h2>
<p>Los cajeros del aeropuerto de Incheon y de las tiendas 24 h aceptan tarjetas extranjeras; busca la etiqueta “Global” o “Foreign card”. Los bancos coreanos cobran unos ₩3.000–4.000 por retirada más la comisión de tu banco, así que saca importes más grandes menos veces. Las casas de cambio de Myeongdong y del aeropuerto compiten bien en USD, JPY y CNY; en el hotel es cómodo pero normalmente peor.</p>

<h2>Apps de pago</h2>
<p>Kakao Pay y Naver Pay piden cuenta o tarjeta coreana, así que casi ningún viajero puede usarlas. Apple Pay funciona donde el terminal lo admite, pero muchas tiendas pequeñas siguen pasando la tarjeta. Tu tarjeta física es la opción segura.</p>

<h2>Cuánto cuestan las cosas (2026)</h2>
<table class="tbl">
  <thead><tr><th>Artículo</th><th>Precio típico</th></tr></thead>
  <tbody>
    <tr><td>Viaje en metro</td><td>₩1.550</td></tr>
    <tr><td>Bus urbano</td><td>₩1.500</td></tr>
    <tr><td>Café</td><td>₩4.500–6.500</td></tr>
    <tr><td>Comida sencilla</td><td>₩9.000–15.000</td></tr>
    <tr><td>Comida de tienda 24 h</td><td>₩5.000–8.000</td></tr>
    <tr><td>Tarifa mínima de taxi (Seúl)</td><td>₩4.800</td></tr>
    <tr><td>Tren del aeropuerto a Seoul Station</td><td>₩4.750</td></tr>
  </tbody>
</table>

<h2>La devolución no es libre de impuestos</h2>
<p>Las tiendas duty free venden sin impuesto desde el principio. Las de devolución cobran con IVA y te dan un 5–8% en la caja o en el aeropuerto, con un mínimo de ₩15.000 por recibo. Son sistemas distintos: no esperes los dos en la misma compra.</p>

<h2>Tres costumbres que ahorran</h2>
<ul>
  <li><strong>Usa T-money o la Climate Card</strong> en vez del billete sencillo: ₩100 menos por viaje y transbordos gratis.</li>
  <li><strong>Paga una vez por tienda</strong> si buscas devolución: el mínimo de ₩15.000 es por recibo.</li>
  <li><strong>Mira el taxímetro</strong> al arrancar. El suplemento nocturno va más o menos de 22:00 a 04:00.</li>
</ul>

<p class="note">Precios y aceptación de tarjetas revisados el 8 de diciembre de 2026 con operadores y la guía de VisitKorea. Las comisiones bancarias varían: mira las condiciones de tu tarjeta.</p>
""",
    "guides.money-payments-korea.sources": [["VisitKorea — dinero y pagos", "https://english.visitkorea.or.kr/"], ["Servicio de Aduanas de Corea — devolución de IVA", "https://www.customs.go.kr/"], ["Información de precios de Seúl", "https://sftc.seoul.go.kr/seoul/mulga/main/contents.do?menuNo=200021"]],

    # ---------------------------------------------------------------- guide: 1330
    "guides.korea-essentials-1330.name": "1330 y emergencias",
    "guides.korea-essentials-1330.oneline": "1330, 112, 119: los números",
    "guides.korea-essentials-1330.title": "Teléfonos de emergencia en Corea, 1330 y apps básicas (2026) | K-TripKit",
    "guides.korea-essentials-1330.desc": "Emergencias en un viaje a Corea: línea 1330, policía 112, ambulancia 119, inmigración 1345, objetos perdidos, farmacias y las cinco apps que conviene instalar antes de volar.",
    "guides.korea-essentials-1330.summary": ["1330 es la línea turística de Corea, 24 horas: interpretación y ayuda gratis en inglés, japonés y chino.", "112 es policía y 119 bomberos y ambulancia; los dos funcionan desde cualquier teléfono, también con SIM extranjera.", "Instala Naver Map, Kakao T, Papago y KakaoTalk antes de aterrizar: cubren el 90% de los problemas diarios."],
    "guides.korea-essentials-1330.h1": "Cuando algo sale mal en Corea",
    "guides.korea-essentials-1330.lede": "Casi todos los viajes salen bien. Los que no, normalmente necesitan un teléfono y una app. Guarda esto antes de volar.",
    "guides.korea-essentials-1330.body": """
<div class="keybox">
  <p class="keybox-title">La respuesta corta</p>
  <ul>
    <li><strong>1330</strong>: línea turística de Corea, 24 horas, interpretación y ayuda gratis.</li>
    <li><strong>112</strong> policía · <strong>119</strong> bomberos y ambulancia · <strong>1345</strong> inmigración.</li>
    <li><strong>¿Has perdido algo?</strong> Portal de objetos perdidos de la policía, lost112.go.kr, o la oficina de la estación si era en el metro.</li>
    <li><strong>Las farmacias</strong> se anuncian como 약국 y cierran hacia las 19:00; las tiendas 24 h venden lo básico toda la noche.</li>
  </ul>
</div>

<h2>Los números que conviene guardar ya</h2>
<table class="tbl">
  <thead><tr><th>Número</th><th>Qué es</th><th>Idiomas</th></tr></thead>
  <tbody>
    <tr><td>1330</td><td>Línea turística de Corea: interpretación, transporte, reclamaciones</td><td>EN, JA, ZH, RU, VI, TH</td></tr>
    <tr><td>112</td><td>Policía</td><td>Intérprete si lo pides</td></tr>
    <tr><td>119</td><td>Bomberos, ambulancia, rescate</td><td>Intérprete si lo pides</td></tr>
    <tr><td>1345</td><td>Centro de contacto de inmigración</td><td>EN, JA, ZH y más</td></tr>
    <tr><td>1339</td><td>Información médica de urgencia (en coreano)</td><td>Casi todo en coreano</td></tr>
  </tbody>
</table>
<p>Desde un teléfono extranjero, marca <strong>+82-2-1330</strong> para la línea. El 112 y el 119 funcionan directamente; si no hablas coreano, di “English” y espera: hay interpretación.</p>

<h2>1330 es el que todo el mundo olvida</h2>
<p>La línea turística la gestiona la Organización de Turismo de Corea y contesta las 24 horas. Interpretan para el taxista, llaman a un restaurante por ti, explican una ruta de bus y recogen reclamaciones por cobros abusivos. Es gratis desde casi cualquier teléfono y es la forma más rápida de resolver un problema de idioma sin una app de traducción.</p>

<h2>Atención médica</h2>
<p>Para una urgencia seria, llama al 119. Para una consulta sin cita, busca la “clínica internacional” de un hospital universitario: en Seúl hay varios con personal que habla inglés. Las farmacias (약국) resuelven problemas leves; enseña al farmacéutico una nota traducida o una foto del medicamento que necesitas. El seguro de viaje que paga primero y reembolsa después es lo normal: guarda todos los recibos.</p>

<h2>Pasaporte, teléfono o bolsa perdidos</h2>
<ul>
  <li><strong>Pasaporte:</strong> denuncia en la policía y luego ve a tu embajada o consulado por un documento de viaje de emergencia.</li>
  <li><strong>Teléfono:</strong> denuncia a la policía y a tu operador; el seguro suele pedir la denuncia.</li>
  <li><strong>Bolsa en el metro:</strong> habla primero con la oficina de la estación; los objetos se guardan en la oficina de objetos perdidos de la línea.</li>
  <li><strong>Taxi:</strong> guarda el recibo, lleva el número del coche. Pagar con tarjeta hace el viaje rastreable.</li>
</ul>

<h2>Cinco apps que instalar antes de volar</h2>
<ol class="steps">
  <li><strong>Naver Map</strong>: el único mapa con rutas a pie y en inglés, japonés y chino.</li>
  <li><strong>Kakao T</strong>: taxis; el registro pide un código por SMS, así que hazlo antes de necesitarlo.</li>
  <li><strong>Papago</strong>: traducción por cámara de cartas y carteles; mejor que los traductores genéricos con el coreano.</li>
  <li><strong>KakaoTalk</strong>: lo usa todo el mundo, y es también la vía de entrada a Kakao T.</li>
  <li><strong>T-money o Mobile T-money</strong>: consulta el saldo y recarga sin máquina.</li>
</ol>

<h2>Avisos pequeños de seguridad</h2>
<p>Seúl es segura de noche, pero la tarifa del taxi es la discusión más común: exige el taxímetro y usa Kakao T para que la ruta quede registrada. Las alertas de emergencia llegan por SMS en coreano: ignora el texto, pero mira Naver Map por cierres si ves a mucha gente moviéndose. No se esperan propinas y nadie legítimo te pedirá la tarjeta por teléfono.</p>

<p class="note">Números y servicios revisados el 8 de diciembre de 2026 con VisitKorea y las guías del gobierno coreano. Los horarios cambian: llama al 1330 para confirmar.</p>
""",
    "guides.korea-essentials-1330.sources": [["VisitKorea — línea 1330", "https://english.visitkorea.or.kr/"], ["Agencia Nacional de Policía de Corea — lost112", "https://www.lost112.go.kr/"], ["Organización de Turismo de Corea", "https://kto.visitkorea.or.kr/"]],

    # ---------------------------------------------------------------- labels
    "diet_labels.shellfish": "Marisco y crustáceos",
    "diet_labels.peanut": "Cacahuete y frutos secos",
    "diet_labels.pork": "Cerdo",
    "diet_labels.beef": "Ternera",
    "diet_labels.dairy": "Lácteos",
    "diet_labels.egg": "Huevo",
    "diet_labels.gluten": "Gluten (trigo)",
    "diet_labels.vegan": "Vegano",
    "diet_labels.halal": "Halal",
    "diet_labels.nofish": "Pescado y salsa de pescado",
    "diet_labels.spicy": "Comida picante",
    "diet_labels.severe": "Alergia grave",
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
    "venues.kspo.station": "Est. Olympic Park (líneas 5 y 9), salida 3",
    "venues.kspo.area": "Olympic Park, Songpa-gu",
    "venues.kspo.note": "El último tren es el de la línea 5 hacia Wangsimni; el fin de semana sale unos 49 min antes.",
    "venues.kspo.tip": "Taquillas en Olympic Park y Mongchontoseong; tiendas 24 h en todas las salidas.",
    "venues.kspo.taxi": "Ve andando a la estación de Olympic Park o a Bangi-dong; la parada del recinto es un caos tras un concierto lleno.",
    "venues.gocheok.name": "Gocheok Sky Dome",
    "venues.gocheok.station": "Est. Guil (línea 1), salida 2",
    "venues.gocheok.area": "Guro-gu",
    "venues.gocheok.note": "Depende de la dirección; los trenes expresos no paran en Guil.",
    "venues.gocheok.tip": "Taquillas en Guil, Gaebong y Guro; las del propio domo no son fiables.",
    "venues.gocheok.taxi": "Camina 15 min hasta Gaebong en vez de esperar la cola de Guil.",
    "venues.inspire.name": "Inspire Arena",
    "venues.inspire.station": "Est. AREX Cargo Terminal → autobús gratis al recinto (días de concierto)",
    "venues.inspire.area": "Yeongjongdo, Incheon (junto al aeropuerto de Incheon)",
    "venues.inspire.note": "El autobús termina en la T2 a las 23:30; el último AREX a Seúl sale de la T2 a las 23:32: lo pierdes.",
    "venues.inspire.tip": "Taquillas 24 h en la T1/T2 del aeropuerto de Incheon; tiendas 24 h dentro del resort.",
    "venues.inspire.taxi": "₩70.000–90.000 hasta Seúl y 60–80 min; para 3–4 personas vale un call van.",
    "venues.jamsil.name": "Jamsil Indoor Stadium (cerrado)",
    "venues.jamsil.station": "Est. Jamsil (líneas 2 y 8), salida 7 · conciertos en Jamsil Students' Gymnasium",
    "venues.jamsil.area": "Songpa-gu",
    "venues.jamsil.note": "Cerrado al alquiler y al uso desde el 21 de septiembre de 2026 (remodelación). Los conciertos han pasado al Jamsil Students' Gymnasium (5.400 plazas, estación Sports Complex, líneas 2 y 9, 8 min a pie).",
    "venues.jamsil.tip": "Las taquillas de la estación se llenan pronto; el Lotte World Mall tiene taquillas de pago.",
    "venues.jamsil.taxi": "Camina a Samjeon o Songpa; la parada de la salida 7 es el peor sitio.",
    "venues.worldcup.name": "Seoul World Cup Stadium",
    "venues.worldcup.station": "Est. World Cup Stadium (línea 6), salida 1",
    "venues.worldcup.area": "Mapo-gu",
    "venues.worldcup.note": "Solo línea 6: de noche no hay línea alternativa cerca.",
    "venues.worldcup.tip": "Pocas taquillas en el estadio; usa las de Hongdae o Digital Media City.",
    "venues.worldcup.taxi": "₩10.000 a Hongdae en 15 min: muchas veces más rápido que la línea 6 tras el concierto.",
})
T.update({
    # ---------------------------------------------------------------- about / privacy
    "about.title": "Acerca de K-TripKit",
    "about.desc": "Quién hace K-TripKit, cómo se comprueban los números y lo que el sitio no hace.",
    "about.h1": "Acerca de K-TripKit",
    "about.body": """
<p>K-TripKit es un conjunto gratuito de herramientas y guías para quien visita Corea, sobre todo para conciertos de K-pop, donde una venta de entradas, una devolución de IVA y un último tren pueden arruinar el mismo fin de semana.</p>
<h2>Cómo se comprueban los números</h2>
<p>Cada tarifa, tramo de devolución y horario del sitio lleva la fecha de la última revisión y un enlace a la fuente oficial: Ayuntamiento de Seúl, VisitKorea, Servicio de Aduanas de Corea, AREX, los datos públicos de horarios de transporte de Corea y los operadores de cada recinto. Cuando una regla cambia — como la Climate Card el 1 de octubre de 2026 — la página se reescribe en vez de parchearla.</p>
<h2>Lo que este sitio no hace</h2>
<p>No vende entradas, no hace reservas ni tramita devoluciones. No guarda lo que escribes: las calculadoras funcionan en tu navegador. No hay cuenta ni boletín.</p>
<h2>¿Has visto algo desactualizado?</h2>
<p>Las tarifas y los horarios cambian. Si un número de aquí no coincide con el de la estación o el del mostrador, fíate del mostrador. El sitio se revisa antes de cada temporada de viajes.</p>
""",
    "privacy.title": "Privacidad — K-TripKit",
    "privacy.desc": "K-TripKit funciona en tu navegador. Qué se guarda, qué no, y cómo funcionan los enlaces compartidos.",
    "privacy.h1": "Privacidad",
    "privacy.body": """
<p>K-TripKit es un sitio estático. No hay inicio de sesión, ni cuenta, ni base de datos de visitantes en el servidor.</p>
<h2>Lo que se queda en tu dispositivo</h2>
<p>El reloj de entradas, la calculadora de devolución, la de transporte y la tarjeta de dieta funcionan enteros en tu navegador. Los valores que escribes se quedan en la memoria de la página y, al compartir, se codifican en la URL. No se nos envían.</p>
<h2>Analítica y anuncios</h2>
<p>Todas las páginas cargan Google Analytics 4 (G-T8WM301EVT), que pone cookies propias para contar visitas y ver qué páginas y herramientas se usan. Los valores que escribes en una herramienta no se envían. Las páginas también cargan Google AdSense (ca-pub-2105760660800495), que puede poner cookies o identificadores de dispositivo para servir y medir anuncios; Google y sus socios pueden usarlos para personalizar anuncios a partir de tu actividad en otros sitios. Puedes desactivar los anuncios personalizados en <a href="https://adssettings.google.com/" rel="noopener">la configuración de anuncios de Google</a>, y las herramientas siguen funcionando con los scripts bloqueados.</p>
<h2>Registros del servidor</h2>
<p>El proveedor de alojamiento guarda registros web estándar (dirección IP, página pedida, hora) por seguridad y fiabilidad.</p>
<h2>Enlaces compartidos</h2>
<p>Un enlace compartido contiene los valores necesarios para rehacer un cálculo: por ejemplo una fecha, una zona horaria y el importe de un recibo. Cualquiera con el enlace puede verlos. No pongas datos personales en el campo del nombre del concierto.</p>
<h2>Enlaces externos</h2>
<p>Los enlaces a fuentes oficiales abren otros sitios con sus propias políticas de privacidad.</p>
""",

    # ---------------------------------------------------------------- courses
    "courses.title": "Rutas por Corea por duración, región y tema | K-TripKit",
    "courses.desc": "Encuentra el itinerario que te encaja: de medio día a 4 días o más, Seúl, Busan, Jeju o Gyeongju, K-pop, comida, palacios o compras. Cada ruta lista estaciones, tiempos y trucos para el mapa.",
    "courses.h1": "Encuentra una ruta que encaje con tu viaje",
    "courses.lede": "Filtra por el tiempo que tienes, dónde estás y a qué has venido. Cada ruta es una secuencia real de estaciones, con tiempos a pie y el nombre en coreano para pegar en Naver Map.",
    "courses.filters.duration": "Duración",
    "courses.filters.region": "Región",
    "courses.filters.theme": "Tema",
    "courses.filters.search": "Buscar",
    "courses.filters.search_ph": "palacio, café, concierto, mercado…",
    "courses.filters.reset": "Borrar filtros",
    "courses.filters.all": "Todo",
    "courses.duration.half": "Medio día",
    "courses.duration.1d": "1 día",
    "courses.duration.2-3d": "2–3 días",
    "courses.duration.4d": "4 días o más",
    "courses.region.seoul": "Seúl",
    "courses.region.busan": "Busan",
    "courses.region.jeju": "Jeju",
    "courses.region.gyeongju": "Gyeongju",
    "courses.theme.kpop": "K-POP",
    "courses.theme.food": "Comida y cafés",
    "courses.theme.palace": "Palacios y tradición",
    "courses.theme.shopping": "Compras y K-beauty",
    "courses.results": "{n} rutas",
    "courses.no_results": "Ninguna ruta coincide con esos filtros. Prueba a quitar uno.",
    "courses.stops": "{n} paradas",
    "courses.total": "≈ {h} horas",
    "courses.view": "Ver ruta",
    "courses.hide": "Ocultar ruta",
    "courses.station": "Estación",
    "courses.line": "Línea {n}",
    "courses.min": "min",
    "courses.map_tip": "Pega el nombre en coreano en Naver Map: los nombres en inglés suelen acabar en otra sucursal.",
    "courses.search_tip": "Truco: el buscador también encuentra nombres de estación.",
    "courses.saved": "Tus filtros van en la URL: compártela para enviar esta lista exacta.",
    "courses.items.seoul-kpop-day.title": "Un día de K-POP en Seúl: de HYBE a Hongdae y Jamsil",
    "courses.items.seoul-kpop-day.summary": "Sede de la agencia, COEX, calles de música en vivo, merchandising y un recinto para cerrar: un día por la geografía K-pop de Seúl.",
    "courses.items.seoul-palace-half.title": "Medio día de palacios: de Gyeongbokgung a Cheonggyecheon",
    "courses.items.seoul-palace-half.summary": "Cuatro horas, un barrio de hanok y un paseo junto al arroyo: la ruta clásica de la primera mañana, sin volver atrás.",
    "courses.items.seoul-food-day.title": "Un día de comida en Seúl: mercados, callejones y Seongsu",
    "courses.items.seoul-food-day.summary": "Gwangjang para desayunar, Ikseon-dong para comer, los cafés de Seongsu y Noryangjin para cenar.",
    "courses.items.seoul-beauty-day.title": "Un día de belleza en Seúl: de Myeongdong a Seongsu",
    "courses.items.seoul-beauty-day.summary": "Compra de cosmética, diseño en el DDP, tiendas de concepto y un centro comercial para terminar, con parada de devolución incluida.",
    "courses.items.seoul-night-half.title": "Seúl de noche: Hongdae, Mangwon y el Han",
    "courses.items.seoul-night-half.summary": "Comida de calle, un mercado de barrio y un parque junto al río: cuatro horas sin multitudes de palacio.",
    "courses.items.busan-food-2d.title": "Busan en dos días: pueblos, mercados y playas",
    "courses.items.busan-food-2d.summary": "Gamcheon, Jagalchi, Gwangalli y Haeundae, con la cápsula del cielo como final.",
    "courses.items.jeju-3d.title": "Jeju en tres días: playas, picos y marisco",
    "courses.items.jeju-3d.summary": "Hamdeok, Seongsan, el mercado de Seogwipo y un campo de té: una vuelta a la isla en coche o en bus.",
    "courses.items.gyeongju-palace-day.title": "Gyeongju en un día: templos, tumbas y Hwangnidan",
    "courses.items.gyeongju-palace-day.summary": "KTX desde Seúl, Bulguksa por la mañana y las tumbas de la antigua capital al atardecer.",
    "courses.items.seoul-4day-first.title": "Seúl en cuatro días: la ruta de la primera vez",
    "courses.items.seoul-4day-first.summary": "Palacios, K-pop, compras y el río: una ciudad, cuatro días, sin transbordos inútiles.",

    # ---------------------------------------------------------------- k-pop hub
    "kpop.title": "K-pop en Seúl: escenarios, ventas de entradas y tarjeta D-day",
    "kpop.desc": "Conciertos de K-pop a la venta en Seúl, cómo funciona la cola de NOL World, las tiendas efímeras de esta semana y una tarjeta gratis que pasa la hora coreana a la tuya.",
    "kpop.kicker": "K-POP · Seúl",
    "kpop.h1": "K-pop en Seúl, con la hora correcta",
    "kpop.lede": "Los escenarios a la venta, la cola explicada paso a paso, las tiendas efímeras que siguen abiertas esta semana y una tarjeta D-day para publicar en cuanto las entradas sean tuyas.",
    "kpop.summary": ["Cada escenario sale del calendario del propio recinto, revisado el 14 dic 2026.", "Las entradas para fans de fuera de Corea se venden en world.nol.com: tarjeta extranjera, nombre del pasaporte y un número de cola.", "Jamsil Indoor Gymnasium no acoge eventos desde el 21 de septiembre de 2026; el gimnasio de estudiantes de al lado sigue funcionando."],
    "kpop.card_h": "Crea tu tarjeta D-day",
    "kpop.card_sub": "Dos horas coreanas dentro, una tarjeta fuera: tu hora de inicio, la cuenta atrás y un texto para X o Instagram.",
    "kpop.ui.group": "Grupo o artista",
    "kpop.ui.group_ph": "DAY6",
    "kpop.ui.show": "Nombre del concierto (opcional)",
    "kpop.ui.show_ph": "The Present",
    "kpop.ui.venue": "Recinto (opcional)",
    "kpop.ui.venue_ph": "KSPO DOME",
    "kpop.ui.show_date": "Fecha del concierto (KST)",
    "kpop.ui.show_time": "Inicio (KST)",
    "kpop.ui.ticket_date": "Apertura de entradas (KST)",
    "kpop.ui.ticket_time": "Abre (KST)",
    "kpop.ui.tz": "Tu zona horaria",
    "kpop.ui.detect": "Usar mi zona horaria",
    "kpop.ui.sample": "Probar un ejemplo",
    "kpop.ui.dday": "D-day",
    "kpop.ui.until_show": "Para el concierto",
    "kpop.ui.until_ticket": "Para las entradas",
    "kpop.ui.your_time": "Tu hora",
    "kpop.ui.kst_time": "Corea (KST)",
    "kpop.ui.copy": "Copiar texto",
    "kpop.ui.share": "Compartir",
    "kpop.ui.download": "Guardar imagen",
    "kpop.ui.link": "Copiar enlace",
    "kpop.ui.ics": "Añadir al calendario",
    "kpop.ui.opened": "Las entradas ya están a la venta",
    "kpop.ui.not_set": "Elige una fecha para empezar",
    "kpop.ui.caption": "Texto",
    "kpop.ui.note": "Funciona en tu navegador. No se sube ni se guarda nada.",
    "kpop.ui.share_copied": "Enlace copiado",
    "kpop.ui.copied": "Copiado",
    "kpop.ui.days": "días",
    "kpop.ui.hours": "h",
    "kpop.ui.minutes": "min",
    "kpop.ui.seconds": "s",
    "kpop.ui.tba": "Por confirmar",
    "kpop.stages_h": "Escenarios a la venta ahora",
    "kpop.stages_sub": "Seúl e Incheon. Las horas son de Corea; un guion significa que el recinto aún no había publicado la hora de inicio cuando miramos.",
    "kpop.stage_cols": ["Fecha", "Concierto", "Recinto", "Inicio (KST)", "Fuente"],
    "kpop.alert_title": "Cambio de recinto",
    "kpop.jamsil_alert": "Jamsil Indoor Gymnasium no acepta reservas desde el 21 de septiembre de 2026 (remodelación). Los conciertos se han mudado al Jamsil Students' Gymnasium, 5.400 plazas, o a otras salas: mira el aviso del propio concierto antes de reservar hotel cerca.",
    "kpop.venue_notes.kspo": "KSPO DOME: estación Olympic Park (líneas 5 y 9), salida 3, 10 min a pie. Último tren de la línea 5 a las 00:38 entre semana y a las 23:49 el fin de semana.",
    "kpop.venue_notes.gocheok": "Gocheok Sky Dome: estación Guil (línea 1), salida 2, 3 min a pie. Los expresos no paran en Guil; toma el tren con paradas.",
    "kpop.venue_notes.inspire": "Inspire Arena: AREX hasta Cargo Terminal y luego el autobús gratuito del día del concierto hasta la T2; el último AREX a Seúl sale de la T2 a las 23:32.",
    "kpop.venue_notes.jamsil-students": "Jamsil Students' Gymnasium: estación Sports Complex (líneas 2 y 9), unos 8 min a pie.",
    "kpop.ticket_h": "Cómo funciona una venta de entradas coreana",
    "kpop.ticket_sub": "Los pasos que deciden si te llevas una localidad. Léelos una vez antes de la venta, no durante.",
    "kpop.tickets": [["El fan club va primero", "Los grupos abren la preventa de fan club un día o dos antes, en Weverse o en su propia app. El aviso da una hora KST, normalmente las 20:00."], ["La página global es NOL World", "world.nol.com (el antiguo Interpark Global) funciona en inglés, japonés y chino. Las tarjetas emitidas en Corea no valen; sí las Visa, Mastercard, AMEX, JCB y UnionPay emitidas fuera. Comisión de 8.000 wones por entrada."], ["Verificación de pasaporte, un día antes", "Los conciertos marcados como Verified Member Only piden foto del pasaporte y escaneo facial, una vez por cuenta. La revisión puede tardar 24 horas, así que no empieces a las 19:55."], ["Un número de cola por cuenta", "Recargar la cola o abrir un segundo dispositivo te manda al final. El mapa de butacas se guarda 10 minutos y el pago 7."], ["El nombre tiene que cuadrar", "Comprador y asistente son la misma persona; en la puerta revisan entrada y pasaporte. QR en el móvil o taquilla desde una hora antes."], ["Ponla en tu reloj", "20:00 KST son las 03:00 en Los Ángeles, las 20:00 en Madrid, las 13:00 en Ciudad de México y las 20:00 en Tokio, que va en el mismo reloj. Pon la hora de la venta en la tarjeta de arriba."]],
    "kpop.ticket_note": "Las reglas cambian por concierto. El aviso de la página del concierto siempre manda sobre esta lista.",
    "kpop.popup_h": "Tiendas efímeras de esta semana",
    "kpop.popup_sub": "Casi todas las tiendas pop-up de K-pop son solo con reserva, y la reserva vive en otra app. Lleva el pasaporte para la devolución de IVA.",
    "kpop.popup_cols": ["Pop-up", "Dónde", "Fechas", "Entrada"],
    "kpop.entry.weverse": "Reserva en Weverse, QR en la puerta",
    "kpop.entry.booking_only": "Solo con reserva previa, piden identificación",
    "kpop.entry.both": "Reserva o cola en el sitio",
    "kpop.entry.app": "Reserva en la app o QR en el sitio",
    "kpop.entry.listing": "Ver la ficha",
    "kpop.note.booking_60": "20 min de retraso = no-show, 1 hora dentro",
    "kpop.note.closed_jan1": "Cerrado el 1 de enero (fiesta de la tienda)",
    "kpop.note.detail_tba": "Detalles de reserva sin publicar",
    "kpop.note.closed_dec18": "No abre el 18 dic",
    "kpop.note.dept": "Lun–jue 10:30–20:00, vie–dom 10:30–20:30",
    "kpop.popup_note": "Las tiendas cambian cada semana. Las tres de arriba son las que pudimos verificar el 23 dic y siguen abiertas esta semana; los calendarios de abajo traen el resto.",
    "kpop.calendars_h": "Mira la lista de hoy",
    "kpop.guides_h": "Herramientas que van con un concierto",
    "kpop.guides_sub": "El reloj, las salidas del recinto y la guía detrás de esta página.",
    "kpop.posts_h": "Lecturas recientes de K-POP",
    "kpop.faq": [["¿Hace falta un teléfono coreano para comprar?", "En NOL World no: basta un correo, Google, Apple o LINE. Las webs coreanas como Melon Ticket e YES24 sí piden identificación o número coreano a menudo, así que lee el aviso antes de la venta."], ["¿Hay devolución de IVA en el merchandising?", "Sí. Un recibo de ₩15.000 o más y el pasaporte en el mostrador. El puesto de la tienda emite el resguardo; la máquina del aeropuerto lo paga."], ["¿Cómo llego al KSPO DOME?", "Estación Olympic Park, líneas 5 o 9, salida 3 y unos 10 minutos a pie. El último tren de la línea 5 sale a las 00:38 entre semana y a las 23:49 el fin de semana."], ["¿A qué hora debería llegar?", "Las puertas suelen abrir dos horas antes. Las colas de merchandising y de eventos de fans empiezan antes, y las entradas de prueba de sonido se compran aparte."], ["¿La tarjeta D-day es gratis de verdad?", "Sí. Sin cuenta y sin correo. Se dibuja en tu navegador y la imagen se guarda directo en el teléfono."]],
    "kpop.checked": "Revisado el 14 de diciembre de 2026 · últimos trenes: los valores que imprime la herramienta de recintos.",
    "kpop.checked_short": "Revisado el 14 dic 2026",
    "kpop.sources_h": "Fuentes",
    "kpop.home_kpop_title": "K-POP en Seúl",
    "kpop.home_kpop_line": "Escenarios a la venta, la cola de entradas, las tiendas de esta semana y una tarjeta D-day.",
    "kpop.hub_card_title": "Centro K-POP",
    "kpop.hub_card_line": "Conciertos, ventas de entradas y tiendas en un solo sitio.",
    "kpop.hub_cta": "Abrir el centro K-POP",
    "kpop.weekdays": ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"],

    # --- trust pages (Terms / Contact / Editorial / expanded About) ---
    'common.terms': 'Términos de uso',
    'common.contact': 'Contacto',
    'common.editorial': 'Política editorial y de datos',
    'about.body': '\n<p>K-TripKit es un conjunto gratuito de herramientas y guías para quienes visitan Corea, sobre todo para los conciertos de K-pop, donde la venta de entradas, la devolución de impuestos y el último tren pueden arruinar el mismo fin de semana. Lo gestiona <b>ClayWorks</b>, un equipo independiente en Seúl que crea herramientas pequeñas y enfocadas de viaje y finanzas bajo la marca K-TripKit.</p>\n<h2>Para quién es</h2>\n<p>Para viajeros que organizan su propio viaje: quienes van a conciertos, visitantes de estancia corta y quienes llegan por primera vez y necesitan una respuesta directa sobre una tarifa, un tramo de devolución o el último tren, en inglés, español, indonesio, japonés, chino tradicional, chino simplificado o coreano. Sin cuenta, sin boletín y sin instalar ninguna app.</p>\n<h2>Qué ofrece el sitio</h2>\n<p>Diez herramientas que funcionan en el navegador (calculadora de devolución de tax free, reloj de venta de entradas, tarjetas de transporte y taxi, números de emergencia, números en coreano y más) y guías con datos. Todas las calculadoras funcionan en tu navegador: lo que escribes no se nos envía.</p>\n<h2>Cómo se comprueban los números</h2>\n<p>Cada tarifa, tramo de devolución y horario lleva la fecha en que se comprobó y un enlace a la fuente oficial: Gobierno Metropolitano de Seúl, VisitKorea, Korea Customs Service, Servicio Nacional de Impuestos, AREX, los datos de horarios de transporte público de Corea y los operadores de cada recinto. Si el mostrador del sitio difiere de la tabla oficial, la página indica el importe del mostrador y la fecha en que se vio. Cuando cambia una norma —como la Climate Card el 1 de octubre de 2026— la página se reescribe en vez de parchearse. Consulta las reglas completas en la página de <a href="/{{LANG}}/editorial/">Política editorial y de datos</a>.</p>\n<h2>Cómo se financia el sitio</h2>\n<p>K-TripKit es gratuito. Se mantiene con anuncios de Google AdSense y con enlaces de afiliados a socios de reserva como Klook y Airalo. Los enlaces de afiliado están etiquetados, llevan <code>rel="sponsored"</code> y nunca cambian el orden ni los números del resultado de una herramienta. Los detalles están en la <a href="/{{LANG}}/editorial/">Política editorial y de datos</a>.</p>\n<h2>Lo que este sitio no hace</h2>\n<p>No vende entradas, no acepta reservas y no tramita devoluciones. Tampoco guarda lo que escribes: las calculadoras funcionan en tu navegador. No hay cuenta ni boletín de noticias.</p>\n<h2>¿Viste algo desactualizado?</h2>\n<p>Las tarifas y los horarios cambian. Si un número de aquí no coincide con lo que ves en la estación o en el mostrador, haz caso al mostrador. Avísanos en la página de <a href="/{{LANG}}/contact/">Contacto</a> o en el <a href="/{{LANG}}/feedback/">formulario de sugerencias</a> y comprobaremos la fuente para corregir la página.</p>\n',
    'terms.title': 'Términos de uso — K-TripKit',
    'terms.desc': 'Las reglas para usar K-TripKit: solo información, sin reservas, enlaces de afiliado y cómo se gestionan los cambios.',
    'terms.h1': 'Términos de uso',
    'terms.body': '\n<p class="tiny muted">Última actualización: 23 de diciembre de 2026</p>\n<p>Estos términos se aplican cuando usas K-TripKit (ktripkit.com), operado por ClayWorks, Seúl, República de Corea. Al usar el sitio los aceptas. Si no estás de acuerdo, no uses el sitio.</p>\n<h2>Qué es K-TripKit</h2>\n<p>K-TripKit es un servicio de información gratuito e independiente: calculadoras en el navegador, tarjetas de referencia y guías para quien viaja por Corea. No es un servicio oficial del gobierno ni de los operadores, y no es una taquilla, agencia de viajes, aseguradora ni asesor financiero.</p>\n<h2>Solo información: comprueba la fuente el mismo día</h2>\n<p>Las tarifas, los tramos de devolución, los horarios, las horas de apertura y las fechas de eventos cambian. Comprobamos cada página con fuentes oficiales e indicamos la fecha de comprobación, pero no podemos garantizar que una cifra siga vigente cuando la leas. Si el cartel de la estación, la máquina o el mostrador dicen otra cosa, vale la cifra del operador. Nada de este sitio es asesoramiento legal, fiscal ni financiero.</p>\n<h2>Sin reservas ni cuentas</h2>\n<p>No vendemos entradas, no aceptamos reservas, no procesamos pagos ni gestionamos devoluciones de impuestos. Cualquier enlace de compra que salga de K-TripKit —por ejemplo a un socio de reservas o a un operador oficial— se rige por los términos de ese proveedor.</p>\n<h2>Publicidad y enlaces de afiliado</h2>\n<p>El sitio es gratuito y se financia con anuncios de Google AdSense y con enlaces de afiliado a socios como Klook y Airalo. Los enlaces de afiliado están etiquetados y marcados con <code>rel="sponsored"</code>. Si compras a través de uno, podemos recibir una comisión sin coste adicional para ti. Los socios nunca pagan para cambiar una tarifa, un orden ni un resultado de cálculo. Los detalles están en la <a href="/{{LANG}}/editorial/">Política editorial y de datos</a>.</p>\n<h2>Uso aceptable</h2>\n<p>Puedes usar las herramientas y compartir enlaces de tus propios resultados con fines personales y no comerciales. No extraigas el sitio de forma que lo sobrecargue, no copies las guías completas ni lo uses de forma contraria a la ley. Los textos, herramientas, ilustraciones y diseño son nuestros o se usan con permiso.</p>\n<h2>Enlaces y servicios de terceros</h2>\n<p>Los enlaces a otros sitios se ofrecen por comodidad. No respondemos por su contenido, disponibilidad ni prácticas de privacidad.</p>\n<h2>Limitación de responsabilidad</h2>\n<p>El sitio se ofrece tal cual. Hasta donde lo permita la ley, ClayWorks no responde por pérdidas derivadas del uso del sitio ni de confiar en una cifra antes de confirmarla con el operador. Nada en estos términos limita derechos que no puedan limitarse según la ley coreana.</p>\n<h2>Cambios y ley aplicable</h2>\n<p>Podemos actualizar estos términos cuando cambien el sitio o la ley; la fecha de arriba indica la versión vigente. Se rigen por las leyes de la República de Corea, con los tribunales de Seúl como foro acordado. ¿Preguntas? Visita <a href="/{{LANG}}/contact/">Contacto</a> o escribe a <a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a>.</p>\n',
    'contact.title': 'Contacto — K-TripKit',
    'contact.desc': 'Contacta con el equipo de K-TripKit: correcciones, tarifas desactualizadas, sugerencias, prensa y colaboraciones. Email: hsangwoo84@gmail.com.',
    'contact.h1': 'Contacto',
    'contact.body': '\n<p>K-TripKit lo gestiona un pequeño equipo independiente de ClayWorks en Seúl. Leemos todos los mensajes y respondemos primero a las correcciones.</p>\n<h2>La forma más rápida de contactarnos</h2>\n<ul>\n<li><b>Email:</b> <a href="mailto:hsangwoo84@gmail.com">hsangwoo84@gmail.com</a></li>\n<li><b>Formulario de sugerencias:</b> <a href="/{{LANG}}/feedback/">/{{LANG}}/feedback/</a> — para avisar de una tarifa errónea, una herramienta rota o un concierto que falta.</li>\n</ul>\n<p>Normalmente respondemos en 2 días hábiles (hora estándar de Corea, UTC+9).</p>\n<h2>Cómo avisar de un error</h2>\n<p>Si una tarifa, un tramo de devolución, un horario o un precio de la página no coincide con lo que viste, envíanos la dirección de la página, la cifra que aparece, lo que viste en su lugar y —si lo tienes— una foto del cartel o del recibo. Comprobamos la fuente oficial, corregimos la página y anotamos la fecha de revisión.</p>\n<h2>Otras consultas</h2>\n<p>Prensa, colaboraciones, correcciones de traducción y preguntas sobre publicidad son bienvenidas en la misma dirección. No aceptamos colocaciones pagadas en resultados de herramientas ni en rankings; consulta la <a href="/{{LANG}}/editorial/">Política editorial y de datos</a>.</p>\n<h2>Quién responde</h2>\n<p>ClayWorks · K-TripKit · Seúl, República de Corea. Para solicitudes de privacidad, consulta la <a href="/{{LANG}}/privacy/">Política de privacidad</a>.</p>\n',
    'editorial.title': 'Política editorial y de datos — K-TripKit',
    'editorial.desc': 'De dónde salen las tarifas, las tablas de devolución y los horarios de K-TripKit, cada cuánto se comprueban y cómo se manejan los anuncios y los enlaces de afiliado.',
    'editorial.h1': 'Política editorial y de datos',
    'editorial.body': '\n<p class="tiny muted">Última actualización: 23 de diciembre de 2026</p>\n<p>Esta página explica quién escribe K-TripKit, de dónde salen los números, cada cuánto se comprueban y cómo se financia el sitio.</p>\n<h2>Quién es responsable</h2>\n<p>K-TripKit lo publica ClayWorks, un equipo independiente en Seúl. Cada página se prepara y revisa internamente; nada se publica sin comprobarlo con los valores de origen que usan las herramientas.</p>\n<h2>Primero las fuentes oficiales</h2>\n<p>Las tarifas, los tramos de devolución, los horarios, las horas de apertura y los números de emergencia se toman de fuentes primarias: Gobierno Metropolitano de Seúl, VisitKorea (Organización de Turismo de Corea), Korea Customs Service y el Servicio Nacional de Impuestos, AREX, los datos de horarios de transporte público de Corea, los operadores de los recintos y las páginas oficiales de venta de cada evento. Cada herramienta y guía enumera sus fuentes con enlaces y la fecha de comprobación.</p>\n<p>Cuando el mostrador o la máquina del sitio difieren de una tabla publicada —por ejemplo el precio de una taquilla o el taxímetro— la página da la cifra del mostrador y la fecha en que se vio, y anota al lado la cifra oficial.</p>\n<h2>Cada cuánto se comprueban los datos</h2>\n<p>Cada página muestra su propia fecha de comprobación. Las páginas que más cambian (tarifas, abonos de transporte, calendarios de conciertos y entradas, números de emergencia) se revisan antes de cada temporada de viajes y siempre que un operador anuncia un cambio. Cuando cambia una norma, la página se reescribe, no se parchea línea a línea, y se actualiza la fecha. Las correcciones que llegan por la página de <a href="/{{LANG}}/contact/">Contacto</a> se comprueban con la fuente antes de cambiar nada.</p>\n<h2>Idiomas</h2>\n<p>Las herramientas y guías se publican en inglés, español, indonesio, japonés, chino tradicional, chino simplificado y coreano. Las traducciones siguen el original inglés y usan los mismos números; cuando un nombre local o una nota importa para el viajero, la versión en ese idioma puede añadir una línea de explicación.</p>\n<h2>Publicidad y enlaces de afiliado</h2>\n<p>K-TripKit es gratuito y se financia con anuncios de Google AdSense y con enlaces de afiliado a socios de reserva como Klook y Airalo. Los enlaces de afiliado están etiquetados, llevan <code>rel="sponsored"</code> y solo aparecen donde el visitante está a punto de reservar un servicio relacionado. Nunca afectan al orden de una comparación, a un importe calculado ni a la elección de fuentes. No aceptamos dinero por colocar un artículo, un resultado de herramienta o un ranking.</p>\n<h2>Correcciones</h2>\n<p>Si un número de aquí no coincide con lo que ves en la estación o en el mostrador, haz caso al mostrador y avísanos mediante la página de <a href="/{{LANG}}/contact/">Contacto</a>. Consulta también <a href="/{{LANG}}/about/">Acerca de</a> y los <a href="/{{LANG}}/terms/">Términos de uso</a>.</p>\n',
})
# END
