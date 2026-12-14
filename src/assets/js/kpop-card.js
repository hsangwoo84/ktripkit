/* K-TripKit /kpop/ — D-day & ticketing card generator.
 *
 * Two KST times in; one card out. Converts both to the visitor's own timezone,
 * counts down to the next one, writes a caption, saves a 1080×1350 PNG.
 * Everything runs in the page: no request leaves the browser, nothing is stored.
 */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  var lang = I.lang || 'en';

  var canvas = document.getElementById('kd-canvas');
  if (!canvas) return;
  function $(id) { return document.getElementById(id); }

  var groupEl = $('kd-group'), showEl = $('kd-show'), venueEl = $('kd-venue');
  var sDate = $('kd-show-date'), sTime = $('kd-show-time');
  var tDate = $('kd-ticket-date'), tTime = $('kd-ticket-time');
  var tzEl = $('kd-tz');
  var ddayEl = $('kd-dday'), statusEl = $('kd-status'), timesEl = $('kd-times');
  var countLabel = $('kd-count-label'), noteEl = $('kd-note');
  var captionEl = $('kd-caption');
  var out = { d: $('kd-cd-d'), h: $('kd-cd-h'), m: $('kd-cd-m'), s: $('kd-cd-s') };
  var timer = null, showMs = null, ticketMs = null;

  var FALLBACK = ['Asia/Seoul', 'Asia/Tokyo', 'Asia/Shanghai', 'Asia/Hong_Kong', 'Asia/Taipei',
    'Asia/Bangkok', 'Asia/Singapore', 'Asia/Manila', 'Asia/Jakarta', 'Asia/Ho_Chi_Minh',
    'Australia/Sydney', 'Australia/Perth', 'Pacific/Auckland', 'Europe/London', 'Europe/Paris',
    'Europe/Berlin', 'Europe/Madrid', 'Europe/Rome', 'Europe/Amsterdam', 'Europe/Stockholm',
    'Europe/Warsaw', 'Europe/Istanbul', 'America/New_York', 'America/Chicago', 'America/Denver',
    'America/Los_Angeles', 'America/Vancouver', 'America/Toronto', 'America/Mexico_City',
    'America/Sao_Paulo', 'America/Bogota', 'Africa/Johannesburg', 'Asia/Dubai', 'Asia/Kolkata'];

  function zones() {
    try { if (Intl.supportedValuesOf) return Intl.supportedValuesOf('timeZone'); } catch (e) {}
    return FALLBACK;
  }
  function detected() {
    try { return Intl.DateTimeFormat().resolvedOptions().timeZone || 'Asia/Seoul'; }
    catch (e) { return 'Asia/Seoul'; }
  }
  function buildZones() {
    if (!tzEl) return;
    var list = zones().slice();
    var cur = detected();
    if (list.indexOf(cur) === -1) list.unshift(cur);
    var frag = document.createDocumentFragment();
    list.forEach(function (z) {
      var o = document.createElement('option');
      o.value = z;
      o.textContent = z.replace(/_/g, ' ');
      frag.appendChild(o);
    });
    tzEl.appendChild(frag);
    tzEl.value = cur;
  }
  function tz() { return (tzEl && tzEl.value) || detected(); }

  function pad(n) { return String(Math.max(0, n)).padStart(2, '0'); }

  /* KST wall time -> epoch ms. Korea has no DST, so the offset is fixed at +9. */
  function kstMs(dateVal, timeVal) {
    if (!dateVal || !timeVal) return null;
    var d = dateVal.split('-').map(Number), t = timeVal.split(':').map(Number);
    if (d.length !== 3 || t.length < 2 || !d[0]) return null;
    return Date.UTC(d[0], d[1] - 1, d[2], t[0] - 9, t[1], 0);
  }

  function fmt(ms, zone, withYear) {
    if (ms === null) return '';
    try {
      return new Intl.DateTimeFormat(K.locale || 'en-US', {
        weekday: 'short', year: withYear ? 'numeric' : undefined, month: 'short', day: 'numeric',
        hour: '2-digit', minute: '2-digit', timeZone: zone, hour12: false
      }).format(new Date(ms));
    } catch (e) { return ''; }
  }

  /* Calendar-day D-day, counted in Korea: a 21:00 KST show is still "today". */
  function ddayLabel(ms) {
    if (ms === null) return '';
    var kstNow = new Date(Date.now() + 9 * 3600 * 1000);
    var today = Date.UTC(kstNow.getUTCFullYear(), kstNow.getUTCMonth(), kstNow.getUTCDate());
    var d = new Date(ms + 9 * 3600 * 1000);
    var day = Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate());
    var diff = Math.round((day - today) / 86400000);
    if (diff === 0) return 'D-DAY';
    return diff > 0 ? 'D-' + diff : 'D+' + Math.abs(diff);
  }

  function values() {
    return {
      g: (groupEl && groupEl.value.trim()) || '',
      n: (showEl && showEl.value.trim()) || '',
      v: (venueEl && venueEl.value.trim()) || '',
      s: showMs, t: ticketMs
    };
  }

  function captionText() {
    var v = values();
    var lines = [];
    var head = [v.g, v.n].filter(Boolean).join(' — ') || ui.dday || 'D-day';
    lines.push(head + ' ' + (ddayLabel(showMs) || ''));
    if (showMs !== null) {
      lines.push((ui.kst_time || 'KST') + ' ' + fmt(showMs, 'Asia/Seoul', true));
      lines.push((ui.your_time || 'Your time') + ' ' + fmt(showMs, tz(), true));
    }
    if (ticketMs !== null) {
      lines.push((ui.ticket_date || 'Ticketing') + ' ' + fmt(ticketMs, 'Asia/Seoul', true) +
        ' → ' + fmt(ticketMs, tz(), true));
    }
    lines.push(shareUrl());
    return lines.join('\n').replace(/\n{3,}/g, '\n\n').trim();
  }

  function shareUrl() {
    return 'https://ktripkit.com/' + lang + '/kpop/' + (location.search || '');
  }

  function renderTimes() {
    if (!timesEl) return;
    var z = tz();
    var rows = '';
    if (showMs !== null) {
      rows += '<dt>' + escapeHtml(ui.your_time || 'Your time') + ' · ' + escapeHtml(z.replace(/_/g, ' ')) +
        '</dt><dd>' + escapeHtml(fmt(showMs, z, true)) + '</dd>';
      rows += '<dt>' + escapeHtml(ui.kst_time || 'KST') + '</dt><dd>' + escapeHtml(fmt(showMs, 'Asia/Seoul', true)) + '</dd>';
    }
    if (ticketMs !== null) {
      rows += '<dt>' + escapeHtml(ui.until_ticket || 'Ticketing') + ' · ' + escapeHtml(ui.your_time || 'Your time') +
        '</dt><dd>' + escapeHtml(fmt(ticketMs, z, true)) + '</dd>';
    }
    timesEl.innerHTML = rows;
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function countdown(target) {
    if (!target) {
      ['d', 'h', 'm', 's'].forEach(function (k) { if (out[k]) out[k].textContent = '--'; });
      return false;
    }
    var diff = target - Date.now();
    var future = diff > 0;
    var rem = Math.abs(diff);
    var s = Math.floor(rem / 1000);
    var d = Math.floor(s / 86400); s -= d * 86400;
    var h = Math.floor(s / 3600); s -= h * 3600;
    var m = Math.floor(s / 60); s -= m * 60;
    if (out.d) out.d.textContent = pad(d);
    if (out.h) out.h.textContent = pad(h);
    if (out.m) out.m.textContent = pad(m);
    if (out.s) out.s.textContent = pad(s);
    return future;
  }

  function tick() {
    if (showMs === null) {
      if (ddayEl) { ddayEl.textContent = '—'; ddayEl.classList.add('is-empty'); }
      if (statusEl) statusEl.textContent = ui.not_set || '';
      countdown(null);
      renderTimes();
      if (captionEl) captionEl.value = '';
      draw();
      return;
    }
    if (ddayEl) { ddayEl.textContent = ddayLabel(showMs); ddayEl.classList.remove('is-empty'); }

    var target = null;
    if (ticketMs !== null && ticketMs > Date.now()) {
      target = ticketMs;
      if (countLabel) countLabel.textContent = ui.until_ticket || '';
      if (statusEl) statusEl.textContent = (ui.until_ticket || '') + ' · ' + fmt(ticketMs, tz(), false);
      countdown(target);
    } else if (showMs > Date.now()) {
      target = showMs;
      if (countLabel) countLabel.textContent = ui.until_show || '';
      if (statusEl) {
        statusEl.textContent = (ticketMs !== null ? (ui.opened || '') + ' · ' : '') +
          (ui.until_show || '') + ' · ' + fmt(showMs, tz(), false);
      }
      countdown(target);
    } else {
      if (countLabel) countLabel.textContent = ui.until_show || '';
      countdown(null);
      if (statusEl) statusEl.textContent = ui.opened || '';
    }
    renderTimes();
    if (captionEl) captionEl.value = captionText();
    draw();
  }

  /* ------------------------------------------------------------ canvas card */
  var FONT = "'Noto Sans KR','Noto Sans CJK KR','Hiragino Sans','Microsoft YaHei',system-ui,-apple-system,'Segoe UI',sans-serif";
  var FONT_MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Noto Sans KR',monospace";
  var NAVY = '#0f172a', RED = '#e0354b', WHITE = '#ffffff', GREY = '#94a3b8', CREAM = '#faf6f0';

  function wrap(ctx, text, maxW) {
    var str = String(text == null ? '' : text).trim();
    if (!str) return [];
    var lines = [], cur = '';
    function flush() { if (cur) { lines.push(cur); cur = ''; } }
    str.split(/\s+/).forEach(function (w) {
      var t = cur ? cur + ' ' + w : w;
      if (ctx.measureText(t).width <= maxW) { cur = t; return; }
      flush();
      if (ctx.measureText(w).width <= maxW) { cur = w; return; }
      /* one long word (Korean/Chinese names have no spaces): break by character */
      var chunk = '';
      Array.prototype.forEach.call(w, function (ch) {
        if (ctx.measureText(chunk + ch).width <= maxW) chunk += ch;
        else { lines.push(chunk); chunk = ch; }
      });
      cur = chunk;
    });
    flush();
    return lines.slice(0, 5);
  }

  function draw() {
    var ctx = canvas.getContext('2d');
    if (!ctx) return;
    var W = canvas.width, H = canvas.height;
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = NAVY;
    ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = RED;
    ctx.fillRect(0, 0, W, 18);

    var v = values();
    var padL = 84;
    var y = 150;

    ctx.fillStyle = '#ff9fb0';
    ctx.font = '700 32px ' + FONT;
    ctx.fillText('K-TRIPKIT · K-POP SEOUL', padL, y);
    y += 96;

    ctx.fillStyle = WHITE;
    ctx.font = '800 104px ' + FONT;
    var head = v.g || ui.group_ph || 'K-POP';
    var lines = wrap(ctx, head, W - padL * 2);
    lines.forEach(function (ln) { ctx.fillText(ln, padL, y); y += 118; });

    if (v.n) {
      ctx.fillStyle = GREY;
      ctx.font = '600 46px ' + FONT;
      wrap(ctx, v.n, W - padL * 2).forEach(function (ln) { y += 12; ctx.fillText(ln, padL, y); y += 56; });
    }

    y += 40;
    ctx.fillStyle = RED;
    ctx.fillRect(padL, y, 150, 10);
    y += 130;

    ctx.fillStyle = WHITE;
    ctx.font = '800 240px ' + FONT_MONO;
    var dd = showMs !== null ? ddayLabel(showMs) : 'D-?';
    ctx.fillText(dd, padL, y);
    y += 90;

    ctx.font = '600 40px ' + FONT;
    var rows = [];
    if (showMs !== null) {
      rows.push(fmt(showMs, 'Asia/Seoul', true) + ' KST');
      rows.push((ui.your_time || 'Your time') + ': ' + fmt(showMs, tz(), true));
    } else {
      rows.push(ui.not_set || '');
    }
    if (ticketMs !== null) {
      rows.push((ui.until_ticket || 'Tickets') + ': ' + fmt(ticketMs, 'Asia/Seoul', true) + ' KST');
    }
    if (v.v) rows.push(v.v);
    rows.forEach(function (r) {
      ctx.fillStyle = GREY;
      wrap(ctx, r, W - padL * 2).forEach(function (ln) { y += 52; ctx.fillText(ln, padL, y); });
    });

    ctx.fillStyle = RED;
    ctx.fillRect(0, H - 240, W, 240);
    ctx.fillStyle = WHITE;
    ctx.font = '700 46px ' + FONT;
    ctx.fillText('ktripkit.com/' + lang + '/kpop/', padL, H - 150);
    ctx.font = '500 32px ' + FONT;
    ctx.fillStyle = 'rgba(255,255,255,.82)';
    ctx.fillText('Korea, Unlocked. · free, no sign-up', padL, H - 92);
  }

  /* ------------------------------------------------------------ url + wiring */
  function readUrl() {
    var p = new URLSearchParams(location.search);
    if (p.get('g') && groupEl) groupEl.value = p.get('g');
    if (p.get('n') && showEl) showEl.value = p.get('n');
    if (p.get('v') && venueEl) venueEl.value = p.get('v');
    if (p.get('s') && sDate && sTime) {
      var s = p.get('s').split('T');
      sDate.value = s[0] || '';
      sTime.value = (s[1] || '').slice(0, 5);
    }
    if (p.get('t') && tDate && tTime) {
      var t = p.get('t').split('T');
      tDate.value = t[0] || '';
      tTime.value = (t[1] || '').slice(0, 5);
    }
    if (p.get('tz') && tzEl) {
      if (!Array.prototype.some.call(tzEl.options, function (o) { return o.value === p.get('tz'); })) {
        var o = document.createElement('option');
        o.value = p.get('tz'); o.textContent = p.get('tz').replace(/_/g, ' ');
        tzEl.appendChild(o);
      }
      tzEl.value = p.get('tz');
    }
  }

  function iso(d, t) { return d && t ? d + 'T' + t : ''; }

  function updateUrl() {
    if (!K.setQuery) return;
    var v = values();
    K.setQuery({
      g: (groupEl && groupEl.value.trim()) || '',
      n: (showEl && showEl.value.trim()) || '',
      v: (venueEl && venueEl.value.trim()) || '',
      s: iso(sDate && sDate.value, sTime && sTime.value),
      t: iso(tDate && tDate.value, tTime && tTime.value),
      tz: tzEl && tzEl.value !== detected() ? tzEl.value : ''
    });
  }

  /* GA4: one kpop_card_create per distinct card, not one per countdown tick. */
  var lastCardSig = '';
  function trackCreate() {
    if (!K.track || showMs === null) return;
    var sig = [groupEl && groupEl.value, showMs, ticketMs].join('|');
    if (sig === lastCardSig) return;
    lastCardSig = sig;
    K.track('kpop_card_create', { tool_name: 'kpop', has_ticket: ticketMs !== null ? 'yes' : 'no' });
  }

  function refresh() {
    showMs = kstMs(sDate && sDate.value, sTime && sTime.value);
    ticketMs = kstMs(tDate && tDate.value, tTime && tTime.value);
    if (timer) { clearInterval(timer); timer = null; }
    tick();
    if (showMs !== null || ticketMs !== null) timer = setInterval(tick, 1000);
    trackCreate();
  }

  function flash(msg) {
    if (!noteEl) return;
    noteEl.textContent = msg || '';
    if (K.toast && msg) K.toast(msg);
    setTimeout(function () { if (noteEl.textContent === msg) noteEl.textContent = ''; }, 2600);
  }

  function savePng() {
    if (showMs === null) { if (sDate) sDate.focus(); return; }
    var name = ((groupEl && groupEl.value.trim()) || 'kpop').toLowerCase()
      .replace(/[^a-z0-9\uac00-\ud7a3]+/gi, '-').replace(/^-+|-+$/g, '') || 'kpop';
    canvas.toBlob(function (blob) {
      if (!blob) return;
      var a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'ktripkit-dday-' + name + '.png';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 2500);
      if (K.track) K.track('kpop_card_download', { tool_name: 'kpop' });
      flash(ui.download || '');
    }, 'image/png');
  }

  buildZones();
  readUrl();

  [groupEl, showEl, venueEl, sDate, sTime, tDate, tTime, tzEl].forEach(function (el) {
    if (!el) return;
    el.addEventListener('input', function () { updateUrl(); refresh(); });
    el.addEventListener('change', function () { updateUrl(); refresh(); });
  });

  var detect = $('kd-detect');
  if (detect) detect.addEventListener('click', function () {
    if (tzEl) { tzEl.value = detected(); updateUrl(); refresh(); }
  });

  var sample = $('kd-sample');
  if (sample) sample.addEventListener('click', function () {
    var s = I.sample || {};
    if (groupEl) groupEl.value = s.g || '';
    if (showEl) showEl.value = s.n || '';
    if (venueEl) venueEl.value = s.v || '';
    if (s.s && sDate && sTime) { var a = s.s.split('T'); sDate.value = a[0]; sTime.value = a[1]; }
    if (s.t && tDate && tTime) { var b = s.t.split('T'); tDate.value = b[0]; tTime.value = b[1]; }
    updateUrl(); refresh();
  });

  var copyBtn = $('kd-copy');
  if (copyBtn) copyBtn.addEventListener('click', function () {
    K.copy && K.copy(captionEl ? captionEl.value : '').then(function () { flash(ui.copied || 'Copied'); });
  });

  var linkBtn = $('kd-link');
  if (linkBtn) linkBtn.addEventListener('click', function () {
    K.copy && K.copy(shareUrl()).then(function () { flash(ui.share_copied || 'Link copied'); });
  });

  var dl = $('kd-download');
  if (dl) dl.addEventListener('click', savePng);

  var shareBtn = $('kd-share');
  if (shareBtn) shareBtn.addEventListener('click', function () {
    if (showMs === null) { if (sDate) sDate.focus(); return; }
    var text = captionEl ? captionEl.value : '';
    canvas.toBlob(function (blob) {
      var file = null;
      try {
        file = blob ? new File([blob], 'ktripkit-dday.png', { type: 'image/png' }) : null;
      } catch (e) { file = null; }
      if (K.track) K.track('kpop_card_share', { tool_name: 'kpop', method: 'web_share' });
      if (file && navigator.canShare && navigator.canShare({ files: [file] })) {
        navigator.share({ files: [file], text: text, title: ui.dday || 'D-day' }).catch(function () {});
      } else if (navigator.share) {
        navigator.share({ text: text, title: ui.dday || 'D-day' }).catch(function () {});
      } else if (K.share) {
        K.share({ text: text });
      } else {
        if (K.track) K.track('kpop_card_share', { tool_name: 'kpop', method: 'copy' });
        K.copy && K.copy(text).then(function () { flash(ui.share_copied || ''); });
      }
    }, 'image/png');
  });

  var ics = $('kd-ics');
  if (ics) ics.addEventListener('click', function () {
    if (showMs === null && ticketMs === null) { if (sDate) sDate.focus(); return; }
    function z(ms) { return new Date(ms).toISOString().replace(/[-:]/g, '').split('.')[0] + 'Z'; }
    var who = [(groupEl && groupEl.value.trim()), (showEl && showEl.value.trim())].filter(Boolean).join(' — ');
    var ev = [];
    function push(ms, mins, title, desc) {
      if (ms === null) return;
      ev.push('BEGIN:VEVENT', 'UID:' + ms + '-' + ev.length + '@ktripkit', 'DTSTAMP:' + z(Date.now()),
        'DTSTART:' + z(ms), 'DTEND:' + z(ms + mins * 60000),
        'SUMMARY:' + title.replace(/[,;\\]/g, ' '),
        'DESCRIPTION:' + desc.replace(/[,;\\]/g, ' ') + ' ' + shareUrl(), 'END:VEVENT');
    }
    var venueTxt = (venueEl && venueEl.value.trim()) || '';
    push(ticketMs, 30, (ui.until_ticket || 'Ticketing') + (who ? ': ' + who : ''),
      (ui.kst_time || 'KST') + ' ' + fmt(ticketMs, 'Asia/Seoul', true));
    push(showMs, 120, who || (ui.dday || 'Show'),
      venueTxt + ' · ' + (ui.kst_time || 'KST') + ' ' + fmt(showMs, 'Asia/Seoul', true));
    var body = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//K-TripKit//K-POP//EN'].concat(ev, 'END:VCALENDAR').join('\r\n');
    var blob = new Blob([body], { type: 'text/calendar;charset=utf-8' });
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'ktripkit-kpop-dday.ics';
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 2500);
  });

  refresh();
})();
