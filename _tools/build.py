import json, html, re, os
from pathlib import Path
REPO=Path(__file__).resolve().parents[1]
C=str(REPO/'_data')+'/'; S=str(REPO)+'/'
META=json.load(open(C+'meta.json')) if os.path.exists(C+'meta.json') else {}
order=['schall','abwaerme','kuehl','co2']
names={'schall':'Schall','abwaerme':'Abwärme','kuehl':'Kühlung','co2':'CO₂'}
data={f: json.load(open(C+f+'.json')) for f in order if os.path.exists(C+f+'.json')}
esc=lambda s: html.escape(s, quote=True)
def starts(e,*p): return any(e['titel'].startswith(x) for x in p)

# --- Korrekturen ---
for e in data.get('schall',[]):
    if e['typ']=='Regulierung' or starts(e,'Salford','Rechenzentren:'): e['trl']='–'
for e in data.get('kuehl',[]):
    if starts(e,'F-Gas'):
        e['text']=('Die revidierte EU-Verordnung verbietet schrittweise neue Wärmepumpen und Klimageräte mit fluorierten Kältemitteln, '
                   'beginnend 2027 bei bestimmten Monoblock-Geräten; Split-Geräte folgen bis 2035. Der HFKW-Verbrauch soll bis 2050 auslaufen.')
for e in data.get('co2',[]):
    if starts(e,'Thermoresponsives'):
        e['synergie']='Idee: Niedertemperatur-Abwärme aus Kälte- und Wärmepumpenanlagen könnte solche Sorbentien ohne zusätzliche Heizenergie regenerieren.'

# --- Schlagworte ---
TAG={'Myzel':['Kreislauf'],'Transfer Learning':['Sensorik & KI'],'KI-optimierte':['Sensorik & KI'],'Physikbasiertes':['Sensorik & KI'],
 'Open DAC':['Sensorik & KI'],'neustark':['Kreislauf'],'Faseroptisches':['Sensorik & KI'],'Satelliten-InSAR':['Sensorik & KI'],
 'IoT-Sensornetz':['Sensorik & KI'],'Jute-Erosionsmatte':['Kreislauf'],'Digitaler Zwilling':['Sensorik & KI']}
# --- Orte ---
ORT={'rechenzentrum':['Rechenzentren:','KI-optimierte','Physikbasiertes','Supercomputer','EnEfG','Rechenzentrums-Abwärme','Thermoresponsives','EU-Bewertungssystem','Trocken- und Adiabat','Feuchte-Swing'],
 'dach':['BEG-Förderung','EU-Konsultation','Salford','Transfer Learning','Zementbasierte','F-Gas','Metamaterialien','neustark','Myzel','ABSORA-Blech','Dachberegnung'],
 'energie':['Batteriespeicher','Köln baut','BECCS','Adsorptions-Wärmepumpe','EU-CRCF'],
 'quartier':['Zementbasierte','Köln baut','Supercomputer','neustark','Myzel']}
KW={'rechenzentrum':['rechenzentr'],'dach':['dach','gründach','fassade','gebäude','hochbau','holzbau','technikzentrale'],'energie':['kraftwerk','kühlturm','industrie'],'quartier':['stadt','schwamm','quartier','kommun','versicker']}
for f,lst in data.items():
    for e in lst:
        e['tags']=[]; e['orte']=[]
        for k,v in TAG.items():
            if starts(e,k): e['tags']+=v
        txt=(e['titel']+' '+e['text']).lower()
        for o,pre in ORT.items():
            if any(starts(e,p) for p in pre): e['orte'].append(o)
        e['tags']+=[t for t in e.get('querschnitt',[]) if t in ('Sensorik & KI','Kreislauf')]
        e['orte']+=[o for o in e.get('orte_fix',[]) if o not in e['orte']]
        e['tags']=sorted(set(e['tags']))
PROJ={'ABSORA-Blech':'P-001','MARGRET':'P-005','Dachberegnung':'P-005','LC R290':'P-003','Thermoresponsives':'P-002','Rechenzentrums-Abwärme':'P-002','Supercomputer-Abwärme':'P-002','BEG-Förderung':'P-003','EU-Konsultation':'P-003','Salford':'P-003',
 'Zementbasierte':'P-001','Transfer Learning':'P-001'}
if os.path.exists(C+'proj_extra.json'): PROJ.update(json.load(open(C+'proj_extra.json')))
for lst in data.values():
    for e in lst:
        e['proj']=next((p for k,p in PROJ.items() if starts(e,k)),None)

REGION={'europa':'Europa','nordamerika':'Nordamerika','asien-pazifik':'Asien-Pazifik','nahost-afrika':'Naher Osten & Afrika','lateinamerika':'Lateinamerika','international':'International'}
def card(e):
    f=e['feld']; trl=e['trl'].strip()
    trl_html=f'TRL {esc(trl)}' if trl not in ('–','-','') else esc(e['typ'])
    syn=re.sub(r'^Idee:\s*','',e['synergie'])
    badge=f'<a class="badge-proj" href="projekt-{e["proj"].lower().replace("-","")}.html">Grundlage für {e["proj"]} →</a>' if e['proj'] else ''
    tags=''.join(f'<span class="tag-q">{esc(t)}</span>' for t in e['tags'])
    if e.get('hinzugefuegt') and e.get('hinzugefuegt')==META.get('letzte_aktualisierung'): tags='<span class="tag-q tag-new">Neu</span>'+tags
    tags=f'<div class="tags">{tags}</div>' if tags else ''
    reg=e.get('region','')
    dtags=esc('|'.join(e['tags']))
    disc=f'<p class="disclose">Hinweis: {esc(e["hinweis"])}</p>' if e.get('hinweis') else ''
    return (f'<article class="card entry c-{f}" data-t="{esc(e["typ"])}" data-f="{f}" data-q="{dtags}" data-r="{esc(reg)}"><div class="top"><span class="field"><span class="dot"></span>{names[f]}</span>'
            f'<span class="chip-line mono">{esc(e["typ"])}</span></div>{badge}<h3>{esc(e["titel"])}</h3><p>{esc(e["text"])}</p>{tags}'
            f'{disc}<p class="syn-idea"><strong>Synergie mit {names[e["synergie_feld"]]}:</strong> {esc(syn)}</p>'
            f'<div class="foot"><span>{trl_html}{(" · "+esc(REGION.get(reg,reg))) if reg else ""}</span><a href="{esc(e["url"])}" rel="noopener" target="_blank">{esc(e["quelle"])} · {esc(e["datum"])}</a></div></article>')
allentries=[e for f in order for e in data.get(f,[])]
N=len(allentries)

# --- Startseite ---
idx=open(S+'index.html').read()
picks={'schall':[0,6],'abwaerme':[0,1],'kuehl':[1,7],'co2':[0,4]}
home='\n'.join(card(data[f][i]) for f in order if f in data for i in picks[f] if i<len(data[f]))
idx=re.sub(r'<!--HOME-RADAR-->.*?<!--/HOME-RADAR-->','<!--HOME-RADAR-->\n'+home+'\n<!--/HOME-RADAR-->',idx,flags=re.S)
open(S+'index.html','w').write(idx)

# --- Kopf/Fuß für Unterseiten aus der Startseite ---
head=idx.split('<main id="inhalt">')[0]
foot='<footer'+idx.split('<footer',1)[1]
def sub_hf(h, title, current):
    h=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',h)
    h=re.sub(r'href="#(?!inhalt|top)([^"]+)"',r'href="index.html#\1"',h)
    h=h.replace(f'<a href="{current}">',f'<a href="{current}" aria-current="page">')
    return h
foot_sub=re.sub(r'href="#(?!inhalt|top)([^"]+)"',r'href="index.html#\1"',foot)
FILTER=''.join(f'<button type="button" data-f="{f}" aria-pressed="false">{names[f]}</button>\n' for f in order if f in data)

