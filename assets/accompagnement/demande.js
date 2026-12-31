/* "Cette formule m'intéresse" form: sends the request to api/formule.php (an email to Me Poughon).
   Nothing is stored in the browser. The page's CSP only allows requests to the site itself. */
(function () {
  'use strict';
  var form = document.getElementById('rv-form');
  if (!form) return;
  var api = form.getAttribute('data-api');
  var err = document.getElementById('rv-err');
  var btn = document.getElementById('rv-send');
  var token = null;
  var NAME_RE = /^\p{L}[\p{L}\p{M} '’-]*$/u;
  var EMAIL_RE = /^[^\s@,;<>"]+@[^\s@,;<>"]+\.[^\s@,;<>".]{2,}$/;

  function post(body) {
    // referrerPolicy: the page is no-referrer, which would send « Origin: null »; the server checks the site's origin.
    return fetch(api, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body),
      credentials: 'same-origin', referrerPolicy: 'same-origin', cache: 'no-store' })
      .then(function (r) { return r.json().catch(function () { return { ok: false, error: 'server' }; }); });
  }
  if (window.fetch) post({ action: 'token' }).then(function (r) { if (r && r.ok) token = { t: r.t, s: r.s }; }).catch(function () {});

  var MSG = {
    name: 'Indiquez votre prénom (lettres seulement).',
    phone: 'Vérifiez votre numéro de téléphone.',
    plan: 'Cochez la formule qui vous intéresse.',
    email: 'Vérifiez votre adresse courriel.',
    consent: 'Cochez la case pour que nous puissions vous répondre.',
    too_fast: 'Un instant, puis réessayez.',
    rate: 'Trop de demandes pour le moment. Écrivez-nous à contact@vpavocat.com.',
    any: 'L\'envoi n\'a pas fonctionné. Écrivez-nous à contact@vpavocat.com.'
  };
  function show(m) { err.textContent = m; err.hidden = false; }
  function mark(id, bad) { var e = document.getElementById(id); if (e) e.setAttribute('aria-invalid', bad ? 'true' : 'false'); }

  // Each plan button preselects its plan in the form.
  Array.prototype.forEach.call(document.querySelectorAll('[data-formule]'), function (a) {
    a.addEventListener('click', function () { form.elements.plan.value = a.getAttribute('data-formule'); });
  });

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    err.hidden = true;
    var name = form.elements.name.value.trim();
    var email = form.elements.email.value.trim();
    var consent = form.elements.consent.checked;
    var badName = !NAME_RE.test(name), badEmail = !EMAIL_RE.test(email);
    mark('rv-name', badName); mark('rv-email', badEmail);
    if (badName) { show(MSG.name); form.elements.name.focus(); return; }
    if (badEmail) { show(MSG.email); form.elements.email.focus(); return; }
    if (!form.elements.plan.value) { show(MSG.plan); return; }
    if (!consent) { show(MSG.consent); return; }
    if (!token) { show(MSG.any); return; }
    btn.disabled = true;
    btn.textContent = 'Envoi…';
    post({ action: 'send', t: token.t, s: token.s, name: name, email: email, plan: form.elements.plan.value, phone: form.elements.phone.value.trim(),
      message: form.elements.message.value, consent: true, website: form.elements.website.value })
      .then(function (r) {
        if (r && r.ok) {
          form.hidden = true;
          document.getElementById('rv-lead').hidden = true;
          document.getElementById('rv-done').hidden = false;
          document.getElementById('rv-done').focus();
          return;
        }
        btn.disabled = false;
        btn.textContent = 'Envoyer ma demande';
        var code = r && r.error;
        show(MSG[code] || MSG.any);
      })
      .catch(function () { btn.disabled = false; btn.textContent = 'Envoyer ma demande'; show(MSG.any); });
  });
})();
