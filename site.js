/* Innovationsdrehscheibe – kleine Helfer, ohne externe Bibliotheken */
(function () {
  var EN = document.documentElement.lang === 'en';

  // Höhe der fixierten Topbar für den darunterliegenden Kopf
  var tb = document.querySelector('.topbar');
  function setTb() { if (tb) document.documentElement.style.setProperty('--tb', tb.offsetHeight + 'px'); }
  setTb(); window.addEventListener('resize', setTb);
  // Mobiles Menü
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('hauptnav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', open ? 'false' : 'true');
      nav.classList.toggle('open', !open);
    });
    nav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') { btn.setAttribute('aria-expanded', 'false'); nav.classList.remove('open'); }
    });
  }

  // Radar: Feld-Filter, Typ-Filter, Suche, Zähler
  var list = document.getElementById('entries');
  if (list) {
    var items = Array.prototype.slice.call(list.querySelectorAll('.entry'));
    var btns = document.querySelectorAll('.filters button');
    var search = document.getElementById('radar-suche');
    var typ = document.getElementById('radar-typ');
    var tag = document.getElementById('radar-tag');
    var reg = document.getElementById('radar-region');
    var count = document.getElementById('radar-count');
    var empty = document.getElementById('radar-leer');
    var field = 'alle';
    function apply() {
      var q = search ? search.value.trim().toLowerCase() : '';
      var t = typ ? typ.value : '';
      var tg = tag ? tag.value : '';
      var rg = reg ? reg.value : '';
      var n = 0;
      items.forEach(function (it) {
        var ok = (field === 'alle' || it.getAttribute('data-f') === field) &&
                 (!t || it.getAttribute('data-t') === t) &&
                 (!tg || (it.getAttribute('data-q') || '').split('|').indexOf(tg) !== -1) &&
                 (!rg || it.getAttribute('data-r') === rg) &&
                 (!q || it.textContent.toLowerCase().indexOf(q) !== -1);
        it.hidden = !ok;
        if (ok) n++;
      });
      if (count) count.textContent = n;
      if (empty) empty.hidden = n !== 0;
    }
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        field = b.getAttribute('data-f');
        btns.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        apply();
      });
    });
    if (search) search.addEventListener('input', apply);
    if (typ) typ.addEventListener('change', apply);
    if (tag) tag.addEventListener('change', apply);
    if (reg) reg.addEventListener('change', apply);
    var reset = document.getElementById('radar-reset');
    if (reset) reset.addEventListener('click', function () {
      if (search) search.value = ''; if (typ) typ.value = ''; if (tag) tag.value = ''; if (reg) reg.value = ''; field = 'alle';
      btns.forEach(function (x) { x.setAttribute('aria-pressed', x.getAttribute('data-f') === 'alle' ? 'true' : 'false'); });
      apply();
    });
    apply();
  }

  // E-Mail-Adresse kopieren
  document.querySelectorAll('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var text = b.getAttribute('data-copy');
      var done = function () { var o = b.textContent; b.textContent = EN ? 'Copied ✓' : 'Kopiert ✓'; setTimeout(function () { b.textContent = o; }, 1800); };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () {});
    });
  });

  // Animiertes Radar: Vorschau beim Überfahren, Projektlink, Sprung zum Eintrag
  document.querySelectorAll('.radar-viz').forEach(function (box) {
    var p = box.querySelector('.radar-panel'); if (!p) return;
    var fEl = p.querySelector('.rp-field'), tEl = p.querySelector('.rp-title'), mEl = p.querySelector('.rp-meta');
    var go = p.querySelector('.rp-go'), pj = p.querySelector('.rp-proj');
    var dots = box.querySelectorAll('.rdot');
    function show(a) {
      dots.forEach(function (d) { d.classList.toggle('active', d === a); });
      fEl.textContent = a.getAttribute('data-field');
      fEl.style.color = a.getAttribute('data-color');
      tEl.textContent = a.getAttribute('data-title');
      mEl.textContent = a.getAttribute('data-meta');
      go.textContent = EN ? 'Go to entry →' : 'Zum Eintrag →';
      go.setAttribute('href', a.getAttribute('data-href'));
      var proj = a.getAttribute('data-proj');
      if (proj) { pj.hidden = false; pj.textContent = (EN ? 'Project idea ' : 'Projektidee ') + proj + ' →'; pj.setAttribute('href', 'projekt-' + proj.toLowerCase().replace('-', '') + '.html'); }
      else { pj.hidden = true; }
    }
    var lastPointer = '', wasActive = false;
    dots.forEach(function (a) {
      a.addEventListener('pointerdown', function (e) { lastPointer = e.pointerType; wasActive = a.classList.contains('active'); });
      a.addEventListener('mouseenter', function () { show(a); });
      a.addEventListener('focus', function () { show(a); });
      // Auf Touch-Geräten: erster Tipp zeigt die Vorschau, zweiter öffnet den Eintrag
      a.addEventListener('click', function (e) {
        if (lastPointer === 'touch' && !wasActive) { e.preventDefault(); show(a); }
      });
    });
  });

  // Radar-Seite: Ziel sichtbar machen, auch wenn Filter aktiv sind
  function revealTarget() {
    if (!location.hash || location.hash.indexOf('#e-') !== 0) return;
    var el = document.getElementById(location.hash.slice(1));
    if (el && el.hidden) { var r = document.getElementById('radar-reset'); if (r) r.click(); }
    if (el) el.scrollIntoView({ block: 'center', behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  }
  window.addEventListener('hashchange', revealTarget);
  revealTarget();

  // Querschnitt: Faden hervorheben, Animation bei reduzierter Bewegung anhalten
  var qsvg = document.querySelector('.qs-svg');
  if (qsvg) {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches && qsvg.pauseAnimations) qsvg.pauseAnimations();
    var keys = document.querySelectorAll('.qs-key');
    keys.forEach(function (k) {
      k.addEventListener('click', function () {
        var on = k.getAttribute('aria-pressed') !== 'true';
        keys.forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
        qsvg.querySelectorAll('.thread').forEach(function (t) { t.classList.remove('on'); });
        if (on) {
          k.setAttribute('aria-pressed', 'true');
          qsvg.classList.add('focus');
          qsvg.querySelector('.thread[data-thread="' + k.getAttribute('data-thread') + '"]').classList.add('on');
        } else { qsvg.classList.remove('focus'); }
      });
    });
  }

  // Nach oben
  var top = document.querySelector('.totop');
  if (top) {
    var onScroll = function () { top.classList.toggle('show', window.scrollY > 900); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }
})();