# --- Radar-Seite ---
radar=sub_hf(head,'Innovationsradar – Crossfield Lab','radar.html')+f'''<main id="inhalt">
<section>
<div class="wrap">
<div class="kicker">INNOVATIONSRADAR · STAND {esc(META.get('stand','November 2026')).upper()}</div>
<h1 style="font-size:clamp(34px,4.5vw,52px);margin-bottom:16px">Was sich in den Feldern bewegt</h1>
<p class="lead" style="margin:0 0 32px">{N} Entwicklungen aus Forschung, Material, Regulierung und KI – jede mit Quelle, geschätztem Reifegrad und einer Idee, wie sie sich mit einem anderen Feld verbinden lässt.</p>
<div class="toolbar">
<label for="radar-suche">Suche<input id="radar-suche" type="search" placeholder="z. B. Abwärme, Rechenzentrum, R290"></label>
<label for="radar-typ">Art<select id="radar-typ"><option value="">Alle Arten</option><option>Studie</option><option>Material</option><option>Konzept</option><option>KI</option><option>Regulierung</option><option>Produkt</option></select></label>
<label for="radar-tag">Querschnitt<select id="radar-tag"><option value="">Alle Themen</option><option>Sensorik &amp; KI</option><option>Kreislauf</option></select></label>
<label for="radar-region">Region<select id="radar-region"><option value="">Weltweit</option>{''.join(f'<option value="{k}">{esc(v)}</option>' for k,v in REGION.items() if any(x.get('region')==k for x in allentries))}</select></label>
<span class="count" aria-live="polite"><span id="radar-count">{N}</span> Einträge</span>
</div>
<div class="filters" role="group" aria-label="Nach Feld filtern" style="margin-bottom:28px">
<button type="button" data-f="alle" aria-pressed="true">Alle</button>
{FILTER}</div>
<div class="grid" id="entries">
{chr(10).join(card(e) for e in allentries)}
</div>
<div class="empty" id="radar-leer" hidden>Keine Einträge gefunden. <button type="button" id="radar-reset" class="btn btn-ghost" style="margin-left:12px">Filter zurücksetzen</button></div>
<p class="muted" style="font-size:13px;margin-top:32px;max-width:760px">Das Radar wird alle zwei Wochen durch KI-Agenten um neue Entwicklungen zu den Querschnittsthemen ergänzt – gesucht wird weltweit, aufgenommen wird, was am meisten taugt; fremdsprachige Quellen sind auf Deutsch zusammengefasst und im Original verlinkt; neue Einträge sind als „Neu“ markiert. Zusammenfassungen in eigenen Worten; maßgeblich ist jeweils die verlinkte Quelle. TRL-Angaben sind redaktionelle Schätzungen. Konferenzbeiträge und Preprints sind noch nicht begutachtet. Synergien sind Ideen der Drehscheibe, keine Aussagen der Quellen.</p>
</div>
</section>
</main>
'''+foot_sub
open(S+'radar.html','w').write(radar)

# --- Orte-Seite ---
PROJECTS={'P-001':('Schallhaube mit Verdunstungskühlung','projekt-p001.html',['dach','energie','quartier']),
 'P-002':('Abwärme regeneriert CO₂-Sorbentien','projekt-p002.html',['rechenzentrum']),
 'P-003':('Schallhauben mit geprüften Kennwerten','projekt-p003.html',['dach','quartier']),
 'P-005':('Technikzentrale auf dem Gründach','projekt-p005.html',['dach','quartier'])}
if os.path.exists(C+'projects_extra.json'):
    for k,v in json.load(open(C+'projects_extra.json')).items(): PROJECTS[k]=tuple(v)
O=[('rechenzentrum','Rechenzentrum','Der dichteste Synergie-Ort: Kühlung erzeugt Lärm und Abwärme – und die Abwärme könnte Fernwärme liefern oder CO₂-Abscheidung antreiben.',
   {'schall':'Kühler, Rückkühler und Notstromaggregate sind Anlass für Anwohnerkonflikte – auch tieffrequent.','abwaerme':'Server geben ganzjährig Wärme ab, die Wärmenetze speisen oder Sorbentien regenerieren kann.','kuehl':'Flüssigkühlung, wasserarme Adiabatik und KI-Regelung senken Energie- und Wasserbedarf.','co2':'Warme Abwärme kann Sorbentien zur CO₂-Abscheidung regenerieren.'}),
  ('dach','Gebäude: Dach, Fassade, Technikzentrale','Am Gebäude kommen alle vier Felder zusammen: auf dem Dach mit Wärmepumpen und Rückkühlern, an der Fassade, in der Technikzentrale und in den Baustoffen selbst.',
   {'schall':'Außengeräte und Technikzentralen müssen strengere Schallgrenzen einhalten.','abwaerme':'Kälteanlagen und Wärmepumpen geben Wärme ab, die im Gebäude oder im Quartier weiter genutzt werden kann.','kuehl':'Kühlbeschichtungen und Bauteilaktivierung senken Lasten; Verdunstung kühlt die Ansaugluft der Technik.','co2':'Baustoffe können CO₂ speichern – vom Recyclingbeton bis zum Holz-Beton-Verbund.'}),
  ('energie','Energiestandort','Batteriespeicher, Großwärmepumpen, Umspannwerke und Kraftwerke haben Schall- und Kühlbedarf und stehen zunehmend nahe an Siedlungen.',
   {'schall':'Lüfter, Pumpen, Wechselrichter und Trafos prägen das Geräusch, oft nachts am stärksten.','abwaerme':'Kraftwerke, Speicher und Industrie geben Wärme ab, die Großwärmepumpen ins Netz heben können.','kuehl':'Großwärmepumpen nutzen Fluss- oder Abwasser mit natürlichen Kältemitteln.','co2':'Kraftwerke mit Biomasse werden mit CO₂-Abscheidung zur Senke.'}),
  ('quartier','Quartier & Stadtklima','Im Quartier summieren sich Hitze, Lärm und Energiebedarf – und hier entscheiden Kommunen und Bauherren.',
   {'schall':'Viele Wärmepumpen auf engem Raum – Lärm wird zum Planungsthema.','abwaerme':'Fernwärme aus Rechenzentren, Industrie und Abwasser macht Abwärme zur Quartiersressource.','kuehl':'Kühlbeschichtungen und effiziente Kälte gegen Hitzeinseln.','co2':'Recyclingbeton mit gebundenem CO₂ im Straßen- und Hochbau.'})]
jump=''.join(f'<a href="#{o[0]}">{esc(o[1])}</a>' for o in O)
body=''
for oid,title,intro,fl in O:
    fields=''.join(f'<div class="c-{f}"><b>{names[f].upper()}</b><p>{esc(fl[f])}</p></div>' for f in order if f in fl)
    ents=[e for e in allentries if oid in e['orte']]
    li=''.join(f'<li class="c-{e["feld"]}"><span class="dot"></span><a href="{esc(e["url"])}" rel="noopener" target="_blank">{esc(e["titel"])}</a><small>{names[e["feld"]]}</small></li>' for e in ents) or '<li>Noch keine Einträge.</li>'
    pj=''.join(f'<li><a href="{v[1]}"><strong>{k}</strong> {esc(v[0])}</a></li>' for k,v in PROJECTS.items() if oid in v[2]) or '<li>Noch keine Projektidee – <a href="index.html#mitmachen">Idee einbringen</a></li>'
    body+=f'''<section class="ort" id="{oid}">
<div class="ort-head"><h2>{esc(title)}</h2><p>{esc(intro)}</p></div>
<div class="ort-fields">{fields}</div>
<div class="ort-cols">
<div><h3>Aus dem Radar ({len(ents)})</h3><ul class="ort-list">{li}</ul></div>
<div><h3>Projektideen an diesem Ort</h3><ul class="ort-list">{pj}</ul>
<p style="margin-top:20px"><a class="btn btn-ghost" href="mailto:info@crossfield-labs.com?subject=Pilotstandort%20{esc(title).replace(' ','%20')}">Diesen Ort als Pilotstandort anbieten</a></p></div>
</div>
</section>
'''
orte=sub_hf(head,'Anwendungsorte – Crossfield Lab','orte.html')+f'''<main id="inhalt">
<div class="wrap">
<section style="padding-bottom:24px">
<div class="kicker">WO SICH DIE FELDER TREFFEN</div>
<h1 style="font-size:clamp(34px,4.5vw,52px);margin-bottom:16px">Anwendungsorte</h1>
<p class="lead" style="margin:0 0 28px">Vier Orte, an denen Schall, Abwärme, Kühlung und CO₂ zusammenkommen – mit den passenden Entwicklungen aus dem Radar und den Projektideen, die dort einen Pilot brauchen.</p>
<nav class="jump" aria-label="Orte">{jump}</nav>
</section>
{body}
</div>
</main>
'''+foot_sub
open(S+'orte.html','w').write(orte)

# --- Themenfelder & Synergie-Matrix (aus _tools/felder_body.html) ---
_fb=open(S+'_tools/felder_body.html',encoding='utf-8').read()
felder=sub_hf(head,'Themenfelder und Synergie-Matrix – Crossfield Lab','felder.html')+'<main id="inhalt">\n'+_fb+'</main>\n'+foot_sub
open(S+'felder.html','w').write(felder)

# Fußzeilen der Projektseiten um Orte ergänzen
for f in os.listdir(S):
    if f.startswith('projekt-') and f.endswith('.html'):
        s=open(S+f).read()
        if 'orte.html' not in s:
            s=s.replace('<li><a href="radar.html">Innovationsradar</a></li>','<li><a href="radar.html">Innovationsradar</a></li><li><a href="orte.html">Anwendungsorte</a></li>')
            open(S+f,'w').write(s)
