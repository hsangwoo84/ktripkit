/* Live Korea: today's exchange rate, everyday prices, weather and PM2.5. */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  var $ = function (id) { return document.getElementById(id); };

  var dataEl = $('live-data');
  if (!dataEl) return;
  var D = {};
  try { D = JSON.parse(dataEl.textContent); } catch (e) { return; }

  var amountEl = $('lk-amount'), fromEl = $('lk-from'), toEl = $('lk-to');
  var outEl = $('lk-out'), outCodeEl = $('lk-out-code'), rateEl = $('lk-rate'), updatedEl = $('lk-updated');
  var statusEl = $('lk-status'), errorEl = $('lk-error'), shopEl = $('lk-shop'), citiesEl = $('lk-cities');
  if (!amountEl || !fromEl || !toEl) return;

  var state = { fx: null, cities: null, source: '' };
  var WMO = ui.wcode || {};

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function locale() { return K.locale || 'en-US'; }
  function nf(n, d) {
    var opt = { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 };
    try { return new Intl.NumberFormat(locale(), opt).format(n); } catch (e) { return String(n); }
  }
  function won(n) {
    return K.fmtWon ? K.fmtWon(n) : '\u20A9' + new Intl.NumberFormat('en-US').format(Math.round(n));
  }
  function decimals(code) {
    var hit = (D.currencies || []).filter(function (c) { return c.code === code; })[0];
    return hit ? hit.decimals : 2;
  }
  function kstTime(iso) {
    if (!iso) return '';
    var d = new Date(iso);
    if (isNaN(d.getTime())) return '';
    try {
      return new Intl.DateTimeFormat(locale(), {
        timeZone: 'Asia/Seoul', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit'
      }).format(d);
    } catch (e) { return ''; }
  }

  function convert(amount, from, to) {
    if (!state.fx || !state.fx.rates) return null;
    var rates = state.fx.rates;
    var krw = from === 'KRW' ? amount : amount / rates[from];
    return to === 'KRW' ? krw : krw * rates[to];
  }

  function renderFx() {
    var amount = parseFloat(amountEl.value);
    if (isNaN(amount) || amount < 0) amount = 0;
    var to = toEl.value;
    var value = convert(amount, fromEl.value, to);
    if (value === null) {
      outEl.textContent = '–';
      outCodeEl.textContent = '';
      rateEl.textContent = '';
      return;
    }
    outEl.textContent = nf(value, decimals(to));
    outCodeEl.textContent = to;
    var foreign = to === 'KRW' ? fromEl.value : to;
    if (state.fx.rates[foreign]) {
      var perWon = 1 / state.fx.rates[foreign];
      var dp = perWon >= 100 ? 0 : (perWon >= 1 ? 2 : 4);
      rateEl.textContent = (ui.rate || '1 {cur} = ₩{krw}')
        .replace('{cur}', foreign).replace('{krw}', nf(perWon, dp));
    }
    updatedEl.textContent = state.fx.updated
      ? (ui.updated || 'Rate updated {time}').replace('{time}', kstTime(state.fx.updated))
      : '';
  }

  function renderShop() {
    if (!shopEl) return;
    var to = toEl.value;
    var items = ui.items || {};
    shopEl.innerHTML = (D.shop || []).map(function (s) {
      var v = convert(s.won, 'KRW', to);
      var conv = v === null ? '–' : nf(v, decimals(to)) + ' ' + to;
      return '<li><span class="lk-shop-name">' + esc(items[s.key] || s.key) + '</span>' +
        '<span class="lk-shop-won">' + won(s.won) + '</span>' +
        '<b class="lk-shop-conv">' + esc(conv) + '</b></li>';
    }).join('');
  }

  function gradeOf(pm25) {
    var g = (D.grades || [[15, 'good'], [35, 'moderate'], [75, 'bad'], [10000, 'very_bad']]);
    for (var i = 0; i < g.length; i++) if (pm25 <= g[i][0]) return g[i][1];
    return 'very_bad';
  }
  function advice(c) {
    var out = [];
    var t = c.feels == null ? c.temp : c.feels;
    if (t >= 28) out.push(ui.a_very_hot);
    else if (t >= 20) out.push(ui.a_hot);
    else if (t >= 10) out.push(ui.a_mild);
    else if (t >= 0) out.push(ui.a_cool);
    else out.push(ui.a_cold);
    if (c.pop >= 60 || c.precip > 0) out.push(ui.a_umbrella);
    var gr = gradeOf(c.pm25 == null ? 0 : c.pm25);
    if ((gr === 'bad' || gr === 'very_bad') && c.pm25 != null) out.push(ui.a_mask);
    return out.filter(Boolean).join(' · ');
  }

  function renderCities() {
    if (!citiesEl) return;
    var names = ui.cities || {};
    if (!state.cities || !state.cities.length) { citiesEl.innerHTML = ''; return; }
    citiesEl.innerHTML = state.cities.map(function (c) {
      var gr = gradeOf(c.pm25 == null ? 0 : c.pm25);
      var wcode = c.code == null ? '' : String(c.code);
      var label = WMO[wcode] || '';
      var hi = c.tmax == null ? '–' : nf(c.tmax, 0) + '°';
      var lo = c.tmin == null ? '–' : nf(c.tmin, 0) + '°';
      return '<article class="lk-city">' +
        '<header class="lk-city-head"><h3>' + esc(names[c.id] || c.id) + '</h3>' +
        '<span class="lk-cond">' + esc(label) + '</span></header>' +
        '<p class="lk-temp">' + (c.temp == null ? '–' : nf(c.temp, 1)) + '<small>°C</small></p>' +
        '<dl class="lk-city-kv">' +
        '<div><dt>' + esc(ui.feels || 'Feels like') + '</dt><dd>' + (c.feels == null ? '–' : nf(c.feels, 1) + '°') + '</dd></div>' +
        '<div><dt>' + esc(ui.high_low || 'High / low') + '</dt><dd>' + hi + ' / ' + lo + '</dd></div>' +
        '<div><dt>' + esc(ui.rain_chance || 'Rain chance') + '</dt><dd>' + (c.pop == null ? '–' : nf(c.pop, 0) + '%') + '</dd></div>' +
        '</dl>' +
        '<p class="lk-dust grade-' + gr + '"><span>' + esc(ui.dust || 'PM2.5') + ' ' +
        (c.pm25 == null ? '–' : nf(c.pm25, 1)) + ' ' + esc(ui.dust_unit || '') + '</span>' +
        '<b>' + esc((ui.grade || {})[gr] || gr) + '</b></p>' +
        '<p class="lk-advice">' + esc(advice(c)) + '</p>' +
        '</article>';
    }).join('');
  }

  function renderAll() {
    renderFx();
    renderShop();
    renderCities();
    if (state.fx && state.fx.updated) {
      statusEl.textContent = (ui.asof || '{time}').replace('{time}', kstTime(state.fx.updated));
      statusEl.hidden = false;
    }
  }

  function showError() {
    state.fx = null;
    if (statusEl) statusEl.hidden = true;
    if (errorEl) {
      errorEl.textContent = ui.error || 'Live data could not be loaded.';
      errorEl.hidden = false;
    }
    var retryBtn = $('lk-retry');
    if (retryBtn) retryBtn.hidden = false;
    outEl.textContent = '–';
    outCodeEl.textContent = '';
    if (rateEl) rateEl.textContent = '';
    if (updatedEl) updatedEl.textContent = '';
    if (shopEl) shopEl.innerHTML = '';
    if (citiesEl) citiesEl.innerHTML = '';
  }

  function apply(payload) {
    if (!payload || !payload.fx || !payload.fx.rates) throw new Error('bad payload');
    state.fx = payload.fx;
    state.cities = payload.cities || [];
    if (errorEl) errorEl.hidden = true;
    var retryBtn = $('lk-retry');
    if (retryBtn) retryBtn.hidden = true;
    renderAll();
  }

  /* Direct public APIs — same sources, used when the edge function is absent. */
  function weatherUrl() {
    var lat = D.cities.map(function (c) { return c.lat; }).join(',');
    var lon = D.cities.map(function (c) { return c.lon; }).join(',');
    return 'https://api.open-meteo.com/v1/forecast?latitude=' + lat + '&longitude=' + lon +
      '&current=temperature_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m' +
      '&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max' +
      '&timezone=Asia%2FSeoul&forecast_days=1';
  }
  function airUrl() {
    var lat = D.cities.map(function (c) { return c.lat; }).join(',');
    var lon = D.cities.map(function (c) { return c.lon; }).join(',');
    return 'https://air-quality-api.open-meteo.com/v1/air-quality?latitude=' + lat +
      '&longitude=' + lon + '&current=pm2_5,pm10&timezone=Asia%2FSeoul';
  }
  function arr(x) { return Array.isArray(x) ? x : [x]; }

  function fromDirect(fx, weather, air) {
    return {
      fx: {
        base: 'KRW', rates: fx.rates, updated: fx.time_last_update_utc || null,
        source: 'https://open.er-api.com/v6/latest/KRW'
      },
      cities: D.cities.map(function (c, i) {
        var w = arr(weather)[i] || {};
        var a = arr(air)[i] || {};
        var cur = w.current || {}, day = w.daily || {}, aq = a.current || {};
        return {
          id: c.id, temp: cur.temperature_2m, feels: cur.apparent_temperature,
          precip: cur.precipitation, code: cur.weather_code, wind: cur.wind_speed_10m,
          tmax: (day.temperature_2m_max || [])[0], tmin: (day.temperature_2m_min || [])[0],
          pop: (day.precipitation_probability_max || [])[0],
          pm25: aq.pm2_5, pm10: aq.pm10, obs: cur.time, airObs: aq.time
        };
      })
    };
  }

  function load() {
    if (statusEl) { statusEl.hidden = false; statusEl.textContent = ui.loading || 'Loading…'; }
    if (errorEl) errorEl.hidden = true;
    fetch('/api/live-korea', { headers: { accept: 'application/json' } })
      .then(function (r) { if (!r.ok) throw new Error('api ' + r.status); return r.json(); })
      .then(apply)
      .catch(function () {
        if (!window.fetch) { showError(); return; }
        Promise.all([
          fetch('https://open.er-api.com/v6/latest/KRW').then(function (r) { return r.json(); }),
          fetch(weatherUrl()).then(function (r) { return r.json(); }),
          fetch(airUrl()).then(function (r) { return r.json(); })
        ]).then(function (res) {
          if (!res[0] || !res[0].rates) throw new Error('fx');
          apply(fromDirect(res[0], res[1], res[2]));
        }).catch(showError);
      });
  }

  amountEl.addEventListener('input', renderFx);
  fromEl.addEventListener('change', function () { renderFx(); renderShop(); });
  toEl.addEventListener('change', function () { renderFx(); renderShop(); });
  var swapBtn = $('lk-swap');
  if (swapBtn) swapBtn.addEventListener('click', function () {
    var a = fromEl.value;
    fromEl.value = toEl.value;
    toEl.value = a;
    renderFx();
    renderShop();
    if (K.track) K.track('rate_convert', { tool_name: 'live-korea', action: 'swap' });
  });
  Array.prototype.forEach.call(document.querySelectorAll('.chip-lite'), function (btn) {
    btn.addEventListener('click', function () {
      fromEl.value = 'KRW';
      amountEl.value = btn.getAttribute('data-won');
      renderFx();
      renderShop();
    });
  });
  var retry = $('lk-retry');
  if (retry) retry.addEventListener('click', load);

  var p = new URLSearchParams(location.search);
  if (p.get('amt')) amountEl.value = p.get('amt');
  if (p.get('cur')) toEl.value = p.get('cur');
  amountEl.addEventListener('change', function () {
    if (K.setQuery) K.setQuery({ amt: amountEl.value, cur: toEl.value });
  });
  toEl.addEventListener('change', function () {
    if (K.setQuery) K.setQuery({ amt: amountEl.value, cur: toEl.value });
  });

  if (K.track) K.track('tool_ready', { tool_name: 'live-korea' });
  window.KTK = window.KTK || {};
  window.KTK.live = {
    convert: convert,
    state: function () { return state; },
    apply: apply,
    format: nf
  };
  load();
})();
