/* Course finder: filter by length, region, theme and free text. */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  function $(id) { return document.getElementById(id); }

  var root = $('course-list');
  if (!root) return;
  var cards = Array.prototype.slice.call(root.querySelectorAll('[data-course]'));
  var countEl = $('course-count');
  var emptyEl = $('course-empty');
  var searchEl = $('course-search');
  if (!countEl) return;  // home-page teaser: the finder lives on /courses/ only
  var state = { days: '', region: '', theme: '' };
  var params = new URLSearchParams(location.search);
  state.days = params.get('d') || '';
  state.region = params.get('r') || '';
  state.theme = params.get('t') || '';
  if (searchEl && params.get('q')) searchEl.value = params.get('q');

  function apply() {
    var q = (searchEl && searchEl.value || '').trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (card) {
      var ok = true;
      if (state.days && card.getAttribute('data-days') !== state.days) ok = false;
      if (state.region && card.getAttribute('data-region') !== state.region) ok = false;
      if (state.theme && card.getAttribute('data-theme') !== state.theme) ok = false;
      var hay = card.getAttribute('data-search') || '';
      if (q && hay.indexOf(q) === -1) ok = false;
      card.hidden = !ok;
      if (ok) shown++;
    });
    if (countEl) countEl.textContent = (ui.results || '{n} courses').replace('{n}', shown);
    if (emptyEl) emptyEl.hidden = shown !== 0;
    document.querySelectorAll('[data-filter]').forEach(function (btn) {
      var group = btn.getAttribute('data-filter');
      var val = btn.getAttribute('data-value');
      var on = (state[group] || '') === val || (val === '' && !state[group]);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    if (K.setQuery) K.setQuery({ d: state.days, r: state.region, t: state.theme, q: q || '' });
  }

  document.addEventListener('click', function (ev) {
    var btn = ev.target.closest('[data-filter]');
    if (!btn) return;
    var group = btn.getAttribute('data-filter');
    state[group] = btn.getAttribute('data-value');
    apply();
  });
  if (searchEl) {
    var t;
    searchEl.addEventListener('input', function () {
      clearTimeout(t);
      t = setTimeout(apply, 120);
    });
  }
  var reset = $('course-reset');
  if (reset) reset.addEventListener('click', function () {
    state = { days: '', region: '', theme: '' };
    if (searchEl) searchEl.value = '';
    apply();
  });

  apply();

  /* deep link: ?c=<id> opens that route */
  var openId = params.get('c');
  if (openId) {
    var card = document.querySelector('[data-course="' + openId + '"]');
    if (card) {
      var det = card.querySelector('details');
      if (det) det.open = true;
      card.scrollIntoView({ block: 'center' });
    }
  }
  document.addEventListener('click', function (ev) {
    var sum = ev.target.closest('details > summary');
    if (!sum) return;
    var card = sum.closest('[data-course]');
    if (card) {
      var p = new URLSearchParams(location.search);
      if (sum.parentElement.open) {
        p.set('c', card.getAttribute('data-course'));
        history.replaceState(null, '', location.pathname + '?' + p.toString());
      }
    }
  });

  /* Keep ?c=<id> in step with the expanded route (the click above runs before
   * <details> flips its open state, so the toggle event is the reliable one). */
  Array.prototype.forEach.call(root.querySelectorAll('[data-course] details'), function (det) {
    det.addEventListener('toggle', function () {
      var card = det.closest('[data-course]');
      if (!card) return;
      var id = card.getAttribute('data-course');
      var p = new URLSearchParams(location.search);
      if (det.open) p.set('c', id);
      else if (p.get('c') === id) p.delete('c');
      var q = p.toString();
      history.replaceState(null, '', location.pathname + (q ? '?' + q : '') + location.hash);
    });
  });
})();
