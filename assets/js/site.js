/* WESC — site behaviour. Arabic is the default and the operative language. */
(function () {
  var html = document.documentElement;
  var STORE = 'wesc-lang';

  /* ── splash: first visit of the session only, and never for long ── */
  var splash = document.getElementById('splash');
  if (splash) {
    var seen = false;
    try { seen = sessionStorage.getItem('wesc-splash') === '1'; } catch (e) {}
    var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (seen || reduced) {
      splash.remove();
    } else {
      splash.hidden = false;
      try { sessionStorage.setItem('wesc-splash', '1'); } catch (e) {}
      var hide = function () {
        splash.classList.add('gone');
        setTimeout(function () { splash.remove(); }, 400);
      };
      setTimeout(hide, 550);
      window.addEventListener('load', function () { setTimeout(hide, 120); });
    }
  }

  /* ── language ── */
  function applyLang(lang) {
    var ar = lang === 'ar';
    html.lang = lang;
    html.dir = ar ? 'rtl' : 'ltr';
    var nodes = document.querySelectorAll('[data-ar][data-en]');
    for (var i = 0; i < nodes.length; i++) {
      var el = nodes[i];
      var next = ar ? el.dataset.ar : el.dataset.en;
      if (next != null) el.textContent = next;
    }
    var btn = document.getElementById('lang');
    if (btn) {
      btn.textContent = ar ? 'English' : 'العربية';
      btn.setAttribute('lang', ar ? 'en' : 'ar');
      btn.setAttribute('aria-label', ar ? 'Switch to English' : 'التبديل إلى العربية');
    }
    try { localStorage.setItem(STORE, lang); } catch (e) {}
  }

  var saved = null;
  try { saved = localStorage.getItem(STORE); } catch (e) {}
  if (saved === 'en') applyLang('en');

  var langBtn = document.getElementById('lang');
  if (langBtn) {
    langBtn.addEventListener('click', function () {
      applyLang(html.lang === 'ar' ? 'en' : 'ar');
    });
  }

  /* ── mobile navigation ── */
  var burger = document.getElementById('burger');
  var nav = document.getElementById('nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', String(open));
    });
    nav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') {
        nav.classList.remove('open');
        burger.setAttribute('aria-expanded', 'false');
      }
    });
  }

  /* ── activity filters ── */
  var filterBar = document.querySelector('.filters');
  if (filterBar) {
    filterBar.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-filter]');
      if (!b) return;
      var want = b.dataset.filter;
      filterBar.querySelectorAll('button').forEach(function (x) {
        x.setAttribute('aria-pressed', String(x === b));
      });
      document.querySelectorAll('.items > li[data-area]').forEach(function (li) {
        li.hidden = !(want === 'all' || li.dataset.area === want);
      });
      // hide a year heading whose items are all filtered out
      document.querySelectorAll('.yearhead').forEach(function (h) {
        var list = h.nextElementSibling;
        if (!list) return;
        var any = list.querySelector('li[data-area]:not([hidden])');
        h.hidden = !any;
        list.hidden = !any;
      });
    });
  }
})();

/* photo lightbox */
(function () {
  var lb = document.getElementById('lb');
  if (!lb) return;
  var img = document.getElementById('lbi'),
      cap = document.getElementById('lbc'),
      x   = document.getElementById('lbx'),
      last = null;
  function lang() { return document.documentElement.getAttribute('lang') === 'en' ? 'en' : 'ar'; }
  function open(b) {
    last = b;
    img.src = b.dataset.full;
    var t = b.dataset[lang() === 'en' ? 'capEn' : 'capAr'] || '';
    cap.textContent = t;
    lb.hidden = false;
    document.body.style.overflow = 'hidden';
    x.focus();
  }
  function close() {
    lb.hidden = true; img.src = '';
    document.body.style.overflow = '';
    if (last) last.focus();
  }
  document.querySelectorAll('.gt-b').forEach(function (b) {
    b.addEventListener('click', function () { open(b); });
  });
  x.addEventListener('click', close);
  lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !lb.hidden) close();
  });
})();
