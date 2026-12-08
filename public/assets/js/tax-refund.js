/* Korea tax refund calculator — Global Tax Free bracket table (2026). */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  function $(id) { return document.getElementById(id); }

  var dataEl = $('tax-data');
  if (!dataEl) return;
  var D = {};
  try { D = JSON.parse(dataEl.textContent); } catch (e) { return; }
  var bands = D.bands || [];
  var MIN = D.min || 15000;
  var BIG = D.big || 6000000;
  var INSTANT_MAX = D.instantMax || 1000000;
  var TRIP_MAX = D.tripMax || 5000000;

  var amountEl = $('tr-amount'), tripEl = $('tr-trip');
  var refundEl = $('tr-refund'), rateEl = $('tr-rate'), detailEl = $('tr-detail'), nextEl = $('tr-next');

  function refundFor(amount) {
    amount = Math.round(amount || 0);
    if (amount < MIN) return 0;
    if (amount >= BIG) return Math.floor((amount / 11 * 0.9) / 100) * 100;
    for (var i = 0; i < bands.length; i++) {
      if (amount >= bands[i][0] && amount < bands[i][1]) return bands[i][2];
    }
    return 0;
  }
  function bandFor(amount) {
    for (var i = 0; i < bands.length; i++) {
      if (amount >= bands[i][0] && amount < bands[i][1]) return bands[i];
    }
    return null;
  }
  function nextBand(amount) {
    var b = bandFor(amount);
    if (!b) return null;
    for (var i = 0; i < bands.length; i++) {
      if (bands[i][0] === b[1]) return bands[i];
    }
    return null;
  }
  function vatOf(amount) { return Math.round(amount / 11); }

  function status(amount, refund, trip) {
    if (amount < MIN) return ui.no_min || 'No — under the minimum';
    if (amount >= INSTANT_MAX) return ui.no_max || 'No — too large';
    if (trip + refund > TRIP_MAX) return ui.no_cap || 'No — trip cap';
    return ui.yes || 'Yes';
  }

  function update() {
    var amount = Math.max(0, Math.round(Number(amountEl.value) || 0));
    var trip = Math.max(0, Math.round(Number(tripEl.value) || 0));
    var refund = refundFor(amount);
    var rate = amount ? refund / amount * 100 : 0;
    refundEl.textContent = K.fmtWon ? K.fmtWon(refund) : '₩' + refund;
    rateEl.textContent = amount ? rate.toFixed(1) + '% ' + (ui.rate || '') : '–';
    var b = bandFor(amount);
    detailEl.innerHTML =
      '<dt>' + (ui.vat || 'VAT') + '</dt><dd>' + (K.fmtWon ? K.fmtWon(vatOf(amount)) : vatOf(amount)) + '</dd>' +
      '<dt>' + (ui.bracket || 'Bracket') + '</dt><dd>' + (amount < MIN ? '—' : (amount >= BIG ? '6,000,000+' : '₩' + b[0].toLocaleString(K.locale || 'en-US') + '–' + (b[1] - 1).toLocaleString(K.locale || 'en-US'))) + '</dd>' +
      '<dt>' + (ui.instant || 'Instant refund') + '</dt><dd>' + status(amount, refund, trip) + '</dd>';

    var nb = amount >= MIN ? nextBand(amount) : bands[0];
    if (amount === 0) {
      nextEl.textContent = ui.empty || '';
    } else if (amount >= BIG) {
      nextEl.textContent = ui.next_none || '';
    } else if (nb) {
      var need = Math.max(0, nb[0] - amount);
      var gain = nb[2] - refund;
      var tpl = ui.next_body || 'Spend ₩{amount} more and the refund rises to ₩{refund} (+₩{gain}).';
      nextEl.textContent = tpl.replace('{amount}', need.toLocaleString(K.locale || 'en-US'))
        .replace('{refund}', nb[2].toLocaleString(K.locale || 'en-US'))
        .replace('{gain}', gain.toLocaleString(K.locale || 'en-US'));
    } else {
      nextEl.textContent = ui.low || '';
    }
    if (amount === 0) {
      refundEl.textContent = K.fmtWon ? K.fmtWon(0) : '₩0';
      rateEl.textContent = '–';
      detailEl.innerHTML = '';
    }
    if (K.setQuery) K.setQuery({ a: amount || '', t: trip || '' });
  }

  [amountEl, tripEl].forEach(function (el) {
    if (!el) return;
    el.addEventListener('input', update);
    el.addEventListener('change', update);
  });

  var share = $('tr-share');
  if (share) share.addEventListener('click', function () {
    K.copy(location.href).then(function () { K.toast((K.t && K.t.share_copied) || 'Link copied'); });
  });

  var p = new URLSearchParams(location.search);
  if (p.get('a')) amountEl.value = p.get('a');
  if (p.get('t')) tripEl.value = p.get('t');
  update();

  /* exposed for browser tests */
  window.KTK = window.KTK || {};
  window.KTK.refundFor = refundFor;
  window.KTK.tax = { refundFor: refundFor, vatOf: vatOf, status: status, bands: bands };
})();
