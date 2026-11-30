// Mobilisten: small page behaviours. No dependencies.
(function () {
  // Mobile menu
  document.querySelectorAll('[data-menu-btn]').forEach(function (btn) {
    var nav = btn.closest('.header').querySelector('.nav');
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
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

  // Repair picker. Models here are examples; the full list comes from content/reparasjon-modeller.csv.
  var models = {
    Apple: ['iPhone 14 Pro Max', 'iPhone 14 Pro', 'iPhone 12 mini'],
    Samsung: ['Galaxy S23 Ultra', 'Galaxy S22 Ultra']
  };
  document.querySelectorAll('[data-picker]').forEach(function (picker) {
    var brand = picker.querySelector('[data-brand]');
    var model = picker.querySelector('[data-model]');
    var fault = picker.querySelector('[data-fault]');
    var out = picker.querySelector('[data-picker-out]');
    function fillModels() {
      model.innerHTML = '';
      (models[brand.value] || []).forEach(function (m) {
        var o = document.createElement('option');
        o.textContent = m;
        model.appendChild(o);
      });
    }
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
          return picked[k].indexOf(t.getAttribute('data-' + k)) > -1;
        });
        t.hidden = !ok;
        if (ok) n++;
      });
      var text = n + (n === 1 ? ' mobil' : ' mobiler');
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

  // Forms have nowhere to go in the design preview
  document.querySelectorAll('form[data-demo]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var go = f.getAttribute('data-go');
      if (go) location.href = go;
    });
  });
})();
