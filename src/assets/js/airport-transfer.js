/* Incheon/Gimpo airport transfer comparison. */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  function $(id) { return document.getElementById(id); }

  var dataEl = $('airport-data');
  if (!dataEl) return;
  var D = {};
  try { D = JSON.parse(dataEl.textContent); } catch (e) { return; }
  var areas = D.areas || [];
  var airEl = $('at-airport'), areaEl = $('at-area'), partyEl = $('at-party'), timeEl = $('at-time');
  var out = $('at-out');

  function fmt(n) { return K.fmtWon ? K.fmtWon(n) : '₩' + n; }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function minutes(hhmm) {
    if (!hhmm) return 15 * 60;
    var p = hhmm.split(':').map(Number);
    return p[0] * 60 + p[1];
  }
  function lastTrain(airport) {
    return airport === 'T2' ? D.last.T2 : D.last.T1;
  }

  function compute(airport, areaId, party, arrival) {
    var a = areas.filter(function (x) { return x.id === areaId; })[0] || areas[0];
    var late = minutes(arrival) > minutes(lastTrain(airport));
    var arexFare = (airport === 'T2' ? D.arex.t2 : airport === 'T1' ? D.arex.t1 : 0) +
      (areaId === 'seoul-station' ? 0 : D.subway);
    var arexMin = airport === 'GMP' ? 35 : a.arex_min + 5;
    var busFare = party * D.busFare;
    var taxiLow = a.taxi[0], taxiHigh = a.taxi[1];
    if (party >= 5) { taxiLow = Math.round(taxiLow * 1.6); taxiHigh = Math.round(taxiHigh * 1.8); }
    var opts = [];
    if (airport === 'GMP') {
      opts.push({ id: 'gmp-subway', name: ui.arex + ' / Line 5·9', fare: 1550, time: 35, note: ui.gmp, best: true });
      opts.push({ id: 'taxi', name: ui.taxi, fare: taxiLow, fareHigh: taxiHigh, time: 40, note: ui.note });
    } else {
      opts.push({
        id: 'arex', name: ui.arex, fare: arexFare, time: arexMin,
        note: ui.arex_note, best: !late, unavailable: late, last: lastTrain(airport)
      });
      if (a.bus) {
        opts.push({ id: 'bus', name: ui.bus + ' ' + a.bus, fare: busFare, time: a.bus_min, note: ui.bus_note, best: false });
      }
      opts.push({ id: 'taxi', name: ui.taxi, fare: taxiLow, fareHigh: taxiHigh, time: a.taxi_min, note: ui.note, best: late });
    }
    return { area: a, party: party, airport: airport, arrival: arrival, late: late, options: opts };
  }

  function render() {
    var airport = airEl.value, areaId = areaEl.value;
    var party = Math.max(1, Math.min(8, parseInt(partyEl.value, 10) || 1));
    var arrival = timeEl.value || '15:00';
    var r = compute(airport, areaId, party, arrival);
    var html = '';
    if (r.late) {
      html += '<p class="late-warn">' + esc(ui.late || '') + '</p>';
    }
    r.options.forEach(function (o) {
      var fare = o.fareHigh ? fmt(o.fare) + '–' + fmt(o.fareHigh) : fmt(o.fare);
      html += '<div class="opt-card' + (o.best ? ' is-best' : '') + (o.unavailable ? ' is-off' : '') + '">' +
        (o.best ? '<span class="opt-badge">' + esc(ui.best || 'Recommended') + '</span>' : '') +
        '<p class="opt-name">' + esc(o.name) + '</p>' +
        '<p class="opt-fare">' + fare + '</p>' +
        '<p class="opt-time">' + o.time + ' ' + esc(ui.min || 'min') + '</p>' +
        (party > 1 && (o.id === 'bus' || o.id === 'taxi') ? '<p class="opt-note">' + esc((ui.for_party || 'for {n}').replace('{n}', party)) + '</p>' : '') +
        (o.unavailable ? '<p class="opt-note">' + esc((ui.last || 'Last train') + ' ' + (o.last || '')) + '</p>' : '') +
        (o.note ? '<p class="opt-note">' + esc(o.note) + '</p>' : '') +
        '</div>';
    });
    out.innerHTML = html;
    if (K.setQuery) K.setQuery({ ap: airport, to: areaId, n: party, at: arrival });
    window.KTK = window.KTK || {};
    window.KTK.airport = compute;
  }

  [airEl, areaEl, partyEl, timeEl].forEach(function (el) {
    if (el) { el.addEventListener('change', render); el.addEventListener('input', render); }
  });
  var share = $('at-share');
  if (share) share.addEventListener('click', function () {
    K.copy(location.href).then(function () { K.toast((K.t && K.t.share_copied) || 'Link copied'); });
  });

  var p = new URLSearchParams(location.search);
  if (p.get('ap')) airEl.value = p.get('ap');
  if (p.get('to')) areaEl.value = p.get('to');
  if (p.get('n')) partyEl.value = p.get('n');
  if (p.get('at')) timeEl.value = p.get('at');
  render();
})();
