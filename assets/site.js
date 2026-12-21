// Embedded view and mobile menu.
(function () {
  // Legal pages open in a dialog on the payment pages: show only their content there.
  if (window.self !== window.top) document.documentElement.classList.add('embed');

  var header = document.querySelector('.site-header');
  var button = header && header.querySelector('.menu-btn');
  if (button) {
    var label = button.querySelector('.menu-label');
    var setOpen = function (open) {
      header.classList.toggle('open', open);
      button.setAttribute('aria-expanded', String(open));
      if (label) label.textContent = open ? button.dataset.close : button.dataset.open;
    };
    button.addEventListener('click', function () {
      setOpen(button.getAttribute('aria-expanded') !== 'true');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && header.classList.contains('open')) {
        setOpen(false);
        button.focus();
      }
    });
    header.querySelectorAll('.header-panel a').forEach(function (a) {
      a.addEventListener('click', function () { setOpen(false); });
    });
    // pointerdown, not click: iOS Safari doesn't send clicks from plain page content.
    document.addEventListener('pointerdown', function (e) {
      if (header.classList.contains('open') && !header.contains(e.target)) setOpen(false);
    });
  }

  // Slow first load: web fonts shift the page after the jump to an anchor, so jump again once they are in.
  if (location.hash && document.fonts) {
    var scrolled = false;
    ['wheel', 'touchmove', 'keydown'].forEach(function (type) {
      window.addEventListener(type, function () { scrolled = true; }, { passive: true });
    });
    document.fonts.ready.then(function () {
      var target = document.getElementById(location.hash.slice(1));
      if (target && !scrolled) target.scrollIntoView({ behavior: 'auto' });
    });
  }

  // Services page: show which section the chips are on, when clicked and while scrolling.
  var chips = document.querySelectorAll('.chips a');
  if (chips.length) {
    var bar = document.querySelector('.chips');
    var setActive = function (id) {
      chips.forEach(function (chip) {
        var on = chip.getAttribute('href') === '#' + id;
        if (on) {
          chip.setAttribute('aria-current', 'true');
          bar.scrollTo({ left: chip.offsetLeft - bar.offsetLeft - 16, behavior: 'smooth' });
        } else {
          chip.removeAttribute('aria-current');
        }
      });
    };
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () { setActive(chip.getAttribute('href').slice(1)); });
    });
    if ('IntersectionObserver' in window) {
      var seen = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) setActive(entry.target.id);
        });
      }, { rootMargin: '-30% 0px -65% 0px' });
      chips.forEach(function (chip) {
        var target = document.querySelector(chip.getAttribute('href'));
        if (target) seen.observe(target);
      });
    }
    setActive(location.hash ? location.hash.slice(1) : chips[0].getAttribute('href').slice(1));
  }
})();

// Teasers (free tool, CanImmiKit app): one box at a time, after 15 s or half a page, once per visitor per box.
// The app box comes first; the free-tool box follows on a later visit. Only "seen" flags are kept in the browser.
(function () {
  if (window.self !== window.top) return;
  var boxes = [['.app-teaser', 'ottavi-app-teaser'], ['.quiz-teaser:not(.app-teaser)', 'ottavi-quiz-teaser']];
  var box = null, KEY = '';
  for (var i = 0; i < boxes.length && !box; i++) {
    var el = document.querySelector(boxes[i][0]);
    if (!el) continue;
    var seen = false;
    try { seen = !!localStorage.getItem(boxes[i][1]); } catch (e) { /* storage blocked: show it, but only this page view */ }
    if (!seen) { box = el; KEY = boxes[i][1]; }
  }
  if (!box) return;
  var remember = function () { try { localStorage.setItem(KEY, '1'); } catch (e) {} };
  var shown = false;
  var show = function () {
    if (shown) return;
    shown = true;
    window.removeEventListener('scroll', onScroll);
    box.hidden = false;
    requestAnimationFrame(function () { box.classList.add('in'); });
  };
  var onScroll = function () {
    var max = document.documentElement.scrollHeight - window.innerHeight;
    if (max > 0 && window.scrollY / max >= 0.5) show();
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  setTimeout(show, 15000);
  box.querySelector('.quiz-teaser-close').addEventListener('click', function () {
    remember();
    box.classList.remove('in');
    setTimeout(function () { box.hidden = true; }, 250);
  });
  box.querySelector('.quiz-teaser-cta').addEventListener('click', remember);
})();

// Ebook sales page: soft reveal of the blocks as they scroll into view. Without JS, or with reduced motion, everything shows at once.
(function () {
  var items = document.querySelectorAll('.eb-rv');
  if (!items.length) return;
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (calm || !('IntersectionObserver' in window)) return;
  document.body.classList.add('eb-js');
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
  items.forEach(function (el) { io.observe(el); });
})();

// Audience measurement without cookies or identifiers (api/visite.php): page views and clicks to booking/payment links.
(function () {
  if (window.self !== window.top || !navigator.sendBeacon) return;
  if (navigator.doNotTrack === '1' || navigator.globalPrivacyControl) return;
  if (!/(^|\.)ottavilawfirm\.com$/.test(location.hostname)) return;
  if (document.querySelector('meta[name="robots"][content*="noindex"]')) return;   // private questionnaires and tool
  var script = document.querySelector('script[src*="assets/site.js"]');
  if (!script) return;
  var endpoint = new URL('../api/visite.php', script.src).href;
  var send = function (data) {
    data.p = location.pathname;
    try { navigator.sendBeacon(endpoint, JSON.stringify(data)); } catch (e) {}
  };
  var ref = '';
  try { ref = document.referrer ? new URL(document.referrer).hostname : ''; } catch (e) {}
  var zone = '';
  try { zone = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
  send({ t: 'vue', r: ref === location.hostname ? 'interne' : ref, z: zone,
         s: new URLSearchParams(location.search).get('utm_source') || '' });
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || a.hostname === location.hostname) return;
    send({ t: 'clic', c: a.protocol === 'mailto:' ? 'courriel' : a.protocol === 'tel:' ? 'telephone' : a.hostname + a.pathname });
  });
})();

// CanImmiKit page: show the store of the visitor's phone first (the two buttons stay visible).
(function () {
  var bar = document.querySelector('.app-btns');
  if (bar && /iPhone|iPad|iPod/i.test(navigator.userAgent)) bar.classList.add('is-ios');
})();
