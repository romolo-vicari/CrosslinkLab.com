"""Seite „Konzeptentwicklung“ (konzeptentwicklung.html). Kopf und Fuß stammen aus index.html."""
import re,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
TITLE='Konzeptentwicklung – Crossfield Lab'
DESC='In drei Phasen vom Problem zum fertigen Konzept für Schall, Abwärme und Kühlung: prüfen, entwerfen, übergeben. Für Hersteller, Planer und Betreiber.'
PH=[('Prüfen', 'Wir sehen uns Ihr Produkt, Ihre Anlage oder Ihre Idee an: Schall, Abwärme, Kühlung und Rückbau.', ('Messwerte und Unterlagen sichten', 'Stand der Technik und Patente recherchieren', 'Normen und Vorschriften zusammenstellen'), 'Kurzbericht mit den größten Hebeln', 'Lohnt sich ein Konzept?'), ('Entwerfen', 'Aus dem besten Hebel wird ein Entwurf, den man rechnen, drehen und zerlegen kann.', ('Varianten auslegen und vergleichen', 'Luftströmung und Druckverlust simulieren (CFD)', '3D-Modell und Zeichnungen erstellen'), 'Variantenvergleich mit berechneten Kennwerten', 'Welche Variante arbeiten wir aus?'), ('Übergeben', 'Sie erhalten das Konzept so aufbereitet, dass Ihre Konstruktion oder Ihr Fertiger damit weiterarbeiten kann.', ('Gewählte Variante ausarbeiten', 'Messkonzept für einen späteren Prototyp vorschlagen', 'Offene Nachweise und Risiken auflisten'), 'Konzeptmappe mit 3D-Modell, Zeichnungen und Kennwerten', '')]
def fig():
    w,g=250,32; o=[]
    C=['#0B76B5','#6A4BE8','#1F6B57']
    for i,p in enumerate(PH):
        x=20+i*(w+g); cx=x+w+g/2
        o.append(f'<rect x="{x}" y="20" width="{w}" height="104" fill="{C[i]}"/><text x="{x+18}" y="58" fill="#fff" font-size="17">{i+1}</text><text x="{x+18}" y="96" fill="#fff" font-size="25" font-weight="700">{p[0]}</text><path d="M{cx-9} 60l11 12-11 12" fill="none" stroke="#F3F4EF" stroke-width="3"/>')
    x=20+3*(w+g)
    o.append(f'<rect x="{x+1.5}" y="21.5" width="{w-3}" height="101" fill="none" stroke="#7FD1B2" stroke-width="2.5" stroke-dasharray="8 7"/><text x="{x+18}" y="58" fill="#7FD1B2" font-size="17">Danach, bei Ihnen</text><text x="{x+18}" y="96" fill="#F3F4EF" font-size="25" font-weight="700">Bau und Serie</text>')
    return '<svg class="pe-fig" viewBox="20 0 1096 134" role="img" aria-label="Drei Phasen: Prüfen, Entwerfen, Übergeben. Danach folgen Bau und Serie beim Kunden." font-family="Inter, Arial, sans-serif">'+''.join(o)+'</svg>'
