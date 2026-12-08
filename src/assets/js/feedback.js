/* Private 1:1 feedback form. Falls back to email when no backend is connected. */
(function () {
  'use strict';
  var K = window.KTK || {};
  var I = (K.getI18N && K.getI18N()) || {};
  var ui = I.ui || {};
  function $(id) { return document.getElementById(id); }
  var form = $('feedback-form');
  if (!form) return;
  var status = $('fb-status');
  var submit = $('fb-submit');
  var EMAIL = 'hsangwoo84@gmail.com';

  function statusText(text, kind, link) {
    status.innerHTML = '';
    status.textContent = text;
    status.className = 'form-status' + (kind ? ' is-' + kind : '');
    if (link) {
      status.appendChild(document.createTextNode(' '));
      var a = document.createElement('a');
      a.href = link;
      a.textContent = ui.mail || EMAIL;
      status.appendChild(a);
    }
  }

  function mailto(type, message) {
    var subject = '[K-TripKit] ' + type;
    var body = message + '\n\n—\nlang: ' + (I.lang || '') + '\npage: ' + location.href;
    return 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  }

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var typeEl = form.querySelector('input[name="fb-type"]:checked');
    var type = typeEl ? typeEl.value : 'other';
    var message = ($('fb-message').value || '').trim();
    var email = ($('fb-email').value || '').trim();
    var lang = $('fb-lang').value;
    var trap = $('fb-website').value;

    if (message.length < 10) {
      statusText(ui.error || 'Please add more detail.', 'error');
      $('fb-message').focus();
      return;
    }
    if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      statusText(ui.error_email || 'Please check the email address.', 'error');
      $('fb-email').focus();
      return;
    }
    submit.disabled = true;
    statusText(ui.sending || 'Sending…', '');

    fetch('/api/feedback', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ type: type, message: message, email: email, lang: lang, website: trap })
    }).then(function (res) {
      return res.json().then(function (data) { return { ok: res.ok, data: data }; });
    }).then(function (r) {
      if (r.ok && r.data && r.data.ok) {
        form.reset();
        statusText(ui.success || 'Thank you.', 'ok');
        document.dispatchEvent(new CustomEvent('ktk:feedback', {
          detail: { type: type, result: 'stored' }
        }));
        return;
      }
      throw r.data || {};
    }).catch(function () {
      statusText(ui.fallback || 'Please email us directly.', 'error', mailto(type, message));
    }).then(function () {
      submit.disabled = false;
    });
  });
})();
