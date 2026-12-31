/* Outil « Quel programme ? »: engine. Builds the questionnaire and the results from window.QP_DATA (programmes.js),
 * entirely in the visitor's browser. No text lives here: every wording is in programmes.js.
 *
 * The answers stay in the browser (no storage, not even localStorage). The only requests go to the site's own
 * api/resultats.php (page CSP connect-src 'self'): a signed timestamp when the tool loads (anti-spam), then, only if the
 * visitor fills the form under the results and asks for it, the first name, email, consents, the piste and tip IDs and the
 * answer codes, so the server emails the results. Nothing is stored there. The mailto: buttons stay as alternatives.
 */
(function () {
  'use strict';
  var root = document.getElementById('qp');
  var D = window.QP_DATA;
  if (!root || !D) return;

  var lang = root.dataset.lang === 'en' ? 'en' : 'fr';
  var U = D.ui[lang];
  var answers = {};
  var stepIndex = 0;
  var uid = 0;

  function tr(o) { return o == null ? '' : (typeof o === 'string' ? o : (o[lang] || o.fr || '')); }
  function el(tag, attrs, children) {
    var e = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === 'text') e.textContent = attrs[k];
      else if (k === 'className') e.className = attrs[k];
      else if (attrs[k] !== false && attrs[k] != null) e.setAttribute(k, attrs[k] === true ? '' : attrs[k]);
    });
    (children || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return e;
  }
  function clear() { while (root.firstChild) root.removeChild(root.firstChild); }

  // Live region for screen readers (step changes, results).
  var live = el('p', { className: 'sr-only', 'aria-live': 'polite' });
  function announce(text) { live.textContent = ''; setTimeout(function () { live.textContent = text; }, 50); }

  /* The cleaned profile: answers of visible steps and questions only, read in order (a later question's visibility
     depends on earlier answers, e.g. « statut » only when « au Canada »). */
  function shown(item, p) { return !item.show || item.show(p); }
  // Each thing is asked once (owner, 2026-12-31): the ranges used by the rules come from the exact answers.
  var DERIVED = ['age', 'exp', 'expWhere', 'province'];
  function derive(p) {
    if (p.ageExact) { var a = +p.ageExact; p.age = a < 18 ? 'u18' : a <= 29 ? '18-29' : a <= 35 ? '30-35' : a <= 44 ? '36-44' : '45+'; }
    if (p.expCan && p.expFor) {
      var can = p.expCan !== 'none', abroad = p.expFor !== 'none', years = (+p.expCan || 0) + (+p.expFor || 0);
      p.exp = !can && !abroad ? 'none' : years === 0 ? 'lt1' : years <= 2 ? '1-2' : '3+';
      if (can || abroad) p.expWhere = can && abroad ? 'both' : can ? 'canada' : 'abroad';
    }
    if (p.provinceName) p.province = p.provinceName === 'qc' || p.provinceName === 'any' ? p.provinceName : 'out';
  }
  function profile() {
    var p = {};
    D.steps.forEach(function (s) {
      if (!shown(s, p)) return;
      s.questions.forEach(function (q) {
        if (shown(q, p) && answers[q.id] !== undefined) { p[q.id] = answers[q.id]; derive(p); }
      });
    });
    return p;
  }
  function visibleSteps() {
    var p = profile();
    return D.steps.filter(function (s) { return shown(s, p); });
  }
  function options(q, p) { return q.options.filter(function (o) { return shown(o, p); }); }

  function answered(q) {
    var v = answers[q.id];
    return q.type === 'checkbox' ? !!(v && v.length) : v !== undefined && v !== '';
  }

  /* ---------- Start screen ---------- */
  function renderStart() {
    clear();
    var card = el('div', { className: 'qp-card qp-start' }, [
      el('h2', { text: U.startTitle, tabindex: '-1' }),
      el('ul', { className: 'qp-points' }, U.startPoints.map(function (t) { return el('li', { text: t }); })),
      el('p', { className: 'qp-privacy', text: U.privacy }),
      el('p', { className: 'qp-fine', text: U.startNote })
    ]);
    var start = el('button', { type: 'button', className: 'btn btn-primary btn-lg', text: U.start });
    start.addEventListener('click', function () { stepIndex = 0; renderStep(true); });
    card.appendChild(el('div', { className: 'qp-nav' }, [start]));
    root.appendChild(card);
    root.appendChild(live);
  }

  /* ---------- Questions ---------- */
  function questionBlock(q, p) {
    var id = 'qp-' + q.id;
    var errId = id + '-err';
    var hintId = q.hint ? id + '-hint' : null;
    var describedBy = [hintId, errId].filter(Boolean).join(' ');
    var wrap;
    if (q.type === 'select') {
      var sel = el('select', { id: id, name: q.id, 'aria-describedby': describedBy });
      sel.appendChild(el('option', { value: '', text: U.choose }));
      options(q, p).forEach(function (o) {
        sel.appendChild(el('option', { value: o.v, text: tr(o), selected: answers[q.id] === o.v }));
      });
      sel.addEventListener('change', function () { setAnswer(q, sel.value || undefined); });
      wrap = el('div', { className: 'qp-q', 'data-q': q.id }, [
        el('label', { className: 'qp-label', 'for': id, text: tr(q.label) }), sel]);
    } else {
      var multi = q.type === 'checkbox';
      var fs = el('fieldset', { className: 'qp-q qp-group' + (q.type === 'levels' ? ' qp-levels' : ''), 'data-q': q.id, 'aria-describedby': describedBy });
      fs.appendChild(el('legend', { className: 'qp-label', text: tr(q.label) }));
      var list = el('div', { className: 'qp-opts' });
      options(q, p).forEach(function (o) {
        var cur = answers[q.id];
        var checked = multi ? !!(cur && cur.indexOf(o.v) !== -1) : cur === o.v;
        var input = el('input', { type: multi ? 'checkbox' : 'radio', name: q.id, id: id + '-' + (++uid), value: String(o.v), checked: checked });
        input.addEventListener('change', function () {
          if (!multi) return setAnswer(q, o.v);
          var vals = (answers[q.id] || []).slice();
          if (input.checked) {
            if (o.exclusive) vals = [o.v];
            else { vals = vals.filter(function (v) { return !q.options.some(function (x) { return x.exclusive && x.v === v; }); }); vals.push(o.v); }
          } else vals = vals.filter(function (v) { return v !== o.v; });
          // Keep the boxes in step with the exclusive « none » choice.
          list.querySelectorAll('input').forEach(function (box) { box.checked = vals.indexOf(box.value) !== -1; });
          setAnswer(q, vals.length ? vals : undefined);
        });
        list.appendChild(el('label', { className: 'qp-opt', 'for': input.id }, [input, el('span', { text: tr(o) })]));
      });
      fs.appendChild(list);
      wrap = fs;
    }
    if (q.hint) wrap.appendChild(el('p', { className: 'qp-hint', id: hintId, text: tr(q.hint) }));
    wrap.appendChild(el('p', { className: 'qp-err', id: errId, hidden: true }));
    return wrap;
  }

  function setAnswer(q, v) {
    if (v === undefined) delete answers[q.id]; else answers[q.id] = v;
    var block = root.querySelector('[data-q="' + q.id + '"]');
    if (block && answered(q)) showError(block, false);
    refreshVisibility();
  }

  // Show or hide the questions of the current step that depend on other answers (no full re-render: focus stays put).
  function refreshVisibility() {
    var form = root.querySelector('form.qp-card');
    if (!form) return;
    var p = profile();
    var step = visibleSteps()[stepIndex];
    step.questions.forEach(function (q) {
      var block = form.querySelector('[data-q="' + q.id + '"]');
      if (block) block.hidden = !shown(q, p);
    });
    updateProgress();
  }

  function showError(block, on) {
    var err = block.querySelector('.qp-err');
    err.hidden = !on;
    err.textContent = on ? U.required : '';
    if (block.tagName === 'FIELDSET') block.classList.toggle('qp-invalid', on);
    var sel = block.querySelector('select');
    if (sel) sel.setAttribute('aria-invalid', on ? 'true' : 'false');
  }

  function updateProgress() {
    var steps = visibleSteps();
    var n = steps.length, i = Math.min(stepIndex, n - 1) + 1;
    var bar = root.querySelector('.qp-progress');
    if (!bar) return;
    var label = U.stepOf.replace('{i}', i).replace('{n}', n);
    bar.setAttribute('aria-valuenow', i);
    bar.setAttribute('aria-valuemax', n);
    bar.setAttribute('aria-valuetext', label);
    bar.querySelector('.qp-bar').style.width = Math.round(i / n * 100) + '%';
    root.querySelector('.qp-stepof').textContent = label;
    var next = root.querySelector('.qp-next');
    if (next) next.textContent = i === n ? U.finish : U.next;
  }

  function renderStep(focus) {
    clear();
    var steps = visibleSteps();
    var step = steps[stepIndex];
    var p = profile();
    var form = el('form', { className: 'qp-card qp-step', novalidate: true, 'aria-labelledby': 'qp-step-title' });
    var progress = el('div', { className: 'qp-progress', role: 'progressbar', 'aria-valuemin': '1', 'aria-labelledby': 'qp-stepof' }, [el('div', { className: 'qp-bar' })]);
    form.appendChild(el('div', { className: 'qp-head' }, [el('p', { className: 'qp-stepof', id: 'qp-stepof' }), progress]));
    form.appendChild(el('h2', { id: 'qp-step-title', tabindex: '-1', text: tr(step.title) }));
    if (step.intro) form.appendChild(el('p', { className: 'qp-intro', text: tr(step.intro) }));
    step.questions.forEach(function (q) {
      var block = questionBlock(q, p);
      block.hidden = !shown(q, p);
      form.appendChild(block);
    });
    var summary = el('p', { className: 'qp-summary', role: 'alert', hidden: true });
    form.appendChild(summary);
    var back = el('button', { type: 'button', className: 'btn btn-outline', text: U.back });
    back.addEventListener('click', function () {
      if (stepIndex === 0) renderStart(); else { stepIndex--; renderStep(true); }
      if (stepIndex === 0 && !root.querySelector('form')) root.querySelector('h2').focus();
    });
    var next = el('button', { type: 'submit', className: 'btn btn-primary qp-next', text: U.next });
    form.appendChild(el('div', { className: 'qp-nav' }, [back, next]));
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var pp = profile(), first = null;
      step.questions.forEach(function (q) {
        if (!shown(q, pp)) return;
        var block = form.querySelector('[data-q="' + q.id + '"]');
        var ok = answered(q);
        showError(block, !ok);
        if (!ok && !first) first = block;
      });
      if (first) {
        summary.hidden = false;
        summary.textContent = U.errorSummary;
        (first.querySelector('input, select')).focus();
        return;
      }
      var all = visibleSteps();
      if (stepIndex < all.length - 1) { stepIndex++; renderStep(true); } else renderGate();
    });
    root.appendChild(form);
    root.appendChild(live);
    updateProgress();
    if (focus) {
      form.querySelector('h2').focus();
      root.scrollIntoView({ block: 'start', behavior: 'auto' });
      announce(root.querySelector('.qp-stepof').textContent + ' : ' + tr(step.title));
    }
  }

  /* ---------- Results ---------- */
  function compute(p) {
    var scored = [];
    D.programs.forEach(function (prog, order) {
      var r = prog.match(p);
      if (r) scored.push({ prog: prog, score: r.score, order: order });
    });
    scored.sort(function (a, b) { return b.score - a.score || a.order - b.order; });
    // Pistes with a reasonable fit, at most maxResults; never fewer than minResults when the rules allow it.
    var list = scored.filter(function (x) { return x.score >= 25; }).slice(0, D.maxResults);
    for (var i = list.length; i < D.minResults && i < scored.length; i++) list.push(scored[i]);
    return { pistes: list };
  }

  // Plain-text lines summarizing the answers (for the on-page recap and the email).
  function answerLines(p, useShort) {
    var lines = [];
    D.steps.forEach(function (s) {
      if (!shown(s, p)) return;
      s.questions.forEach(function (q) {
        if (!shown(q, p) || p[q.id] === undefined) return;
        var vals = [].concat(p[q.id]).map(function (v) {
          var o = q.options.filter(function (x) { return x.v === v; })[0];
          return o ? tr(o) : String(v);
        });
        lines.push([tr(useShort && q.short ? q.short : q.label), vals.join(', ')]);
      });
    });
    return lines;
  }

  /* Email summary (short labels), kept small so the mailto: link still opens on phones: at most MAIL_MAX characters of
     text, and the encoded body at most MAIL_ENCODED_MAX (accents triple in size once encoded); answer lines are
     dropped from the end, then the text is cut, if a summary is ever longer. */
  var MAIL_MAX = 1800, MAIL_ENCODED_MAX = 1800;
  function mailBody(p, res, toLawyer) {
    var sep = lang === 'fr' ? ' : ' : ': ';
    var lines = answerLines(p, true).map(function (l) { return '- ' + l[0] + sep + l[1]; });
    function build(n) {
      var parts = [];
      if (toLawyer) parts.push(U.mailHello, '', U.mailIntro, '');
      parts.push(U.mailAnswers);
      parts = parts.concat(lines.slice(0, n));
      if (n < lines.length) parts.push('- …');

      return parts.join('\n');
    }
    var n = lines.length, body = build(n);
    while (n > 0 && (body.length > MAIL_MAX || encodeURIComponent(body).length > MAIL_ENCODED_MAX)) body = build(--n);
    if (body.length > MAIL_MAX) body = body.slice(0, MAIL_MAX - 1) + '…';
    return body;
  }
  function mailHref(to, body) {
    return 'mailto:' + (to || '') + '?subject=' + encodeURIComponent(U.mailSubject) + '&body=' + encodeURIComponent(body);
  }

  /* Last step (owner, 2026-12-31): first name and email, then the results are shown and emailed with the booking link.
     If the email cannot be sent, the results are shown all the same. */
  function renderGate() {
    var p = profile();
    var res = compute(p);
    clear();
    var box = el('section', { className: 'qp-results' });
    var form = sendForm(p, res, renderResults);
    box.appendChild(form);
    box.appendChild(el('p', { className: 'qp-privacy', text: U.privacy }));
    root.appendChild(box);
    var title = form.querySelector('h3');
    title.setAttribute('tabindex', '-1');
    title.focus();
  }

  function renderResults(sent) {
    var p = profile();
    var res = compute(p);
    clear();
    var box = el('section', { className: 'qp-results', 'aria-labelledby': 'qp-res-title' });
    box.appendChild(el('h2', { id: 'qp-res-title', tabindex: '-1', text: U.resultsTitle }));
    box.appendChild(el('p', { className: 'qp-lead', text: U.resultsLead }));
    if (sent) box.appendChild(el('p', { className: 'qp-send-status is-ok', text: U.sendOk }));
    // Once the answers are sent, the visitor goes back to the plans and à la carte page (owner, 2026-12-31).
    var back = null;
    if (sent && root.dataset.formules) {
      box.appendChild(el('p', { className: 'qp-lead', text: U.backNote }));
      box.appendChild(el('div', { className: 'btn-row' }, [
        el('a', { className: 'btn btn-primary btn-gold btn-lg', href: root.dataset.formules, text: U.backCta })]));
      back = setTimeout(function () { location.assign(root.dataset.formules); }, 8000);
    }
    // No pathways and no booking button: Me Poughon sends the meeting link herself (owner, 2026-12-31).
    // Sending failed: the visitor can still send the answers from their own email app.
    if (!sent) box.appendChild(el('div', { className: 'btn-row' }, [
      el('a', { className: 'btn btn-outline qp-mail-lawyer', href: mailHref(root.dataset.email || '', mailBody(p, res, true)), text: U.mailToLawyer })]));

    var edit = el('button', { type: 'button', className: 'btn btn-outline', text: U.edit });
    edit.addEventListener('click', function () { clearTimeout(back); stepIndex = visibleSteps().length - 1; renderStep(true); });
    var restart = el('button', { type: 'button', className: 'btn btn-outline', text: U.restart });
    restart.addEventListener('click', function () { clearTimeout(back); answers = {}; stepIndex = 0; renderStart(); root.scrollIntoView({ block: 'start' }); root.querySelector('h2').focus(); });
    box.appendChild(el('div', { className: 'btn-row qp-actions' }, [edit, restart]));

    root.appendChild(box);
    root.appendChild(live);
    root.scrollIntoView({ block: 'start', behavior: 'auto' });
    box.querySelector('h2').focus();
    announce(U.announceResults);
    onComplete(p, res);
  }

  /* ---------- Results by email (api/resultats.php) ---------- */
  var api = root.dataset.api || '';
  var token = null;
  function post(body) {
    // referrerPolicy: the page is no-referrer, which would send « Origin: null »; the server checks the site's origin.
    return fetch(api, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body),
      credentials: 'same-origin', referrerPolicy: 'same-origin', cache: 'no-store' })
      .then(function (r) { return r.json().catch(function () { return { ok: false, error: 'server' }; }); });
  }
  // Signed timestamp (anti-spam: the server refuses a send that comes too soon after the page loaded).
  function getToken() {
    if (!api || !window.fetch) return;
    post({ action: 'token' }).then(function (r) { if (r && r.ok) token = { t: r.t, s: r.s }; }).catch(function () {});
  }

  // Codes only: question IDs and option codes, piste IDs with their rule keys, tip IDs. The server rebuilds every text.
  function payload(p, res) {
    return {
      lang: lang,
      answers: Object.keys(p).reduce(function (o, k) { if (DERIVED.indexOf(k) === -1) o[k] = p[k]; return o; }, {}),
      pistes: res.pistes.map(function (x) { return x.prog.id; })
    };
  }

  var NAME_RE = /^\p{L}[\p{L}\p{M} '’-]*$/u;   // same rule as the server: no digits, dots or « @ »
  var EMAIL_RE = /^[^\s@,;<>"]+@[^\s@,;<>"]+\.[^\s@,;<>".]{2,}$/;
  function cleanName(v) { return v.trim().replace(/\s+/g, ' '); }

  function sendForm(p, res, done) {
    function field(id, label, type, auto) {
      var input = el('input', { id: id, name: id, type: type, autocomplete: auto, maxlength: type === 'email' ? '254' : '60',
        'aria-describedby': id + '-err', spellcheck: 'false', 'aria-required': 'true' });
      return { input: input, wrap: el('div', { className: 'qp-field' }, [
        el('label', { 'for': id, text: label }), input, el('p', { className: 'qp-err', id: id + '-err', hidden: true })]) };
    }
    function check(id, label, note, required) {
      var input = el('input', { type: 'checkbox', id: id, name: id, 'aria-describedby': (note ? id + '-note ' : '') + id + '-err',
        'aria-required': required ? 'true' : false });
      var kids = [el('label', { className: 'qp-check', 'for': id }, [input, el('span', { text: label })])];
      if (note) kids.push(el('p', { className: 'qp-fine qp-check-note', id: id + '-note', text: note }));
      kids.push(el('p', { className: 'qp-err', id: id + '-err', hidden: true }));
      return { input: input, wrap: el('div', { className: 'qp-checkwrap' }, kids) };
    }
    var fName = field('qp-send-name', U.sendName, 'text', 'given-name');
    var fEmail = field('qp-send-email', U.sendEmail, 'email', 'email');
    var c1 = check('qp-send-c1', U.sendConsentResults, '', true);
    var c2 = check('qp-send-c2', U.sendConsentMarketing + ' ' + U.sendOptional, U.sendConsentMarketingNote, false);
    // Honeypot: hidden from people and screen readers; bots that fill every field give themselves away.
    var trap = el('input', { type: 'text', name: 'website', id: 'qp-send-website', tabindex: '-1', autocomplete: 'off' });
    var button = el('button', { type: 'submit', className: 'btn btn-primary qp-send-btn', text: U.sendButton });
    var status = el('p', { className: 'qp-send-status', role: 'status', 'aria-live': 'polite' });
    var form = el('form', { className: 'qp-send', novalidate: true, 'aria-labelledby': 'qp-send-title' }, [
      el('h3', { id: 'qp-send-title', text: U.sendTitle }),
      el('p', { className: 'qp-fine', text: U.sendLead }),
      el('div', { className: 'qp-fields' }, [fName.wrap, fEmail.wrap]),
      c1.wrap, c2.wrap,
      el('div', { className: 'qp-hp', 'aria-hidden': 'true' }, [el('label', { 'for': 'qp-send-website', text: 'Website' }), trap]),
      el('div', { className: 'qp-send-row' }, [button]),
      status
    ]);

    function setErr(input, msg) {
      var err = document.getElementById(input.id + '-err');
      err.hidden = !msg; err.textContent = msg || '';
      input.setAttribute('aria-invalid', msg ? 'true' : 'false');
    }
    function validate() {
      var first = null;
      var name = cleanName(fName.input.value);
      var okName = !!name && name.length <= 60 && NAME_RE.test(name);
      setErr(fName.input, okName ? '' : U.sendErrName); if (!okName) first = first || fName.input;
      var okEmail = EMAIL_RE.test(fEmail.input.value.trim());
      setErr(fEmail.input, okEmail ? '' : U.sendErrEmail); if (!okEmail) first = first || fEmail.input;
      setErr(c1.input, c1.input.checked ? '' : U.sendErrConsent); if (!c1.input.checked) first = first || c1.input;
      return first;
    }
    var ERR = { name: U.sendErrName, email: U.sendErrEmail, consent: U.sendErrConsent, rate: U.sendErrRate, too_fast: U.sendErrFast };
    function show(cls, msg) { status.className = 'qp-send-status' + (cls ? ' ' + cls : ''); status.textContent = msg; }
    function reset() { button.disabled = false; button.textContent = U.sendButton; }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (button.disabled) return;
      var first = validate();
      if (first) { show('', ''); first.focus(); return; }
      if (!api || !window.fetch) return done(false);
      if (!token) { getToken(); return show('is-err', U.sendErrFast); }
      button.disabled = true; button.textContent = U.sending; show('', '');
      var body = payload(p, res);
      body.action = 'send'; body.t = token.t; body.s = token.s; body.website = trap.value;
      body.name = cleanName(fName.input.value); body.email = fEmail.input.value.trim();
      body.consent_results = c1.input.checked; body.consent_marketing = c2.input.checked;
      post(body).then(function (r) {
        if (r && r.ok) return done(true);
        var code = r && r.error;
        if (code === 'expired' || code === 'token') { token = null; getToken(); }
        if (code === 'name') setErr(fName.input, U.sendErrName);
        if (code === 'email') setErr(fEmail.input, U.sendErrEmail);
        if (!ERR[code] && code !== 'expired' && code !== 'token' || code === 'rate') return done(false);
        show('is-err', ERR[code] || U.sendErr);
        reset();
      }).catch(function () { done(false); });
    });
    return form;
  }

  // Called once the results are shown. Nothing is sent here: the email only goes when the visitor asks for it.
  function onComplete(p, res) { if (!token) getToken(); }

  // For tests and later phases: read-only access to the rules.
  window.QP = { compute: compute, profile: profile, mailBody: mailBody, payload: payload };
  getToken();
  renderStart();
})();
