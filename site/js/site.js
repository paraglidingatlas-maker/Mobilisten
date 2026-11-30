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
    }
    brand.addEventListener('change', function () { fillModels(); show(); });
    model.addEventListener('change', show);
    fault.addEventListener('change', show);
    fillModels();
    show();
  });

  // Forms have nowhere to go in the design preview
  document.querySelectorAll('form[data-demo]').forEach(function (f) {
    f.addEventListener('submit', function (e) { e.preventDefault(); });
  });
})();
