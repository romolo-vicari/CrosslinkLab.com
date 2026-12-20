#!/usr/bin/env python3
"""Crossfield Lab – erzeugt die englische Fassung unter /en aus den deutschen Seiten.

Ablauf: nach build.py ausführen.
    python3 _tools/translate.py            # schreibt en/*.html, meldet fehlende Übersetzungen
    python3 _tools/translate.py --missing  # schreibt zusätzlich _tools/i18n/missing.json

Übersetzungen kommen aus
  * _tools/i18n/en.json  – Wörterbuch für Seitentexte (Schlüssel = deutscher Text/HTML-Inhalt eines Absatzes)
  * _data/<feld>.json    – Feld "en" je Eintrag: {"titel", "text", "synergie"}
Fehlt eine Übersetzung, bleibt der deutsche Text stehen und wird gemeldet.
"""
import json, re, sys, glob, html, copy
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag, Comment, Doctype

ROOT = Path(__file__).resolve().parents[1]
I18N = ROOT / '_tools' / 'i18n'
OUT = ROOT / 'en'
PAGES = sorted(p.name for p in ROOT.glob('*.html'))

BLOCKS = {'p', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'dt', 'dd', 'th', 'td', 'figcaption', 'blockquote',
          'label', 'button', 'legend', 'summary', 'option', 'title', 'div', 'text', 'small'}
SKIP = {'script', 'style', 'code', 'svg'}
ATTRS = ['aria-label', 'alt', 'title', 'placeholder', 'data-title', 'data-meta', 'data-field', 'data-ex', 'data-pair']
MONTHS = dict(zip('Januar Februar März April Mai Juni Juli August September Oktober November Dezember'.split(),
                  'January February March April May June July August September October November December'.split()))

D = json.loads((I18N / 'en.json').read_text(encoding='utf-8')) if (I18N / 'en.json').exists() else {}
D = {re.sub(r'\s+', ' ', k).strip(): v for k, v in D.items()}
# Einträge aus den Daten
for f in glob.glob(str(ROOT / '_data' / '*.json')):
    if f.endswith('meta.json'):
        continue
    for e in json.loads(Path(f).read_text(encoding='utf-8')):
        en = e.get('en') or {}
        for k in ('titel', 'text', 'programm', 'frist', 'wer', 'ebene'):
            if en.get(k) and e.get(k):
                D.setdefault(html.escape(e[k], quote=False), html.escape(en[k], quote=False))
        if en.get('synergie'):
            de = re.sub(r'^Idee:\s*', '', e['synergie'])
            D.setdefault(html.escape(de, quote=False), html.escape(re.sub(r'^Idea:\s*', '', en['synergie']), quote=False))
            D.setdefault(html.escape(e['synergie'], quote=False), html.escape(en['synergie'], quote=False))

TERMS = {k: v for k, v in json.loads((I18N / 'terms_en.json').read_text(encoding='utf-8')).items() if not k.startswith('_')} if (I18N / 'terms_en.json').exists() else {}
MISSING = {}


def terms(s):
    for k in sorted(TERMS, key=len, reverse=True):
        s = s.replace(html.escape(k, quote=False), html.escape(TERMS[k], quote=False))
    return s


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def tr_text(s, page, report=True, lenient=False):
    """Übersetzt einen reinen Text (HTML-escaped Schlüssel). Gibt None zurück, wenn unbekannt."""
    key = norm(s)
    if not key or not re.search(r'[A-Za-zÄÖÜäöüß]', html.unescape(key)):
        return s
    if key in D:
        return D[key]
    nums = re.findall(r'\d+', key)
    if nums:
        tpl = re.sub(r'\d+', '{n}', key)
        if tpl in D:
            out = D[tpl]
            for n in nums:
                out = out.replace('{n}', n, 1)
            return out
    m = re.fullmatch(r'STAND (\S+) (\d{4})', key)
    if m:
        mo = {k.upper(): v.upper() for k, v in MONTHS.items()}.get(m.group(1), m.group(1))
        return f'AS OF {mo} {m.group(2)}'
    m = re.fullmatch(r'(Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember)( \d{4})', key)
    if m:
        return MONTHS[m.group(1)] + m.group(2)
    if ' · ' in key:
        parts = [tr_text(p, page, False, lenient) for p in key.split(' · ')]
        if lenient:
            parts = [q if q is not None else terms(p) for q, p in zip(parts, key.split(' · '))]
        if all(p is not None for p in parts):
            return ' · '.join(parts)
    m = re.fullmatch(r'([^:]{2,20}): (.+) \(([^()]+)\)', key)
    if m:
        parts = [tr_text(g, page, False) for g in m.groups()]
        if all(p is not None for p in parts):
            return f'{parts[0]}: {parts[1]} ({parts[2]})'
    if re.fullmatch(r'TRL [\d–\-]+|P-\d{3}|[A-Z0-9-]{1,6}', key):
        return key
    if lenient:
        return terms(key)
    if report:
        MISSING.setdefault(key, page)
    return None