print(N,'Einträge;', {o[0]:sum(1 for e in allentries if o[0] in e['orte']) for o in O})

# ================= Animiertes, klickbares Radar =================
import math
LIGHT={'schall':'#B7AAFF','abwaerme':'#FF8FA3','kuehl':'#7FCDF5','co2':'#FFA875'}
LBL={'schall':'SCHALL','abwaerme':'ABWÄRME','kuehl':'KÜHLUNG','co2':'CO₂'}
for f in order:
    for i,e in enumerate(data.get(f,[])): e['id']=f'e-{f}-{i+1}'
def trl_val(t):
    nums=[int(x) for x in re.findall(r'\d',t)]
    return sum(nums)/len(nums) if nums else None
def radar_svg(base):
    cx=cy=200
    s=['<svg class="radar-svg" viewBox="-40 -24 480 448" role="group" aria-label="Innovationsradar: Punkte nach Feld und Reifegrad. Punkt wählen, um zum Eintrag zu gelangen.">',
       '<defs><linearGradient id="swg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7FD1B2" stop-opacity="0"/><stop offset="1" stop-color="#7FD1B2" stop-opacity=".28"/></linearGradient></defs>']
    for r,st in ((165,'#2C3934'),(110,'#2C3934'),(55,'#3A4943')): s.append(f'<circle cx="200" cy="200" r="{r}" fill="none" stroke="{st}"/>')
    s.append('<circle cx="200" cy="200" r="182" fill="none" stroke="#3A4943" stroke-dasharray="3 5"/>')
    # Sweep
    a=math.radians(-90); b=math.radians(-90+40)
    s.append(f'<g class="sweep" aria-hidden="true"><path d="M200 200 L{200+182*math.cos(a):.1f} {200+182*math.sin(a):.1f} A182 182 0 0 1 {200+182*math.cos(b):.1f} {200+182*math.sin(b):.1f} Z" fill="url(#swg)"/></g>')
    fs=[f for f in order if f in data]; n=len(fs); span=360/n
    k=0
    LABELS=[]
    for i,f in enumerate(fs):
        a0=-90+i*span
        a1=a0+span
        p0=(200+182*math.cos(math.radians(a0)),200+182*math.sin(math.radians(a0))); p1=(200+182*math.cos(math.radians(a1)),200+182*math.sin(math.radians(a1)))
        s.append(f'<path d="M200 200 L{p0[0]:.1f} {p0[1]:.1f} A182 182 0 0 1 {p1[0]:.1f} {p1[1]:.1f} Z" fill="{LIGHT[f]}" fill-opacity="{0.07 if i%2 else 0.04}" aria-hidden="true"/>')
        s.append(f'<line x1="200" y1="200" x2="{p0[0]:.1f}" y2="{p0[1]:.1f}" stroke="#3A4943"/>')
        am=math.radians(a0+span/2); lx=200+194*math.cos(am); ly=200+194*math.sin(am)+(8 if math.sin(am)>0.5 else 0)
        anc='middle' if abs(math.cos(am))<0.3 else ('start' if math.cos(am)>0 else 'end')
        tr={'middle':'-50%','start':'0','end':'-100%'}[anc]
        LABELS.append(f'<span class="rv-lbl" style="left:{(lx+40)/480*100:.2f}%;top:{(ly+24)/448*100:.2f}%;color:{LIGHT[f]};transform:translate({tr},-50%)">{LBL[f]}</span>')
        ents=data[f]; m=len(ents)
        for j,e in enumerate(ents):
            t=trl_val(e['trl'])
            r=182 if t is None else 30+(9-t)/8*130
            ang=math.radians(a0+span*(j+0.5)/m + (6 if j%2 else -6)*0)
            x=cx+r*math.cos(ang); y=cy+r*math.sin(ang)
            proj=e.get('proj') or ''
            trltxt=('Regulierung' if e['typ']=='Regulierung' else 'Übersicht, ohne TRL') if t is None else f'TRL {e["trl"]}'
            ring=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="none" stroke="#F3F4EF" stroke-width="1.5"/>' if proj else ''
            s.append(f'<a class="rdot" href="{base}#{e["id"]}" style="animation-delay:{0.15+k*0.04:.2f}s" aria-label="{esc(names[f])}: {esc(e["titel"])} ({esc(trltxt)})" '
                     f'data-field="{esc(names[f])}" data-color="{LIGHT[f]}" data-title="{esc(e["titel"])}" data-meta="{esc(e["typ"])} · {esc(trltxt)}" data-href="{base}#{e["id"]}" data-proj="{esc(proj)}">'
                     f'<circle class="hit" cx="{x:.1f}" cy="{y:.1f}" r="14" fill="transparent"/>{ring}<circle class="core" cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{LIGHT[f]}"/></a>')
            k+=1
    s.append('<circle cx="200" cy="200" r="4" fill="#E8EBE4" aria-hidden="true"/></svg>')
    return '<div class="radar-stage">' + ''.join(s) + '<div class="rv-lbls" aria-hidden="true">' + ''.join(LABELS) + '</div></div>'
PANEL='''<div class="radar-panel" aria-live="polite">
<small class="rp-field">So funktioniert das Radar</small>
<strong class="rp-title">Jeder Punkt ist ein Eintrag. Je näher an der Mitte, desto marktreifer.</strong>
<span class="rp-meta">Mit der Maus über einen Punkt fahren oder ihn antippen.</span>
<div class="rp-links"><a class="rp-go" href="radar.html">Alle Einträge →</a><a class="rp-proj" href="#" hidden></a></div>
</div>
<div class="radar-legend" aria-hidden="true"><span><i class="lg-ring"></i>mit Projektidee</span><span><i class="lg-dash"></i>Außenring: Regulierung &amp; Übersichten</span></div>'''
def viz(base,head_html):
    return f'<!--RADAR-VIZ--><div class="radar radar-viz">\n{head_html}\n{radar_svg(base)}\n{PANEL}\n</div><!--/RADAR-VIZ-->'
HEAD_HOME=f'<div class="radar-head"><strong>Innovationsradar</strong><small>{N} Einträge · innen = marktreif</small></div>'
# Startseite
idx=open(S+'index.html').read()
if '<!--RADAR-VIZ-->' in idx:
    idx=re.sub(r'<!--RADAR-VIZ-->.*?<!--/RADAR-VIZ-->',lambda m:viz('radar.html',HEAD_HOME),idx,flags=re.S)
else:
    idx=re.sub(r'<div class="radar">\n<div class="radar-head">.*?</svg>\n<p>.*?</p>\n</div>',lambda m:viz('radar.html',HEAD_HOME),idx,count=1,flags=re.S)
open(S+'index.html','w').write(idx)
# Radar-Seite: Radar oben, Einträge mit IDs
rd=open(S+'radar.html').read()
for e in allentries:
    rd=rd.replace(f'<article class="card entry c-{e["feld"]}" data-t="{esc(e["typ"])}" data-f="{e["feld"]}" data-q="{esc("|".join(e["tags"]))}" data-r="{esc(e.get("region",""))}"><div class="top"><span class="field"><span class="dot"></span>{names[e["feld"]]}</span><span class="chip-line mono">{esc(e["typ"])}</span></div>{"" if not e["proj"] else ""}',
                  f'<article id="{e["id"]}" class="card entry c-{e["feld"]}" data-t="{esc(e["typ"])}" data-f="{e["feld"]}" data-q="{esc("|".join(e["tags"]))}" data-r="{esc(e.get("region",""))}"><div class="top"><span class="field"><span class="dot"></span>{names[e["feld"]]}</span><span class="chip-line mono">{esc(e["typ"])}</span></div>',1)
HEAD_R=f'<div class="radar-head"><strong>Radar</strong><small>Punkt wählen, um zum Eintrag zu springen</small></div>'
rd=rd.replace('<div class="toolbar">',f'<div class="radar-top">{viz("",HEAD_R)}</div>\n<div class="toolbar">',1)
rd=rd.replace('href="#e-','href="#e-')
open(S+'radar.html','w').write(rd)
print('radar viz ok', rd.count('class="rdot"'), idx.count('class="rdot"'), rd.count('<article id="e-'))

