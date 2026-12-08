/**
 * K-TripKit — root language routing.
 *
 * Only "/" is touched. Direct visits to /en/, /ja/, /ko/ ... are never redirected.
 * A manual language choice is stored in the `ktk_lang` cookie by the switcher.
 * Search and social crawlers always get the language chooser page.
 */
const LANGS = new Set(['en', 'ja', 'zh-tw', 'zh-cn', 'ko']);
const BY_COUNTRY = {
  JP: 'ja',
  TW: 'zh-tw',
  HK: 'zh-tw',
  MO: 'zh-tw',
  CN: 'zh-cn',
  KR: 'ko',
};
const BOT = /bot|crawler|spider|crawling|bingpreview|google-inspectiontool|facebookexternalhit|slurp|yeti|daum|kakaotalk-scrap|twitterbot|linkedinbot|embedly|pinterest|applebot|petalbot|bytespider/i;

export async function onRequest(context) {
  const { request, next } = context;
  const url = new URL(request.url);

  // Canonical host: www.ktripkit.com answers with a 301 to the apex domain.
  if (url.hostname.startsWith('www.')) {
    const dest = new URL(url.toString());
    dest.hostname = url.hostname.slice(4);
    return Response.redirect(dest.toString(), 301);
  }

  if (url.pathname !== '/') return next();
  if (request.method !== 'GET' && request.method !== 'HEAD') return next();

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
