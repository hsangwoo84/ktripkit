/* K-TripKit — GA4 event layer (safe no-op when gtag is blocked or absent).
 *
 * Events: lang, tool_view, tool_open, course_filter, shortcut_save_click,
 * feedback_submit, share_click, outbound_click.
 * Custom dimensions (register in GA4 Admin > Custom definitions):
 *   tool_name, from_lang, to_lang, filter_type, filter_value, feedback_type,
 *   placement (head | banner | menu), method (prompt | sheet)
 */
(function () {
  'use strict';
  var body = document.body;
  var lang = body.getAttribute('data-lang') || 'en';
  var page = body.getAttribute('data-page') || '';
  var articleTitle = body.getAttribute('data-article-title') || '';
  var articleCategory = body.getAttribute('data-article-category') || '';
  var articleSlug = body.getAttribute('data-article-slug') || '';
  var path = location.pathname;
  var LANGS = { en: 1, es: 1, id: 1, ja: 1, 'zh-tw': 1, 'zh-cn': 1, ko: 1 };

  function track(name, params) {
    if (typeof window.gtag !== 'function') return;
    var p = params || {};
    /* On a blog post every event carries the article's identity so GA4 can
     * group by article_title / article_category (event-scope dimensions). */
    if (articleTitle) { p.article_title = articleTitle; p.article_category = articleCategory; }
    try { window.gtag('event', name, p); } catch (e) {}
  }

  window.KTK = window.KTK || {};
  window.KTK.track = track;

  /* 1. Language switch — fired on the outgoing page with a beacon so the
   *    navigation does not drop it. */
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest ? ev.target.closest('.lang-list a') : null;
    if (!a) return;
    var m = (a.getAttribute('href') || '').match(/^\/(en|ja|zh-tw|zh-cn|ko)\//);
    if (!m || m[1] === lang) return;
    track('lang', {
      from_lang: lang, to_lang: m[1], method: 'switcher', transport_type: 'beacon'
    });
  });

  /* 1b. Arriving in a language straight after reading another one (no JS on
   *     the outgoing page, e.g. a back/forward navigation). */
  try {
    if (document.referrer) {
      var r = new URL(document.referrer);
      if (r.hostname === location.hostname) {
        var rm = r.pathname.match(/^\/(en|ja|zh-tw|zh-cn|ko)\//);
        if (rm && rm[1] !== lang) track('lang_landing', { from_lang: rm[1], to_lang: lang });
      }
    }
  } catch (e) {}

  /* 1c. Blog post view — article_title / article_category dimensions. */
  if (articleSlug) track('blog_view', { article_slug: articleSlug });

  /* 2. Tool pages — which tool, in which language. */
  var tm = path.match(/^\/(en|ja|zh-tw|zh-cn|ko)\/tools\/([a-z0-9-]+)\//);
  if (tm && tm[2] !== '') track('tool_view', { tool_name: tm[2], tool_lang: tm[1] });

  /* 3. Tool links — from tiles, cards, footer or a guide. */
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest ? ev.target.closest('a[href]') : null;
    if (!a) return;
    var m = (a.getAttribute('href') || '').match(/\/tools\/([a-z0-9-]+)\//);
    if (!m) return;
    track('tool_open', { tool_name: m[1], source: page, transport_type: 'beacon' });
  });

  /* 4. Course finder — filters and free-text search. */
  document.addEventListener('click', function (ev) {
    var btn = ev.target.closest ? ev.target.closest('[data-filter]') : null;
    if (!btn) return;
    var group = btn.getAttribute('data-filter');
    var value = btn.getAttribute('data-value') || 'all';
    setTimeout(function () {
      var shown = document.querySelectorAll('#course-list [data-course]:not([hidden])').length;
      track('course_filter', { filter_type: group, filter_value: value, results: shown });
    }, 0);
  });
  var searchEl = document.getElementById('course-search');
  if (searchEl) {
    var t;
    searchEl.addEventListener('input', function () {
      clearTimeout(t);
      t = setTimeout(function () {
        var shown = document.querySelectorAll('#course-list [data-course]:not([hidden])').length;
        track('course_filter', {
          filter_type: 'search', filter_value: (searchEl.value || '').slice(0, 40), results: shown
        });
      }, 800);
    });
  }

  /* 5. Add-to-home-screen (shortcut) buttons. app.js dispatches ktk:shortcut
   *    with where the tap was and whether it reached the browser's one-tap
   *    prompt or the device guide. */
  document.addEventListener('ktk:shortcut', function (ev) {
    var d = ev.detail || {};
    track('shortcut_save_click', { placement: d.placement || 'banner', method: d.mode || 'sheet' });
  });

  /* 6. Feedback form — feedback.js dispatches ktk:feedback after a saved POST. */
  document.addEventListener('ktk:feedback', function (ev) {
    var d = ev.detail || {};
    track('feedback_submit', { feedback_type: d.type || 'other', feedback_result: d.result || 'stored' });
  });

  /* 7. Share / copy a result. */
  document.addEventListener('ktk:share', function (ev) {
    var d = ev.detail || {};
    track('share_click', { tool_name: d.tool || path.split('/').filter(Boolean).pop() || 'home', method: d.method || 'link' });
  });

  /* 8. Outbound links (official sources, maps). */
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest ? ev.target.closest('a[href^="http"]') : null;
    if (!a) return;
    var host;
    try { host = new URL(a.href).hostname; } catch (e) { return; }
    if (host === location.hostname || /(^|\.)ktripkit\.com$/.test(host)) return;
    track('outbound_click', { link_domain: host, source: page, transport_type: 'beacon' });
  });
})();
