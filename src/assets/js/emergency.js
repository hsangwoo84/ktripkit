/* Emergency & pharmacy: Korean card, hotel line, copy/share, Korean audio. */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  var $ = function (id) { return document.getElementById(id); };

  var dataEl = $('emg-data');
  if (!dataEl) return;
  var DATA = {};
  try { DATA = JSON.parse(dataEl.textContent); } catch (e) { return; }
  var LINES = DATA.lines || [];
  var HOTEL_KEY = 'ktk_hotel';

  var overlay = $('emg-overlay');
  var koEl = $('emg-ko');
  var labelEl = $('emg-label');
  var hotelEl = $('emg-hotel');
  var hotelLine = $('emg-hotel-line');
  var current = null;

  function byKey(k) {
    for (var i = 0; i < LINES.length; i++) if (LINES[i].key === k) return LINES[i];
    return null;
  }

  /* The hotel name is the one thing worth keeping: a visitor types it once. */
  function loadHotel() {
    if (!hotelEl) return '';
    try { return window.localStorage.getItem(HOTEL_KEY) || ''; } catch (e) { return ''; }
  }

  function saveHotel(v) {
    try {
      if (v) window.localStorage.setItem(HOTEL_KEY, v);
      else window.localStorage.removeItem(HOTEL_KEY);
    } catch (e) { /* private mode: the card still works for this visit */ }
  }

  if (hotelEl) {
    hotelEl.value = loadHotel();
    hotelEl.addEventListener('change', function () { saveHotel(hotelEl.value.trim()); });
  }

  function hotelText() {
    var v = hotelEl ? hotelEl.value.trim() : '';
    if (!v) return '';
    return (DATA.hotel || '{hotel}').replace('{hotel}', v);
  }

  function koText() {
    if (!current) return '';
    var out = [current.ko];
    var h = hotelText();
    if (h) out.push(h);
    out.push(DATA.foot || '');
    return out.filter(Boolean).join('\n');
  }

  function renderCard() {
    if (!current) return;
    koEl.textContent = current.ko;
    labelEl.textContent = current.label || '';
    var h = hotelText();
    if (h) {
      hotelLine.textContent = h;
      hotelLine.hidden = false;
    } else {
      hotelLine.hidden = true;
      hotelLine.textContent = '';
    }
  }

  function openCard(key) {
    var line = byKey(key);
    if (!line) return;
    current = line;
    renderCard();
    overlay.hidden = false;
    document.body.classList.add('is-card');
    var b = $('emg-close');
    if (b) b.focus();
  }

  function closeCard() {
    if (!overlay || overlay.hidden) return;
    overlay.hidden = true;
    document.body.classList.remove('is-card');
    if (window.speechSynthesis) window.speechSynthesis.cancel();
    var chip = current ? document.querySelector('[data-line="' + current.key + '"]') : null;
    if (chip) chip.focus();
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-line]'), function (btn) {
    btn.addEventListener('click', function () { openCard(btn.getAttribute('data-line')); });
  });

  var closeBtn = $('emg-close');
  if (closeBtn) closeBtn.addEventListener('click', closeCard);
  if (overlay) overlay.addEventListener('click', function (ev) { if (ev.target === overlay) closeCard(); });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape' && overlay && !overlay.hidden) closeCard();
  });

  var speakBtn = $('emg-speak');
  if (speakBtn) {
    if (!K.speak) {
      speakBtn.hidden = true;
    } else {
      speakBtn.addEventListener('click', function () {
        var speak = K.speak;
        var text = koEl ? koEl.textContent : '';
        if (!text) { if (K.toast) K.toast(ui.empty || ''); return; }
        if (!speak(text)) {
          if (K.toast) K.toast(ui.speak_fail || '');
          speakBtn.hidden = true;
        }
      });
    }
  }

  var copyBtn = $('emg-card-copy');
  if (copyBtn) {
    copyBtn.addEventListener('click', function () {
      K.copy(koText()).then(function () { if (K.toast) K.toast(ui.copied || 'Copied'); });
    });
  }

  var shareBtn = $('emg-share');
  if (shareBtn) {
    shareBtn.addEventListener('click', function () {
      var text = koText();
      if (navigator.share) {
        navigator.share({ title: ui.card_title || 'K-TripKit', text: text, url: location.href }).catch(function () {});
      } else {
        K.copy(location.href).then(function () {
          if (K.toast) K.toast((K.t && K.t.share_copied) || 'Link copied');
        });
      }
    });
  }
})();
