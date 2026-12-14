/* Korean numbers: an amount in, the spoken Korean out, its unit pieces, a card. */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  function $(id) { return document.getElementById(id); }

  var input = $('num-amount');
  if (!input) return;
  var outKo = $('num-ko');
  var outParts = $('num-parts');
  var overlay = $('num-overlay');
  var cardKo = $('num-card-ko');
  var cardNum = $('num-card-num');

  /* Sino-Korean numerals: the set money, phone numbers and dates use. */
  var DIG = ['', '일', '이', '삼', '사', '오', '육', '칠', '팔', '구'];
  var UNIT4 = ['', '십', '백', '천'];
  var BIG = ['', '만', '억', '조'];
  var MAX = 999_999_999;

  /* One four-digit group, said the way a counter says it: 일 is dropped before
     a unit (천, not 일천; 백십일, not 일백일십일). */
  function group4(n) {
    var s = String(n), out = '';
    for (var i = 0; i < s.length; i++) {
      var d = +s[i];
      if (!d) continue;
      var unit = UNIT4[s.length - 1 - i];
      if (!(d === 1 && unit)) out += DIG[d];
      out += unit;
    }
    return out;
  }

  function groups(n) {
    var out = [], i = 0;
    while (n > 0) {
      var g = n % 10000;
      if (g) {
        /* 10,000 is said 만, but 100,000,000 is 일억, not 억. */
        var head = g === 1 ? (i === 1 ? '' : '일') : group4(g);
        out.push({ ko: head + BIG[i], value: g * Math.pow(10000, i) });
      }
      n = Math.floor(n / 10000);
      i += 1;
    }
    return out.reverse();
  }

  function readKo(n) {
    if (n === 0) return '영';
    return groups(n).map(function (g) { return g.ko; }).join(' ');
  }

  var current = 0;
  var fmt = function (n) { return '₩' + new Intl.NumberFormat(K.locale || 'en-US').format(n); };

  function parseAmount(raw) {
    var digits = String(raw || '').replace(/[^0-9]/g, '');
    if (!digits) return null;
    var n = parseInt(digits, 10);
    if (!isFinite(n) || n > MAX) return null;
    return Math.min(n, MAX);
  }

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function render() {
    var n = parseAmount(input.value);
    if (n === null) {
      current = 0;
      outKo.textContent = ui.empty || '';
      outKo.classList.add('is-empty');
      outParts.innerHTML = '';
      return;
    }
    current = n;
    var ko = readKo(n);
    outKo.classList.remove('is-empty');
    outKo.textContent = ko + ' 원';
    outParts.innerHTML = groups(n).map(function (g) {
      return '<span>' + esc(g.ko) + ' · ' + new Intl.NumberFormat(K.locale || 'en-US').format(g.value) + '</span>';
    }).join('');
    if (K.setQuery) K.setQuery({ n: n === 25000 ? '' : String(n) });
  }

  function koText() {
    return current ? readKo(current) + ' 원' : '';
  }

  /* The field formats itself as digits: type 25000, read 25,000. No value is
     rewritten on focus, so editing mid-string never jumps the caret. */
  input.addEventListener('input', function () {
    var n = parseAmount(input.value);
    if (n !== null) input.value = new Intl.NumberFormat(K.locale || 'en-US').format(n);
    render();
  });

  Array.prototype.forEach.call(document.querySelectorAll('.num-chips [data-amount]'), function (b) {
    b.addEventListener('click', function () {
      input.value = b.getAttribute('data-amount');
      render();
      input.focus();
    });
  });

  /* ---- fullscreen card ---- */
  function openCard() {
    if (!current) { K.toast && K.toast(ui.empty || ''); return; }
    if (cardKo) cardKo.textContent = koText();
    if (cardNum) cardNum.textContent = fmt(current);
    overlay.hidden = false;
    document.body.classList.add('is-card');
    var close = $('num-close');
    if (close) close.focus();
  }

  function closeCard() {
    overlay.hidden = true;
    document.body.classList.remove('is-card');
    if (window.speechSynthesis) window.speechSynthesis.cancel();
    var show = $('num-show');
    if (show) show.focus();
  }

  var show = $('num-show'); if (show) show.addEventListener('click', openCard);
  var close = $('num-close'); if (close) close.addEventListener('click', closeCard);
  if (overlay) overlay.addEventListener('click', function (ev) { if (ev.target === overlay) closeCard(); });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape' && overlay && !overlay.hidden) closeCard();
  });

  function doCopy() {
    if (!current) { K.toast && K.toast(ui.empty || ''); return; }
    K.copy(koText()).then(function () { K.toast && K.toast(ui.copied || 'Copied'); });
  }
  var copyBtn = $('num-copy'); if (copyBtn) copyBtn.addEventListener('click', doCopy);
  var cardCopy = $('num-card-copy'); if (cardCopy) cardCopy.addEventListener('click', doCopy);

  function doSpeak(btn) {
    if (!current) { K.toast && K.toast(ui.empty || ''); return; }
    if (!K.speak || !K.speak(koText(), 'ko-KR')) {
      K.toast && K.toast(ui.speak_fail || '');
      if (btn) btn.hidden = true;
    }
  }
  var speakBtn = $('num-speak');
  var cardSpeak = $('num-card-speak');
  [speakBtn, cardSpeak].forEach(function (b) {
    if (!b) return;
    if (!K.speak) { b.hidden = true; return; }
    b.addEventListener('click', function () { doSpeak(b); });
  });

  /* deep link: /tools/korean-numbers/?n=4800 */
  var params = new URLSearchParams(location.search);
  var fromUrl = parseAmount(params.get('n'));
  if (fromUrl) input.value = String(fromUrl);
  var start = parseAmount(input.value);
  if (start !== null) input.value = new Intl.NumberFormat(K.locale || 'en-US').format(start);
  render();
})();
