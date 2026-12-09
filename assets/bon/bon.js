/* Gift-voucher questionnaire. Questions: window.BON_Q (assets/bon/questions.js, generated). The answers stay in this tab
 * (sessionStorage, erased when the tab closes or after sending). The only request goes to api/audit-bon.php. */
(function () {
  'use strict';
  var root = document.getElementById('bon');
  var Q = window.BON_Q;
  if (!root || !Q) return;
  var API = root.getAttribute('data-api');
  var EMAIL = root.getAttribute('data-email');
  var PRIVACY = root.getAttribute('data-privacy') || '/confidentialite/';
  var KEY = 'bon-questionnaire-v1';
  var state = { step: 0, answers: {}, consent: false };
  var tok = null;
  var sending = false;

  try {
    var saved = JSON.parse(sessionStorage.getItem(KEY) || 'null');
    if (saved && typeof saved === 'object') {
      state.answers = saved.answers || {};
      state.step = Math.min(Math.max(0, saved.step | 0), Q.steps.length - 1);
    }
  } catch (e) { /* storage blocked: the form still works */ }

  function save() {
    try { sessionStorage.setItem(KEY, JSON.stringify({ step: state.step, answers: state.answers })); } catch (e) { /* ignore */ }
  }
  function clearSaved() { try { sessionStorage.removeItem(KEY); } catch (e) { /* ignore */ } }

  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === 'text') n.textContent = attrs[k];
      else if (k === 'class') n.className = attrs[k];
      else n.setAttribute(k, attrs[k]);
    });
    (kids || []).forEach(function (c) { if (c) n.appendChild(c); });
    return n;
  }

  function visible(q) {
    if (!q.showIf) return true;
    var v = state.answers[q.showIf.id];
    return typeof v === 'string' && q.showIf['in'].indexOf(v) !== -1;
  }
  function validEmail(s) { return /^[^\s@,;<>"]+@[^\s@,;<>"]+\.[^\s@,;<>"]{2,}$/.test(s) && s.length <= 254; }

  function fetchToken() {
    return fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ action: 'token' }), credentials: 'omit' })
      .then(function (r) { return r.json(); })
      .then(function (j) { if (j && j.ok) tok = { t: j.t, s: j.s }; })
      .catch(function () { tok = null; });
  }

  function errorsFor(step) {
    var errs = {};
    step.questions.forEach(function (q) {
      if (!visible(q)) return;
      var v = (state.answers[q.id] || '').trim();
      if (!v) errs[q.id] = 'Cette réponse est requise.';
      else if (q.type === 'email' && !validEmail(v)) errs[q.id] = 'Indiquez une adresse courriel valide.';
    });
    return errs;
  }

  function field(q, err) {
    var id = 'q-' + q.id;
    var wrap = el('div', { class: 'ik-f wide', 'data-q': q.id });
    var describedBy = [];
    var hintId = id + '-hint', errId = id + '-err';
    var hint = q.hint ? el('p', { class: 'ik-hint', id: hintId, text: q.hint }) : null;
    if (hint) describedBy.push(hintId);
    var errNode = err ? el('p', { class: 'ik-err', id: errId, role: 'alert', text: err }) : null;
    if (errNode) describedBy.push(errId);
    var val = state.answers[q.id] || '';
    if (q.type === 'choice') {
      var fs = el('fieldset', { class: 'ik-radios bon-options' });
      var lg = el('legend', { class: 'ik-label', text: q.label });
      fs.appendChild(lg);
      if (err) fs.setAttribute('aria-invalid', 'true');
      if (describedBy.length) fs.setAttribute('aria-describedby', describedBy.join(' '));
      var list = el('div', { class: 'bon-opts' });
      q.options.forEach(function (o, i) {
        var rid = id + '-' + i;
        var inp = el('input', { type: 'radio', name: id, id: rid, value: o });
        if (val === o) inp.checked = true;
        inp.addEventListener('change', function () { state.answers[q.id] = o; save(); refreshConditionals(); });
        list.appendChild(el('label', { class: 'bon-opt', 'for': rid }, [inp, el('span', { text: o })]));
      });
      fs.appendChild(list);
      wrap.appendChild(fs);
    } else {
      wrap.appendChild(el('label', { class: 'ik-label', 'for': id, text: q.label }));
      var inp2;
      if (q.type === 'textarea') inp2 = el('textarea', { id: id, rows: '4', maxlength: '1500' });
      else inp2 = el('input', { id: id, type: q.type === 'email' ? 'email' : 'text', maxlength: q.type === 'email' ? '254' : '300' });
      if (q.type === 'email') { inp2.setAttribute('autocomplete', 'email'); inp2.setAttribute('inputmode', 'email'); inp2.setAttribute('autocapitalize', 'none'); }
      if (q.id === 'nom') inp2.setAttribute('autocomplete', 'name');
      inp2.value = val;
      if (err) inp2.setAttribute('aria-invalid', 'true');
      if (describedBy.length) inp2.setAttribute('aria-describedby', describedBy.join(' '));
      inp2.addEventListener('input', function () { state.answers[q.id] = inp2.value; save(); });
      wrap.appendChild(inp2);
    }
    if (hint) wrap.appendChild(hint);
    if (errNode) wrap.appendChild(errNode);
    return wrap;
  }

  var holder = null;
  function refreshConditionals() {
    // Re-draw the current step (keeps answers) so that questions shown only for some answers appear or disappear.
    var y = window.scrollY;
    render(null, true);
    window.scrollTo(0, y);
  }

  function render(errs, keepFocus) {
    errs = errs || {};
    var step = Q.steps[state.step];
    var last = state.step === Q.steps.length - 1;
    root.textContent = '';
    var pct = Math.round(((state.step + 1) / Q.steps.length) * 100);
    var bar = el('span', {});
    bar.style.width = pct + '%'; // CSSOM, allowed by the page's CSP (a style attribute is not)
    var prog = el('div', { class: 'bon-progress', role: 'group', 'aria-label': 'Progression' }, [
      el('p', { class: 'bon-step-label', text: 'Étape ' + (state.step + 1) + ' sur ' + Q.steps.length }),
      el('div', { class: 'bon-bar', 'aria-hidden': 'true' }, [bar])
    ]);
    var card = el('div', { class: 'ik-card' });
    var h2 = el('h2', { tabindex: '-1', text: step.title });
    card.appendChild(h2);
    if (step.lead) card.appendChild(el('p', { class: 'ik-lead', text: step.lead }));
    step.questions.forEach(function (q) { if (visible(q)) card.appendChild(field(q, errs[q.id])); });

    if (last) {
      var cid = 'bon-consent';
      var cb = el('input', { type: 'checkbox', id: cid });
      cb.checked = !!state.consent;
      cb.addEventListener('change', function () { state.consent = cb.checked; });
      var a = el('a', { href: PRIVACY, target: '_blank', rel: 'noopener', text: 'politique de confidentialité' });
      var lab = el('label', { 'for': cid, class: 'bon-consent' }, [cb, el('span', {}, [
        document.createTextNode('J’accepte que mes réponses soient envoyées par courriel à Me Poughon pour établir mon audit (voir la '), a, document.createTextNode(').')])]);
      card.appendChild(lab);
      if (errs.__consent) card.appendChild(el('p', { class: 'ik-err', role: 'alert', text: errs.__consent }));
      card.appendChild(el('div', { class: 'bon-hp', 'aria-hidden': 'true' }, [el('label', { 'for': 'bon-website', text: 'Ne pas remplir' }), el('input', { id: 'bon-website', name: 'website', tabindex: '-1', autocomplete: 'off' })]));
    }
    var nav = el('div', { class: 'bon-nav' });
    if (state.step > 0) {
      var back = el('button', { type: 'button', class: 'btn btn-ghost', text: 'Retour' });
      back.addEventListener('click', function () { state.step--; save(); render(); focusTop(); });
      nav.appendChild(back);
    }
    var next = el('button', { type: 'button', class: 'btn btn-primary btn-lg', text: last ? 'Envoyer mes réponses' : 'Continuer' });
    next.addEventListener('click', function () { last ? submit(next) : advance(); });
    nav.appendChild(next);
    card.appendChild(nav);
    if (errs.__server) card.appendChild(el('p', { class: 'ik-err bon-server', role: 'alert', text: errs.__server }));
    root.appendChild(prog);
    root.appendChild(card);
    holder = h2;
    if (!keepFocus) { /* focus handled by focusTop */ }
  }

  function focusTop() {
    root.scrollIntoView({ block: 'start' });
    if (holder) holder.focus({ preventScroll: true });
  }

  function advance() {
    var errs = errorsFor(Q.steps[state.step]);
    if (Object.keys(errs).length) { render(errs); var f = root.querySelector('[aria-invalid="true"]'); if (f) f.focus(); return; }
    state.step++; save(); render(); focusTop();
  }

  var MSG = {
    rate: 'Trop de tentatives. Patientez un peu, puis réessayez.',
    too_fast: 'Un instant, puis réessayez dans quelques secondes.',
    expired: 'La page est restée ouverte trop longtemps. Rechargez-la : vos réponses sont conservées dans cet onglet.',
    token: 'La session a expiré. Rechargez la page : vos réponses sont conservées dans cet onglet.',
    send: 'L’envoi n’a pas fonctionné. Vos réponses sont conservées : réessayez, ou écrivez-nous à ' + EMAIL + '.',
    invalid: 'Certaines réponses sont incomplètes. Vérifiez les étapes précédentes.'
  };

  function submit(btn) {
    if (sending) return;
    var errs = errorsFor(Q.steps[state.step]);
    if (!state.consent) errs.__consent = 'Cochez la case pour envoyer vos réponses.';
    if (Object.keys(errs).length) { render(errs); var f = root.querySelector('[aria-invalid="true"]') || root.querySelector('.ik-err'); if (f && f.focus) f.focus(); return; }
    // Every step must be complete, in case a previous answer changed which questions are shown.
    for (var i = 0; i < Q.steps.length; i++) {
      if (Object.keys(errorsFor(Q.steps[i])).length) { state.step = i; save(); render(errorsFor(Q.steps[i])); focusTop(); return; }
    }
    var hp = document.getElementById('bon-website');
    var out = {};
    Q.steps.forEach(function (s) { s.questions.forEach(function (q) { if (visible(q)) out[q.id] = (state.answers[q.id] || '').trim(); }); });
    sending = true; btn.disabled = true; btn.textContent = 'Envoi en cours…';
    var go = tok ? Promise.resolve() : fetchToken();
    go.then(function () {
      if (!tok) throw new Error('token');
      return fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, credentials: 'omit',
        body: JSON.stringify({ action: 'send', t: tok.t, s: tok.s, answers: out, consent: true, website: hp ? hp.value : '' }) });
    }).then(function (r) { return r.json(); }).then(function (j) {
      sending = false;
      if (j && j.ok) { clearSaved(); done(out.courriel); return; }
      var e = {}; e.__server = MSG[(j && j.error) || 'send'] || MSG.send; if (j && (j.error === 'token' || j.error === 'expired')) tok = null;
      render(e);
    }).catch(function () {
      sending = false; tok = null;
      var e = {}; e.__server = MSG.send; render(e);
    });
  }

  function done(mail) {
    root.textContent = '';
    var card = el('div', { class: 'ik-card bon-done' }, [
      el('h2', { tabindex: '-1', text: 'Merci, vos réponses sont envoyées' }),
      el('p', { text: 'Me Poughon analyse personnellement votre profil. Vous recevrez votre audit écrit à ' + mail + ' sous 48 heures ouvrables.' }),
      el('p', { class: 'ik-hint', text: 'Un courriel de confirmation vient de vous être envoyé (pensez à vérifier vos courriels indésirables). Vous pouvez fermer cette page.' })
    ]);
    root.appendChild(card);
    holder = card.querySelector('h2');
    focusTop();
  }

  render();
  fetchToken();
})();
