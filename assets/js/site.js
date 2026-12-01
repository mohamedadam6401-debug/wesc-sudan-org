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
      document.querySelectorAll('.wgrid > li[data-area], .items > li[data-area]').forEach(function (li) {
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

/* photo lightbox, steppable */
(function () {
  var lb = document.getElementById('lb');
  if (!lb) return;
  var img = document.getElementById('lbi'),
      cap = document.getElementById('lbc'),
      x   = document.getElementById('lbx'),
      btns = [].slice.call(document.querySelectorAll('.gt-b')),
      at = -1;
  if (!btns.length) return;

  var prev = document.createElement('button');
  prev.className = 'lb-nav lb-prev'; prev.type = 'button';
  prev.setAttribute('aria-label', 'Previous photograph'); prev.innerHTML = '&#8249;';
  var next = document.createElement('button');
  next.className = 'lb-nav lb-next'; next.type = 'button';
  next.setAttribute('aria-label', 'Next photograph'); next.innerHTML = '&#8250;';
  var count = document.createElement('p');
  count.className = 'lb-count';
  lb.appendChild(prev); lb.appendChild(next); lb.appendChild(count);

  function lang() { return document.documentElement.getAttribute('lang') === 'en' ? 'en' : 'ar'; }
  function show(i) {
    at = (i + btns.length) % btns.length;
    var b = btns[at];
    img.src = b.dataset.full;
    cap.textContent = b.dataset[lang() === 'en' ? 'capEn' : 'capAr'] || '';
    count.textContent = (at + 1) + ' / ' + btns.length;
  }
  function open(i) {
    show(i);
    lb.hidden = false;
    document.body.style.overflow = 'hidden';
    x.focus();
  }
  function close() {
    lb.hidden = true; img.src = '';
    document.body.style.overflow = '';
    if (btns[at]) btns[at].focus();
  }
  btns.forEach(function (b, i) { b.addEventListener('click', function () { open(i); }); });
  x.addEventListener('click', close);
  prev.addEventListener('click', function () { show(at - 1); });
  next.addEventListener('click', function () { show(at + 1); });
  lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
  document.addEventListener('keydown', function (e) {
    if (lb.hidden) return;
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowRight') show(at + 1);
    else if (e.key === 'ArrowLeft') show(at - 1);
  });
})();

/* condensed header on scroll, and back to top */
(function () {
  var top = document.getElementById('totop');
  function onScroll() {
    var y = window.scrollY || document.documentElement.scrollTop;
    document.body.classList.toggle('scrolled', y > 24);
    if (top) top.hidden = y < 700;
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (top) top.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
})();

/* unfold a long photo set */
(function () {
  document.querySelectorAll('.showall').forEach(function (b) {
    b.addEventListener('click', function () {
      var g = b.previousElementSibling;
      if (g) g.classList.add('open');
      b.hidden = true;
    });
  });
})();

/* hero: step through the photographs */
(function () {
  var fig = document.getElementById('heroshot');
  if (!fig) return;
  var cap = document.getElementById('herocap');
  var imgs = [].slice.call(fig.querySelectorAll('img'));
  if (imgs.length < 2) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var at = 0;
  // each frame is fetched one cycle before it is shown, never all at once
  function load(i) {
    var im = imgs[(i + imgs.length) % imgs.length];
    if (im && im.dataset.src && !im.getAttribute('src')) im.setAttribute('src', im.dataset.src);
  }
  setTimeout(function () { load(1); }, 2500);
  setInterval(function () {
    load(at + 2);
    imgs[at].classList.remove('on');
    at = (at + 1) % imgs.length;
    imgs[at].classList.add('on');
    if (cap) {
      var en = document.documentElement.getAttribute('lang') === 'en';
      cap.setAttribute('data-ar', imgs[at].dataset.capAr || '');
      cap.setAttribute('data-en', imgs[at].dataset.capEn || '');
      cap.textContent = (en ? imgs[at].dataset.capEn : imgs[at].dataset.capAr) || '';
    }
  }, 6000);
})();
