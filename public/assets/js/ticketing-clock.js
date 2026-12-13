/* K-POP ticket clock: KST -> local timezone, live countdown. */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  function $(id) { return document.getElementById(id); }

  var evEl = $('tc-event'), dateEl = $('tc-date'), timeEl = $('tc-time'), tzEl = $('tc-tz');
  if (!dateEl || !timeEl || !tzEl) return;
  var statusEl = $('tc-status'), labelEl = $('tc-label'), timesEl = $('tc-times');
  var out = { d: $('cd-d'), h: $('cd-h'), m: $('cd-m'), s: $('cd-s') };
  var target = null;
  var timer = null;

  var FALLBACK = ['Asia/Seoul', 'Asia/Tokyo', 'Asia/Shanghai', 'Asia/Hong_Kong', 'Asia/Taipei',
    'Asia/Bangkok', 'Asia/Singapore', 'Asia/Manila', 'Asia/Jakarta', 'Asia/Ho_Chi_Minh',
    'Australia/Sydney', 'Pacific/Auckland', 'Europe/London', 'Europe/Paris', 'Europe/Berlin',
    'Europe/Madrid', 'Europe/Rome', 'Europe/Amsterdam', 'Europe/Stockholm', 'Europe/Warsaw',
    'Europe/Istanbul', 'America/New_York', 'America/Chicago', 'America/Denver',
    'America/Los_Angeles', 'America/Vancouver', 'America/Toronto', 'America/Mexico_City',
    'America/Sao_Paulo', 'America/Bogota', 'Africa/Johannesburg', 'Asia/Dubai', 'Asia/Kolkata'];

  function zones() {
    try {
      if (Intl.supportedValuesOf) return Intl.supportedValuesOf('timeZone');
    } catch (e) {}
    return FALLBACK;
  }
  function detected() {
    try { return Intl.DateTimeFormat().resolvedOptions().timeZone || 'Asia/Seoul'; }
    catch (e) { return 'Asia/Seoul'; }
  }
  function buildZones() {
    var list = zones().slice();
    var cur = detected();
    if (list.indexOf(cur) === -1) list.unshift(cur);
    var frag = document.createDocumentFragment();
    list.forEach(function (z) {
      var o = document.createElement('option');
      o.value = z;
      o.textContent = z.replace(/_/g, ' ') + (z === cur ? ' — ' + (ui.auto || 'auto') : '');
      frag.appendChild(o);
    });
    tzEl.appendChild(frag);
    tzEl.value = cur;
  }

  function pad(n) { return String(Math.max(0, n)).padStart(2, '0'); }

  function readTarget() {
    if (!dateEl.value || !timeEl.value) return null;
    var d = dateEl.value.split('-').map(Number);
    var t = timeEl.value.split(':').map(Number);
    if (d.length !== 3 || t.length < 2) return null;
    return Date.UTC(d[0], d[1] - 1, d[2], t[0] - 9, t[1], 0);
  }

  function fmtIn(ts, tz) {
    try {
      return new Intl.DateTimeFormat(K.locale || 'en-US', {
        weekday: 'short', month: 'short', day: 'numeric',
        hour: '2-digit', minute: '2-digit', timeZone: tz
      }).format(new Date(ts));
    } catch (e) { return ''; }
  }

  function renderTimes() {
    if (!target) { timesEl.innerHTML = ''; return; }
    var tz = tzEl.value || detected();
    timesEl.innerHTML =
      '<dt>' + (ui.your_time || 'Your local time') + '</dt><dd>' + fmtIn(target, tz) +
      ' <span class="muted tiny">' + tz.replace(/_/g, ' ') + '</span></dd>' +
      '<dt>' + (ui.kst_time || 'Korea time (KST)') + '</dt><dd>' + fmtIn(target, 'Asia/Seoul') + '</dd>';
  }

  function tick() {
    if (!target) {
      statusEl.textContent = ui.not_set || '';
      labelEl.textContent = ui.countdown || '';
      ['d', 'h', 'm', 's'].forEach(function (k) { out[k].textContent = '--'; });
      timesEl.innerHTML = '';
      return;
    }
    var diff = target - Date.now();
    var past = diff < 0;
    var rem = Math.abs(diff);
    var s = Math.floor(rem / 1000);
    var d = Math.floor(s / 86400); s -= d * 86400;
    var h = Math.floor(s / 3600); s -= h * 3600;
    var m = Math.floor(s / 60); s -= m * 60;
    out.d.textContent = pad(d); out.h.textContent = pad(h);
    out.m.textContent = pad(m); out.s.textContent = pad(s);
    labelEl.textContent = past ? (ui.opened || 'Sales opened') : (ui.opens_in || ui.countdown || '');
    if (past) {
      var parts = [];
      if (d) parts.push(d + ' ' + (ui.days || 'd'));
      if (h) parts.push(h + ' ' + (ui.hours || 'h'));
      parts.push(m + ' ' + (ui.minutes || 'm'));
      statusEl.textContent = parts.join(' ') + ' ' + (ui.ago || 'ago');
    } else {
      statusEl.textContent = d + (ui.days || 'd') + ' ' + h + (ui.hours || 'h') + ' ' + m + (ui.minutes || 'm');
    }
    renderTimes();
  }

  function updateUrl() {
    if (!K.setQuery) return;
    K.setQuery({ d: dateEl.value, t: timeEl.value, tz: tzEl.value === detected() ? '' : tzEl.value, e: evEl.value });
  }

  function refresh() {
    target = readTarget();
    if (timer) { clearInterval(timer); timer = null; }
    tick();
    if (target) timer = setInterval(tick, 1000);
  }

  function applyPreset(offsetDays) {
    var now = new Date();
    var kst = new Date(now.getTime() + 9 * 3600 * 1000);
    kst.setUTCDate(kst.getUTCDate() + offsetDays);
    dateEl.value = kst.toISOString().slice(0, 10);
    timeEl.value = '20:00';
    updateUrl(); refresh();
  }

  buildZones();
  var p = new URLSearchParams(location.search);
  if (p.get('d')) dateEl.value = p.get('d');
  if (p.get('t')) timeEl.value = p.get('t');
  if (p.get('e')) evEl.value = p.get('e');
  if (p.get('tz')) {
    if (!Array.prototype.some.call(tzEl.options, function (o) { return o.value === p.get('tz'); })) {
      var o = document.createElement('option'); o.value = p.get('tz'); o.textContent = p.get('tz').replace(/_/g, ' ');
      tzEl.appendChild(o);
    }
    tzEl.value = p.get('tz');
  }

  [dateEl, timeEl, tzEl, evEl].forEach(function (el) {
    el.addEventListener('input', function () { updateUrl(); refresh(); });
    el.addEventListener('change', function () { updateUrl(); refresh(); });
  });
  var detect = $('tc-detect');
  if (detect) detect.addEventListener('click', function () { tzEl.value = detected(); updateUrl(); refresh(); });
  [$('tc-sample')].forEach(function (btn) {
    if (btn) btn.addEventListener('click', function () { applyPreset(7); });
  });

  var share = $('tc-share');
  if (share) share.addEventListener('click', function () {
    K.copy(location.href).then(function () { K.toast((K.t && K.t.share_copied) || 'Link copied'); });
  });

  var ics = $('tc-ics');
  if (ics) ics.addEventListener('click', function () {
    if (!target) { dateEl.focus(); return; }
    function z(d) { return d.toISOString().replace(/[-:]/g, '').split('.')[0] + 'Z'; }
    var start = new Date(target), end = new Date(target + 3600 * 1000);
    var title = (evEl.value || 'K-POP ticket sale').replace(/[,;\\]/g, ' ');
    var body = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//K-TripKit//EN', 'BEGIN:VEVENT',
      'UID:' + Date.now() + '@ktripkit', 'DTSTAMP:' + z(new Date()),
      'DTSTART:' + z(start), 'DTEND:' + z(end), 'SUMMARY:' + title,
      'DESCRIPTION:Ticket sale in KST. Countdown: ' + location.href, 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    var blob = new Blob([body], { type: 'text/calendar;charset=utf-8' });
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'ktripkit-ticket-sale.ics';
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
  });

  /* checklist persistence */
  var store = 'ktk.tc.checks';
  var saved = [];
  try { saved = JSON.parse(localStorage.getItem(store) || '[]'); } catch (e) { saved = []; }
  Array.prototype.forEach.call(document.querySelectorAll('[data-check]'), function (box) {
    var i = parseInt(box.getAttribute('data-check'), 10);
    box.checked = saved.indexOf(i) !== -1;
    box.addEventListener('change', function () {
      var on = Array.prototype.filter.call(document.querySelectorAll('[data-check]'), function (b) { return b.checked; })
        .map(function (b) { return parseInt(b.getAttribute('data-check'), 10); });
      try { localStorage.setItem(store, JSON.stringify(on)); } catch (e) {}
    });
  });

  refresh();
})();