# ================= Querschnitt-Landingpage =================
THREADS=[('sensorik','Sensorik & KI','#7FD1B2','Messen, vorhersagen, steuern',
  'Sensoren, digitale Zwillinge und KI-Modelle tauchen in allen vier Feldern auf – von der KI-Prognose für den Lärm eines Außengeräts bis zum lernenden Regler für die Kühlung eines Rechenzentrums. Wer dieselbe Mess- und Datenbasis nutzt, kann Schall, Temperatur, Abwärme und CO₂-Bindung gemeinsam überwachen und steuern.',
  ['projekt-p003.html','P-003 Schallhauben mit geprüften Kennwerten'],['projekt-p001.html','P-001 Schallhaube mit Verdunstungskühlung']),
 ('kreislauf','Kreislauf','#E8EBE4','Rückbauen, wiederverwenden, Reststoffe nutzen',
  'Materialien aus Reststoffen, rückbaubare Konstruktionen und karbonatisierter Recyclingbeton verbinden Klimaschutz mit Ressourcenschonung. Für technische Anlagen heißt das: modular bauen, sortenrein zurückbauen und Bauteile wieder in den Kreislauf führen.',
  ['projekt-p003.html','P-003 Schallhauben mit geprüften Kennwerten'],None)]
TAGNAME={'sensorik':'Sensorik & KI','kreislauf':'Kreislauf'}
# Hero-Animation: vier Feldknoten, zwei Fäden
NODES={}
for i,f in enumerate(order):
    a=math.radians(-135+i*90); NODES[f]=(200+140*math.cos(a),200+140*math.sin(a))
PATHS={'sensorik':['schall','abwaerme','kuehl','co2','schall'],'kreislauf':['schall','kuehl','co2']}
def pathd(seq,off):
    pts=[NODES[f] for f in seq]
    d=f'M{pts[0][0]+off:.1f} {pts[0][1]+off:.1f}'
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        cxp=(x0+x1)/2*0.82+200*0.18; cyp=(y0+y1)/2*0.82+200*0.18
        d+=f' Q{cxp+off:.1f} {cyp+off:.1f} {x1+off:.1f} {y1+off:.1f}'
    return d
hs=['<svg class="qs-svg" viewBox="20 20 360 360" role="img" aria-label="Vier Felder als Knoten, verbunden durch zwei Querschnittsthemen: Sensorik und KI sowie Kreislauf">']
offs={'sensorik':0,'kreislauf':-4,'abwaerme':4}
for tid,_,col,*_ in THREADS:
    d=pathd(PATHS[tid],offs[tid])
    hs.append(f'<g class="thread" data-thread="{tid}"><path class="th-base" d="{d}" fill="none" stroke="{col}" stroke-opacity=".18" stroke-width="3"/>'
              f'<path class="th-draw" d="{d}" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round" pathLength="100"/>'
              f'<circle r="5" fill="{col}"><animateMotion dur="{ {"sensorik":9,"kreislauf":6,"abwaerme":5}[tid] }s" repeatCount="indefinite" path="{d}"/></circle></g>')
for f in order:
    x,y=NODES[f]
    hs.append(f'<g class="node"><circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="#0E1A17" stroke="{LIGHT[f]}" stroke-width="2.5"/>'
              f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{LIGHT[f]}"/>'
              f'<text x="{x:.1f}" y="{y+(38 if y>200 else -32):.1f}" text-anchor="middle" fill="{LIGHT[f]}" font-family="ui-monospace, Consolas, monospace" font-size="13">{LBL[f]}</text></g>')
hs.append('</svg>')
HERO_SVG=''.join(hs)
legend=''.join(f'<button type="button" class="qs-key" data-thread="{t[0]}" aria-pressed="false"><i style="background:{t[2]}"></i>{esc(t[1])}</button>' for t in THREADS)
secs=''
for tid,title,col,sub,text,p1,p2 in THREADS:
    ents=[e for e in allentries if TAGNAME[tid] in e['tags']]
    li=''.join(f'<li class="c-{e["feld"]}"><span class="dot"></span><a href="radar.html#{e["id"]}">{esc(e["titel"])}</a><small>{names[e["feld"]]}</small></li>' for e in ents)
    fields=sorted({e['feld'] for e in ents},key=order.index)
    chips=''.join(f'<span class="chip c-{f}">{names[f].upper()}</span>' for f in fields)
    pj=''.join(f'<li><a href="{p[0]}">{esc(p[1])}</a></li>' for p in (p1,p2) if p)
    secs+=f'''<section class="qs-sec" id="{tid}">
<div class="wrap qs-grid">
<div class="qs-intro"><div class="qs-mark" style="background:{col}" aria-hidden="true"></div><h2>{esc(title)}</h2><p class="qs-sub">{esc(sub)}</p><p>{esc(text)}</p>
<div class="chips" style="margin:16px 0 0">{chips}</div>
<h3 style="font-size:17px;margin:28px 0 10px">Projektideen</h3><ul class="ort-list">{pj}</ul></div>
<div><h3 style="font-size:17px;margin-bottom:10px">Aus dem Radar ({len(ents)})</h3><ul class="ort-list">{li}</ul>
<p style="margin-top:18px"><a class="btn btn-ghost" href="radar.html">Im Radar filtern →</a></p></div>
</div>
</section>
'''
FAQ=[('Was sind Querschnittsthemen?','Themen, die nicht zu einem einzelnen Feld gehören, sondern in allen auftauchen: Sensorik und KI sowie Kreislauf. Sie sind oft der Schlüssel, um zwei Felder in einem Projekt zu verbinden.'),
 ('Warum sind sie keine eigenen Felder?','Sie beschreiben Werkzeuge und Prinzipien, keine Anwendungsgebiete. Als Schlagwort an den Einträgen zeigen sie, wo dieselbe Technik in mehreren Feldern wirkt – ohne die klare Gliederung nach Feldern aufzulösen.'),
 ('Wie kommen Einträge ins Radar?','KI-gestützte Recherche findet neue Entwicklungen in Fachjournalen, Konferenzbeiträgen, Patenten, Förderprojekten und Regulierung. Jeder Eintrag wird mit seiner Quelle geprüft und in eigenen Worten zusammengefasst.'),
 ('Wie zuverlässig sind die Reifegrade (TRL)?','Die TRL-Angaben sind redaktionelle Schätzungen auf Basis der Quelle. Bei Regulierungen und Übersichtsstudien wird kein Reifegrad angegeben. Konferenzbeiträge und Preprints sind als noch nicht begutachtet gekennzeichnet.'),
 ('Kann ich eine Entwicklung oder Projektidee vorschlagen?','Ja. Senden Sie uns die Quelle oder eine kurze Beschreibung, was vorhanden ist und was fehlt. Wir prüfen den Vorschlag und nehmen ihn ins Radar oder in die Projektideen auf.'),
 ('Was passiert mit vertraulichen Informationen?','Öffentlich zeigen wir nur Ziel und gesuchte Rollen einer Projektidee. Technische Details, Zeichnungen und Kalkulationen erhalten Partner erst nach einer Geheimhaltungsvereinbarung. Namen von Kunden und Projektstandorten veröffentlichen wir nicht.'),
 ('Wer steht hinter der Drehscheibe?','Liliana Menduni und Romolo Vicari. Beide kommen aus dem Datenmanagement, waren in den 1990er-Jahren zusammen als Infobroker tätig und bringen rund 70 Jahre Erfahrung als selbstständige Projektentwickler mit – mehr dazu auf der Seite „Über uns“.')]
faq_html=''.join(f'<details class="faq-item"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in FAQ)
faq_ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False)
qhead=sub_hf(head,'Querschnittsthemen – Crossfield Lab','querschnitt.html').replace('</head>',f'<script type="application/ld+json">{faq_ld}</script>\n</head>',1)
qs=qhead+f'''<main id="inhalt">
<section class="bg-dark qs-hero">
<div class="wrap qs-hero-grid">
<div>
<div class="kicker" style="color:var(--mint)">QUERSCHNITTSTHEMEN</div>
<h1 style="color:#F3F4EF;margin-bottom:20px">Zwei Fäden, die alle Felder verbinden.</h1>
<p style="font-size:18px;max-width:560px;margin:0 0 28px">Sensorik und KI sowie Kreislauf gehören keinem Feld allein. Genau deshalb sind sie der schnellste Weg zu Projekten, die Schall, Abwärme, Kühlung und CO₂ zusammenbringen.</p>
<div class="qs-keys" role="group" aria-label="Querschnittsthema hervorheben">{legend}</div>
<p style="font-size:14px;color:#A8B2AC;margin:16px 0 0">Thema wählen, um seinen Faden hervorzuheben. Direkt zum Abschnitt: {' · '.join(f'<a href="#{t[0]}" style="color:#7FD1B2">{esc(t[1])}</a>' for t in THREADS)} · <a href="#faq" style="color:#7FD1B2">FAQ</a></p>
</div>
<div class="qs-viz">{HERO_SVG}</div>
</div>
</section>
{secs}
<section class="bg-white" id="faq">
<div class="wrap" style="max-width:860px">
<h2 style="margin-bottom:24px">Häufige Fragen</h2>
{faq_html}
<p style="margin-top:28px"><a class="btn" href="index.html#mitmachen">Frage nicht dabei? Kontakt aufnehmen</a></p>
</div>
</section>
</main>
'''+foot_sub
open(S+'querschnitt.html','w').write(qs)

