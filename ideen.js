/* Ideen-Konfigurator – läuft vollständig im Browser, ohne Übertragung */
(function () {
  var dataEl = document.getElementById('ik-data');
  var input = document.getElementById('idee');
  if (!dataEl || !input) return;
  var D = JSON.parse(dataEl.textContent);
  var N = D.names;
  var EN = document.documentElement.lang === 'en';
  function L(de, en) { return EN ? en : de; }
  var TAG_NAMES = EN ? { 'Sensorik & KI': 'Sensing & AI', 'Kreislauf': 'Circularity', 'Abwärme': 'Waste heat' } : { 'Sensorik & KI': 'Sensorik & KI', 'Kreislauf': 'Kreislauf', 'Abwärme': 'Abwärme' };
  var COLORS = { schall: 'var(--schall)', kuehl: 'var(--kuehl)', co2: 'var(--co2)', boden: 'var(--boden)', wasser: 'var(--wasser)' };

  // Schlüsselbegriffe je Feld (Wortstämme; auch in zusammengesetzten Wörtern erkannt)
  var FIELD_KEYS = {
    schall: ['lärm', 'laerm', 'schall', 'akust', 'geräusch', 'dezibel', 'leise', 'ventilat', 'lüfter', 'tonal', 'dämpf', 'absorb', 'haube', 'einhaus', 'immission', 'noise', 'sound', 'acoust', 'quiet', 'fan', 'decibel', 'enclos', 'muffl'],
    kuehl: ['kühl', 'kuehl', 'kälte', 'kaelte', 'wärmepump', 'waermepump', 'klima', 'rückkühl', 'adiabat', 'kältemittel', 'r290', 'chiller', 'hitze', 'temperatur', 'heiz', 'fernwärme', 'cool', 'heatpump', 'districtheat', 'refrig', 'hvac', 'evapor', 'heating'],
    co2: ['co2', 'kohlenstoff', 'carbon', 'treibhaus', 'abscheid', 'dac', 'sorben', 'pflanzenkohle', 'biokohle', 'biochar', 'zertifik', 'senke', 'klimaneutral', 'gesteinsmehl', 'verwitter', 'mineralis', 'capture', 'sequest', 'removal', 'greenhouse', 'weathering'],
    boden: ['boden', 'erosion', 'hanglage', 'hangsicher', 'hangrutsch', 'böschung', 'boeschung', 'geotextil', 'rutsch', 'deich', 'substrat', 'erdaushub', 'setzung', 'erdreich', 'wall', 'begrün', 'soil', 'slope', 'embankment', 'geotext', 'landslide', 'levee', 'dike', 'excavat', 'erosi'],
    wasser: ['wasser', 'regenwasser', 'niederschlag', 'regenrückhalt', 'grauwasser', 'versicker', 'schwamm', 'retention', 'feucht', 'starkregen', 'zisterne', 'verdunst', 'trinkwasser', 'abwasser', 'water', 'rainwater', 'rainfall', 'storm', 'sponge', 'greywater', 'graywater', 'cistern', 'drain', 'humid']
  };
  var TAG_KEYS = {
    'Sensorik & KI': ['sensor', 'iot', 'künstlich', 'daten', 'monitor', 'überwach', 'digital', 'zwilling', 'messung', 'messdaten', 'messtechnik', 'messen', 'algorith', 'prognos', 'lorawan', 'satellit', 'steuerung', 'regelung', 'artificial', 'data', 'monitor', 'twin', 'measur', 'predict'],
    'Kreislauf': ['recycl', 'rückbau', 'rueckbau', 'kreislauf', 'reststoff', 'wiederverw', 'modular', 'abfall', 'sekundär', 'erdaushub', 'upcycl', 'circular', 'reuse', 'dismantl', 'secondary'],
    'Abwärme': ['abwärme', 'abwaerme', 'fernwärme', 'wärmerück', 'wärmenutz', 'rechenzentr', 'serverwärme', 'wasteheat', 'datacent', 'districtheat', 'heatrecover']
  };
  var SHORT = { ki: 'Sensorik & KI', ai: 'Sensorik & KI' };
  var ORT_KEYS = {
    rechenzentrum: ['rechenzentr', 'datacent', 'server'],
    dach: ['dach', 'gründach', 'fassade', 'gebäude', 'gebaeude', 'hochbau', 'holzbau', 'technikzentrale', 'büro', 'wohnbau', 'roof', 'building', 'facade', 'office', 'residential'],
    boeschung: ['böschung', 'boeschung', 'deich', 'straße', 'strasse', 'bahn', 'autobahn', 'hanglage', 'wall', 'slope', 'embankment', 'motorway', 'roadside', 'railway', 'highway', 'levee', 'dike'],
    energie: ['batteriespeicher', 'bess', 'kraftwerk', 'umspann', 'solarpark', 'windpark', 'trafo', 'battery', 'substation', 'transformer'],
    quartier: ['quartier', 'stadt', 'kommun', 'siedlung', 'wohngebiet', 'schule', 'klinik', 'district', 'cities', 'urban', 'municipal', 'neighbourhood', 'neighborhood', 'school', 'hospital']
  };
  var ORT_NAMES = EN ? { rechenzentrum: 'Data centre', dach: 'Building: roof, façade, plant room', boeschung: 'Slope, dike & transport route', energie: 'Energy site', quartier: 'District & urban climate' } : { rechenzentrum: 'Rechenzentrum', dach: 'Gebäude: Dach, Fassade, Technikzentrale', boeschung: 'Böschung, Deich & Verkehrsweg', energie: 'Energiestandort', quartier: 'Quartier & Stadtklima' };
  var ROLES = EN ? {
    schall: ['Acoustic test institute or noise consultant', 'Manufacturer of noise control and enclosures'],
    kuehl: ['Manufacturer of heat pumps or chillers', 'Refrigeration and HVAC contractor'],
    co2: ['Research on carbon capture or biochar', 'Certifier for carbon removals'],
    boden: ['Geotechnical or soil research', 'Landscaping and earthworks'],
    wasser: ['Urban drainage or water management', 'Stormwater management planner']
  } : {
    schall: ['Akustik-Prüfinstitut oder Schallgutachter', 'Hersteller von Schallschutz und Einhausungen'],
    kuehl: ['Hersteller von Wärmepumpen oder Kälteanlagen', 'Anlagenbauer Kälte- und Klimatechnik'],
    co2: ['Forschung zu CO₂-Abscheidung oder Pflanzenkohle', 'Zertifizierer für CO₂-Entnahmen'],
    boden: ['Geotechnik- oder Bodenforschung', 'Landschafts- und Erdbau'],
    wasser: ['Stadtentwässerung oder Wasserwirtschaft', 'Planer für Regenwassermanagement']
  };
  var ORT_ROLES = EN ? {
    rechenzentrum: 'Data centre operator as pilot site', dach: 'Owner or developer of a suitable building',
    boeschung: 'Municipality or infrastructure owner with a pilot section', energie: 'Operator of an energy site', quartier: 'Municipality or housing company'
  } : {
    rechenzentrum: 'Betreiber eines Rechenzentrums als Pilotstandort', dach: 'Bauherr oder Eigentümer eines geeigneten Gebäudes',
    boeschung: 'Kommune oder Baulastträger mit Pilotstrecke', energie: 'Betreiber eines Energiestandorts', quartier: 'Kommune oder Wohnungsunternehmen'
  };
  var TAG_ROLES = EN ? { 'Sensorik & KI': 'Specialist in sensing, IoT or data analysis', 'Kreislauf': 'Partner for recycling and dismantling', 'Abwärme': 'Planner for heat networks and waste heat use' } : { 'Sensorik & KI': 'Spezialist für Sensorik, IoT oder Datenanalyse', 'Kreislauf': 'Partner für Recycling und Rückbau', 'Abwärme': 'Planer für Wärmenetze und Abwärmenutzung' };

  function tokens(t) {
    return t.toLowerCase().replace(/co₂/g, 'co2').replace(/waste[ -]heat/g, 'wasteheat').replace(/heat[ -]pump/g, 'heatpump').replace(/data[ -]cent/g, 'datacent').replace(/district[ -]heat/g, 'districtheat').replace(/heat[ -]recover/g, 'heatrecover').split(/[^a-z0-9äöüß]+/).filter(Boolean);
  }
  var STOP = ['eine', 'einer', 'einen', 'eines', 'nicht', 'durch', 'werden', 'wird', 'sollen', 'soll', 'kann', 'können', 'dabei', 'diese', 'dieser', 'dieses', 'unsere', 'meine', 'damit', 'sowie', 'oder', 'auch', 'mehr', 'ohne', 'gegen', 'unter', 'über', 'beim', 'zwischen', 'deren', 'dessen', 'welche', 'welcher', 'idee', 'ideen', 'projekt', 'neue', 'neuen', 'neuer', 'which', 'would', 'should', 'could', 'their', 'there', 'these', 'those', 'about', 'between', 'without', 'project', 'using', 'where', 'while'];
  function countKeys(toks, keys) {
    var n = 0;
    toks.forEach(function (t) { keys.forEach(function (k) { if (k.length <= 3 ? t === k : t.indexOf(k) !== -1) n++; }); });
    return n;
  }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function link(href, text, ext) { var a = el('a', null, text); a.href = href; if (ext) { a.target = '_blank'; a.rel = 'noopener'; } return a; }
  function clear(n) { while (n.firstChild) n.removeChild(n.firstChild); }

  // Volltext je Eintrag vorbereiten
  D.entries.forEach(function (e) { e._t = e.t.toLowerCase().replace(/co₂/g, 'co2'); e._x = (e.x + ' ' + e.s).toLowerCase().replace(/co₂/g, 'co2'); });

  var out = document.getElementById('ik-out'), empty = document.getElementById('ik-empty');
  // Geführte Auswahl (Schritte 1–3)
  var sel = { ort: [], feld: [], tag: [] };
  document.querySelectorAll('.ik-chips').forEach(function (g) {
    var key = g.getAttribute('data-group');
    g.querySelectorAll('button').forEach(function (b) {
      b.addEventListener('click', function () {
        var v = b.getAttribute('data-v'), on = b.getAttribute('aria-pressed') !== 'true';
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
        var arr = sel[key], i = arr.indexOf(v);
        if (on && i === -1) arr.push(v); if (!on && i !== -1) arr.splice(i, 1);
        run();
      });
    });
  });
  function run() {
    var text = input.value.trim();
    var anySel = sel.ort.length + sel.feld.length + sel.tag.length > 0;
    if (text.length < 12 && !anySel) { out.hidden = true; empty.hidden = false; return; }
    var toks = tokens(text);
    // Felder
    var fs = {};
    Object.keys(FIELD_KEYS).forEach(function (f) { fs[f] = countKeys(toks, FIELD_KEYS[f]) + (sel.feld.indexOf(f) !== -1 ? 3 : 0); });
    var maxF = Math.max.apply(null, Object.keys(fs).map(function (k) { return fs[k]; })) || 1;
    var fields = Object.keys(fs).filter(function (f) { return fs[f] > 0; }).sort(function (a, b) { return fs[b] - fs[a]; });
    // Querschnitt
    var tg = {};
    Object.keys(TAG_KEYS).forEach(function (k) { tg[k] = countKeys(toks, TAG_KEYS[k]); });
    toks.forEach(function (t) { if (SHORT[t]) tg[SHORT[t]] = (tg[SHORT[t]] || 0) + 1; });
    sel.tag.forEach(function (t) { tg[t] = (tg[t] || 0) + 2; });
    var tags = Object.keys(tg).filter(function (k) { return tg[k] > 0; });
    // Orte
    var orte = Object.keys(ORT_KEYS).filter(function (o) { return countKeys(toks, ORT_KEYS[o]) > 0 || sel.ort.indexOf(o) !== -1; });
    // Einträge bewerten
    var q6 = []; toks.forEach(function (t) { if (t.length >= 5 && STOP.indexOf(t) === -1) { var s = t.slice(0, 6); if (q6.indexOf(s) === -1) q6.push(s); } });
    var scored = D.entries.map(function (e) {
      var s = 0, hits = 0;
      q6.forEach(function (q) { if (e._t.indexOf(q) !== -1) { s += 1.5; hits++; } else if (e._x.indexOf(q) !== -1) { s += 1; hits++; } });
      if (fields.indexOf(e.f) !== -1) s += 1.5 * (fs[e.f] / maxF) + 0.5;
      if (fields.indexOf(e.sf) !== -1) s += 0.75;
      e.tags.forEach(function (t) { if (tags.indexOf(t) !== -1) s += 1.5; });
      e.orte.forEach(function (o) { if (orte.indexOf(o) !== -1) s += 1; });
      return { e: e, s: s, hits: hits };
    }).filter(function (r) { return r.s >= 2.5 && (r.hits > 0 || r.s >= 3.5); }).sort(function (a, b) { return b.s - a.s; });
    var top = scored.slice(0, 6);

    // --- Ausgabe ---
    empty.hidden = true; out.hidden = false;
    var fEl = document.getElementById('ik-fields'); clear(fEl);
    if (!fields.length) fEl.appendChild(el('p', 'ik-note', L('Noch kein Feld eindeutig erkannt – nennen Sie Anlage, Material oder Ziel.', 'No field clearly recognised yet – name the equipment, material or goal.')));
    fields.forEach(function (f) {
      var row = el('div', 'ik-bar');
      row.appendChild(el('span', null, N[f]));
      var track = el('i'); var fill = el('b'); fill.style.width = Math.round(fs[f] / maxF * 100) + '%'; fill.style.background = COLORS[f];
      track.appendChild(fill); row.appendChild(track); fEl.appendChild(row);
    });
    var sEl = document.getElementById('ik-syn'); clear(sEl);
    if (fields.length >= 2) {
      var pairs = [];
      for (var i = 0; i < Math.min(fields.length, 3); i++) for (var j = i + 1; j < Math.min(fields.length, 3); j++) {
        var a = fields[i], b = fields[j];
        var id = D.syn.indexOf(a + '-' + b) !== -1 ? a + '-' + b : (D.syn.indexOf(b + '-' + a) !== -1 ? b + '-' + a : null);
        if (id) pairs.push([id, N[a] + ' × ' + N[b]]);
      }
      if (pairs.length) {
        sEl.appendChild(el('span', null, L('Ihre Idee liegt an der Schnittstelle: ', 'Your idea sits at the interface: ')));
        pairs.forEach(function (p, k) { if (k) sEl.appendChild(document.createTextNode(' · ')); sEl.appendChild(link('felder.html#syn-' + p[0], p[1])); });
        var sc = D.syncards && D.syncards[pairs[0][0]];
        if (sc) {
          var box = el('div', 'ik-syncard');
          box.appendChild(el('small', null, L('SYNERGIE-VORSCHLAG · ', 'SYNERGY SUGGESTION · ') + pairs[0][1].toUpperCase()));
          box.appendChild(el('strong', null, sc.t));
          box.appendChild(el('p', null, sc.x));
          var more = link('felder.html#syn-' + pairs[0][0], L('In der Synergie-Matrix ansehen →', 'View in the synergy matrix →')); box.appendChild(more);
          sEl.appendChild(box);
        }
      }
    }
    var tEl = document.getElementById('ik-tags'); clear(tEl);
    if (!tags.length) tEl.appendChild(el('p', 'ik-note', L('Kein Querschnittsthema erkannt. Tipp: Gibt es Sensorik, Daten, Rückbau oder Abwärme in Ihrer Idee?', 'No cross-cutting theme recognised. Tip: does your idea involve sensors, data, dismantling or waste heat?')));
    tags.forEach(function (t) {
      var a = link('querschnitt.html#' + ({ 'Sensorik & KI': 'sensorik', 'Kreislauf': 'kreislauf', 'Abwärme': 'abwaerme' })[t], TAG_NAMES[t] || t);
      a.className = 'ik-tag'; tEl.appendChild(a);
    });
    var pEl = document.getElementById('ik-pubs'); clear(pEl);
    if (!top.length) pEl.appendChild(el('li', 'ik-note', L('Noch keine passende Publikation im Radar – ein guter Grund für eine vertiefte Recherche.', 'No matching publication in the radar yet – a good reason for in-depth research.')));
    top.forEach(function (r) {
      var e = r.e, li = el('li', 'c-' + e.f);
      var head = el('div', 'ik-pub-head'); head.appendChild(el('span', 'dot')); head.appendChild(el('small', null, N[e.f] + ' · ' + e.typ));
      li.appendChild(head);
      var h = el('strong'); h.appendChild(link('radar.html#' + e.id, e.t)); li.appendChild(h);
      li.appendChild(el('p', null, e.x));
      var src = el('small', 'ik-src'); src.appendChild(link(e.u, e.q + ' · ' + e.d, true)); li.appendChild(src);
      pEl.appendChild(li);
    });
    var roles = [];
    fields.slice(0, 3).forEach(function (f) { ROLES[f].forEach(function (r) { if (roles.indexOf(r) === -1) roles.push(r); }); });
    orte.forEach(function (o) { if (roles.indexOf(ORT_ROLES[o]) === -1) roles.unshift(ORT_ROLES[o]); });
    tags.forEach(function (t) { if (roles.indexOf(TAG_ROLES[t]) === -1) roles.push(TAG_ROLES[t]); });
    var rEl = document.getElementById('ik-roles'); clear(rEl);
    roles.slice(0, 7).forEach(function (r) { rEl.appendChild(el('li', null, r)); });
    if (!roles.length) rEl.appendChild(el('li', 'ik-note', L('Rollen erscheinen, sobald Felder erkannt sind.', 'Roles appear as soon as fields are recognised.')));
    var iEl = document.getElementById('ik-inst'); clear(iEl);
    var inst = [];
    scored.slice(0, 12).forEach(function (r) { if (r.e.p && inst.every(function (x) { return x.p !== r.e.p; })) inst.push(r.e); });
    inst.slice(0, 5).forEach(function (e) {
      var li = el('li', 'c-' + e.f); li.appendChild(el('span', 'dot'));
      li.appendChild(link('radar.html#' + e.id, e.p)); li.appendChild(el('small', null, N[e.f])); iEl.appendChild(li);
    });
    if (!inst.length) iEl.appendChild(el('li', 'ik-note', L('Noch keine passenden Institutionen im Radar.', 'No matching institutions in the radar yet.')));
    var prEl = document.getElementById('ik-proj'); clear(prEl);
    var projIds = {}; top.forEach(function (r) { if (r.e.proj) projIds[r.e.proj] = 1; });
    D.projects.forEach(function (p) { if (projIds[p.id] || p.orte.some(function (o) { return orte.indexOf(o) !== -1; })) { var li = el('li'); var a = link(p.h, p.id + ' ' + p.t); li.appendChild(a); prEl.appendChild(li); } });
    orte.forEach(function (o) { var li = el('li'); li.appendChild(link('orte.html#' + o, L('Anwendungsort: ', 'Application site: ') + ORT_NAMES[o])); prEl.appendChild(li); });
    if (!prEl.children.length) prEl.appendChild(el('li', 'ik-note', L('Noch keine verwandte Projektidee – vielleicht wird Ihre die erste.', 'No related project idea yet – perhaps yours will be the first.')));
    // Einreichen
    var summary = L('Idee:\n', 'Idea:\n') + (text ? text.slice(0, 1500) : L('(keine Beschreibung)', '(no description)')) + L('\n\nErkannte Felder: ', '\n\nRecognised fields: ') + (fields.map(function (f) { return N[f]; }).join(', ') || '–') +
      L('\nQuerschnittsthemen: ', '\nCross-cutting themes: ') + (tags.map(function (t) { return TAG_NAMES[t] || t; }).join(', ') || '–') + L('\nAnwendungsorte: ', '\nApplication sites: ') + (orte.map(function (o) { return ORT_NAMES[o]; }).join(', ') || '–');
    document.getElementById('ik-send').href = 'mailto:info@crossfield-labs.com?subject=' + encodeURIComponent(L('Idee zur Recherche', 'Idea for research')) + '&body=' + encodeURIComponent(summary);
    document.getElementById('ik-copy').onclick = function () {
      var b = this; if (navigator.clipboard) navigator.clipboard.writeText(summary).then(function () { var o = b.textContent; b.textContent = L('Kopiert ✓', 'Copied ✓'); setTimeout(function () { b.textContent = o; }, 1800); }, function () {});
    };
  }
  var timer;
  input.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(run, 200); });
  document.querySelectorAll('[data-ex]').forEach(function (b) {
    b.addEventListener('click', function () { input.value = b.getAttribute('data-ex'); run(); input.focus(); });
  });
  run();
})();
