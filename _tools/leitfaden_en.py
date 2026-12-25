#!/usr/bin/env python3
"""Englische Fassung des Leitfadens: en/leitfaden/index.html.
Liest leitfaden/index.html und das Wörterbuch i18n/leitfaden_en.json. Läuft nach translate.py.
Fehlt eine Übersetzung, bricht der Lauf ab."""
import re, json, html
from pathlib import Path
R=Path(__file__).resolve().parents[1]
D=json.loads((R/'_tools/i18n/leitfaden_en.json').read_text(encoding='utf-8'))
URL='https://crossfield-labs.com/en/leitfaden/'
TITLE='Guide: From AltaVista to AI agents – Crossfield Lab'
DESC='Thirty years of the internet in nine stages: how search, platforms, digital processes and AI changed business models – with a self-check and principles.'
JS=[('Kein Punkt angekreuzt','Nothing ticked'),('Einzelne Stellen unter Druck','Some areas under pressure'),('Mehrere Stellen zugleich unter Druck','Several areas under pressure at once'),('Das Geschäftsmodell selbst steht zur Prüfung','The business model itself is up for review'),
('Gute Ausgangslage','A good starting position'),('Prüfen Sie die Punkte in einem Jahr noch einmal. Die Stufen folgen schneller aufeinander als früher.','Go through the points again in a year. The stages follow one another faster than they used to.'),
('holz','wood'),('energie','energy'),('möbel','furniture'),("' Treffer'","(n===1?' hit':' hits')")]
missing=[]
def num(s):
    s=re.sub(r'(?<![\d.])(\d{1,3})\.(\d{3})(?!\d)',r'\1,\2',s) if ',' not in s else re.sub(r'(\d),(\d)',r'\1.\2',s)
    return s.replace(' %','%')
def tr(x):
    k=re.sub(r'\s+',' ',html.unescape(x)).strip()
    if not k: return x
    if k in D: v=D[k]
    elif not re.search('[A-Za-zÄÖÜäöü]{2}',k): v=num(k)
    else: missing.append(k); return x
    a=re.match(r'\s*',x)[0]; b=re.search(r'\s*$',x)[0]
    return a+html.escape(v,quote=False)+b
def translate(s):
    parts=re.split(r'(<script.*?</script>|<style.*?</style>|<[^>]+>)',s,flags=re.S)
    for i,p in enumerate(parts):
        if not p.startswith('<'): parts[i]=tr(p)
        elif not p.startswith(('<script','<style')):
            parts[i]=re.sub(r'(aria-label|data-label|data-h|data-r|data-l)="([^"]*)"',lambda m:f'{m[1]}="{html.escape(html.unescape(tr(m[2])))}"',p)
    return ''.join(parts)
def build():
    de=(R/'leitfaden/index.html').read_text(encoding='utf-8'); en=(R/'en/index.html').read_text(encoding='utf-8')
    main=translate(de[de.index('<main'):de.index('</main>')+7])
    if missing: raise SystemExit('leitfaden_en: Übersetzung fehlt: '+' | '.join(missing[:8]))
    js=re.search(r'<script>\{.*?</script>',de,re.S)[0]
    m3=re.search(r'<script>\(\(\)=>\{const e=document\.getElementById\(.m3d.*?</script>',de,re.S)[0]
    for a,b in JS:
        assert a in js,a; js=js.replace(a,b)
    head=en[:en.index('<main')]; foot='<footer'+en.split('<footer',1)[1]
    head=re.sub(r'<title>.*?</title>',f'<title>{TITLE}</title>\n<meta name="author" content="Liliana Menduni, Romolo Vicari"/>',head,flags=re.S)
    for a,v in(('name="description"',DESC),('property="og:title"',TITLE),('property="og:description"',DESC),('property="og:url"',URL),('property="og:image"','https://crossfield-labs.com/og-guide.png')):
        head,n=re.subn(rf'<meta content="[^"]*" {a}/>',f'<meta content="{v}" {a}/>',head); assert n==1,a
    head=re.sub(r'<link href="[^"]*" rel="canonical"/>',f'<link href="{URL}" rel="canonical"/>',head)
    head=re.sub(r'<link href="[^"]*" hreflang="[a-z]+" rel="alternate"/>','',head)
    def up(s): return re.sub(r'(href|src)="(?!https?:|mailto:|data:)([^"]*)"',lambda m: m[0] if m[2] in('#inhalt','#top') else f'{m[1]}="../'+('index.html' if m[2].startswith('#') else '')+m[2]+'"',s)
    head,foot=up(head),up(foot)
    head=head.replace('</head>','<link rel="stylesheet" href="../../leitfaden/leitfaden.css"/>\n<link rel="alternate" hreflang="de" href="../../leitfaden/"/><link rel="alternate" hreflang="en" href="./"/></head>',1)
    def sw(m): return re.sub(r'href="[^"]*"','href="../../leitfaden/"',m[0])
    head,n=re.subn(r'<a class="lang-switch"[^>]*>',sw,head); assert n==1,'lang-switch'
    main=main.replace('src="modell3d.jpg"','src="../../leitfaden/modell3d.jpg"')
    out=R/'en/leitfaden'; out.mkdir(exist_ok=True)
    (out/'index.html').write_text(head+main+'\n'+foot.replace('</body>',m3+js+'\n</body>'),encoding='utf-8'); print('leitfaden en ok')
if __name__=='__main__': build()
