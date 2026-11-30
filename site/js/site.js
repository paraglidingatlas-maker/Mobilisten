// Mobilisten: page behaviours. Only dependency: Lenis (js/lenis.min.js) for smooth scrolling.
(function () {
  // ---------- Smooth scrolling ----------
  // With "reduce motion" switched on there is no Lenis, no reveals and no pinning.
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var lenis = null;
  if (!reduce && window.Lenis) {
    try {
      lenis = new window.Lenis({ lerp: 0.085, smoothWheel: true });
      (function raf(t) { lenis.raf(t); requestAnimationFrame(raf); })(performance.now());
    } catch (e) { lenis = null; }
  }
  function headerOffset() {
    var h = 0;
    document.querySelectorAll('.header').forEach(function (el) { h = Math.max(h, el.offsetHeight); });
    return -((h || 70) + 12);
  }
  // Glide to an element (or to the top). Menu and anchor links take 1.6 s.
  function glide(el, instant) {
    var top = el ? Math.max(0, el.getBoundingClientRect().top + window.scrollY + headerOffset()) : 0;
    if (lenis) {
      lenis.resize();
      lenis.scrollTo(top, { duration: 1.6, immediate: !!instant, force: true });
    } else {
      window.scrollTo({ top: top, behavior: reduce || instant ? 'auto' : 'smooth' });
    }
  }
  // Used by the one-file preview when it switches page
  window.mobilistenTop = function (el, smooth) { glide(el || null, !(el && smooth)); };
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href*="#"]');
    if (!a || a.hasAttribute('data-jump')) return;
    var href = a.getAttribute('href');
    var i = href.indexOf('#');
    if (i > 0 && a.pathname !== location.pathname) return;
    var t = document.getElementById(href.slice(i + 1));
    if (!t || !t.getClientRects().length) return;
    e.preventDefault();
    glide(t);
    if (!t.hasAttribute('tabindex')) t.setAttribute('tabindex', '-1');
    t.focus({ preventScroll: true });
  });

  // Mobile menu
  document.querySelectorAll('[data-menu-btn]').forEach(function (btn) {
    var nav = btn.closest('.header').querySelector('.nav');
    function setMenu(open) {
      nav.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (lenis) { if (open) lenis.stop(); else lenis.start(); }
    }
    btn.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); btn.focus(); } });
  });

  // Choice chips (colour, storage, condition, gallery thumbs): one pressed per group
  document.querySelectorAll('[data-choice]').forEach(function (group) {
    group.addEventListener('click', function (e) {
      var chip = e.target.closest('button');
      if (!chip || !group.contains(chip)) return;
      group.querySelectorAll('button').forEach(function (b) {
        b.setAttribute('aria-pressed', b === chip ? 'true' : 'false');
      });
      var out = document.querySelector('[data-choice-out="' + group.getAttribute('data-choice') + '"]');
      if (out) out.textContent = chip.getAttribute('data-value') || chip.textContent.trim();
    });
  });

  // Repair and trade-in pickers. The full list is in js/modeller.js, made by build.py
  // from content/reparasjon-modeller.csv. The short list is only a fallback.
  var models = window.MOBILISTEN_MODELLER || {
    Apple: ['iPhone 14 Pro Max', 'iPhone 14 Pro', 'iPhone 12 mini'],
    Samsung: ['Galaxy S23 Ultra', 'Galaxy S22 Ultra']
  };
  function fillSelect(select, list, first) {
    select.innerHTML = '';
    (list || []).forEach(function (m) {
      var o = document.createElement('option');
      o.textContent = m;
      if (m === first) o.selected = true;
      select.appendChild(o);
    });
  }
  document.querySelectorAll('[data-picker]').forEach(function (picker) {
    var brand = picker.querySelector('[data-brand]');
    var model = picker.querySelector('[data-model]');
    var fault = picker.querySelector('[data-fault]');
    var out = picker.querySelector('[data-picker-out]');
    function fillModels() { fillSelect(model, models[brand.value], 'iPhone 14 Pro Max'); }
    function show() {
      out.textContent = fault.value + ' på ' + model.value;
      picker.dispatchEvent(new CustomEvent('picked', { bubbles: true }));
    }
    brand.addEventListener('change', function () { fillModels(); show(); });
    model.addEventListener('change', show);
    fault.addEventListener('change', show);
    fillModels();
    show();
  });

  // Trade-in picker
  document.querySelectorAll('[data-trade]').forEach(function (form) {
    var brand = form.querySelector('[data-brand]');
    var model = form.querySelector('[data-model]');
    var out = form.querySelector('[data-trade-out]');
    function show() {
      out.textContent = model.value + ', ' + form.querySelector('[data-storage]').value + ', ' +
        form.querySelector('[data-cond]').value.toLowerCase();
    }
    brand.addEventListener('change', function () { fillSelect(model, models[brand.value]); show(); });
    form.addEventListener('change', show);
    fillSelect(model, models[brand.value], 'iPhone 14 Pro Max');
    show();
  });

  // Category filters and sorting
  document.querySelectorAll('[data-filter]').forEach(function (root) {
    var list = root.querySelector('[data-list]');
    var tiles = Array.prototype.slice.call(list.querySelectorAll('.tile'));
    var empty = root.querySelector('[data-empty]');
    var sort = root.querySelector('[data-sort]');
    function apply() {
      var picked = {};
      root.querySelectorAll('.filters input:checked').forEach(function (i) {
        (picked[i.name] = picked[i.name] || []).push(i.value);
      });
      var n = 0;
      tiles.forEach(function (t) {
        var ok = Object.keys(picked).every(function (k) {
          if (k === 'pris') {
            var p = +t.getAttribute('data-pris');
            return picked[k].some(function (r) { var a = r.split('-'); return p >= +a[0] && p < +a[1]; });
          }
          var have = (t.getAttribute('data-' + k) || '').split('|');
          return picked[k].some(function (v) { return have.indexOf(v) > -1; });
        });
        t.hidden = !ok;
        if (ok) n++;
      });
      var noun = (root.getAttribute('data-noun') || 'mobil,mobiler').split(',');
      var text = n + ' ' + (n === 1 ? noun[0] : noun[1]);
      root.querySelectorAll('[data-count], [data-count2]').forEach(function (el) { el.textContent = text; });
      empty.hidden = n > 0;
    }
    function order() {
      var v = sort.value;
      var sorted = tiles.slice();
      if (v !== 'pop') sorted.sort(function (a, b) {
        var d = +a.getAttribute('data-pris') - +b.getAttribute('data-pris');
        return v === 'lav' ? d : -d;
      });
      sorted.forEach(function (t) { list.appendChild(t); });
    }
    root.addEventListener('change', function (e) {
      if (e.target === sort) order(); else apply();
    });
    root.querySelectorAll('[data-reset]').forEach(function (b) {
      b.addEventListener('click', function () {
        root.querySelectorAll('.filters input').forEach(function (i) { i.checked = false; });
        apply();
      });
    });
    if (window.matchMedia('(max-width: 860px)').matches) root.querySelector('.filters details').open = false;
    apply();
  });

  // Repair booking summary
  document.querySelectorAll('[data-book]').forEach(function (form) {
    var day = form.querySelector('[data-day]');
    var d = new Date(); d.setDate(d.getDate() + 1);
    if (d.getDay() === 0) d.setDate(d.getDate() + 1);
    day.value = d.toISOString().slice(0, 10);
    day.min = new Date().toISOString().slice(0, 10);
    var done = form.querySelector('[data-done]');
    function set(k, v) { form.querySelector('[data-s="' + k + '"]').textContent = v; }
    function sum() {
      set('mobil', form.querySelector('[data-model]').value);
      set('feil', form.querySelector('[data-fault]').value);
      set('del', form.querySelector('input[name="del"]:checked').value);
      set('butikk', form.querySelector('input[name="butikk"]:checked').value);
      var t = form.querySelector('[data-choice="tid"] [aria-pressed="true"]');
      var dt = new Date(day.value + 'T12:00:00');
      var dayText = isNaN(dt) ? '' : dt.toLocaleDateString('nb-NO', { weekday: 'long', day: 'numeric', month: 'long' });
      set('tid', dayText + (t ? ' kl. ' + t.textContent.trim() : ''));
      done.hidden = true;
    }
    form.addEventListener('change', sum);
    form.addEventListener('picked', sum);
    form.addEventListener('click', function (e) { if (e.target.closest('.chip')) setTimeout(sum, 0); });
    form.addEventListener('submit', function () { done.hidden = false; });
    sum();
  });

  // ---------- Reveal on scroll: once per element, IntersectionObserver only ----------
  if (!reduce && 'IntersectionObserver' in window) {
    var mark = function (sel, cls) {
      document.querySelectorAll(sel).forEach(function (el) {
        if (!el.closest('.summary, .filters, .header, .footer')) el.classList.add(cls);
      });
    };
    mark('main h1, main .h2', 'rv-line');
    mark('main .lede, .hero-actions, .ready, .doors li, .tile, .steps > li, .shop, .split > div, main .picker, ' +
      '.doors-plain > li, .hours, .store-facts, .map, .grades > li, .checklist > li, .faq details, .help-links > li, ' +
      '.lines > li, .book-steps > li, .buy, .spec, .draft, .prose > h2, .prose > p:not(.lede):not(.draft), .prose > ol, .trade', 'rv');
    mark('.tile .shot, .gallery > .shot, .lines .shot', 'rv-img');
    // Neighbours that come into view together are staggered by 0.08 s
    var stagger = function (els) {
      var seen = [];
      els.forEach(function (el) {
        var p = el.parentNode, n = 0;
        seen.forEach(function (s) { if (s === p) n++; });
        seen.push(p);
        el.style.setProperty('--d', Math.min(n, 5) * 0.08 + 's');
        el.classList.add('in');
      });
    };
    var io = new IntersectionObserver(function (entries) {
      var hits = [];
      entries.forEach(function (en) { if (en.isIntersecting) { hits.push(en.target); io.unobserve(en.target); } });
      stagger(hits);
    }, { rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('.rv, .rv-img').forEach(function (el) { if (!el.closest('[data-gal-track]')) io.observe(el); });
    // The gallery row reveals as one group, so phones that slide in later are already there
    var gio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        gio.unobserve(en.target);
        stagger(Array.prototype.slice.call(en.target.children));
        en.target.querySelectorAll('.rv-img').forEach(function (el, i) {
          el.style.setProperty('--d', Math.min(i, 5) * 0.08 + 's');
          el.classList.add('in');
        });
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('[data-gal-track]').forEach(function (el) { gio.observe(el); });
    // A clipped heading has no visible area, so watch its parent instead
    var lio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        lio.unobserve(en.target);
        Array.prototype.forEach.call(en.target.children, function (c) { if (c.classList.contains('rv-line')) c.classList.add('in'); });
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('.rv-line').forEach(function (h) { lio.observe(h.parentNode); });
  }

  // ---------- Front page gallery ----------
  // Wide screen with mouse or trackpad: the section sticks and scrolling moves the row sideways.
  // Touch screens, small screens and "reduce motion": a normal swipe row with scroll-snap.
  document.querySelectorAll('[data-gal]').forEach(function (gal) {
    var track = gal.querySelector('[data-gal-track]');
    var tiles = Array.prototype.slice.call(track.children);
    var count = gal.querySelector('[data-gal-count]');
    var bar = gal.querySelector('[data-gal-bar]');
    var pinned = false, travel = 0, lastY = -1, lastW = -1;
    function index(p) {
      var i = Math.min(tiles.length - 1, Math.round(p * (tiles.length - 1)));
      if (count) count.textContent = ('0' + (i + 1)).slice(-2);
      if (bar) bar.style.transform = 'scaleX(' + (1 / tiles.length + (1 - 1 / tiles.length) * p) + ')';
    }
    function mode() {
      var want = !reduce && fine && window.innerWidth >= 768 && window.innerHeight >= 560 && gal.getClientRects().length > 0;
      track.style.transform = '';
      gal.classList.toggle('pinned', want);
      if (want) {
        var last = tiles[tiles.length - 1];
        var pad = parseFloat(getComputedStyle(track).paddingRight) || 0;
        travel = Math.max(0, last.getBoundingClientRect().right + pad - track.getBoundingClientRect().left - track.clientWidth);
        if (travel < 40) { want = false; gal.classList.remove('pinned'); }
      }
      pinned = want;
      if (pinned) gal.style.setProperty('--gh', (window.innerHeight + travel) + 'px');
      else { gal.style.removeProperty('--gh'); var m = track.scrollWidth - track.clientWidth; index(m > 0 ? track.scrollLeft / m : 0); }
      lastY = -1;
    }
    function span() { return Math.max(1, gal.offsetHeight - window.innerHeight); }
    track.addEventListener('scroll', function () {
      if (pinned) return;
      var m = track.scrollWidth - track.clientWidth;
      index(m > 0 ? track.scrollLeft / m : 0);
    }, { passive: true });
    // Keyboard: bring a focused phone into view while the row is pinned
    track.addEventListener('focusin', function (e) {
      var tile = e.target.closest('.tile');
      if (!pinned || !tile) return;
      var p = tiles.indexOf(tile) / (tiles.length - 1);
      var top = gal.getBoundingClientRect().top + window.scrollY + p * span();
      if (lenis) lenis.scrollTo(top, { duration: 0.8, force: true }); else window.scrollTo(0, top);
    });
    mode();
    window.addEventListener('resize', mode);
    window.addEventListener('load', mode);
    (function loop() {
      var y = window.scrollY;
      if (pinned && (y !== lastY || window.innerWidth !== lastW)) {
        lastY = y; lastW = window.innerWidth;
        var p = Math.min(1, Math.max(0, -gal.getBoundingClientRect().top / span()));
        track.style.transform = 'translate3d(' + (-p * travel) + 'px,0,0)';
        index(p);
      }
      requestAnimationFrame(loop);
    })();
  });

  // ---------- Repair price list: brand buttons and model search ----------
  document.querySelectorAll('[data-pricelist]').forEach(function (root) {
    var rows = Array.prototype.slice.call(root.querySelectorAll('tbody tr'));
    var input = root.querySelector('[data-pricelist-search]');
    var none = root.querySelector('[data-pricelist-empty]');
    var brand = '';
    function apply() {
      var q = input.value.trim().toLowerCase(), n = 0;
      rows.forEach(function (r) {
        var ok = (!brand || r.getAttribute('data-brand') === brand) && (!q || r.cells[0].textContent.toLowerCase().indexOf(q) > -1);
        r.hidden = !ok;
        if (ok) n++;
      });
      none.hidden = n > 0;
    }
    root.querySelectorAll('[data-brand-btn]').forEach(function (b) {
      b.addEventListener('click', function () {
        brand = b.getAttribute('data-brand-btn');
        root.querySelectorAll('[data-brand-btn]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        apply();
      });
    });
    input.addEventListener('input', apply);
  });

  // ---------- Search: results from the index that build.py makes (js/sok.js) ----------
  var views = window.MOBILISTEN_VIEWS;            // only in the one-file preview
  function link(href) { return views && views[href] ? '#' + views[href] : href; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function search(q) {
    var box = document.querySelector('[data-search-results]');
    if (!box) return;
    var count = document.querySelector('[data-search-count]');
    document.querySelectorAll('[data-search-input]').forEach(function (i) { i.value = q; });
    var words = q.toLowerCase().split(/\s+/).filter(Boolean);
    if (!words.length) return;
    var hits = (window.MOBILISTEN_SOK || []).filter(function (e) {
      var hay = (e.t + ' ' + e.s).toLowerCase();
      return words.every(function (w) { return hay.indexOf(w) > -1; });
    });
    // A hit in the name counts more than a hit in the description
    hits.sort(function (a, b) {
      var an = words.every(function (w) { return a.t.toLowerCase().indexOf(w) > -1; });
      var bn = words.every(function (w) { return b.t.toLowerCase().indexOf(w) > -1; });
      return (bn ? 1 : 0) - (an ? 1 : 0);
    });
    count.textContent = hits.length ? hits.length + (hits.length === 1 ? ' treff på «' : ' treff på «') + q + '»' : 'Ingen treff på «' + q + '». Prøv et kortere søk, for eksempel bare modellnavnet.';
    var html = '';
    ['Mobiler', 'Tilbehør', 'Reparasjon', 'Sider'].forEach(function (kind) {
      var part = hits.filter(function (e) { return e.k === kind; }).slice(0, 12);
      if (!part.length) return;
      html += '<h2>' + kind + '</h2>';
      part.forEach(function (e) {
        var shot = kind === 'Mobiler' ? '<span class="shot">' + (e.i ? '<img src="' + esc(e.i) + '" alt="" loading="lazy" width="1200" height="1200">' : '') + '</span>' : '';
        html += '<a class="result' + (shot ? '' : ' result-none') + '" href="' + esc(link(e.u)) + '">' + shot +
          '<span><span class="result-name">' + esc(e.t) + '</span><span class="small muted">' + esc(e.s) + '</span></span>' +
          (e.p ? '<span class="price">' + esc(e.p) + '</span>' : '<span></span>') + '</a>';
      });
    });
    if (!hits.length) {
      html = '<div class="trade"><div><strong>Fant du ikke det du lette etter?</strong><div class="small muted">Ring 22 22 76 50 eller skriv til oss, så hjelper vi deg.</div></div>' +
        '<a class="textlink" href="' + link('kundeservice.html') + '">Kontakt kundeservice</a></div>';
    }
    box.innerHTML = html;
  }
  document.querySelectorAll('form[data-search]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      var q = f.querySelector('input[type="search"]').value.trim();
      if (views) {                                 // preview: no page loads, so switch view and search here
        e.preventDefault();
        if (location.hash !== '#sok') location.hash = '#sok';
        search(q);
      } else if (document.querySelector('[data-search-results]')) {
        e.preventDefault();
        if (history.replaceState) history.replaceState(null, '', 'sok.html?q=' + encodeURIComponent(q));
        search(q);
      }
    });
  });
  var asked = /[?&]q=([^&]*)/.exec(location.search);
  if (asked) search(decodeURIComponent(asked[1].replace(/\+/g, ' ')));

  // ---------- Cookie consent: asked once, remembered in the browser ----------
  var consent = null, memory = null;
  function readConsent() { try { return localStorage.getItem('mobilisten-samtykke'); } catch (e) { return memory; } }
  function saveConsent(v) {
    memory = v;
    try { localStorage.setItem('mobilisten-samtykke', v); } catch (e) { /* kept for this visit only */ }
    document.documentElement.classList.add('cookies-set');
    document.querySelectorAll('[data-cookie-opt]').forEach(function (i) { i.checked = v.split(',').indexOf(i.name) > -1; });
  }
  consent = readConsent();
  if (consent) saveConsent(consent);
  else document.querySelectorAll('[data-cookie]').forEach(function (el) { el.hidden = false; });
  document.querySelectorAll('[data-cookie-set]').forEach(function (b) {
    b.addEventListener('click', function () {
      saveConsent(b.getAttribute('data-cookie-set') === 'alle' ? 'statistikk,markedsforing' : 'nodvendige');
    });
  });
  document.querySelectorAll('[data-cookie-form]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var on = [];
      f.querySelectorAll('[data-cookie-opt]:checked').forEach(function (i) { on.push(i.name); });
      saveConsent(on.length ? on.join(',') : 'nodvendige');
      f.querySelector('[data-done]').hidden = false;
    });
  });

  // Forms have nowhere to go in the design preview
  document.querySelectorAll('form[data-demo]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var go = f.getAttribute('data-go');
      if (go) { location.href = go; return; }
      var done = f.querySelector('[data-done]');
      if (done) done.hidden = false;
    });
  });
})();
