/* Climate Card vs T-money for a 1–7 day Seoul trip (2026). */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  function $(id) { return document.getElementById(id); }

  var daysEl = $('ts-days'), ridesEl = $('ts-rides'), airEl = $('ts-airport'), haveEl = $('ts-have');
  if (!daysEl || !ridesEl) return;
  var verdictEl = $('ts-verdict'), breakEl = $('ts-breakeven');

  var PASS = { 1: 5000, 2: 8000, 3: 10000, 5: 15000, 7: 20000 };
  var CARD = 3000;      // physical card, Climate or T-money
  var FARE = 1550;      // Seoul subway by card, 2026
  var AREX = 4750;      // Incheon T1 -> Seoul Station, all-stop

  function bestPass(days, rides) {
    var best = null;
    [1, 2, 3, 5, 7].forEach(function (p) {
      var extra = Math.max(0, days - p);
      var cost = PASS[p] + extra * rides * FARE;
      if (!best || cost < best.cost) best = { days: p, extra: extra, cost: cost };
    });
    return best;
  }

  function compute(days, rides, airport, have) {
    var b = bestPass(days, rides);
    var card = have ? 0 : CARD;
    var air = airport ? AREX * 2 : 0;
    var climate = b.cost + card + air;
    var tmoney = days * rides * FARE + card + air;
    return { climate: climate, tmoney: tmoney, best: b, card: card, air: air, days: days, rides: rides };
  }

  function fmt(n) { return K.fmtWon ? K.fmtWon(n) : '₩' + n; }
  function row(label, value) { return '<dt>' + label + '</dt><dd>' + value + '</dd>'; }

  function render() {
    var days = Math.max(1, Math.min(7, parseInt(daysEl.value, 10) || 1));
    var rides = Math.max(1, Math.min(12, parseInt(ridesEl.value, 10) || 1));
    var airport = !!(airEl && airEl.checked);
    var have = !!(haveEl && haveEl.checked);
    var r = compute(days, rides, airport, have);
    var diff = r.tmoney - r.climate;

    $('cmp-climate-total').textContent = fmt(r.climate);
    $('cmp-tmoney-total').textContent = fmt(r.tmoney);
    $('cmp-climate-pass').textContent = r.best.days + ' ' + (ui.days_unit || 'days') + (r.best.extra ? ' + T-money' : '');
    $('cmp-climate-detail').innerHTML =
      row(ui.pass || 'Pass', fmt(PASS[r.best.days])) +
      (r.best.extra ? row('T-money ' + r.best.extra + ' ' + (ui.days_unit || 'days'), fmt(r.best.extra * rides * FARE)) : '') +
      row(ui.card || 'Card', fmt(r.card)) +
      (airport ? row(ui.airport_cost || 'Airport', fmt(r.air)) : '') +
      row(ui.per_day || 'per day', fmt(Math.round(r.climate / days)));
    $('cmp-tmoney-detail').innerHTML =
      row((ui.rides || 'Rides') + ' ' + days + '×' + rides, fmt(days * rides * FARE)) +
      row(ui.card || 'Card', fmt(r.card)) +
      (airport ? row(ui.airport_cost || 'Airport', fmt(r.air)) : '') +
      row(ui.per_day || 'per day', fmt(Math.round(r.tmoney / days)));

    $('cmp-climate').classList.toggle('is-win', diff > 0);
    $('cmp-tmoney').classList.toggle('is-win', diff <= 0);

    var msg;
    if (Math.abs(diff) < 1000) {
      msg = ui.verdict_close || 'It is close.';
    } else if (diff > 0) {
      msg = (ui.verdict_climate || 'Buy the {n}-day pass.').replace('{n}', r.best.days) +
        ' — ' + (ui.save || 'Save ₩{n}').replace('{n}', Math.abs(diff).toLocaleString(K.locale || 'en-US'));
    } else {
      msg = (ui.verdict_tmoney || 'Use T-money.').replace('{r}', rides) +
        ' — ' + (ui.save || 'Save ₩{n}').replace('{n}', Math.abs(diff).toLocaleString(K.locale || 'en-US'));
    }
    verdictEl.textContent = msg;

    var need = Math.ceil((PASS[r.best.days] + r.card) / FARE);
    breakEl.textContent = (ui.breakeven_body || 'The pass pays for itself at {n} rides — about {d} per day over your {days} days.')
      .replace('{n}', need).replace('{d}', (need / days).toFixed(1)).replace('{days}', days);

    if (K.setQuery) K.setQuery({ d: days, r: rides, a: airport ? '1' : '', c: have ? '1' : '' });

    window.KTK = window.KTK || {};
    window.KTK.transit = compute;
    window.KTK.transitModel = { PASS: PASS, CARD: CARD, FARE: FARE, AREX: AREX };
  }

  [daysEl, ridesEl, airEl, haveEl].forEach(function (el) {
    if (!el) return;
    el.addEventListener('change', render);
    el.addEventListener('input', render);
  });
  var share = $('ts-share');
  if (share) share.addEventListener('click', function () {
    K.copy(location.href).then(function () { K.toast((K.t && K.t.share_copied) || 'Link copied'); });
  });

  var p = new URLSearchParams(location.search);
  if (p.get('d')) daysEl.value = p.get('d');
  if (p.get('r')) ridesEl.value = p.get('r');
  if (p.get('a') === '1' && airEl) airEl.checked = true;
  if (p.get('c') === '1' && haveEl) haveEl.checked = true;
  render();
})();
