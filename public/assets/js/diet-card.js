/* Korean allergy / diet card: selection, fullscreen card, copy and share. */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  function $(id) { return document.getElementById(id); }

  var dataEl = $('diet-data');
  if (!dataEl) return;
  var DATA = {};
  try { DATA = JSON.parse(dataEl.textContent); } catch (e) { return; }
  var items = DATA.items || [];
  var overlay = $('dc-overlay');
  var listEl = $('dc-card-list');
  var countEl = $('dc-count');
  var severeEl = $('dc-severe');
  var selected = new Set();
  var params = new URLSearchParams(location.search);

  function byKey(k) { return items.filter(function (i) { return i.key === k; })[0]; }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function readUrl() {
    var d = (params.get('d') || '').split(',').filter(Boolean);
    d.forEach(function (k) { if (byKey(k) && !byKey(k).mod) selected.add(k); });
    if (params.get('s') === '1') severeEl.checked = true;
    Array.prototype.forEach.call(document.querySelectorAll('[data-diet]'), function (b) {
      if (selected.has(b.getAttribute('data-diet'))) b.checked = true;
    });
  }

  function saveUrl() {
    if (!K.setQuery) return;
    K.setQuery({ d: Array.from(selected).join(','), s: severeEl.checked ? '1' : '' });
  }

  function updateCount() {
    var n = selected.size + (severeEl.checked ? 1 : 0);
    if (countEl) countEl.textContent = (ui.count || '{n} selected').replace('{n}', n);
  }

  function koText() {
    var lines = [DATA.head];
    selected.forEach(function (k) {
      var it = byKey(k);
      if (it) lines.push('· ' + it.ko);
    });
    if (severeEl.checked) lines.push('· ' + DATA.severe);
    lines.push('감사합니다.');
    return lines.join('\n');
  }

  function renderCard() {
    var html = '';
    selected.forEach(function (k) {
      var it = byKey(k);
      if (!it) return;
      html += '<li><b>' + esc(it.short) + '</b><span>' + esc(it.ko) + '</span><em>' + esc(it.label) + '</em></li>';
    });
    if (severeEl.checked) {
      html += '<li><b>심한 알레르기</b><span>' + esc(DATA.severe) + '</span><em>' + esc((ui.severity || '')) + '</em></li>';
    }
    listEl.innerHTML = html;
  }

  function openCard() {
    if (!selected.size && !severeEl.checked) {
      K.toast && K.toast(ui.empty || '');
      return;
    }
    renderCard();
    overlay.hidden = false;
    document.body.classList.add('is-card');
    var close = $('dc-close');
    if (close) close.focus();
  }
  function closeCard() {
    overlay.hidden = true;
    document.body.classList.remove('is-card');
    if (window.speechSynthesis) window.speechSynthesis.cancel();
    var show = $('dc-show');
    if (show) show.focus();
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-diet]'), function (box) {
    box.addEventListener('change', function () {
      var k = box.getAttribute('data-diet');
      if (box.checked) selected.add(k); else selected.delete(k);
      updateCount && updateCount();
      saveUrl && saveUrl();
    });
  });
  if (severeEl) severeEl.addEventListener('change', function () { updateCount && updateCount(); saveUrl && saveUrl(); });

  var show = $('dc-show'); if (show) show.addEventListener('click', openCard);
  var close = $('dc-close'); if (close) close.addEventListener('click', closeCard);
  if (overlay) overlay.addEventListener('click', function (ev) { if (ev.target === overlay) closeCard(); });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape' && overlay && !overlay.hidden) closeCard();
  });

  function doCopy() {
    if (!selected.size && !severeEl.checked) { K.toast && K.toast(ui.empty || ''); return; }
    K.copy(koText()).then(function () {
      K.toast && K.toast(ui.copied || 'Copied');
    });
  }
  var copyBtn = $('dc-copy'); if (copyBtn) copyBtn.addEventListener('click', doCopy);
  var cardCopy = $('dc-card-copy'); if (cardCopy) cardCopy.addEventListener('click', doCopy);

  /* Read the Korean card aloud — useful when the kitchen would rather listen
     than read, or when you want to hear it before you hand the phone over. */
  var speakBtn = $('dc-card-speak');
  if (speakBtn) {
    if (!K.speak) {
      speakBtn.hidden = true;
    } else {
      speakBtn.addEventListener('click', function () {
        if (!selected.size && !severeEl.checked) { K.toast && K.toast(ui.empty || ''); return; }
        if (!K.speak(koText())) {
          K.toast && K.toast(ui.speak_fail || '');
          speakBtn.hidden = true;
        }
      });
    }
  }

  function doShare() {
    var text = koText();
    if (navigator.share) {
      navigator.share({ title: ui.card_title || 'K-TripKit', text: text, url: location.href }).catch(function () {});
    } else {
      K.copy(location.href).then(function () { K.toast && K.toast((K.t && K.t.share_copied) || 'Link copied'); });
    }
  }
  var shareBtn = $('dc-share'); if (shareBtn) shareBtn.addEventListener('click', doShare);
  var cardShare = $('dc-card-share'); if (cardShare) cardShare.addEventListener('click', doShare);

  readUrl();
  updateCount && updateCount();
})();
