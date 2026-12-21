/**
 * K-TripKit — language routing at the edge.
 *
 * 1. www.ktripkit.com → 301 to the apex domain, same path.
 * 2. A language-neutral path (/blog/, /tools/tax-refund/ …) → 301 to the same
 *    page under /en/. Every real page exists only under a language prefix, so
 *    these bare paths are what shared links, truncated URLs and copied links
 *    land on; without this they answered 404. English is the canonical
 *    fallback (hreflang x-default), and the visitor can switch language there.
 * 3. "/" alone is language-picked (cookie → country → English) with a 302.
 *    Direct visits to /en/, /ja/, /ko/ ... are never redirected.
 *    A manual language choice is stored in the `ktk_lang` cookie by the switcher.
 *    Search and social crawlers always get the language chooser page.
 */
const LANGS = new Set(['en', 'es', 'id', 'ja', 'zh-tw', 'zh-cn', 'ko']);
const BY_COUNTRY = {
  JP: 'ja',
  TW: 'zh-tw',
  HK: 'zh-tw',
  MO: 'zh-tw',
  CN: 'zh-cn',
  KR: 'ko',
  // Spanish-speaking markets, then Indonesia and the K-pop audience around it.
  ES: 'es', MX: 'es', CO: 'es', AR: 'es', CL: 'es', PE: 'es', EC: 'es',
  VE: 'es', UY: 'es', PY: 'es', BO: 'es', CR: 'es', GT: 'es', PA: 'es',
  DO: 'es', PR: 'es', SV: 'es', HN: 'es', NI: 'es', CU: 'es',
  ID: 'id',
};
const BOT = /bot|crawler|spider|crawling|bingpreview|google-inspectiontool|facebookexternalhit|slurp|yeti|daum|kakaotalk-scrap|twitterbot|linkedinbot|embedly|pinterest|applebot|petalbot|bytespider/i;

// Sections that exist only as /{lang}/{section}/… — never at the site root.
const SECTION = new Set(['blog', 'tools', 'courses', 'guides', 'about', 'privacy', 'feedback']);

export async function onRequest(context) {
  const { request, next } = context;
  const url = new URL(request.url);

  // Canonical host: www.ktripkit.com answers with a 301 to the apex domain.
  if (url.hostname.startsWith('www.')) {
    const dest = new URL(url.toString());
    dest.hostname = url.hostname.slice(4);
    return Response.redirect(dest.toString(), 301);
  }

  const method = request.method;
  const readable = method === 'GET' || method === 'HEAD';

  // /404 and /404.html are the error page itself: answer them with a 404
  // status, never as a normal 200 page that a crawler could index.
  if (readable && (url.pathname === '/404' || url.pathname === '/404.html')) {
    const res = await next();
    return new Response(res.body, { status: 404, statusText: 'Not Found', headers: res.headers });
  }

  // Bare section paths: /blog/ → /en/blog/ (301, query string kept).
  if (readable) {
    const first = url.pathname.split('/')[1] || '';
    if (SECTION.has(first)) {
      let path = `/en${url.pathname}`;
      const last = path.split('/').pop();
      if (!path.endsWith('/') && !last.includes('.')) path += '/';
      const dest = new URL(url.toString());
      dest.pathname = path;
      return Response.redirect(dest.toString(), 301);
    }
  }

  if (url.pathname !== '/' || !readable) return next();

  const ua = request.headers.get('user-agent') || '';
  if (BOT.test(ua)) return next();

  let lang = '';
  const cookie = (request.headers.get('cookie') || '').match(/(?:^|;\s*)ktk_lang=([^;]+)/);
  if (cookie && LANGS.has(cookie[1])) lang = cookie[1];

  if (!lang) {
    const country = (request.cf && request.cf.country) || '';
    lang = BY_COUNTRY[country] || 'en';
  }

  const dest = new URL(url.toString());
  dest.pathname = `/${lang}/`;
  return Response.redirect(dest.toString(), 302);
}