# ---------- Illustrationen: dieselbe Anlage in allen drei Phasen ----------
W,Mi,O,V,B='#F3F4EF','#7FD1B2','#FF9A66','#A99BFF','#6EC1F0'
class Iso:
    def __init__(s,cx,cy,k): s.cx,s.cy,s.k,s.o=cx,cy,k,[]
    def p(s,x,y,z): return s.cx+(x-y)*.866*s.k, s.cy+(x+y)*.5*s.k-z*s.k
    def poly(s,pts,fill,st='#0E1A17',sw=1.5,op=1,ex=''):
        s.o.append('<polygon points="'+' '.join('%.1f,%.1f'%s.p(*q) for q in pts)+f'" fill="{fill}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round" opacity="{op}"{ex}/>')
    def box(s,x,y,z,a,b,h,c,op=1,st='#0E1A17'):
        t,l,r=c
        s.poly([(x,y,z+h),(x+a,y,z+h),(x+a,y+b,z+h),(x,y+b,z+h)],t,st,op=op)
        s.poly([(x,y+b,z),(x+a,y+b,z),(x+a,y+b,z+h),(x,y+b,z+h)],l,st,op=op)
        s.poly([(x+a,y,z),(x+a,y+b,z),(x+a,y+b,z+h),(x+a,y,z+h)],r,st,op=op)
    def line(s,pts,c,sw=2,ex=''): s.o.append('<polyline points="'+' '.join('%.1f,%.1f'%s.p(*q) for q in pts)+f'" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{ex}/>')
    def fan(s,x,y,z,r):
        cx,cy=s.p(x,y,z);a=r*s.k*1.22;b=a*.577
        s.o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="#20292B"/><ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{a*.24:.1f}" ry="{b*.24:.1f}" fill="#8D979B"/>'+''.join(f'<path d="M{cx:.1f} {cy:.1f}L{cx+a*.86*dx:.1f} {cy+b*.86*dy:.1f}" stroke="#8D979B" stroke-width="{max(1.5,s.k*.05):.1f}"/>' for dx,dy in((1,0),(-.5,.87),(-.5,-.87))))
    def unit(s,x=0,y=0,z=0):
        s.box(x,y,z,2.4,1.2,1.15,('#F3F4EF','#D3D8DA','#AEB7BA'))
        for i in range(2): s.poly([(x+.14+i*1.1,y+1.2,z+.18),(x+1.12+i*1.1,y+1.2,z+.18),(x+1.12+i*1.1,y+1.2,z+.98),(x+.14+i*1.1,y+1.2,z+.98)],'#2C3A3F')
        for i in range(2): s.fan(x+.65+i*1.1,y+.6,z+1.15,.42)
    def svg(s): return ''.join(s.o)
def tx(x,y,t,c=W,z=17,a='start',w=400): return f'<text x="{x}" y="{y}" fill="{c}" font-size="{z}" text-anchor="{a}" font-weight="{w}">{t}</text>'
def wrap(b,label): return f'<figure class="pe-i"><svg viewBox="0 0 560 400" role="img" aria-label="{label}" font-family="Inter, Arial, sans-serif">{b}</svg></figure>'
PAD=('#46554F','#2B3833','#22302B')
def ill1():
    i=Iso(178,232,68); i.box(-.35,-.35,-.14,3.1,1.9,.14,PAD); i.unit(); b=i.svg()
    # Abwärme
    for x in(196,262): b+=f'<path d="M{x} {150+(x-196)*.5}q-13 -16 0 -32t0 -32" fill="none" stroke="{O}" stroke-width="4" stroke-linecap="round"/>'
    b+=tx(284,96,'Abwärme',O,19)
    # Schall
    for k,r in enumerate((40,68,96)): b+=f'<path d="M{342+r*.77:.0f} {262-r*.64:.0f}A{r} {r} 0 0 1 {342+r*.77:.0f} {262+r*.64:.0f}" fill="none" stroke="{V}" stroke-width="4" stroke-linecap="round" opacity="{1-k*.22}"/>'
    b+=tx(398,352,'Schall',V,19)
    # Messpunkt
    b+=f'<g stroke="{W}" stroke-width="3" stroke-linecap="round"><path d="M476 262V310M476 300l-15 34M476 300l15 34" fill="none"/></g><rect x="462" y="206" width="28" height="56" rx="5" fill="{Mi}"/><circle cx="476" cy="198" r="9" fill="{W}"/><rect x="467" y="216" width="18" height="13" fill="#0E1A17"/>'+tx(476,172,'Messpunkt',W,17,'middle')
    return wrap(b,'Eine Anlage gibt Abwärme und Schall ab, daneben steht ein Messgerät')