# ================= Über uns =================
uh=sub_hf(head,'Über uns – Crossfield Lab','ueber-uns.html')
ueber=uh+'''<main id="inhalt">
<section>
<div class="wrap">
<div class="kicker">ÜBER UNS</div>
<h1 style="font-size:clamp(34px,4.5vw,56px);margin-bottom:20px;max-width:900px">Wissen vermitteln und Technik bauen – zwei Erfahrungen, eine Idee.</h1>
<p class="lead" style="margin:0 0 36px;max-width:760px">Die Innovationsdrehscheibe ist eine Idee, die lange gewachsen ist: Fachgebiete, die meist getrennt arbeiten, an einen Tisch zu holen und aus ihren Ergebnissen gemeinsame Projekte zu machen. Dafür braucht es beides – technisches Verständnis und die Fähigkeit, Menschen mit unterschiedlichem Hintergrund zusammenzubringen. Wir arbeiten seit 45 Jahren als eingespieltes Team zusammen.</p>
<div class="facts-band">
<div><b>rund 70</b><span>Jahre Erfahrung als selbstständige Projektentwickler</span></div>
<div><b>1990er</b><span>gemeinsam als Infobroker im Datenmanagement gestartet</span></div>
<div><b>über 30</b><span>Jahre Erwachsenenbildung</span></div>
<div><b>über 10</b><span>Jahre Schallschutz für Anlagen in Europa, den USA und Australien</span></div>
</div>
<div class="team">
<article class="person">
<img class="avatar avatar-img" src="img/liliana-menduni.jpg" alt="Liliana Menduni" width="120" height="120" loading="lazy">
<div>
<h2>Liliana Menduni</h2>
<p class="role">Wissenstransfer &amp; Vernetzung</p>
<p>Liliana Menduni kommt aus dem Datenmanagement und war in den 1990er-Jahren gemeinsam mit Romolo Vicari als Infobroker tätig. Seitdem arbeitet sie als selbstständige Projektentwicklerin und bringt über 30 Jahre Erfahrung in der Erwachsenenbildung mit. Sie weiß, wie man komplexes Wissen so aufbereitet, dass Fachleute aus verschiedenen Disziplinen es verstehen und nutzen können – und wie aus einer Gruppe von Einzelnen ein arbeitsfähiges Team wird.</p>
<p>In der Drehscheibe verantwortet sie, dass aus Forschungsergebnissen verständliche Einträge werden und dass Partner aus Forschung, Industrie und Kommunen gut zusammenfinden.</p>
</div>
</article>
<article class="person">
<img class="avatar avatar-img" src="img/romolo-vicari.jpg" alt="Romolo Vicari" width="120" height="120" loading="lazy">
<div>
<h2>Romolo Vicari</h2>
<p class="role">Silent Engineering · Technik &amp; Projekte</p>
<p>Romolo Vicari teilt diese Wurzeln im Datenmanagement und in der gemeinsamen Arbeit als Infobroker; seither ist er als selbstständiger Projektentwickler tätig.</p>
<p>Seit über zehn Jahren entwickelt er Schallschutzlösungen für Wärmepumpen, Kälte- und Energieanlagen. Den Anstoß gab seine eigene Arbeit an Wärmepumpen in China, bei der er das Lärmproblem aus erster Hand kennenlernte. Aus den daraus entstandenen modularen Schallhauben wurden Projekte in ganz Europa, in kleinerer Zahl auch in den USA und in Australien.</p>
<p>Er legt Anlagen mit KI, BIM und CFD aus und setzt auf modulare Bauweisen, die sich sortenrein zurückbauen lassen. In der Drehscheibe verantwortet er die technische Bewertung und die Entwicklung der Projektideen.</p>
</div>
</article>
</div>
</div>
</section>
<section id="praxis">
<div class="wrap">
<div class="kicker">DIE PRAXIS DAHINTER</div>
<h2 style="margin-bottom:12px">Ingenieurs- und Fertigungserfahrung aus über 500 Projekten</h2>
<p class="muted" style="margin:0 0 32px;font-size:16px;max-width:760px">Crossfield Lab entsteht nicht im luftleeren Raum. Hinter der Plattform steht die Arbeit von Silent Engineering an Schallschutz und Kühlung technischer Anlagen.</p>
<div class="grid praxis-grid">
<a class="card praxis" href="https://www.forcotech.com/" rel="noopener"><span class="mono">FORCOTECH</span><strong>Schallhauben für die Gebäudetechnik</strong><p>Modulare Schallhauben für Wärmepumpen, Kälte- und VRF-Anlagen, ausgelegt mit CFD und KI, mit Online-Konfigurator für Planer.</p><em>forcotech.com →</em></a>
<a class="card praxis" href="https://www.esilent-schallhauben.com/" rel="noopener"><span class="mono">ESILENT</span><strong>Schallschutz für Energieanlagen</strong><p>Einhausungen für Batteriespeicher, Wechselrichter, Ladestationen, Transformatoren und weitere Energietechnik.</p><em>esilent-schallhauben.com →</em></a>
<a class="card praxis" href="https://www.absora.eco/" rel="noopener"><span class="mono">ABSORA</span><strong>Fertigung mit HSA3</strong><p>Partner für die Fertigung – Entwickler und Patentinhaber des mikroperforierten ABSORA-Blechs HSA3.</p><em>absora.eco →</em></a>
</div>
<p class="muted" style="font-size:14px;margin-top:20px;max-width:760px">Transparenz: ForCoTech und eSilent gehören zum Umfeld von Silent Engineering; bei der Fertigung arbeitet Silent Engineering mit ABSORA zusammen. Das Radar und die Projektideen bleiben offen für Lösungen aller Anbieter – entscheidend ist, was fachlich passt.</p>
</div>
</section>
<section class="bg-white" style="border-bottom:0">
<div class="wrap">
<h2 style="margin-bottom:8px">Schon einmal: aus einer Recherche wurde eine Plattform</h2>
<p class="muted" style="margin:0 0 32px;font-size:16px;max-width:720px">Crossfield Lab ist nicht unser erster Versuch, aus Wissen eine Plattform zu machen.</p>
<ol class="timeline">
<li><b>1990er</b><div><strong>Infobroker im Datenmanagement</strong><p>Gemeinsam recherchieren wir Wissen für Auftraggeber, prüfen es und bereiten es für Entscheidungen auf.</p></div></li>
<li><b>Danach</b><div><strong>Naturpellets</strong><p>Aus einem Infobroker-Auftrag entsteht mit Naturpellets eine der ersten Handelsplattformen für Biomasse. Wir bauen sie auf und verkaufen sie später.</p></div></li>
<li><b>Seither</b><div><strong>Projektentwicklung &amp; Bildung</strong><p>Selbstständige Projektentwicklung und über 30 Jahre Erwachsenenbildung.</p></div></li>
<li><b>2015</b><div><strong>Schallschutz für Anlagen</strong><p>Erste Projekte mit modularen Schallhauben für Wärmepumpen, Kälte- und Energieanlagen – heute in ganz Europa, in kleinerer Zahl auch in den USA und Australien; seit 2024 unter Silent Engineering.</p></div></li>
<li class="now"><b>2026</b><div><strong>Crossfield Lab</strong><p>Dasselbe Prinzip mit heutigen Mitteln: KI-Agenten recherchieren, wir prüfen – und testen, wie weit sich das automatisieren lässt.</p></div></li>
</ol>
<p style="margin:28px 0 0"><a class="btn btn-ghost" href="leitfaden/">Leitfaden: Von AltaVista zu KI-Agenten</a></p>
</div>
</section>
<section class="bg-white">
<div class="wrap split">
<div>
<h2 style="margin-bottom:16px">Warum wir das machen</h2>
<p style="font-size:16px;color:var(--text);line-height:1.65;margin:0 0 14px">In der Praxis sehen wir immer wieder dasselbe: Eine Lösung für Lärm schafft ein Problem bei der Kühlung, und Abwärme wird weggekühlt, statt sie zu nutzen. Die besten Ideen liegen an den Schnittstellen – aber dort fühlt sich selten jemand zuständig.</p>
<p style="font-size:16px;color:var(--text);line-height:1.65;margin:0 0 14px">Als Infobroker haben wir in den 1990er-Jahren gelernt, Wissen aus verstreuten Quellen zu finden, zu prüfen und für Entscheidungen nutzbar zu machen. Genau das tut die Drehscheibe heute – mit KI als Werkzeug und rund 70 Jahren Erfahrung in der Entwicklung von Projekten.</p>
<p style="font-size:16px;color:var(--text);line-height:1.65;margin:0">Die Drehscheibe macht diese Schnittstellen sichtbar und gibt ihnen einen Ort, an dem Forschung, Hersteller, Planer und Betreiber gemeinsam Projekte starten.</p>
</div>
<div>
<h2 style="margin-bottom:16px">Wie wir arbeiten</h2>
<ul class="checks">
<li>Jeder Eintrag mit offener Quelle und in eigenen Worten</li>
<li>Reifegrade als ehrliche Schätzung, Unsicherheiten benannt</li>
<li>Projektdetails nur nach Geheimhaltungsvereinbarung</li>
<li>Keine Veröffentlichung von Kundennamen oder Projektstandorten</li>
<li>Wo wir selbst beteiligt sind – etwa über die Zusammenarbeit mit ABSORA –, sagen wir das offen</li>
<li>Keine Cookies, kein Tracking auf dieser Website</li>
</ul>
</div>
</div>
</section>
<section>
<div class="wrap">
<h2 style="margin-bottom:12px">Sprechen Sie uns an</h2>
<p class="muted" style="margin:0 0 8px;font-size:16px;max-width:640px">Sie haben eine Idee an der Schnittstelle zweier Felder, einen möglichen Pilotstandort oder Forschungsergebnisse, die in die Praxis sollen?</p>
<div class="contact"><span>Kontakt:</span><b>info@crossfield-labs.com</b><button type="button" data-copy="info@crossfield-labs.com">Adresse kopieren</button></div>
</div>
</section>
</main>
'''+foot_sub
open(S+'ueber-uns.html','w').write(ueber)

