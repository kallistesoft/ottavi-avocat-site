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

// Free-tool teaser: slides in after 15 s or half a page, once per visitor. Only a "seen" flag is kept in the browser.
(function () {
  var box = document.querySelector('.quiz-teaser');
  if (!box || window.self !== window.top) return;
  var KEY = 'ottavi-quiz-teaser';
  try { if (localStorage.getItem(KEY)) return; } catch (e) { /* storage blocked: show it, but only this page view */ }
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