def esc_text(node):
    return html.escape(str(node), quote=False)


def inner(tag):
    return norm(''.join(str(c) if isinstance(c, Tag) else esc_text(c) for c in tag.contents if not isinstance(c, Comment)))


STRUCT = BLOCKS | {'nav', 'svg', 'ul', 'ol', 'section', 'header', 'footer', 'form', 'table', 'select', 'input', 'textarea'}


def has_block_desc(tag):
    return any(isinstance(d, Tag) and d.name in STRUCT for d in tag.descendants)


def translate_nodes(tag, page, report):
    ok = True
    for c in list(tag.children):
        if isinstance(c, (Comment, Doctype)):
            continue
        if isinstance(c, NavigableString):
            raw = str(c)
            if not raw.strip():
                continue
            ext = tag.name == 'a' and str(tag.get('href', '')).startswith('http')
            t = tr_text(esc_text(c), page, report, ext)
            if t is None:
                ok = False
                continue
            lead = raw[:len(raw) - len(raw.lstrip())]
            trail = raw[len(raw.rstrip()):]
            c.replace_with(NavigableString(lead + html.unescape(t) + trail))
        elif isinstance(c, Tag) and c.name == 'svg':
            for t in c.find_all(['text', 'title']):
                if not t.find(['text', 'title']):
                    ok = translate_block(t, page) and ok
        elif isinstance(c, Tag) and c.name not in SKIP:
            if c.name in BLOCKS and not has_block_desc(c):
                ok = translate_block(c, page) and ok
            else:
                ok = translate_nodes(c, page, report) and ok
    return ok


def translate_block(tag, page):
    key = inner(tag)
    if not key or not re.search(r'[A-Za-zÄÖÜäöüß]', html.unescape(re.sub(r'<[^>]+>', '', key))):
        return True
    if key in D:
        frag = BeautifulSoup(D[key], 'html.parser')
        tag.clear()
        for c in list(frag.contents):
            tag.append(c)
        return True
    if '<' not in key:
        t = tr_text(key, page, True)
        if t is None:
            return False
        tag.clear()
        tag.append(NavigableString(html.unescape(t)))
        return True
    # Inline-Markup: zuerst einzelne Textteile versuchen, sonst den ganzen Absatz melden
    trial = copy.copy(tag)
    if translate_nodes(trial, page, False):
        tag.clear()
        for c in list(trial.contents):
            tag.append(c)
        return True
    MISSING.setdefault(key, page)
    return False


def tr_plain(s, page, lenient=False):
    """Für JSON-Werte (unescaped Text)."""
    if not isinstance(s, str):
        return s
    t = tr_text(html.escape(s, quote=False), page, True, lenient)
    return html.unescape(t) if t is not None else s


LENIENT_KEYS = ('p', 'q')  # Institutionen und Quellen: Eigennamen, nur bekannte Begriffe übersetzen


def walk_json(o, page, skip=('@context', '@type', 'url', 'u', 'id', 'h', 'f', 'sf', 'tags', 'orte', 'syn', 'proj'), lenient=False):
    if isinstance(o, dict):
        return {k: (v if k in skip else walk_json(v, page, skip, k in LENIENT_KEYS)) for k, v in o.items()}
    if isinstance(o, list):
        return [walk_json(v, page, skip, lenient) for v in o]
    return tr_plain(o, page, lenient)


def asset(v):
    return not re.match(r'^(https?:|mailto:|tel:|#|/|data:|\.\./)', v) and not re.search(r'\.html(#.*)?$', v)


def lang_switch(soup, target, label, hreflang):
    links = soup.select_one('.topbar-links')
    if links and not links.select_one('a.lang-switch'):
        a = soup.new_tag('a', href=target, hreflang=hreflang)
        a['class'] = 'lang-switch'
        a['lang'] = hreflang
        a.string = label
        links.append(a)


def alternates(soup, page, en):
    head = soup.head
    for l in head.select('link[rel=alternate][hreflang]'):
        l.decompose()
    for hl, href in (('de', ('../' if en else '') + page), ('en', ('' if en else 'en/') + page)):
        l = soup.new_tag('link', rel='alternate', hreflang=hl, href=href)
        head.append(l)


