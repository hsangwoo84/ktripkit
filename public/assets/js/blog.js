/* K-TripKit blog — hub filter, deep links and CTA measurement.
 *
 * The hub is static HTML: with JS off every card is still listed and every
 * link works. JS only adds the topic filter (?cat=…) and reports clicks to
 * GA4 through window.KTK.track (ga.js), which attaches article_title and
 * article_category to every event on a post.
 */
(function () {
  'use strict';

  function track(name, params) {
    if (window.KTK && window.KTK.track) window.KTK.track(name, params || {});
  }

  /* ---------- hub: category chips ---------- */
  var list = document.getElementById('blogList');
  var chips = Array.prototype.slice.call(document.querySelectorAll('[data-blog-filter]'));
  var empty = document.getElementById('blogEmpty');

  function apply(cat, report) {
    if (!list) return 0;
    var cards = list.querySelectorAll('[data-cat]');
    var shown = 0;
    for (var i = 0; i < cards.length; i++) {
      var hit = cat === 'all' || cards[i].getAttribute('data-cat') === cat;
      cards[i].hidden = !hit;
      if (hit) shown++;
    }
    var featured = document.querySelector('.blog-featured');
    if (featured) featured.hidden = cat !== 'all';
    if (empty) empty.hidden = shown !== 0;
    chips.forEach(function (c) {
      var on = c.getAttribute('data-blog-filter') === cat;
      c.classList.toggle('is-on', on);
      c.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    if (report) track('blog_filter', { filter_type: 'category', filter_value: cat, results: shown });
    return shown;
  }

  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      var cat = chip.getAttribute('data-blog-filter') || 'all';
      apply(cat, true);
      try {
        var url = new URL(location.href);
        if (cat === 'all') url.searchParams.delete('cat'); else url.searchParams.set('cat', cat);
        url.hash = '';
        history.replaceState(null, '', url.pathname + (url.search || ''));
      } catch (e) {}
    });
  });

  if (chips.length) {
    var want = '';
    try { want = new URL(location.href).searchParams.get('cat') || ''; } catch (e) {}
    var known = chips.some(function (c) { return c.getAttribute('data-blog-filter') === want; });
    if (want && known) apply(want, false);
  }

  /* ---------- article: CTA clicks ---------- */
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest ? ev.target.closest('[data-blog-cta]') : null;
    if (!a) return;
    track('blog_cta_click', {
      from_post: a.getAttribute('data-post') || '',
      cta_position: a.getAttribute('data-cta-position') || 'landing',
      to_page: a.getAttribute('data-cta-to') || ''
    });
  });

  /* ---------- article: did anyone open the FAQ ---------- */
  var faq = document.getElementById('faq');
  if (faq) {
    var opened = false;
    faq.addEventListener('toggle', function (ev) {
      if (opened || !ev.target.open) return;
      opened = true;
      track('blog_faq_open', { keep: 1 });
    }, true);
  }
})();
