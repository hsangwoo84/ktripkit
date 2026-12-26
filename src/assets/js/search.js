/* K-TripKit — on-site search (/{lang}/search/).
 *
 * Pagefind's JS and WASM bundle is imported lazily: nothing under /pagefind/
 * is requested until the visitor focuses or types in the box (or opens a
 * shared /search/?q=… link). Pagefind reads <html lang> itself, so this page
 * searches only the index of its own language. */
(function () {
  'use strict';
  var i18nEl = document.getElementById('search-i18n');
  var UI = {};
  try { UI = (JSON.parse(i18nEl ? i18nEl.textContent : '{}').ui) || {}; } catch (e) { UI = {}; }
  var form = document.getElementById('search-form');
  var input = document.getElementById('site-search');
  var statusEl = document.getElementById('search-status');
  var resultsEl = document.getElementById('search-results');
  if (!form || !input || !statusEl || !resultsEl) return;

  var MAX = 20;
  var pf = null;
  var loadPromise = null;
  var seq = 0;
  var timer = 0;

  function t(key, vars) {
    var s = UI[key] || '';
    if (vars) {
      Object.keys(vars).forEach(function (k) { s = s.replace('{' + k + '}', vars[k]); });
    }
    return s;
  }

  function load() {
    if (loadPromise) return loadPromise;
    loadPromise = import('/pagefind/pagefind.js').then(function (mod) {
      pf = mod;
      return Promise.resolve(pf.options({ excerptLength: 28, excerptEllipsis: '…' }))
        .then(function () { return pf.init(); })
        .then(function () { return pf; });
    }).catch(function (err) {
      loadPromise = null;
      pf = null;
      throw err;
    });
    return loadPromise;
  }

  function setStatus(text) { statusEl.textContent = text; }

  function typeLabel(url) {
    var m = /^\/[^\/]+\/(.*)$/.exec(url || '');
    var p = m ? m[1] : (url || '');
    var types = UI.types || {};
    if (p.indexOf('tools/') === 0) return types.tool || '';
    if (p.indexOf('guides/') === 0) return types.guide || '';
    if (p.indexOf('courses/') === 0) return types.course || '';
    if (p.indexOf('kpop/') === 0 || p === 'kpop/') return types.kpop || '';
    if (p.indexOf('blog/') === 0) return types.blog || '';
    return types.page || '';
  }

  function hitNode(d) {
    var li = document.createElement('li');
    var a = document.createElement('a');
    a.className = 'search-hit';
    a.href = d.url;

    var top = document.createElement('span');
    top.className = 'search-hit-top';
    var type = document.createElement('span');
    type.className = 'search-hit-type';
    type.textContent = typeLabel(d.url);
    top.appendChild(type);

    var title = document.createElement('b');
    title.className = 'search-hit-title';
    title.textContent = (d.meta && d.meta.title) || d.url;

    var excerpt = document.createElement('span');
    excerpt.className = 'search-hit-excerpt';
    /* Pagefind escapes the text and wraps matches in <mark>; safe as HTML. */
    excerpt.innerHTML = d.excerpt || '';

    var path = document.createElement('span');
    path.className = 'search-hit-url';
    path.textContent = d.url;

    a.appendChild(top);
    a.appendChild(title);
    a.appendChild(excerpt);
    a.appendChild(path);
    li.appendChild(a);
    return li;
  }

  function syncUrl(q) {
    try {
      var u = new URL(location.href);
      if (q) u.searchParams.set('q', q); else u.searchParams.delete('q');
      history.replaceState(null, '', u.pathname + (u.search || ''));
    } catch (e) {}
  }

  function render(q, search) {
    resultsEl.textContent = '';
    var total = search.results.length;
    if (!total) {
      setStatus(t('none', { q: q }));
      return;
    }
    setStatus(t('count', { n: total, q: q }));
    var top = search.results.slice(0, MAX);
    Promise.all(top.map(function (r) { return r.data(); })).then(function (items) {
      resultsEl.textContent = '';
      var list = document.createElement('ol');
      list.className = 'search-list';
      items.forEach(function (d) { list.appendChild(hitNode(d)); });
      resultsEl.appendChild(list);
      if (total > MAX) {
        var note = document.createElement('p');
        note.className = 'search-more tiny muted';
        note.textContent = t('top', { shown: MAX, total: total });
        resultsEl.appendChild(note);
      }
    }).catch(function () {
      resultsEl.textContent = '';
      setStatus(t('error'));
    });
  }

  function run(q, updateUrl) {
    q = (q || '').trim();
    if (!q) {
      seq++;
      resultsEl.textContent = '';
      setStatus(t('hint'));
      if (updateUrl !== false) syncUrl('');
      return;
    }
    var mine = ++seq;
    if (updateUrl !== false) syncUrl(q);
    setStatus(t('loading'));
    load().then(function (mod) { return mod.search(q); }).then(function (search) {
      if (mine !== seq) return;
      render(q, search);
    }).catch(function () {
      if (mine !== seq) return;
      resultsEl.textContent = '';
      setStatus(t('error'));
    });
  }

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    clearTimeout(timer);
    run(input.value, true);
  });

  input.addEventListener('focus', function () {
    load().catch(function () {});
  });

  input.addEventListener('input', function () {
    var q = input.value.trim();
    clearTimeout(timer);
    if (!q) {
      seq++;
      resultsEl.textContent = '';
      setStatus(t('hint'));
      syncUrl('');
      return;
    }
    /* First keystroke starts the Pagefind download while the visitor types. */
    load().then(function (mod) {
      try { mod.preload(q); } catch (e) {}
    }).catch(function () {});
    timer = setTimeout(function () { run(q, true); }, 240);
  });

  /* The native clear (×) button of type=search fires a 'search' event. */
  input.addEventListener('search', function () {
    if (!input.value.trim()) {
      clearTimeout(timer);
      seq++;
      resultsEl.textContent = '';
      setStatus(t('hint'));
      syncUrl('');
    }
  });

  document.addEventListener('click', function (ev) {
    var chip = ev.target.closest ? ev.target.closest('[data-q]') : null;
    if (!chip) return;
    clearTimeout(timer);
    input.value = chip.getAttribute('data-q') || '';
    input.focus();
    run(input.value, true);
  });

  document.addEventListener('keydown', function (ev) {
    if (ev.key !== '/' || ev.ctrlKey || ev.metaKey || ev.altKey) return;
    var el = document.activeElement;
    var tag = el && el.tagName ? el.tagName : '';
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (el && el.isContentEditable)) return;
    ev.preventDefault();
    input.focus();
    input.select();
  });

  /* Shared links: /en/search/?q=tax+refund runs straight away. */
  try {
    var q0 = new URL(location.href).searchParams.get('q');
    if (q0) {
      input.value = q0;
      run(q0, false);
    }
  } catch (e) {}
})();
