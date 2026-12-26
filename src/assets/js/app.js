/* K-TripKit — shared behaviour: mobile menu, language menu, copy/share, home-screen shortcut. */
(function () {
  'use strict';
  var body = document.body;
  var lang = body.getAttribute('data-lang') || 'en';
  var LOCALES = { en: 'en-US', es: 'es-ES', id: 'id-ID', ja: 'ja-JP', 'zh-tw': 'zh-TW', 'zh-cn': 'zh-CN', ko: 'ko-KR' };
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
    var q = url.searchParams.toString();
    history.replaceState(null, '', url.pathname + (q ? '?' + q : '') + url.hash);
    return url.toString();
  }

  /* Speak a Korean sentence with the device's own voice (cards, phrases).
     Returns false when the browser has no speech synthesis, so the caller can
     hide the button instead of leaving a dead control. */
  function speak(text, langCode) {
    if (!('speechSynthesis' in window) || !window.SpeechSynthesisUtterance) return false;
    var code = langCode || 'ko-KR';
    try {
      var u = new SpeechSynthesisUtterance(String(text));
      u.lang = code;
      u.rate = 0.92;
      u.pitch = 1;
      var voices = window.speechSynthesis.getVoices() || [];
      var want = code.slice(0, 2).toLowerCase();
      for (var i = 0; i < voices.length; i++) {
        if ((voices[i].lang || '').toLowerCase().indexOf(want) === 0) { u.voice = voices[i]; break; }
      }
      window.speechSynthesis.cancel();
      window.speechSynthesis.speak(u);
      return true;
    } catch (e) {
      return false;
    }
  }

  window.KTK = {
    lang: lang, locale: locale, t: COMMON, copy: copy, toast: toast, speak: speak,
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

  /* ---------------- mobile menu (hamburger) ---------------- */
  var navToggle = document.getElementById('nav-toggle');
  var mnav = document.getElementById('mnav');
  function closeMenu() {
    if (!mnav || mnav.hidden) return;
    mnav.hidden = true;
    if (navToggle) {
      navToggle.setAttribute('aria-expanded', 'false');
      navToggle.classList.remove('is-on');
    }
  }
  function openMenu() {
    if (!mnav) return;
    mnav.hidden = false;
    if (navToggle) {
      navToggle.setAttribute('aria-expanded', 'true');
      navToggle.classList.add('is-on');
    }
  }
  if (navToggle && mnav) {
    navToggle.addEventListener('click', function () {
      if (mnav.hidden) openMenu(); else closeMenu();
    });
    document.addEventListener('click', function (ev) {
      if (mnav.hidden) return;
      if (mnav.contains(ev.target) || navToggle.contains(ev.target)) return;
      closeMenu();
    });
    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') closeMenu();
    });
    mnav.addEventListener('click', function (ev) {
      if (ev.target.closest('a')) closeMenu();
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 900) closeMenu();
    });
  }

  /* ---------------- bottom tab bar: "more" sheet ---------------- */
  var moreTab = document.getElementById('more-tab');
  var moreSheet = document.getElementById('more-sheet');
  function closeMore() {
    if (!moreSheet || moreSheet.hidden) return;
    moreSheet.hidden = true;
    document.body.classList.remove('is-more');
    if (moreTab) moreTab.setAttribute('aria-expanded', 'false');
  }
  function openMore() {
    if (!moreSheet) return;
    moreSheet.hidden = false;
    document.body.classList.add('is-more');
    if (moreTab) moreTab.setAttribute('aria-expanded', 'true');
  }
  if (moreTab && moreSheet) {
    moreTab.addEventListener('click', function () {
      if (moreSheet.hidden) openMore(); else closeMore();
    });
    moreSheet.addEventListener('click', function (ev) {
      if (ev.target === moreSheet || ev.target.hasAttribute('data-more-close') || ev.target.closest('a')) closeMore();
    });
    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') closeMore();
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 768) closeMore();
    });
  }

  /* ---------------- home-screen shortcut ----------------
   * Hybrid: when the browser offers its own install prompt (Chrome, Edge,
   * Samsung Internet 21+), one tap on any shortcut button opens that prompt and
   * nothing has to be read. Where no prompt exists (iOS Safari, in-app
   * browsers, older or locked-down browsers) the same button opens the 2-step
   * guide for the device the visitor is actually on.
   */
  var banner = document.getElementById('pwa-banner');
  var bannerBtn = document.getElementById('pwa-banner-install');
  var bannerBody = document.getElementById('pwa-banner-body');
  var headBtn = document.getElementById('pwa-install-btn');
  var menuAdd = document.getElementById('mnav-add');
  var sheet = document.getElementById('add-sheet');
  var PWA = {};
  try { PWA = JSON.parse((document.getElementById('pwa-i18n') || {}).textContent || '{}'); } catch (e) { PWA = {}; }
  var DEVICES = PWA.devices || {};
  var DEVICE_ORDER = ['samsung', 'android', 'ios', 'inapp', 'desktop'];
  var standalone = window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true;
  var ua = navigator.userAgent || '';
  var isIOS = /iPad|iPhone|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var isAndroid = /Android/i.test(ua);
  var isSamsung = /SamsungBrowser/i.test(ua);
  var inApp = /KAKAOTALK|Instagram|FBAN|FBAV|NAVER\(|DaumApps|\bLine\//i.test(ua);
  var KEY = 'ktk.pwa.dismissed';
  var deferredPrompt = null;

  /* The browser's own install prompt, once captured. A captured event can be
   * used only once, and iOS Safari / in-app browsers never fire it — a stray
   * event there (emulation, a wrapper browser) is not a one-tap we can trust. */
  function canPrompt() {
    return !!deferredPrompt && !isIOS && !inApp;
  }

  function syncShortcutLabels() {
    var oneTap = canPrompt();
    if (bannerBtn) {
      bannerBtn.textContent = oneTap ? (PWA.add || 'Add to home screen') : (PWA.how || 'Show me how');
    }
    if (bannerBody) {
      bannerBody.textContent = oneTap ? (PWA.body_prompt || PWA.body || '') : (PWA.body || '');
    }
  }

  function detectDevice() {
    if (inApp) return 'inapp';
    if (isSamsung) return 'samsung';
    if (isAndroid) return 'android';
    if (isIOS) return 'ios';
    return 'desktop';
  }

  function dismissedRecently() {
    try {
      var t = parseInt(localStorage.getItem(KEY) || '0', 10);
      return Date.now() - t < 14 * 24 * 3600 * 1000;
    } catch (e) { return false; }
  }
  function hideShortcut() {
    if (banner) banner.hidden = true;
    if (headBtn) headBtn.hidden = true;
  }
  function showShortcut() {
    if (standalone) return;
    syncShortcutLabels();
    if (headBtn) headBtn.hidden = false;
    if (banner && !dismissedRecently()) banner.hidden = false;
  }

  var sheetTrigger = null;
  function stepsHtml(key) {
    var d = DEVICES[key] || DEVICES.android || {};
    var out = '';
    (d.steps || []).forEach(function (s, i) {
      out += '<li><span class="add-step-n" aria-hidden="true">' + (i + 1) + '</span><span>' + s + '</span></li>';
    });
    return out;
  }
  function tabsHtml(current) {
    var out = '';
    DEVICE_ORDER.forEach(function (key) {
      if (!DEVICES[key]) return;
      out += '<button type="button" role="tab" data-device="' + key + '" aria-selected="' +
        (key === current ? 'true' : 'false') + '" class="' + (key === current ? 'is-on' : '') + '">' +
        DEVICES[key].label + '</button>';
    });
    return out;
  }
  function renderDevice(key) {
    var d = DEVICES[key] || DEVICES.android || {};
    var kicker = document.getElementById('add-kicker');
    var list = document.getElementById('add-steps');
    var note = document.getElementById('add-note');
    var tabs = document.getElementById('add-tabs');
    if (kicker) kicker.textContent = d.kicker || '';
    if (list) list.innerHTML = stepsHtml(key);
    if (note) note.textContent = d.note || '';
    if (tabs) {
      tabs.innerHTML = tabsHtml(key);
      tabs.setAttribute('data-current', key);
    }
  }
  function openSheet(trigger) {
    if (!sheet) return;
    sheetTrigger = trigger || null;
    renderDevice(detectDevice());
    sheet.hidden = false;
    document.body.classList.add('is-sheet');
    var close = document.getElementById('add-close');
    if (close) close.focus();
  }
  function closeSheet() {
    if (!sheet || sheet.hidden) return;
    sheet.hidden = true;
    document.body.classList.remove('is-sheet');
    if (sheetTrigger && sheetTrigger.focus) sheetTrigger.focus();
  }

  /* Keep the browser's prompt instead of letting it pop over the page, so it
   * appears exactly when the visitor taps a shortcut button. */
  window.addEventListener('beforeinstallprompt', function (ev) {
    ev.preventDefault();
    if (isIOS || inApp) return;
    deferredPrompt = ev;
    syncShortcutLabels();
  });
  window.addEventListener('appinstalled', function () {
    deferredPrompt = null;
    hideShortcut();
  });

  /* Where the tap goes: the one-tap prompt when the browser has one, the
   * device guide otherwise. ga.js turns the event into shortcut_save_click. */
  function noteShortcut(placement, mode) {
    try {
      document.dispatchEvent(new CustomEvent('ktk:shortcut', {
        detail: { placement: placement, mode: mode }
      }));
    } catch (e) {}
  }

  function fireShortcut(placement, trigger) {
    if (!canPrompt()) {
      noteShortcut(placement, 'sheet');
      openSheet(trigger);
      return;
    }
    var prompt = deferredPrompt;
    deferredPrompt = null;
    noteShortcut(placement, 'prompt');
    syncShortcutLabels();
    try { prompt.prompt(); } catch (e) { openSheet(trigger); return; }
    Promise.resolve(prompt.userChoice).then(function (choice) {
      if ((choice && choice.outcome) === 'accepted') {
        hideShortcut();
      } else if (banner) {
        banner.hidden = true;
      }
    }).catch(function () {});
  }

  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('/sw.js').catch(function () {});
    });
  }
  if (standalone) hideShortcut();
  else setTimeout(showShortcut, 4500);

  if (bannerBtn) bannerBtn.addEventListener('click', function () { fireShortcut('banner', bannerBtn); });
  if (headBtn) headBtn.addEventListener('click', function () { fireShortcut('head', headBtn); });
  if (menuAdd) menuAdd.addEventListener('click', function () {
    closeMenu();
    fireShortcut('menu', menuAdd);
  });
  var moreInstall = document.getElementById('more-install');
  if (moreInstall) moreInstall.addEventListener('click', function () {
    closeMore();
    fireShortcut('more', moreInstall);
  });
  var later = document.getElementById('pwa-banner-later');
  if (later) later.addEventListener('click', function () {
    if (banner) banner.hidden = true;
    try { localStorage.setItem(KEY, String(Date.now())); } catch (e) {}
  });
  var addClose = document.getElementById('add-close');
  if (addClose) addClose.addEventListener('click', closeSheet);
  var addTabs = document.getElementById('add-tabs');
  if (addTabs) addTabs.addEventListener('click', function (ev) {
    var tab = ev.target.closest('[data-device]');
    if (tab) renderDevice(tab.getAttribute('data-device'));
  });
  if (sheet) sheet.addEventListener('click', function (ev) {
    if (ev.target === sheet || ev.target.hasAttribute('data-sheet-close')) closeSheet();
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape' && sheet && !sheet.hidden) closeSheet();
  });

  /* Search: Ctrl/Cmd+K (or "/" outside a field) opens this language's search
     page. The search page itself handles "/" by focusing its input. */
  if (body.getAttribute('data-page') !== 'search') {
    document.addEventListener('keydown', function (ev) {
      var el = document.activeElement;
      var tag = el && el.tagName ? el.tagName : '';
      if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (el && el.isContentEditable)) return;
      var cmdK = (ev.ctrlKey || ev.metaKey) && !ev.altKey && (ev.key === 'k' || ev.key === 'K');
      var slash = ev.key === '/' && !ev.ctrlKey && !ev.metaKey && !ev.altKey;
      if (cmdK || slash) {
        ev.preventDefault();
        location.href = '/' + lang + '/search/';
      }
    });
  }

  /* expose helpers used by tool scripts */
  window.KTK.getI18N = function () { return I18N; };
})();
