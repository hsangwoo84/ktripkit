/* Taxi card: full-screen Korean address card + meter fare estimate. */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  var $ = function (id) { return document.getElementById(id); };

  var dataEl = $('taxi-data');
  if (!dataEl) return;
  var D = {};
  try { D = JSON.parse(dataEl.textContent); } catch (e) { return; }
  var byId = {};
  (D.places || []).forEach(function (p) { byId[p.id] = p; });

  var fromEl = $('tx-from'), toEl = $('tx-to'), timeEl = $('tx-time'), customEl = $('tx-custom');
  var rangeEl = $('tx-range'), detailEl = $('tx-detail');
  var overlay = $('tx-overlay'), koEl = $('tx-ko'), addrEl = $('tx-addr'), phraseEl = $('tx-phrase');
  var naverEl = $('tx-naver'), kakaoEl = $('tx-kakao');
  if (!fromEl || !toEl || !overlay) return;

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function num(n, d) {
    return new Intl.NumberFormat(K.locale || 'en-US', { maximumFractionDigits: d == null ? 1 : d }).format(n);
  }
  function won(n) {
    return K.fmtWon ? K.fmtWon(n) : '₩' + Math.round(n).toLocaleString('en-US');
  }
  function minutes(hhmm) {
    var p = String(hhmm || '00:00').split(':').map(Number);
    return (p[0] || 0) * 60 + (p[1] || 0);
  }
  function nowHHMM() {
    var d = new Date();
    return ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2);
  }

  /* straight-line km between two places */
  function kmBetween(a, b) {
    var R = 6371, toRad = Math.PI / 180;
    var dLat = (b.lat - a.lat) * toRad, dLon = (b.lon - a.lon) * toRad;
    var s = Math.sin(dLat / 2) * Math.sin(dLat / 2) +
      Math.cos(a.lat * toRad) * Math.cos(b.lat * toRad) * Math.sin(dLon / 2) * Math.sin(dLon / 2);
    return 2 * R * Math.asin(Math.min(1, Math.sqrt(s)));
  }

  /* night window in force at a given pick-up time; windows may cross midnight.
     A 5-value window carries the city's own night meter (w[3] base, w[4] per
     step) — Seoul switches rates instead of multiplying the day fare. */
  function nightWindow(cityId, hhmm) {
    var c = D.cities[cityId] || D.cities.seoul;
    var t = minutes(hhmm), best = null;
    (c.night || []).forEach(function (w) {
      var s = minutes(w[0]), e = minutes(w[1]), pct = w[2];
      var inside = s < e ? (t >= s && t < e) : (t >= s || t < e);
      if (inside && (!best || pct > best[2])) best = w;
    });
    return best;
  }

  function nightRate(cityId, hhmm) {
    var w = nightWindow(cityId, hhmm);
    return w ? w[2] : 0;
  }

  /* meter estimate for a city, road distance in km and a pick-up time */
  function fare(cityId, km, hhmm) {
    var c = D.cities[cityId] || D.cities.seoul;
    var extra = Math.max(0, km - c.base_km);
    var steps = Math.round(extra * 1000 / c.per_m);
    var w = nightWindow(cityId, hhmm);
    var rate = w ? w[2] : 0;
    var own = !!(w && w.length >= 5);
    var base = own ? w[3] : c.base;
    var per = own ? w[4] : c.per_won;
    var extraWon = steps * per;
    var low = base + extraWon;
    var high = base + Math.round(extraWon * 1.15);
    var mult = own ? 1 : (1 + rate);
    var round10 = function (v) { return Math.round(v * mult / 10) * 10; };
    return {
      low: round10(low), high: round10(high), rate: rate,
      km: Math.round(km * 10) / 10, steps: steps, city: cityId
    };
  }

  function destText() {
    var custom = (customEl.value || '').trim();
    if (custom) return { ko: custom, addr: '', custom: true };
    var t = byId[toEl.value];
    return t ? { ko: t.ko, addr: t.addr, custom: false, place: t } : { ko: '', addr: '', custom: false };
  }

  function updateLinks(dest) {
    if (!dest.ko) return;
    var q = encodeURIComponent(dest.ko);
    if (naverEl) naverEl.href = 'https://map.naver.com/p/search/' + q;
    if (kakaoEl) kakaoEl.href = 'https://map.kakao.com/link/search/' + q;
  }

  function render() {
    var dest = destText();
    var time = timeEl.value || nowHHMM();
    updateLinks(dest);

    if (dest.custom) {
      rangeEl.textContent = '–';
      detailEl.innerHTML = '<span>' + esc(ui.custom_no_fare || '') + '</span>';
      return;
    }
    var f = byId[fromEl.value], t = byId[toEl.value];
    if (!f || !t || f.id === t.id) {
      rangeEl.textContent = '–';
      detailEl.innerHTML = '<span>' + esc(ui.same || '') + '</span>';
      return;
    }
    var km = kmBetween(f, t) * 1.3;   /* road factor for city driving */
    var r = fare(f.area, km, time);
    rangeEl.textContent = won(r.low) + ' – ' + won(r.high);
    var nightTxt = r.rate ? (ui.night_line || 'Night {pct}').replace('{pct}', Math.round(r.rate * 100) + '%')
      : (ui.night_off || 'Day rate');
    detailEl.innerHTML =
      '<span>' + esc(ui.distance || 'Distance') + ' ' + num(r.km, 1) + ' km</span>' +
      '<span>' + esc((ui.city_tariff || '{city}').replace('{city}', (D.names && D.names[f.area]) || f.area)) + '</span>' +
      '<span>' + esc(nightTxt) + '</span>';
    if (K.setQuery) K.setQuery({ f: f.id, t: t.id, at: timeEl.value || '', q: '' });
  }

  function openCard(mode) {
    var dest = destText();
    if (!dest.ko) return;
    koEl.textContent = dest.ko;
    addrEl.textContent = dest.addr;
    phraseEl.textContent = mode === 'stop' ? (ui.card_stop_ko || '여기서 세워 주세요') : (ui.card_take_ko || '기사님, 여기로 가주세요');
    phraseEl.lang = 'ko';
    var kicker = overlay.querySelector('.card-kicker');
    if (kicker) kicker.hidden = (K.lang === 'ko');
    overlay.hidden = false;
    document.body.classList.add('is-card');
    var close = $('tx-close');
    if (close) close.focus();
    if (K.track) K.track('taxi_card_open', { tool_name: 'taxi-card', phrase: mode, place: dest.place ? dest.place.id : 'custom' });
    updateLinks(dest);
  }
  function closeCard() {
    if (overlay.hidden) return;
    overlay.hidden = true;
    document.body.classList.remove('is-card');
  }

  [fromEl, toEl, timeEl].forEach(function (el) {
    el.addEventListener('change', render);
    el.addEventListener('input', render);
  });
  if (customEl) customEl.addEventListener('input', render);
  var takeBtn = $('tx-show-take'), stopBtn = $('tx-show-stop');
  if (takeBtn) takeBtn.addEventListener('click', function () { openCard('take'); });
  if (stopBtn) stopBtn.addEventListener('click', function () { openCard('stop'); });
  var closeBtn = $('tx-close');
  if (closeBtn) closeBtn.addEventListener('click', closeCard);
  var copyBtn = $('tx-copy');
  if (copyBtn) copyBtn.addEventListener('click', function () {
    var dest = destText();
    var text = dest.ko + (dest.addr ? ' ' + dest.addr : '');
    var done = function () { if (K.toast) K.toast(ui.copied || 'Copied'); };
    if (K.copy) K.copy(text).then(done); else done();
    if (K.track) K.track('share_click', { tool_name: 'taxi-card', method: 'copy_address' });
  });
  overlay.addEventListener('click', function (ev) {
    if (ev.target === overlay) closeCard();
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape' && !overlay.hidden) closeCard();
  });

  var p = new URLSearchParams(location.search);
  if (p.get('f') && byId[p.get('f')]) fromEl.value = p.get('f');
  if (p.get('t') && byId[p.get('t')]) toEl.value = p.get('t');
  if (p.get('at')) timeEl.value = p.get('at');
  if (p.get('q') && customEl) customEl.value = p.get('q');
  render();

  window.KTK = window.KTK || {};
  window.KTK.taxi = { fare: fare, kmBetween: kmBetween, nightRate: nightRate };
})();