def build_en(page):
    src = (ROOT / page).read_text(encoding='utf-8')
    soup = BeautifulSoup(src, 'html.parser')
    # Deutsche Seite: Sprachumschalter und hreflang ergänzen (als Text, damit der Rest unverändert bleibt)
    de_out = src
    sw = f'<a class="lang-switch" href="en/{page}" hreflang="en" lang="en">EN</a>'
    if 'class="lang-switch"' in de_out:
        de_out = re.sub(r'<a class="lang-switch"[^>]*>EN</a>', sw, de_out)
    else:
        de_out = re.sub(r'(<span class="topbar-links">.*?)(</span>)', lambda m: m.group(1) + sw + m.group(2), de_out, count=1, flags=re.S)
    alt = f'<link rel="alternate" hreflang="de" href="{page}">\n<link rel="alternate" hreflang="en" href="en/{page}">\n'
    de_out = re.sub(r'<link rel="alternate" hreflang="[a-z]+" href="[^"]*"/?>\n?', '', de_out)
    de_out = de_out.replace('</head>', alt + '</head>', 1)
    if de_out != src:
        (ROOT / page).write_text(de_out, encoding='utf-8')

    soup = BeautifulSoup(de_out, 'html.parser')
    soup.html['lang'] = 'en'
    sw = soup.select_one('a.lang-switch')
    if sw:
        sw['href'] = '../' + page
        sw['hreflang'] = sw['lang'] = 'de'
        sw.string = 'DE'
    alternates(soup, page, True)
    # Pfade zu Dateien
    for t in soup.find_all(True):
        for a in ('href', 'src'):
            if t.has_attr(a) and asset(t[a]):
                t[a] = '../' + t[a]
    # Externe Links mit englischer Entsprechung
    _lp = ROOT / '_tools/i18n/links_en.json'
    if _lp.exists():
        _lm = json.loads(_lp.read_text(encoding='utf-8'))
        for t in soup.find_all('a', href=True):
            if t['href'] in _lm:
                t['href'] = _lm[t['href']]
    # Auswahllisten: interne Werte deutsch lassen
    for o in soup.find_all('option'):
        if not o.has_attr('value'):
            o['value'] = o.get_text()
    # Skripte mit Daten
    for s in soup.find_all('script'):
        typ = s.get('type', '')
        if typ in ('application/json', 'application/ld+json') and s.string:
            data = json.loads(s.string.replace('<\\/', '</'))
            data = walk_json(data, page)
            s.string = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    # Texte
    body_and_head = [soup.head, soup.body]
    for root in body_and_head:
        if root:
            translate_nodes(root, page, True)
    # Attribute
    for t in soup.find_all(True):
        for a in ATTRS:
            if t.has_attr(a):
                v = tr_plain(t[a], page)
                t[a] = v
        if t.name == 'meta' and t.has_attr('content') and (t.get('name') in ('description',) or str(t.get('property', '')).startswith('og:')):
            if t.get('property') not in ('og:url', 'og:image', 'og:type'):
                t['content'] = tr_plain(t['content'], page)
                if t.get('property') == 'og:locale':
                    t['content'] = 'en_GB'
    # Vorschau-Tags und kanonische Adresse auf die englische Seite umstellen
    _site = 'https://crossfield-labs.com/'
    for t in soup.find_all('meta', property=True):
        if t['property'] == 'og:url' and t.get('content', '').startswith(_site) and not t['content'].startswith(_site + 'en/'):
            t['content'] = _site + 'en/' + t['content'][len(_site):]
        elif t['property'] == 'og:image' and t.get('content') == _site + 'og.png':
            t['content'] = _site + 'og-en.png'
    for t in soup.find_all('link', rel='canonical'):
        if t.get('href', '').startswith(_site) and not t['href'].startswith(_site + 'en/'):
            t['href'] = _site + 'en/' + t['href'][len(_site):]
    out = str(soup)
    if not out.lstrip().lower().startswith('<!doctype'):
        out = '<!DOCTYPE html>\n' + out
    OUT.mkdir(exist_ok=True)
    (OUT / page).write_text(out, encoding='utf-8')


if __name__ == '__main__':
    for p in PAGES:
        build_en(p)
    print(f'en: {len(PAGES)} Seiten, {len(MISSING)} fehlende Übersetzungen')
    mf = I18N / 'missing.json'
    if MISSING:
        mf.write_text(json.dumps(MISSING, ensure_ascii=False, indent=1), encoding='utf-8')
    elif mf.exists():
        mf.unlink()
