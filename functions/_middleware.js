/**
 * K-TripKit — language routing at the edge.
 *
 * 1. www.ktripkit.com → 301 to the apex domain, same path.
 * 2. A language-neutral path (/blog/, /tools/tax-refund/ …) → 301 to the same
 *    page under /en/. Every real page exists only under a language prefix, so
 *    these bare paths are what shared links, truncated URLs and copied links
 *    land on; without this they answered 404. English is the canonical
 *    fallback (hreflang x-default), and the visitor can switch language there.
 * 3. "/" is never redirected. It is served as the static 200 language hub
 *    (public/index.html: seven language cards, canonical https://ktripkit.com/,
 *    hreflang en…ko + x-default). It is served with 200 OK, never redirected,
 *    so crawlers and sitemap checks see the same page a visitor does.
 *    Direct visits to /en/, /ja/, /ko/ ... are never redirected either.
 */
// Sections that exist only as /{lang}/{section}/… — never at the site root.
const SECTION = new Set(['blog', 'tools', 'courses', 'guides', 'about', 'privacy', 'feedback',
                         'editorial', 'contact', 'terms']);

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

  // Everything else — including "/" — is served as-is. "/" is the static
  // language hub (200 OK), not a redirect.
  return next();
}
