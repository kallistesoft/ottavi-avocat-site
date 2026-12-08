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
  function profile() {
    var p = {};
    D.steps.forEach(function (s) {
      if (!shown(s, p)) return;
      s.questions.forEach(function (q) {
        if (shown(q, p) && answers[q.id] !== undefined) p[q.id] = answers[q.id];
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
      if (stepIndex < all.length - 1) { stepIndex++; renderStep(true); } else renderResults();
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
      if (r) scored.push({ prog: prog, score: r.score, why: r.why || [], notes: r.notes || [], order: order });
    });
    scored.sort(function (a, b) { return b.score - a.score || a.order - b.order; });
    // Pistes with a reasonable fit, at most maxResults; never fewer than minResults when the rules allow it.
    var list = scored.filter(function (x) { return x.score >= 25; }).slice(0, D.maxResults);
    for (var i = list.length; i < D.minResults && i < scored.length; i++) list.push(scored[i]);
    var tipList = D.tips.filter(function (t) { return t.when(p); }).slice(0, D.maxTips);
    return { pistes: list, tips: tipList.map(function (t) { return t[lang]; }), tipIds: tipList.map(function (t) { return t.id; }) };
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
      parts.push('', U.mailPistes);
      res.pistes.forEach(function (x, i) { parts.push((i + 1) + '. ' + tr(x.prog.name)); });
      parts.push('', U.mailEnd);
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

  function renderResults() {
    var p = profile();
    var res = compute(p);
    clear();
    var box = el('section', { className: 'qp-results', 'aria-labelledby': 'qp-res-title' });
    box.appendChild(el('h2', { id: 'qp-res-title', tabindex: '-1', text: U.resultsTitle }));
    box.appendChild(el('p', { className: 'qp-lead', text: U.resultsLead }));
    box.appendChild(el('p', { className: 'qp-privacy', text: U.privacy }));

    var ol = el('ol', { className: 'qp-pistes' });
    res.pistes.forEach(function (x, i) {
      var prog = x.prog;
      var t = prog.texts || {};
      var why = x.why.map(function (k) { return tr(t[k]); }).filter(Boolean).join(' ');
      var notes = x.notes.map(function (k) { return tr(t[k]); }).filter(Boolean);
      var isGeneral = prog.link === D.links.general;
      var li = el('li', { className: 'qp-piste' }, [
        el('h3', {}, [el('span', { className: 'qp-num', 'aria-hidden': 'true', text: String(i + 1) }), el('span', { text: tr(prog.name) })]),
        why ? el('p', { className: 'qp-why' }, [el('strong', { text: U.why + (lang === 'fr' ? ' : ' : ': ') }), why]) : null,
        el('p', { className: 'qp-sub', text: U.conditions }),
        el('ul', { className: 'qp-conds' }, prog.conditions[lang].map(function (c) { return el('li', { text: c }); })),
        notes.length ? el('ul', { className: 'qp-notes' }, notes.map(function (n) { return el('li', { text: n }); })) : null,
        el('a', { className: 'link-arrow qp-link', href: tr(prog.link), rel: 'noopener', text: isGeneral ? U.generalLink : U.official })
      ]);
      ol.appendChild(li);
    });
    box.appendChild(ol);
    box.appendChild(el('p', { className: 'qp-fallback', text: U.fallback }));

    if (res.tips.length) {
      box.appendChild(el('div', { className: 'qp-tips' }, [
        el('h3', { text: U.tipsTitle }),
        el('ul', {}, res.tips.map(function (t) { return el('li', { text: t }); }))
      ]));
    }

    var recap = el('details', { className: 'qp-recap' }, [el('summary', { text: U.summaryTitle })]);
    var dl = el('dl');
    answerLines(p).forEach(function (l) { dl.appendChild(el('dt', { text: l[0] })); dl.appendChild(el('dd', { text: l[1] })); });
    recap.appendChild(dl);
    box.appendChild(recap);

    box.appendChild(el('div', { className: 'qp-disclaimer' }, [el('p', { text: U.disclaimer }), el('p', { text: U.lawyer })]));

    box.appendChild(sendForm(p, res));

    // Or keep or share by mailto: the visitor's own email app opens with the summary, they send it themselves.
    var email = root.dataset.email || '';
    box.appendChild(el('div', { className: 'qp-mail' }, [
      el('h3', { text: U.mailTitle }),
      el('p', { className: 'qp-mail-or', text: U.mailOr }),
      el('p', { className: 'qp-fine', text: U.mailHelp }),
      el('div', { className: 'btn-row' }, [
        el('a', { className: 'btn btn-outline qp-mail-lawyer', href: mailHref(email, mailBody(p, res, true)), text: U.mailToLawyer }),
        el('a', { className: 'btn btn-outline qp-mail-self', href: mailHref('', mailBody(p, res, false)), text: U.mailToSelf })
      ]),
      el('p', { className: 'qp-fine qp-mail-note', text: U.mailNote })
    ]));

    box.appendChild(el('div', { className: 'qp-next-steps' }, [
      el('h3', { text: U.nextTitle }),
      el('p', { text: U.nextLead }),
      el('div', { className: 'qp-offers' }, [
        el('div', { className: 'qp-offer' }, [
          el('h4', { text: U.auditTitle }), el('p', { text: U.auditText }),
          el('a', { className: 'link-arrow', href: root.dataset.audit, text: U.auditCta })]),
        el('div', { className: 'qp-offer' }, [
          el('h4', { text: U.consultTitle }), el('p', { text: U.consultText }),
          el('a', { className: 'btn btn-primary', href: root.dataset.calendly, rel: 'noopener', text: U.consultCta })])
      ])
    ]));

    var edit = el('button', { type: 'button', className: 'btn btn-outline', text: U.edit });
    edit.addEventListener('click', function () { stepIndex = visibleSteps().length - 1; renderStep(true); });
    var restart = el('button', { type: 'button', className: 'btn btn-outline', text: U.restart });
    restart.addEventListener('click', function () { answers = {}; stepIndex = 0; renderStart(); root.scrollIntoView({ block: 'start' }); root.querySelector('h2').focus(); });
    var print = el('button', { type: 'button', className: 'btn btn-outline', text: U.print });
    print.addEventListener('click', function () { recap.open = true; window.print(); });
    box.appendChild(el('div', { className: 'btn-row qp-actions' }, [edit, restart, print]));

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
      answers: p,
      pistes: res.pistes.map(function (x) { return { id: x.prog.id, why: x.why, notes: x.notes }; }),
      tips: res.tipIds
    };
  }

  var NAME_RE = /^\p{L}[\p{L}\p{M} '’-]*$/u;   // same rule as the server: no digits, dots or « @ »
  var EMAIL_RE = /^[^\s@,;<>"]+@[^\s@,;<>"]+\.[^\s@,;<>".]{2,}$/;
  function cleanName(v) { return v.trim().replace(/\s+/g, ' '); }

  function sendForm(p, res) {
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
      if (!api || !window.fetch) return show('is-err', U.sendErr);
      if (!token) { getToken(); return show('is-err', U.sendErrFast); }
      button.disabled = true; button.textContent = U.sending; show('', '');
      var body = payload(p, res);
      body.action = 'send'; body.t = token.t; body.s = token.s; body.website = trap.value;
      body.name = cleanName(fName.input.value); body.email = fEmail.input.value.trim();
      body.consent_results = c1.input.checked; body.consent_marketing = c2.input.checked;
      post(body).then(function (r) {
        if (r && r.ok) {
          show('is-ok', U.sendOk);
          button.textContent = U.sendButton;
          [fName.input, fEmail.input, c1.input, c2.input].forEach(function (i) { i.disabled = true; });
          return;
        }
        var code = r && r.error;
        if (code === 'expired' || code === 'token') { token = null; getToken(); }
        if (code === 'name') setErr(fName.input, U.sendErrName);
        if (code === 'email') setErr(fEmail.input, U.sendErrEmail);
        show('is-err', ERR[code] || U.sendErr);
        reset();
      }).catch(function () { show('is-err', U.sendErr); reset(); });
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