# Fußzeilen der Projektseiten ergänzen
for f in os.listdir(S):
    if f.startswith('projekt-') and f.endswith('.html'):
        s=open(S+f).read()
        if 'ueber-uns.html' not in s:
            s=s.replace('<li><a href="orte.html">Anwendungsorte</a></li>','<li><a href="orte.html">Anwendungsorte</a></li><li><a href="querschnitt.html">Querschnittsthemen</a></li><li><a href="ueber-uns.html">Über uns</a></li>')
            open(S+f,'w').write(s)
print('querschnitt + ueber-uns ok')

# ================= Ideen-Konfigurator =================
PARTNER={'Metamaterialien':'Universität Bologna','Myzel':'EPFL Lausanne','Transfer Learning':'Midea Group, Forschungszentrum',
 'Salford':'University of Salford, Acoustics Research Centre','KI-optimierte':'Microsoft / Corintis','Physikbasiertes':'Penn State College of Engineering',
 'Adsorptions-Wärmepumpe':'Korea Institute of Machinery and Materials (KIMM)','Supercomputer':'TU Dresden / SachsenEnergie','Köln baut':'RheinEnergie',
 'Thermoresponsives':'HKUST Guangzhou','Fünf Jahre Gletscher':'Universität Kopenhagen / Yale','Open DAC':'Meta AI Research (Open DAC)',
 'BECCS':'Stockholm Exergi','neustark':'neustark AG','Faseroptisches':'Univ. Campania Luigi Vanvitelli / Univ. Wien','Satelliten-InSAR':'CNR-IRPI',
 'Bio-Zementierung':'Kyushu University','Pflanzenkohle stabilisiert':'Xi\'an Jiaotong-Liverpool University','IoT-Sensornetz':'University of Exeter',
 'Jute-Erosionsmatte':'KFUPM','Digitaler Zwilling':'WTM Engineers / TU Hamburg','Trocken- und Adiabat':'Uptime Institute','i.WET':'Fraunhofer ISI',
 'UBA-Ausschreibungshinweise':'IÖW – Institut für ökologische Wirtschaftsforschung','Deep Learning':'Universität Tübingen','Gesteinsverwitterung':'UNDO Carbon u. a.'}
SYNIDS=re.findall(r'id="syn-([a-z0-9]+-[a-z0-9]+)"',open(S+'_tools/felder_body.html').read())
idea_data={
 'entries':[{'id':e['id'],'f':e['feld'],'typ':e['typ'],'t':e['titel'],'x':e['text'],'s':re.sub(r'^Idee:\s*','',e['synergie']),'sf':e['synergie_feld'],
             'tags':e['tags'],'orte':e['orte'],'q':e['quelle'],'d':e['datum'],'u':e['url'],'p':next((v for k,v in PARTNER.items() if starts(e,k)),e.get('partner')),'proj':e.get('proj')} for e in allentries],
 'projects':[{'id':k,'t':v[0],'h':v[1],'orte':v[2]} for k,v in PROJECTS.items()],
 'syn':SYNIDS,
 'names':names}
_ix=open(S+'_tools/felder_body.html').read()
idea_data['syncards']={m.group(1):{'t':html.unescape(m.group(2)),'x':html.unescape(m.group(3))} for m in re.finditer(r'<div class="syn" id="syn-([a-z0-9-]+)">.*?<h3>(.*?)</h3><p>(.*?)</p>',_ix,flags=re.S)}
idea_json=json.dumps(idea_data,ensure_ascii=False).replace('</','<\\/')
ih=sub_hf(head,'Ideen-Konfigurator – Crossfield Lab','ideen.html')
ideen=ih+f'''<main id="inhalt">
<section class="bg-dark" style="padding:56px 0 40px">
<div class="wrap">
<div class="kicker" style="color:var(--mint)">IDEEN-KONFIGURATOR</div>
<h1 style="color:#F3F4EF;margin-bottom:16px;max-width:900px">Beschreiben Sie Ihre Idee – wir zeigen, woran sie anknüpft.</h1>
<p style="font-size:18px;max-width:720px;margin:0">Drei Klicks genügen: Der Konfigurator zeigt sofort die berührten Felder, einen Synergie-Vorschlag, passende Publikationen aus dem Radar und mögliche Partner. Ein paar Sätze zur Idee machen die Treffer genauer. Für eine vertiefte Recherche schicken wir anschließend unsere KI-Agenten los.</p>
</div>
</section>
<section style="padding-top:40px">
<div class="wrap ik-layout">
<div class="ik-input">
<div class="ik-guide">
<fieldset class="ik-step"><legend><b>1</b> Wo soll die Idee wirken?</legend>
<div class="ik-chips" data-group="ort">
<button type="button" data-v="rechenzentrum" aria-pressed="false">Rechenzentrum</button><button type="button" data-v="dach" aria-pressed="false">Gebäude (Dach, Fassade)</button><button type="button" data-v="energie" aria-pressed="false">Energiestandort</button><button type="button" data-v="quartier" aria-pressed="false">Quartier &amp; Stadt</button>
</div></fieldset>
<fieldset class="ik-step"><legend><b>2</b> Was soll besser werden?</legend>
<div class="ik-chips" data-group="feld">
<button type="button" data-v="schall" aria-pressed="false">Leiser</button><button type="button" data-v="abwaerme" aria-pressed="false">Abwärme nutzen</button><button type="button" data-v="kuehl" aria-pressed="false">Kühler / effizienter</button><button type="button" data-v="co2" aria-pressed="false">CO₂ binden</button>
</div></fieldset>
<fieldset class="ik-step"><legend><b>3</b> Was bringen Sie mit?</legend>
<div class="ik-chips" data-group="tag">
<button type="button" data-v="Sensorik &amp; KI" aria-pressed="false">Sensoren / Daten</button><button type="button" data-v="Kreislauf" aria-pressed="false">Material / Recycling</button>
</div></fieldset>
</div>
<label for="idee" class="ik-label"><b class="ik-num">4</b> Beschreiben Sie Ihre Idee <span class="muted" style="font-weight:400;font-size:14px">(optional – verbessert die Treffer)</span></label>
<textarea id="idee" rows="5" placeholder="z. B. Die Abwärme einer Kälteanlage soll ein Wärmenetz speisen, die Rückkühler sollen leiser werden …"></textarea>
<div class="ik-examples"><span>Beispiele:</span>
<button type="button" data-ex="Die Abwärme einer gewerblichen Kälteanlage soll über eine Wärmepumpe ins Nahwärmenetz eingespeist werden, ohne dass die Anlage lauter wird.">Abwärme</button>
<button type="button" data-ex="Die Abwärme eines Rechenzentrums soll Sorbentien zur CO2-Abscheidung regenerieren, die Rückkühler sollen leiser werden.">Rechenzentrum</button>
<button type="button" data-ex="Eine leise Wärmepumpe auf dem Dach, deren Ansaugluft mit gespeichertem Regenwasser adiabatisch vorgekühlt wird.">Dach</button>
</div>
<div class="ik-privacy"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="11" width="16" height="10"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg><span>Die Auswertung läuft vollständig in Ihrem Browser. Ihre Idee wird erst übertragen, wenn Sie sie selbst an uns senden.</span></div>
<ol class="ik-steps">
<li class="on"><b>1</b>Geführter Sofort-Check im Browser</li>
<li><b>2</b>Idee einreichen</li>
<li><b>3</b>KI-Agenten recherchieren Publikationen, Institutionen und Förderwege</li>
<li><b>4</b>Sie erhalten einen Steckbrief und Partnervorschläge</li>
</ol>
</div>
<div class="ik-results" aria-live="polite">
<div id="ik-empty" class="ik-empty"><p><strong>Starten Sie mit drei Klicks.</strong></p><p>Wählen Sie links Ort, Ziel und was Sie mitbringen – die Treffer erscheinen sofort. Mit ein paar Sätzen zur Idee werden sie genauer.</p></div>
<div id="ik-out" hidden>
<div class="ik-block"><h2>Berührte Felder</h2><div id="ik-fields" class="ik-bars"></div><div id="ik-syn" class="ik-syn"></div></div>
<div class="ik-block"><h2>Querschnittsthemen</h2><div id="ik-tags" class="ik-tags"></div></div>
<div class="ik-block"><h2>Passende Publikationen aus dem Radar</h2><ul id="ik-pubs" class="ik-pubs"></ul></div>
<div class="ik-block"><h2>Potenzielle Partner</h2>
<div class="ik-two"><div><h3>Gesuchte Rollen</h3><ul id="ik-roles" class="ort-list"></ul></div>
<div><h3>Institutionen mit verwandten Arbeiten</h3><ul id="ik-inst" class="ort-list"></ul><p class="ik-note">Aus den Quellen im Radar – keine vereinbarte Zusammenarbeit.</p></div></div></div>
<div class="ik-block"><h2>Verwandte Projektideen &amp; Orte</h2><ul id="ik-proj" class="ort-list"></ul></div>
<div class="ik-cta">
<div><strong>Vertiefte Recherche anfordern</strong><p>Wir lassen KI-Agenten aktuelle Publikationen, forschende Institutionen und passende Förderprogramme zu Ihrer Idee suchen, prüfen die Ergebnisse und melden uns mit einem Steckbrief.</p></div>
<div class="btns"><a id="ik-send" class="btn btn-mint" href="mailto:info@crossfield-labs.com">Idee per E-Mail einreichen</a><button type="button" id="ik-copy" class="btn btn-ghost" style="color:#F3F4EF;border-color:#F3F4EF">Text kopieren</button></div>
<p class="ik-note" style="color:#A8B2AC">E-Mail-Programm öffnet sich nicht? Kopieren Sie den Text und senden Sie ihn an info@crossfield-labs.com.</p>
</div>
</div>
</div>
</div>
</section>
</main>
<script id="ik-data" type="application/json">{idea_json}</script>
<script src="ideen.js"></script>
'''+foot_sub
open(S+'ideen.html','w').write(ideen)
print('ideen ok', len(idea_data['entries']), 'entries,', sum(1 for e in idea_data['entries'] if e['p']), 'with partner')