def ill2():
    b=''; HO=('#DDE3DE','#B9C6C0','#94A49D')
    b+=f'<rect x="196" y="22" width="168" height="312" fill="#1F3A33" stroke="{Mi}" stroke-width="2.5"/>'
    for n,cx in enumerate((104,280,456)):
        i=Iso(cx-19,140,34); i.box(-.4,-.4,-.12,3.2,2,.12,PAD)
        if n==0:
            i.box(-.28,-.3,0,3,.1,1.75,HO); i.box(-.3,-.2,0,.1,1.7,1.75,HO); i.unit()
        else:
            h=1.7 if n==1 else 1.55
            i.box(-.25,-.25,0,2.9,1.7,h,HO)
            for q in range(6): z=.25+q*.2; i.line([(.1,1.45,z),(2.3,1.45,z)],'#2C3A3F',2.5)
            if n==1:
                for q in range(9): i.line([(.1+q*.27,.05,h),(.1+q*.27,1.15,h)],'#2C3A3F',2)
            else: i.box(.35,.1,h,1.7,1,.75,HO); i.poly([(.5,.2,h+.75),(1.9,.2,h+.75),(1.9,1,h+.75),(.5,1,h+.75)],'#20292B')
        b+=i.svg()+tx(cx,238,'Variante '+'ABC'[n],Mi if n==1 else W,17,'middle',600)
        for q,(v,c) in enumerate(zip(((34,92,70),(104,88,82),(96,46,48))[n],(V,B,O))): b+=f'<rect x="{cx-56}" y="{258+q*24}" width="112" height="12" fill="#2C3E38"/><rect x="{cx-56}" y="{258+q*24}" width="{v}" height="12" fill="{c}"/>'
    b+=f'<g>'+''.join(f'<rect x="{x}" y="357" width="12" height="12" fill="{c}"/>'+tx(x+20,369,t,W,16) for x,t,c in((66,'Lärmschutz',V),(224,'Luftführung',B),(382,'Einfachheit',O)))+'</g>'
    return wrap(b,'Drei Varianten einer Einhausung im Vergleich, die mittlere ist ausgewählt')
def ill3():
    b=f'<path d="M34 100h140l22 26h330v248H34z" fill="#1F6B57"/>'
    # Zeichnung
    b+=f'<g transform="translate(-26 -8) rotate(-5 170 200)"><rect x="82" y="62" width="196" height="240" fill="{W}"/><g fill="none" stroke="#0E1A17" stroke-width="2.5"><rect x="122" y="142" width="116" height="84"/><path d="M122 168h116M151 168v58M180 168v58M209 168v58"/></g><g stroke="#C2410C" stroke-width="2" fill="none"><path d="M122 250h116M122 242v16M238 242v16M102 142v84M94 142h16M94 226h16"/></g>'+tx(100,96,'Zeichnung','#0E1A17',17,'start',600)+'</g>'
    # 3D
    i=Iso(262,176,33); i.box(-.25,-.25,0,2.9,1.7,1.6,('#DDE3DE','#B9C6C0','#94A49D'))
    for q in range(6): z=.22+q*.2; i.line([(.1,1.45,z),(2.3,1.45,z)],'#2C3A3F',2.5)
    for q in range(9): i.line([(.1+q*.27,.05,1.6),(.1+q*.27,1.15,1.6)],'#2C3A3F',2)
    b+=f'<rect x="184" y="40" width="196" height="240" fill="#14231F" stroke="{Mi}" stroke-width="2"/>'+tx(202,72,'3D-Modell',Mi,17,'start',600)+i.svg()
    # Liste
    b+=f'<g transform="translate(0 -22) rotate(3 420 190)"><rect x="330" y="62" width="186" height="240" fill="{W}"/>'+tx(348,96,'Checkliste','#0E1A17',17,'start',600)
    for q,(t,ok) in enumerate((('Kennwerte',1),('Rückbau',1),('Messung',0),('Statik',0))):
        y=120+q*40; b+=f'<rect x="348" y="{y}" width="22" height="22" fill="{"#1F6B57" if ok else "none"}" stroke="#1F6B57" stroke-width="2.5"/>'+(f'<path d="M353 {y+11}l5 6 9-12" fill="none" stroke="#fff" stroke-width="3"/>' if ok else '')+tx(382,y+17,t,'#0E1A17',17)
    b+='</g>'+f'<path d="M34 292h492v82H34z" fill="#2A8069"/>'+tx(280,343,'Konzeptmappe','#fff',27,'middle',700)
    return wrap(b,'Eine Konzeptmappe mit Zeichnung, 3D-Modell und einer Checkliste')
