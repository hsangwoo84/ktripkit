/* K-TripKit — shared behaviour: language menu, copy/share, PWA install. */
(function () {
  'use strict';
  var body = document.body;
  var lang = body.getAttribute('data-lang') || 'en';
  var LOCALES = { en: 'en-US', ja: 'ja-JP', 'zh-tw': 'zh-TW', 'zh-cn': 'zh-CN' };
  var locale = LOCALES[lang] || 'en-US';
  var i18nEl = document.getElementById('page-i18n');
  var I18N = {};
  try { I18N = i18nEl ? JSON.parse(i18nEl.textContent) : {}; } catch (e) { I18N = {}; }
  var COMMON = I18N.common || {};

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  function toast(msg) {
    var el = document.getElementById('ktk-toast');
    if (!el) {
      el = document.createElement('div');
      el.id = 'ktk-toast';
      el.className = 'toast';
      el.setAttribute('role', 'status');
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.classList.add('is-on');
    clearTimeout(el._t);
    el._t = setTimeout(function () { el.classList.remove('is-on'); }, 2200);
  }

  function fallbackCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand('copy'); } catch (e) {}
    document.body.removeChild(ta);
  }

  function copy(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text).catch(function () { fallbackCopy(text); });
    }
    fallbackCopy(text);
    return Promise.resolve();
  }

  function shareOrCopy(data) {
    if (navigator.share) {
      return navigator.share(data).catch(function () {});
    }
    return copy(data.url || data.text || '');
  }

  function fmtWon(n) {
    return '\u20A9' + new Intl.NumberFormat(locale).format(Math.round(n || 0));
  }

  function setQuery(params) {
    var url = new URL(location.href);
    Object.keys(params).forEach(function (k) {
      var v = params[k];
      if (v === '' || v === null || v === undefined) url.searchParams.delete(k);
      else url.searchParams.set(k, v);
    });
    history.replaceState(null, '', url.pathname + '?' + url.searchParams.toString() + url.hash);
    return url.toString();
  }

  window.KTK = {
    lang: lang, locale: locale, t: COMMON, copy: copy, toast: toast,
    share: shareOrCopy, fmtWon: fmtWon, setQuery: setQuery,
    nf: function (n, d) { return new Intl.NumberFormat(locale, d ? { maximumFractionDigits: d } : undefined).format(n); }
  };

  /* language menu */
  var menu = document.getElementById('lang-menu');
  if (menu) {
    document.addEventListener('click', function (ev) {
      if (menu.open && !menu.contains(ev.target)) menu.open = false;
    });
    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && menu.open) menu.open = false;
    });
  }

  /* language choice: remember it for the next visit to "/" */
  $$('.lang-list a').forEach(function (a) {
    a.addEventListener('click', function () {
      var m = (a.getAttribute('href') || '').match(/^\/(en|ja|zh-tw|zh-cn|ko)\//);
      if (!m) return;
      document.cookie = 'ktk_lang=' + m[1] + '; path=/; max-age=31536000; SameSite=Lax';
      try { localStorage.setItem('ktk.lang', m[1]); } catch (e) {}
    });
  });

  /* copy-a-link buttons (guides) */
  $$('[data-copy-url]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      copy(location.href).then(function () {
        toast(COMMON.share_copied || 'Link copied');
        var note = document.getElementById('copy-note');
        if (note) note.textContent = COMMON.share_copied || '';
      });
    });
  });

  /* PWA */
  var banner = document.getElementById('pwa-banner');
  var headBtn = document.getElementById('pwa-install-btn');
  var deferred = null;
  var standalone = window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true;
  var isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) && !window.MSStream;
  var KEY = 'ktk.pwa.dismissed';

  function dismissedRecently() {
    try {
      var t = parseInt(localStorage.getItem(KEY) || '0', 10);
      return Date.now() - t < 14 * 24 * 3600 * 1000;
    } catch (e) { return false; }
  }
  function hideInstall() {
    if (banner) banner.hidden = true;
    if (headBtn) headBtn.hidden = true;
  }
  function showInstall() {
    if (standalone) return;
    if (headBtn) headBtn.hidden = false;
    if (banner && !dismissedRecently()) banner.hidden = false;
  }
  function promptInstall() {
    if (deferred) {
      deferred.prompt();
      deferred.userChoice.then(function () { deferred = null; hideInstall(); });
      return;
    }
    if (isIOS) {
      var sheet = document.getElementById('ios-sheet');
      if (sheet) sheet.hidden = false;
      return;
    }
    showInstall();
  }

  window.addEventListener('beforeinstallprompt', function (ev) {
    ev.preventDefault();
    deferred = ev;
    setTimeout(showInstall, 1200);
  });
  window.addEventListener('appinstalled', function () { hideInstall(); });

  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('/sw.js').catch(function () {});
    });
  }
  if (standalone) hideInstall();
  else if (isIOS) setTimeout(showInstall, 4000);

  var installBtn = document.getElementById('pwa-banner-install');
  if (installBtn) installBtn.addEventListener('click', promptInstall);
  if (headBtn) headBtn.addEventListener('click', promptInstall);
  var later = document.getElementById('pwa-banner-later');
  if (later) later.addEventListener('click', function () {
    if (banner) banner.hidden = true;
    try { localStorage.setItem(KEY, String(Date.now())); } catch (e) {}
  });
  var iosClose = document.getElementById('ios-close');
  if (iosClose) iosClose.addEventListener('click', function () {
    var sheet = document.getElementById('ios-sheet');
    if (sheet) sheet.hidden = true;
  });

  /* expose helpers used by tool scripts */
  window.KTK.getI18N = function () { return I18N; };
})();
