/* K-TripKit service worker — offline shell for the tools. */
const V = 'ktk-ad4200ebe3';
const CORE = ["/", "/en/", "/es/", "/id/", "/ja/", "/zh-tw/", "/zh-cn/", "/ko/", "/assets/css/style.css", "/assets/js/app.js", "/assets/js/ticketing-clock.js", "/assets/js/concert-venues.js", "/assets/js/diet-card.js", "/assets/js/tax-refund.js", "/assets/js/transit-card.js", "/assets/js/taxi-card.js", "/assets/js/live-korea.js", "/assets/js/emergency.js", "/assets/js/korean-numbers.js", "/assets/img/icon-192.png", "/assets/img/icon.svg", "/en/manifest.webmanifest"];
const LANGS = ["en", "es", "id", "ja", "zh-tw", "zh-cn", "ko"];
self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(V).then((c) => c.addAll(CORE)).catch(() => null).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== V).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
/* Offline navigation lands on the same language the visitor was reading. */
function fallbackFor(pathname) {
  const seg = (pathname || '/').split('/')[1];
  const lang = LANGS.indexOf(seg) !== -1 ? seg : 'en';
  return caches.match('/' + lang + '/').then((r) => r || caches.match('/en/'));
}
self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const u = new URL(req.url);
  if (u.origin !== location.origin) return;
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then((r) => {
      const copy = r.clone();
      caches.open(V).then((c) => c.put(req, copy));
      return r;
    }).catch(() => caches.match(req).then((r) => r || fallbackFor(u.pathname))));
    return;
  }
  e.respondWith(caches.match(req).then((hit) => hit || fetch(req).then((r) => {
    if (r.ok && (u.pathname.startsWith('/assets/'))) {
      const copy = r.clone();
      caches.open(V).then((c) => c.put(req, copy));
    }
    return r;
  })));
});