ILL=(ill1,ill2,ill3)
def phase(i,p):
    d=f'<p class="pe-q"><span>Ihre Entscheidung danach</span>{p[4]}</p>' if p[4] else '<p class="pe-q"><span>Danach</span>Prototyp, Zulassung und Fertigung liegen bei Ihnen oder Ihrem Hersteller.</p>'
    return f'<li class="pe-p">{ILL[i]()}<div><div class="pe-h"><span class="pe-n">{i+1}</span><h3>{p[0]}</h3></div><p>{p[1]}</p><ul class="checks">'+''.join(f'<li>{a}</li>' for a in p[2])+f'</ul><div class="pe-r"><p class="pe-g"><span>Das bekommen Sie</span>{p[3]}</p>{d}</div></div></li>'
CSS='''<style>
.pe-fig{display:block;width:100%;height:auto;margin-top:44px}.pe-l{list-style:none;margin:36px 0 0;padding:0}
.pe-p{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:48px;padding:44px 0;border-top:1px solid var(--line2)}
.pe-n{font:700 52px/1 var(--display);color:var(--green)}.pe-h{display:flex;align-items:baseline;gap:16px;margin-bottom:10px}.pe-p h3{font-size:30px}.pe-i{margin:0;background:var(--ink);align-self:start}.pe-i svg{display:block;width:100%;height:auto}.pe-z{display:block;width:100%;height:auto;margin-top:8px}.pe-p p{margin:0 0 14px;color:var(--text);font-size:17px;max-width:620px}
.pe-r{background:var(--white);padding:22px 24px;display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:22px}.pe-r p,.pe-p .pe-r p{margin:0;font-size:16px;color:var(--ink);font-weight:600}.pe-r span{display:block;font-weight:400;font-size:14px;color:var(--muted);margin-bottom:3px}
.pe-t{font-size:17px;line-height:1.6;color:var(--text);max-width:680px;margin:0 0 16px}
.pe-w{display:grid;grid-template-columns:repeat(3,1fr);gap:36px;margin-top:32px}.pe-w h3{font-size:21px;margin-bottom:8px}.pe-w p{margin:0;color:var(--text)}
@media(max-width:820px){.pe-fig{display:none}.pe-p{grid-template-columns:1fr;gap:22px;padding:34px 0}.pe-r{grid-template-columns:1fr;gap:16px}.pe-w{grid-template-columns:1fr;gap:26px}}
</style>'''
MAIL='mailto:info@crossfield-labs.com?subject=Konzeptentwicklung'
BODY=CSS+f'''<main id="inhalt">
<section class="bg-dark" style="padding:64px 0"><div class="wrap">
<div class="kicker" style="color:var(--mint)">KONZEPTENTWICKLUNG</div>
<h1 style="color:#F3F4EF;margin-bottom:18px;max-width:940px">Vom Problem zum fertigen Konzept</h1>
<p style="font-size:19px;max-width:740px;margin:0">Ihr Produkt oder Ihre Anlage ist zu laut, verschenkt Wärme oder kühlt nicht gut genug? Wir entwickeln das Konzept für die Lösung, in drei Phasen. Nach jeder Phase entscheiden Sie, ob es weitergeht.</p>
{fig()}</div></section>
<section><div class="wrap"><h2>So läuft es ab</h2><ol class="pe-l">{''.join(phase(i,p) for i,p in enumerate(PH))}</ol></div></section>
<section class="bg-white"><div class="wrap split"><div><h2 style="margin-bottom:16px">Den Weg sind wir selbst gegangen</h2>
<p class="pe-t">Unsere Schallhauben begannen mit einem Problem: Wärmepumpen, die zu laut waren. Heute steckt die Erfahrung aus über 500 Projekten in Regeln, einem Online-Konfigurator und einer durchgehenden Kette von der Anfrage bis zur Montageanweisung.</p>
<p class="pe-t">In unserem Beispielfall brauchte ein technisches Angebot mit Zeichnungen und 3D-Modell rund drei Stunden Arbeit statt etwa einer Woche. Zwei der drei Stunden waren Prüfung.</p>
<div class="btns"><a class="btn" href="leitfaden/#modell">3D-Modell ausprobieren</a><a class="btn btn-ghost" href="leitfaden/#fall">Den Fall lesen</a></div></div>
<div><h2 style="margin-bottom:16px">Rückbau wird mitgeplant</h2>
<p class="pe-t">Was modular aufgebaut ist, lässt sich modular zurückbauen: beim Wechsel der Anlage, nach einer Mietzeit und am Ende der Nutzung. Deshalb gehört das Zerlegen schon ins Konzept.</p>
<p class="pe-t">Das Ziel sind sortenreine Teile, die in den Kreislauf zurückgehen.</p><img class="pe-z" src="haube-zerlegt.jpg" width="1200" height="800" loading="lazy" alt="Beispielhaube, in Rahmen, Paneele, Akustikverkleidung und Schalldämpfer zerlegt"></div></div></section>
<section><div class="wrap"><h2>Darauf können Sie sich verlassen</h2><div class="pe-w">
<div><h3>Mensch prüft, KI prüft KI</h3><p>KI-Agenten recherchieren, rechnen und zeichnen. Eine zweite KI sucht nach Fehlern, freigegeben wird von einem Menschen.</p></div>
<div><h3>Rechte sind vorher geklärt</h3><p>Wem gehört, was gemeinsam entsteht? Das halten wir schriftlich fest, bevor der Entwurf beginnt.</p></div>
<div><h3>Grenzen sind benannt</h3><p>Wir liefern Konzepte mit berechneten Werten. Statik, Zulassungen, Messungen und Fertigung übernehmen die zuständigen Fachstellen und Hersteller.</p></div></div></div></section>
<section class="bg-dark"><div class="wrap"><h2 style="color:#F3F4EF;margin-bottom:14px">Was soll leiser, kühler oder sparsamer werden?</h2>
<p style="font-size:18px;max-width:680px;margin:0 0 24px">Schreiben Sie uns drei Sätze: Was ist es, was stört daran, und was wäre ein gutes Ergebnis? Vertrauliches bitte noch nicht mitschicken.</p>
<div class="btns"><a class="btn btn-mint" href="{MAIL}">Vorhaben beschreiben</a></div></div></section>
</main>
'''
def build():
    idx=(R/'index.html').read_text(encoding='utf-8')
    head=idx.split('<main id="inhalt">')[0]; foot='<footer'+idx.split('<footer',1)[1]
    head=re.sub(r'<!--OG-->.*?<!--/OG-->\n?','',head,flags=re.S)
    head=re.sub(r'<title>.*?</title>',f'<title>{TITLE}</title>',head,flags=re.S)
    head=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+DESC,head)
    head=re.sub(r'<link rel="alternate" hreflang[^>]*>\n?','',head)
    head=re.sub(r'(<a class="lang-switch" href=")[^"]*',r'\1en/konzeptentwicklung.html',head)
    fix=lambda s:re.sub(r'href="#(?!inhalt"|top")([^"]+)"',r'href="index.html#\1"',s)
    (R/'konzeptentwicklung.html').write_text(fix(head)+BODY+fix(foot),encoding='utf-8'); print('konzeptentwicklung ok')
if __name__=='__main__': build()