# ================= Das Experiment =================
eh=sub_hf(head,'Arbeitsweise – Crossfield Lab','experiment.html')
nf=len([f for f in order if f in data])
_meth=open(S+'_tools/methode_body.html',encoding='utf-8').read()
exp=eh+f'''<main id="inhalt">
<section class="bg-dark" style="padding:64px 0">
<div class="wrap">
<div class="kicker" style="color:var(--mint)">ARBEITSWEISE</div>
<h1 style="color:#F3F4EF;margin-bottom:18px;max-width:900px">Wie weit lässt sich Innovationsrecherche automatisieren?</h1>
<p style="font-size:18px;max-width:760px;margin:0">Für Crossfield Lab übernehmen KI-Agenten große Teile der Arbeit eines Infobrokers: Quellen finden, prüfen, zusammenfassen, Verbindungen zwischen Fachgebieten erkennen und Förderaufrufe suchen. Wir prüfen alles vor der Veröffentlichung – und halten offen fest, was die Agenten gut können und wo nicht.</p>
</div>
</section>
<section>
<div class="wrap split">
<div>
<h2 style="margin-bottom:16px">Die Fragestellung</h2>
<p style="font-size:16px;color:var(--text);line-height:1.65;margin:0 0 18px">Wie viel der Arbeit, die wir in den 1990er-Jahren als Infobroker von Hand gemacht haben, können KI-Agenten heute übernehmen – und wo bleibt der Mensch unverzichtbar?</p>
<h3 style="font-size:19px;margin:0 0 10px">Unsere Annahmen</h3>
<ul class="checks exp-hyp">
<li>Agenten finden schneller und breiter relevante Quellen als eine Person allein.</li>
<li>Beim Einordnen – Reifegrad, Bedeutung, Synergie – brauchen sie fachliche Prüfung.</li>
<li>Die besten Projektideen entstehen dort, wo Agenten Verbindungen vorschlagen und Menschen sie bewerten.</li>
</ul>
</div>
<div>
<h2 style="margin-bottom:16px">Woran wir den Erfolg messen</h2>
<div class="exp-metrics">
<div><b>Trefferquote</b><span>Anteil der Agenten-Vorschläge, die nach Prüfung ins Radar kommen</span></div>
<div><b>Fehlerquote</b><span>Wie oft Aussagen korrigiert oder verworfen werden müssen</span></div>
<div><b>Aufwand</b><span>Prüfzeit pro Eintrag im Vergleich zur Recherche von Hand</span></div>
<div><b>Wirkung</b><span>Projektideen, eingereichte Ideen und gefundene Partner</span></div>
</div>
<p class="muted" style="font-size:14px;margin:14px 0 0">Die Werte erheben wir mit jeder Aktualisierung und veröffentlichen sie hier, sobald genug Läufe vorliegen.</p>
</div>
</div>
</section>
<section>
<div class="wrap">
<h2 style="margin-bottom:24px">Wo die Automatisierung heute steht</h2>
<div class="exp-grid">
<div class="exp-col"><div class="exp-head" style="--c:var(--green)">Automatisiert</div>
<ul class="checks"><li>Recherche neuer Entwicklungen durch KI-Agenten – {N} Einträge in {nf} Feldern</li><li>Zusammenfassung jeder Quelle in eigenen Worten</li><li>Schätzung des Reifegrads (TRL)</li><li>Vorschläge für Synergien zwischen den Feldern</li><li>Ideen-Check im Browser: Felder, Querschnittsthemen, Publikationen, Partner</li></ul></div>
<div class="exp-col"><div class="exp-head" style="--c:var(--co2)">Von Menschen geprüft</div>
<ul class="checks"><li>Auswahl und Freigabe jedes Eintrags</li><li>Korrektur von Fehlern und unsicheren Aussagen</li><li>Formulierung der Projektideen</li><li>Steckbriefe zu eingereichten Ideen</li><li>Alles, was vertraulich ist</li></ul></div>
<div class="exp-col"><div class="exp-head" style="--c:var(--kuehl)">Noch offen</div>
<ul class="checks exp-open"><li>Agenten, die zu jeder eingereichten Idee live recherchieren</li><li>Aktualisierung alle zwei Wochen durch Agenten – eingerichtet, im Test (Vorschläge gehen vor der Veröffentlichung zur Prüfung)</li><li>Messung, wie oft Agenten danebenliegen</li><li>Agenten, die Partner direkt ansprechen</li></ul></div>
</div>
</div>
</section>
<section class="bg-white">
<div class="wrap split">
<div>
<h2 style="margin-bottom:16px">Was wir bisher gelernt haben</h2>
<ul class="checks">
<li>Agenten finden belastbare Quellen und benennen ihre Unsicherheiten oft selbst – etwa wenn eine Studie nur als Kurzfassung oder Preprint vorliegt.</li>
<li>Den Reifegrad müssen sie schätzen: Kaum eine Quelle nennt ihn. Deshalb kennzeichnen wir TRL-Angaben als Schätzung.</li>
<li>Synergie-Ideen sind anregend, aber nicht immer richtig. Beispiel: Die Idee, Schallhauben könnten lautere Wärmepumpen förderfähig machen, haben wir verworfen – die Förderung bewertet die Schallleistung des Geräts selbst.</li>
</ul>
</div>
<div>
<h2 style="margin-bottom:16px">Warum wir so arbeiten</h2>
<p style="font-size:16px;color:var(--text);line-height:1.65;margin:0 0 14px">In den 1990er-Jahren haben wir als Infobroker Wissen von Hand recherchiert, geprüft und für Entscheidungen aufbereitet. Aus einem dieser Aufträge ist damals mit Naturpellets eine der ersten Handelsplattformen für Biomasse entstanden, die wir aufgebaut und später verkauft haben. Heute können KI-Agenten große Teile davon in Minuten erledigen. Die spannende Frage ist, welcher Teil – und wo der Mensch unverzichtbar bleibt.</p>
<p style="font-size:16px;color:var(--text);line-height:1.65;margin:0 0 20px">Schall, Abwärme, Kühlung und CO₂ sind dafür ein gutes Testfeld: Die Themen liegen nah beieinander, werden aber selten zusammen gedacht.</p>
<div class="btns"><a class="btn" href="ideen.html">Ideen-Konfigurator ausprobieren</a><a class="btn btn-ghost" href="radar.html">Zum Radar</a></div>
</div>
</div>
</section>
{_meth}
<section>
<div class="wrap" style="max-width:860px">
<h2 style="margin-bottom:12px">Transparenz</h2>
<p style="font-size:16px;color:var(--text);line-height:1.65;margin:0">Die Einträge im Radar, die Synergie-Vorschläge und die Entwürfe der Projektideen entstehen mit Unterstützung von KI-Agenten und werden von uns geprüft und freigegeben. Jede Aussage im Radar ist mit ihrer Quelle verlinkt. Fehler, die uns auffallen oder gemeldet werden, korrigieren wir. Crossfield Lab ist eine Projektplattform von Silent Engineering di Romolo Vicari, initiiert von Liliana Menduni und Romolo Vicari.</p>
</div>
</section>
</main>
'''+foot_sub
open(S+'experiment.html','w').write(exp)
print('experiment ok')

