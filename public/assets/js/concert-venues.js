/* Venue routes, facilities and last trains. */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  function $(id) { return document.getElementById(id); }

  var dataEl = $('venue-data');
  var panel = $('venue-panel');
  var tabs = $('venue-tabs');
  var baseTabs = $('base-tabs');
  if (!dataEl || !panel || !tabs || !baseTabs) return;

  var DATA = {};
  try { DATA = JSON.parse(dataEl.textContent); } catch (e) { return; }
  var venues = DATA.venues || [];
  var bases = DATA.bases || [];
  var params = new URLSearchParams(location.search);
  var state = { v: params.get('v') || venues[0].id, b: params.get('from') || bases[0].id };
  if (!venues.some(function (v) { return v.id === state.v; })) state.v = venues[0].id;
  if (!bases.some(function (b) { return b.id === state.b; })) state.b = bases[0].id;

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function route(v, base) {
    var r = v.routes[base];
    if (!r) return '';
    var n = r.n === 0 ? (ui.direct || 'direct') : (r.n === 1 ? (ui.change_one || '1 change') : (ui.change_many || '{n} changes').replace('{n}', r.n));
    return (ui.route_tpl || '≈{m} min · {n}').replace('{m}', r.m).replace('{n}', n);
  }

  function toMin(t) { var p = t.split(':'); return parseInt(p[0], 10) * 60 + parseInt(p[1], 10); }
  function fmtMin(m) {
    m = ((m % 1440) + 1440) % 1440;
    return String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0');
  }
  function leaveBy(v, last) {
    var times = (last.match(/([01]?\d|2[0-3]):[0-5]\d/g) || []).map(toMin);
    if (!times.length) return '';
    // Use the latest departure in the range (after-midnight times count as +1 day),
    // then subtract the walk and a 10 minute buffer.
    var latest = times.reduce(function (a, m) { return Math.max(a, m < 360 ? m + 1440 : m); }, 0);
    latest = ((latest % 1440) + 1440) % 1440;
    return fmtMin(latest - v.walk - 10);
  }

  function fmtLast(t) {
    return String(t).replace(/\bshuttle\b/gi, ui.shuttle || 'shuttle');
  }

  function render() {
    var v = venues.filter(function (x) { return x.id === state.v; })[0];
    Array.prototype.forEach.call(tabs.querySelectorAll('[data-venue]'), function (b) {
      b.setAttribute('aria-selected', b.getAttribute('data-venue') === state.v ? 'true' : 'false');
    });
    Array.prototype.forEach.call(baseTabs.querySelectorAll('[data-base]'), function (b) {
      b.setAttribute('aria-selected', b.getAttribute('data-base') === state.b ? 'true' : 'false');
    });
    var wd = leaveBy(v, v.last_wd), we = leaveBy(v, v.last_we);
    panel.innerHTML =
      (v.closed ? '<p class="venue-alert"><b>' + esc(ui.closed || 'Closed') + '</b> ' + esc(v.note) + '</p>' : '') +
      '<div class="venue-title"><h3>' + esc(v.name) + '</h3><span class="venue-ko">' + esc(v.ko) + '</span></div>' +
      '<p class="venue-meta">' + esc(v.area) + ' · ' + (ui.capacity || 'Capacity') + ' ' + esc(v.capacity) + '</p>' +
      '<div class="venue-grid">' +
        '<div class="venue-box"><h4>' + esc(ui.route || 'Route') + ' · ' + esc(bases.filter(function (b) { return b.id === state.b; })[0].label) + '</h4>' +
          '<p class="big">' + esc(route(v, state.b)) + '</p></div>' +
        '<div class="venue-box"><h4>' + esc(ui.station || 'Nearest station') + '</h4>' +
          '<p>' + esc(v.station) + '</p><p class="muted tiny">' + esc(ui.walk || 'Walk') + ' ' + v.walk + ' ' + esc(ui.minutes || 'min') + '</p></div>' +
        '<div class="venue-box warn"><h4>' + esc(ui.last_train || 'Last train') + ' · ' + esc(ui.weekday || 'Mon–Fri') + '</h4>' +
          '<p class="big">' + esc(fmtLast(v.last_wd)) + '</p>' +
          '<p class="muted tiny">' + (ui.leave_by || 'Leave the venue by') + ' ' + esc(wd) + '</p></div>' +
        '<div class="venue-box warn"><h4>' + esc(ui.last_train || 'Last train') + ' · ' + esc(ui.weekend || 'Sat–Sun') + '</h4>' +
          '<p class="big">' + esc(fmtLast(v.last_we)) + '</p>' +
          '<p class="muted tiny">' + (ui.leave_by || 'Leave the venue by') + ' ' + esc(we) + '</p></div>' +
        '<div class="venue-box"><h4>' + esc(ui.locker || 'Lockers') + '</h4><p>' + esc(v.tip) + '</p></div>' +
        '<div class="venue-box"><h4>' + esc(ui.taxi || 'Taxi') + '</h4><p>' + esc(v.taxi) + '</p></div>' +
      '</div>' +
      (v.closed ? '' : '<p class="venue-note">' + esc(v.note) + '</p>') +
      '<div class="btnrow"><a class="btn btn-ghost btn-sm" target="_blank" rel="noopener" href="https://map.naver.com/p/search/' + encodeURIComponent(v.ko) + '">' + esc(ui.map || 'Open in Naver Map') + '</a></div>' +
      '<p class="venue-note">' + esc(ui.note || '') + '</p>';
    if (K.setQuery) K.setQuery({ v: state.v, from: state.b });
  }

  tabs.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-venue]');
    if (!b) return;
    state.v = b.getAttribute('data-venue');
    render();
  });
  baseTabs.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-base]');
    if (!b) return;
    state.b = b.getAttribute('data-base');
    render();
  });
  render();
})();