# ================= Förderaufrufe (Startseite + Projektseiten) =================
import datetime as _dt
FOE=json.load(open(C+'foerderung.json',encoding='utf-8')) if os.path.exists(C+'foerderung.json') else []
_today=_dt.date.today().isoformat()
FOE=[f for f in FOE if not f.get('frist_datum') or f['frist_datum']>=_today]
FOE.sort(key=lambda f:(f.get('frist_datum') is None, f.get('frist_datum') or '9999'))
PNAMES={k:v[0] if isinstance(v,(list,tuple)) else k for k,v in PROJECTS.items()} if 'PROJECTS' in globals() else {}
FRIST_BALD_TAGE=42  # Aufrufe mit Frist in den nächsten 6 Wochen werden hervorgehoben
def frist_bald(f):
    fd=f.get('frist_datum')
    return bool(fd) and (_dt.date.fromisoformat(fd)-_dt.date.today()).days<=FRIST_BALD_TAGE
def foe_card(f, proj_links=True):
    pl=''.join(f'<a href="projekt-{p.lower().replace("-","")}.html">{esc(p)}</a>' for p in f.get('passt_zu',[])) if proj_links else ''
    bald=frist_bald(f)
    badge=(f'<div class="f-bald">Frist bald: {_dt.date.fromisoformat(f["frist_datum"]).strftime("%d.%m.%Y")}</div>') if bald else ''
    return (f'<article class="foerder{" bald" if bald else ""}"><div class="f-top"><span>{esc(f["ebene"])}</span><span>{esc(f["programm"])}</span></div>'
            f'{badge}<h3>{esc(f["titel"])}</h3><div class="f-frist">{esc(f["frist"])}</div><p>{esc(f["text"])}</p>'
            f'<div class="f-wer">{esc(f["wer"])}</div>'
            f'<a class="f-src" href="{esc(f["url"])}" rel="noopener" target="_blank">{esc(f["quelle"])} · geprüft am {esc(_dt.date.fromisoformat(f["geprueft"]).strftime("%d.%m.%Y"))} →</a>'
            + (f'<div class="f-proj">{pl}</div>' if pl else '') + '</article>')
_home=open(S+'index.html',encoding='utf-8').read()
_fh='<div class="foerder-grid">'+''.join(foe_card(f) for f in FOE)+'</div>' if FOE else '<p class="muted">Derzeit ist kein passender Aufruf geöffnet. Wir melden neue Aufrufe hier, sobald die Agenten sie gefunden und wir sie geprüft haben.</p>'
_home=re.sub(r'<!--FOERDER-->.*?<!--/FOERDER-->','<!--FOERDER-->'+_fh+'<!--/FOERDER-->',_home,flags=re.S)
open(S+'index.html','w',encoding='utf-8').write(_home)
for _n in range(1,10):
    _pp=S+f'projekt-p00{_n}.html'
    if not os.path.exists(_pp): continue
    _ps=open(_pp,encoding='utf-8').read()
    _mk=f'FOERDER-P00{_n}'
    if _mk not in _ps: continue
    _fl=[f for f in FOE if f'P-00{_n}' in f.get('passt_zu',[])]
    _h=('<div class="foerder-grid">'+''.join(foe_card(f,False) for f in _fl)+'</div>') if _fl else '<p class="muted" style="font-size:15px">Ein passender Aufruf ist gerade nicht geöffnet. Wir suchen laufend weiter und ergänzen ihn hier.</p>'
    _ps=re.sub(rf'<!--{_mk}-->.*?<!--/{_mk}-->',f'<!--{_mk}-->'+_h+f'<!--/{_mk}-->',_ps,flags=re.S)
    open(_pp,'w',encoding='utf-8').write(_ps)
print('foerderung ok', len(FOE), 'Aufrufe')

# ================= Konzeptentwicklung =================
import runpy as _rpe
_rpe.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'konzeptentwicklung.py'), run_name='__main__')

# ================= Artikel =================
_rpe.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'artikel.py'), run_name='__main__')

# ================= Vorschau-Tags (Open Graph) für LinkedIn & Co. =================
import glob
SITE='https://crossfield-labs.com/'
def _attr(v): return v.replace('&','&amp;').replace('"','&quot;')
for _pg in sorted(glob.glob(S+'*.html')):
    _name=os.path.basename(_pg)
    _s=open(_pg,encoding='utf-8').read()
    _t=re.search(r'<title>(.*?)</title>',_s,re.S)
    _d=re.search(r'<meta name="description" content="([^"]*)"',_s)
    _title=html.unescape(_t.group(1).strip()) if _t else 'Crossfield Lab'
    _desc=html.unescape(_d.group(1)) if _d else 'Crossfield Lab verbindet Schall, Abwärme, Kühlung und CO₂-Abscheidung, macht Synergien sichtbar und bringt Partner für Pilotprojekte und Förderkonsortien zusammen.'
    _url=SITE+('' if _name=='index.html' else _name)
    _og=('<!--OG-->\n'
         f'<link rel="canonical" href="{_url}">\n'
         '<meta property="og:type" content="website">\n'
         '<meta property="og:site_name" content="Crossfield Lab">\n'
         '<meta property="og:locale" content="de_DE">\n'
         f'<meta property="og:title" content="{_attr(_title)}">\n'
         f'<meta property="og:description" content="{_attr(_desc)}">\n'
         f'<meta property="og:url" content="{_url}">\n'
         f'<meta property="og:image" content="{SITE}og.png">\n'
         '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
         '<meta name="twitter:card" content="summary_large_image">\n'
         '<!--/OG-->\n')
    if '<!--OG-->' in _s:
        _s=re.sub(r'<!--OG-->.*?<!--/OG-->\n?',lambda m:_og,_s,flags=re.S)
    else:
        _s=_s.replace('</head>',_og+'</head>',1)
    open(_pg,'w',encoding='utf-8').write(_s)
print('open graph ok')

# ================= Leitfaden (/leitfaden) =================
import runpy as _rp
_rp.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leitfaden.py'), run_name='__main__')

# ================= Englische Fassung (/en) =================
import runpy as _runpy
_runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'translate.py'), run_name='__main__')
_runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leitfaden_en.py'), run_name='__main__')

# ================= Sitemap und robots.txt =================
_heute=_dt.date.today().isoformat()
_urls=[]
for _pg in sorted(glob.glob(S+'*.html')):
    _n=os.path.basename(_pg); _p='' if _n=='index.html' else _n
    _urls.append(SITE+_p); _urls.append(SITE+'en/'+_p)
_urls.append(SITE+'projektradar/')  # nur Deutsch
_urls+=[SITE+'leitfaden/',SITE+'en/leitfaden/']
_sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{_heute}</lastmod></url>\n' for u in _urls)+'</urlset>\n'
open(S+'sitemap.xml','w',encoding='utf-8').write(_sm)
open(S+'robots.txt','w',encoding='utf-8').write('User-agent: *\nAllow: /\n\nSitemap: '+SITE+'sitemap.xml\n')
print('sitemap ok', len(_urls), 'Seiten')
