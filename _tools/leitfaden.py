#!/usr/bin/env python3
"""Erzeugt leitfaden/index.html – „Vom Suchen zum Handeln“ (Deutsch; Englisch: leitfaden_en.py).
Wird von build.py aufgerufen; Kopf- und Fußzeile kommen aus index.html."""
import re, html
from pathlib import Path
R=Path(__file__).resolve().parents[1]
idx=(R/'index.html').read_text(encoding='utf-8')
P,G,K,O,M,W,D,T='#A99BFF','#FF8FA3','#6EC3F0','#FF9A66','#7FD1B2','#F3F4EF','#2C3934','#A8B2AC'
CS={'s':'var(--schall)','a':'var(--abwaerme)','k':'var(--kuehl)','c':'var(--co2)','g':'var(--green)'}

def t(x,y,s,f=W,z=16,a='start',w=500,mono=False,extra=''):
    fam='ui-monospace,Consolas,monospace' if mono else 'Inter,system-ui,sans-serif'
    return f'<text x="{x}" y="{y}" fill="{f}" font-size="{z}" text-anchor="{a}" font-weight="{w}" font-family="{fam}" {extra}>{html.escape(s,quote=False)}</text>'
def r(x,y,w,h,f,s='none',sw=2,rx=0,extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{s}" stroke-width="{sw}" rx="{rx}" {extra}/>'
def l(x1,y1,x2,y2,s=T,sw=2,c=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{s}" stroke-width="{sw}" class="{c}"/>'
def c(x,y,q,f,s='none',sw=2,k=''): return f'<circle cx="{x}" cy="{y}" r="{q}" fill="{f}" stroke="{s}" stroke-width="{sw}" class="{k}"/>'
def p(d,s=T,sw=2,f='none',k=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" class="{k}"/>'
def svg(b,label): return f'<svg viewBox="0 0 480 340" role="img" aria-label="{html.escape(label)}">{b}</svg>'
def doc(x,y,w=46,h=58,f=W,ln='#9AA59F'):
    return r(x,y,w,h,f)+''.join(l(x+8,y+14+i*11,x+w-8-(10 if i==3 else 0),y+14+i*11,ln,3) for i in range(4))
def person(x,y,f=O,s=1): return f'<g transform="translate({x} {y}) scale({s})">{c(0,-16,11,f)}<path d="M-20 20a20 20 0 0 1 40 0z" fill="{f}"/></g>'

# ---------- Illustrationen ----------
F={}
F[1]=svg(r(0,272,480,68,'#1F3A33')+
  p('M70 84h206l14 16v128H70z','none',0,'#CFC9B4')+p('M276 84l14 16v128h-14z','none',0,'#A9A38D')+r(88,102,170,104,'#07110E')+
  t(98,128,'? suche holz',M,15,mono=True)+t(98,150,'  UND energie',M,15,mono=True)+t(98,172,'> 214 Treffer',M,15,mono=True)+r(98,182,10,14,M,extra='class="pulse"')+
  r(120,228,120,14,'#A9A38D')+r(80,242,200,30,'#CFC9B4')+''.join(r(92+i*15,248,11,7,'#8E8975')+r(92+i*15,259,11,7,'#8E8975') for i in range(12))+
  r(306,226,134,46,'#26443B')+c(324,249,5,O,k='pulse')+c(342,249,5,M)+t(360,254,'Modem',W,15)+
  p('M280 256C292 256 296 249 306 249',T,3)+
  p('M373 226C373 150 420 160 420 60',T,3,k='flow')+r(330,28,130,34,'none',T)+t(395,51,'Datenbank-Host',W,15,'middle')+
  t(88,310,'Suchzeit kostet Geld – jede Minute zählt',W,16),
  'Ein Bildschirm-Terminal mit Suchanfrage, über ein Modem mit einem Datenbank-Host verbunden')
F[2]=svg(''.join(doc(18+(i%8)*57,96+(i//8)*72,46,58,W if i in(3,12,18) else '#33473F','#1F6B57' if i in(3,12,18) else '#4A5F56') for i in range(24))+
  r(40,26,400,44,W)+t(56,54,'+wärmepumpe +schall -auto',"#0E1A17",17,mono=True)+r(366,26,74,44,M)+t(403,54,'Suche',"#0E1A17",16,'middle',600)+
  c(268,206,52,'rgba(127,209,178,.18)',M,7)+l(306,244,350,290,M,12)+
  t(20,330,'16 Mio. Seiten im Volltext, ab 15. Dezember 1995',W,15),
  'Eine Suchmaske über vielen Webseiten; wenige Seiten sind als Treffer hervorgehoben')
nodes={'a':(150,150,34),'b':(52,70,11),'c':(150,42,13),'d':(246,76,16),'e':(40,170,12),'f':(66,262,14),'g':(166,272,12),'h':(248,226,18)}
E_=[('b','a'),('c','a'),('d','a'),('e','a'),('f','a'),('g','a'),('h','a'),('c','d'),('g','h'),('b','e')]
F[3]=svg(''.join(l(*nodes[u][:2],*nodes[v][:2],P if v=='a' else '#4A5F56',3 if v=='a' else 2,'flow' if v=='a' else '') for u,v in E_)+''.join(c(x,y,q,M if n=='a' else P if n in'dh' else '#7E8E86') for n,(x,y,q) in nodes.items())+
  t(150,156,'1',"#0E1A17",26,'middle',700)+
  t(306,38,'Trefferliste',T,15)+''.join(r(306,50+i*46,w,36,cc) + t(318,74+i*46,str(i+1),"#0E1A17",17,w=700) for i,(w,cc) in enumerate([(154,M),(118,P),(100,P),(60,'#7E8E86')]))+
  r(306,240,154,40,'none',O,2)+t(383,265,'Anzeige · pro Klick',O,14.5,'middle',600)+
  t(20,322,'Links zählen als Empfehlung, die Anzeige finanziert',W,15),
  'Netz aus verlinkten Seiten; die meistverlinkte steht oben in der Trefferliste, darunter eine bezahlte Anzeige')
# Nasdaq: Jahresschlussstände 1995–2003, dazu Hoch (10.3.2000) und Tief (9.10.2002)
nd=[(1995,1052),(1996,1291),(1997,1570),(1998,2193),(1999,4069),(1999.19,5049),(2000,2471),(2001,1950),(2001.77,1114),(2002,1336),(2003,2003)]
X=lambda v:48+(v-1995)*50; Y=lambda v:286-v*.043
pts=[(round(X(a),1),round(Y(b),1)) for a,b in nd]
F[4]=svg(''.join(l(48,Y(v),460,Y(v),D,1)+t(42,Y(v)+5,f'{v//1000}.000' if v else '0',T,13,'end') for v in(0,1000,2000,3000,4000,5000))+
  p('M'+'L'.join(f'{a} {b}' for a,b in pts)+f'L{pts[-1][0]} 286L48 286z','none',0,'rgba(255,143,163,.28)')+p('M'+'L'.join(f'{a} {b}' for a,b in pts),G,4)+
  c(X(1999.19),Y(5049),7,W)+t(X(1999.19)+14,Y(5049)+2,'5.048 · 10. März 2000',W,15,w=600)+
  c(X(2001.77),Y(1114),7,W)+t(X(2001.77)+6,Y(1114)-84,'1.114',W,15,'start',600)+t(X(2001.77)+6,Y(1114)-66,'Okt. 2002',W,14)+l(X(2001.77),Y(1114)-60,X(2001.77),Y(1114)-9,W,1.5)+
  t(400,112,'−78 %',G,34,'middle',700)+
  ''.join(t(X(a),306,f'{b}',T,13,'middle') for a,b in[(1995,1995),(1997,1997),(1999,1999),(2001,2001),(2003,2003)])+t(48,330,'Nasdaq Composite, Jahresende sowie Hoch und Tief',W,14),
  'Kurve des Nasdaq Composite: Anstieg von rund 1.050 Punkten Ende 1995 auf 5.048 im März 2000, Absturz auf 1.114 im Oktober 2002')
sup=[56,116,176,236]; 
F[5]=svg(''.join(l(74,y,240,146,K,3,'flow')+l(240,146,406,y,M,3,'flow') for y in sup)+''.join(r(34,y-17,40,34,K)+p(f'M34 {y-17}l20 -14l20 14z','none',0,K)+person(426,y,M,.8) for y in sup)+
  c(240,146,62,'#0E1A17',O,6)+t(240,142,'Plattform',W,18,'middle',700)+t(240,164,'Regeln, Daten',T,14,'middle')+
  r(212,218,56,24,O)+t(240,235,'Provision',"#0E1A17",11.5,'middle',700)+
  t(54,286,'Anbieter',K,16,'middle',600)+t(426,286,'Kunden',M,16,'middle',600)+t(240,322,'Wer den Kontakt hält, setzt die Bedingungen',W,16,'middle'),
  'Anbieter links und Kunden rechts sind nur über eine zentrale Plattform verbunden, die eine Provision nimmt')
iu=[(2005,15.6),(2008,22.8),(2010,28.4),(2012,33.3),(2015,39.9),(2018,49.4),(2020,60.1),(2022,67.0),(2024,71.2),(2025,73.6)]
F[6]=svg(t(24,34,'Anteil der Weltbevölkerung, der online ist',W,16,w=600)+''.join(r(24+i*44,278-v*2.6,36,v*2.6,M if i==9 else K)+t(42+i*44,270-v*2.6,f'{v:.0f}',W,15,'middle',600)+t(42+i*44,298,f"’{str(a)[2:]}",T,14,'middle') for i,(a,v) in enumerate(iu))+
  t(24,326,'in Prozent, 2005–2025',T,14),
  'Balken: Anteil der Weltbevölkerung im Internet steigt von 16 Prozent 2005 auf 74 Prozent 2025')
st=['Anfrage','Auslegung','Angebot','Fertigung','Rückbau']
F[7]=svg(t(24,34,'Früher: Medienbrüche',G,16,w=600)+''.join(doc(24+i*92,52,52,62)+(p(f'M{82+i*92} 76l10 12l-8 6l10 12',G,3) if i<4 else '') for i in range(5))+
  t(24,166,'Heute: ein Datensatz, eine Kette',M,16,w=600)+r(24,186,432,64,'#1F6B57')+l(34,218,446,218,M,4,'flow')+''.join(c(60+i*90,218,15,W)+c(60+i*90,218,7,'#1F6B57')+t(60+i*90,278,s,W,14.5,'middle') for i,s in enumerate(st))+
  t(24,322,'Der Vorteil entsteht zwischen den Schritten',W,16),
  'Oben fünf einzelne Papierdokumente mit Brüchen dazwischen, unten eine durchgehende Prozesskette von der Anfrage bis zum Rückbau')
ai=[('2021',7.7),('2024',13.5),('2025',20.0),('2026',32.5)]
F[8]=svg(p('M24 14h196v60H84l-18 16v-16H24z','none',0,P)+t(38,38,'Welche Lösung',"#0E1A17",16,w=600)+t(38,60,'passt zu uns?',"#0E1A17",16,w=600)+
  p('M250 44h206v68h-26v18l-18 -18H250z','none',0,W)+t(264,73,'Drei Möglichkeiten,',"#0E1A17",16,w=600)+t(264,96,'hier der Vergleich …',"#0E1A17",16,w=600)+
  t(24,160,'EU-Unternehmen, die KI nutzen',W,16,w=600)+''.join(t(24,199+i*32,a,T,15)+r(72,182+i*32,v*9.6,24,M if i==3 else P)+t(80+v*9.6,200+i*32,f'{v:.1f} %'.replace('.',','),W,16,w=600) for i,(a,v) in enumerate(ai))+t(24,328,'ab 10 Beschäftigten, Eurostat',T,14),
  'Dialog zwischen Mensch und KI; darunter Balken: Anteil der EU-Unternehmen mit KI steigt von 7,7 Prozent 2021 auf 32,5 Prozent 2026')
F[9]=svg(person(56,150,O,1.3)+t(56,206,'Auftrag',W,16,'middle',600)+l(90,146,136,146,T,3,'flow')+
  r(140,44,174,204,'none',M,3,extra='stroke-dasharray="8 7"')+t(227,34,'KI-Agenten',M,16,'middle',600)+
  ''.join(r(152,y,150,42,'#1F3A33')+c(168,y+21,6,M,k='pulse')+t(184,y+27,s,W,15.5) for y,s in[(60,'recherchieren'),(125,'rechnen'),(190,'zeichnen')])+
  l(318,146,332,146,T,3,'flow')+p('M372 104l40 42l-40 42l-40 -42z','none',0,O)+t(372,152,'Prüfung',"#0E1A17",13,'middle',700)+l(414,146,434,146,T,3,'flow')+doc(434,118,38,54)+t(372,214,'Mensch',W,16,'middle',600)+t(372,234,'gibt frei',W,15,'middle')+
  p('M372 254V284H227V256',O,3,k='flow')+t(300,304,'zurück mit Korrektur',O,15,'middle')+t(24,328,'',W),
  'Ein Mensch gibt einen Auftrag, KI-Agenten recherchieren, rechnen und zeichnen, ein Mensch prüft und gibt frei oder schickt zurück')

def post(x,y,odd=False):
    if odd: return r(x,y,136,84,M)+t(x+12,y+30,'Letzte Woche','#0E1A17',14.5,w=700)+t(x+12,y+50,'auf dem Dach','#0E1A17',14.5,w=700)+t(x+12,y+70,'gemessen: …','#0E1A17',14.5,w=700)
    return r(x,y,136,84,'#33473F')+c(x+18,y+18,8,'#7E8E86')+r(x+32,y+14,60,7,'#7E8E86')+r(x+12,y+36,112,7,'#7E8E86')+r(x+12,y+50,112,7,'#7E8E86')+r(x+12,y+64,70,7,'#7E8E86')
F['s']=svg(''.join(post(24+(i%3)*148,22+(i//3)*96,i==4) for i in range(9))+t(24,330,'Was auffällt, hat jemand selbst erlebt',W,16),
  'Neun Beiträge in einem Netzwerk: acht sehen gleich aus, einer in der Mitte erzählt eine eigene Beobachtung')
QS=[('holz* OR energie*',7),('holz* AND energie*',3),('… NOT möbel*',2),('… NEAR/3 …',1)]
F['b']=svg(t(24,34,'Vier Abfragen, ein Ziel',M,17,w=700)+''.join(t(24,72+i*66,q,W,17,mono=True)+r(24,82+i*66,n*50,26,P if i<3 else M)+t(34+n*50,102+i*66,f'{n} Treffer',W,16,w=600) for i,(q,n) in enumerate(QS))+t(24,328,'Beispiel mit acht Titeln',T,14),
  'Vier Abfragen mit abnehmender Trefferzahl: sieben, drei, zwei, ein Treffer')
F['w']=svg(t(24,34,'Aktive Faktencheck-Projekte weltweit',W,16,w=600)+''.join(t(24,71+i*40,a,T,15)+r(76,53+i*40,v*.68,26,M if i==2 else P)+t(86+v*.68,72+i*40,str(v),W,16,w=600) for i,(a,v) in enumerate([('2017',229),('2024',464),('2026',437)]))+
  t(24,206,'KI-Antworten zu Nachrichten',W,16,w=600)+''.join(r(24,220+i*48,432,28,'#33473F')+r(24,220+i*48,432*v/100,28,O)+t(34,240+i*48,f'{v} %','#0E1A17',16,w=700)+t(446,240+i*48,a,W,14.5,'end') for i,(v,a) in enumerate([(45,'erheblicher Mangel'),(31,'Quellen mangelhaft')])),
  'Faktencheck-Projekte: 229 im Jahr 2017, 464 im Jahr 2024, 437 im Jahr 2026. KI-Antworten zu Nachrichten: 45 Prozent mit erheblichem Mangel, 31 Prozent mit mangelhaften Quellenangaben')
XK=lambda j:48+(j-2008)*21; YK=lambda v:270-(v-100)*2.3
kl=lambda g:'M'+'L'.join(f'{XK(j):.0f} {YK(100*(1+g)**(j-2008)):.1f}' for j in range(2008,2026))
F['k']=svg(t(24,34,'Investitionen seit 2008, real, 2008 = 100',W,16,w=600)+''.join(l(48,YK(v),410,YK(v),D,1)+t(42,YK(v)+5,str(v),T,13,'end') for v in(100,125,150,175))+
  p(kl(.0098),O,5)+p(kl(.035),M,5)+t(414,YK(179.5)+5,'179',M,19,w=700)+t(414,YK(118)+5,'118',O,19,w=700)+
  t(110,86,'Wissen, Software, Daten, Marken',M,15,w=600)+t(240,263,'Maschinen, Gebäude',O,15,w=600)+t(48,296,'2008',T,14)+t(405,296,'2025',T,14,'end')+t(24,328,'29 Länder, berechnet aus Jahresraten von 3,5 und 0,98 %',T,13.5),
  'Zwei Linien ab 2008: Investitionen in Wissen, Software, Daten und Marken steigen von 100 auf 179, in Maschinen und Gebäude auf 118')
F['h']=svg(''.join(doc(24+i*9,60+i*7,58,74) for i in range(4))+t(68,186,'Archiv',W,16,'middle',600)+t(68,206,'Projekte, Fehler',T,13.5,'middle')+l(120,110,150,110,T,3,'flow')+
  r(156,64,122,92,'none',P,3)+''.join(t(168,88+i*27,x,W,13.5,mono=True) for i,x in enumerate(['wenn … dann','Grenzwert','Ausnahme']))+t(217,186,'Regelwerk',W,16,'middle',600)+t(217,206,'KI hilft beim Heben',T,13.5,'middle')+l(284,110,312,110,T,3,'flow')+
  r(318,56,138,108,M)+r(330,68,114,14,W)+r(330,90,70,10,'#1F6B57')+r(330,106,94,10,'#1F6B57')+r(330,130,60,22,O)+t(387,186,'Werkzeug',W,16,'middle',600)+t(387,206,'Kunde bedient sich',T,13.5,'middle')+
  p('M387 222V268H68V222',O,3,k='flow')+t(228,294,'Jeder Fall verbessert das Archiv',O,16,'middle',600),
  'Ablauf vom Projektarchiv über ein Regelwerk zum Werkzeug für Kunden; jeder neue Fall fließt ins Archiv zurück')
F['n']=svg(t(24,34,'Mittelstand in Deutschland, Pläne bis Ende 2029',W,16,w=600)+r(24,54,432*545/569,44,M)+t(38,83,'545.000 suchen eine Nachfolge','#0E1A17',17,w=700)+r(24,108,432,44,G)+t(38,137,'569.000 wollen schließen','#0E1A17',17,w=700)+
  person(70,232,O,1.2)+t(70,280,'Wissen im Kopf',W,14.5,'middle',600)+t(70,300,'geht mit',T,14,'middle')+l(126,226,190,226,T,3,'flow')+
  r(204,190,92,66,'none',M,3)+t(250,220,'Regeln',W,14.5,'middle')+t(250,240,'Daten',W,14.5,'middle')+t(250,280,'Wissen im System',W,14.5,'middle',600)+t(250,300,'bleibt',T,14,'middle')+l(310,226,372,226,T,3,'flow')+person(412,232,K,1.2)+t(412,280,'Nachfolge',W,14.5,'middle',600)+t(412,300,'arbeitet damit',T,14,'middle'),
  'Bis Ende 2029 suchen 545.000 Mittelständler eine Nachfolge, 569.000 wollen schließen. Darunter: Wissen wandert vom Kopf des Inhabers ins System und von dort zur Nachfolge')
def quad(x,y,fill,h,z1,z2,ink='#0E1A17'): return r(x,y,196,122,fill)+t(x+14,y+34,h,ink,17,w=700)+t(x+14,y+62,z1,ink,14.5)+t(x+14,y+82,z2,ink,14.5)
F['d']=svg(quad(60,20,P,'Gründlich','Gute Arbeit,','aber langsam')+quad(262,20,M,'Schwer einzuholen','Schnell, und jemand','merkt die Fehler')+quad(60,148,'#33473F','Austauschbar','Weder Tempo','noch Tiefe',W)+quad(262,148,G,'Schnell falsch','Überzeugend und','niemand merkt es')+
  t(158,296,'wenig KI',T,14.5,'middle')+t(360,296,'viel KI',T,14.5,'middle')+t(38,81,'viel Fachwissen',T,14.5,'middle',extra='transform="rotate(-90 38 81)"')+t(38,209,'wenig',T,14.5,'middle',extra='transform="rotate(-90 38 209)"')+t(60,326,'KI verstärkt, was schon da ist',W,16),
  'Vier Felder aus Fachwissen und KI: viel von beidem ist schwer einzuholen, viel KI ohne Fachwissen ist schnell falsch')
F['q']=svg(l(52,24,52,308,T,5)+l(252,24,252,308,T,5)+''.join((l(52,y,252,y,cc,12) if not d else f'<line x1="58" y1="{y}" x2="246" y2="{y}" stroke="{G}" stroke-width="4" stroke-dasharray="4 10"/>')+t(276,y-2,a,cc,17,w=700)+t(276,y+18,b,W if not d else T,14.5) for y,a,b,cc,d in [(56,'KI kontrollieren','Fehler erkennen',M,0),(118,'Urteilen','Sonderfälle lösen',M,0),(180,'Erfahrung sammeln','eigene Fehler machen',M,0),(242,'Routine','übernimmt die KI',G,1),(292,'Einstieg','übernimmt die KI',G,1)]),
  'Eine Leiter: Die oberen Sprossen Erfahrung, Urteil und Kontrolle sind da, die unteren Sprossen Einstieg und Routine fehlen, weil die KI sie übernimmt')
OLD=['Anfrage','Rückfragen','Auslegung','Preis','Entscheidung'];NEW=['Auslegung','Preis','Entscheidung','Anfrage','Fertigung']
KE=[('Akquise',K),('Entwicklung',P),('Planung',M),('Administration',M),('Einkauf',O),('Fertigung',O)]
_kx=lambda i:24+(i if i<3 else 5-i)*148
F['e']=svg(''.join(l(a,y,b,y,T,3,'flow') for a,b,y in((160,172,75),(308,320,75),(320,308,235),(172,160,235)))+l(388,112,388,198,T,3,'flow')+
  ''.join(r(_kx(i),38 if i<3 else 198,136,74,'#1F3A33',co)+t(_kx(i)+14,64 if i<3 else 224,str(i+1),co,16,w=700)+t(_kx(i)+14,94 if i<3 else 254,n,W,15.5,w=600) for i,(n,co) in enumerate(KE))+
  r(24,134,336,42,M)+t(192,161,'Ein Datensatz für alle Schritte','#0E1A17',16,'middle',700)+
  c(36,298,7,O)+t(52,304,'An jeder Station gibt ein Mensch frei',W,16),
  'Sechs Stationen als Kette: Akquise, Entwicklung, Planung, Administration, Einkauf, Fertigung. Alle greifen auf denselben Datensatz zu, an jeder Station gibt ein Mensch frei')
_rz=[('Heute',1,2,'3 Stunden'),('KI doppelt so schnell',.5,2,'2,5 Stunden'),('Prüfung halbiert',1,1,'2 Stunden')]
F['g']=svg(t(24,34,'Zeit je Angebot, nach unserem Fall',W,16,w=600)+''.join(t(24,76+i*78,a,T,16)+r(24,86+i*78,b*108,32,M)+r(24+b*108,86+i*78,d*108,32,O)+t(34+(b+d)*108,108+i*78,z,W,16,w=600) for i,(a,b,d,z) in enumerate(_rz))+
  r(24,302,16,16,M)+t(48,316,'Erstellen',W,15)+r(148,302,16,16,O)+t(172,316,'Prüfzeit',W,15),
  'Balken: heute eine Stunde Erstellen und zwei Stunden Prüfen, zusammen 3 Stunden. Mit doppelt so schneller KI 2,5 Stunden, mit halbierter Prüfung 2 Stunden')
def _mrow(y,titel,frage,helfer,erg,co):
    b=t(24,y,titel,co,16,w=700)+r(24,y+12,84,96,'none',W)+t(66,y+66,frage,W,15,'middle',600)
    for i,n in enumerate(helfer): b+=l(108,y+60,150,y+26+i*34,T,2,'flow')+r(150,y+12+i*34,128,28,'#1F3A33',co)+t(214,y+31+i*34,n,W,15,'middle')+l(278,y+26+i*34,322,y+60,T,2,'flow')
    return b+r(322,y+12,134,96,co)+t(389,y+66,erg,'#0E1A17',15.5,'middle',700)
F['v']=svg(_mrow(34,'1995 · Metasuche','Frage',('Suchdienst A','Suchdienst B','Suchdienst C'),'Eine Liste',M)+_mrow(182,'Heute · KI-Agenten','Auftrag',('nachlesen','rechnen','zeichnen'),'Ein Entwurf',O)+t(24,324,'Gleiche Form, andere Helfer',W,16),
  'Oben die Metasuche von 1995: eine Frage geht an drei Suchdienste, zurück kommt eine Liste. Unten KI-Agenten heute: ein Auftrag geht an Helfer, die nachlesen, rechnen und zeichnen, zurück kommt ein Entwurf')
F['f']=svg(t(24,32,'Üblich',G,17,w=700)+t(262,32,'Mit Konfigurator',M,17,w=700)+
  ''.join(r(24,48+i*50,194,40,'#33473F')+t(40,74+i*50,f'{i+1}  {a}',W,16,w=600) for i,a in enumerate(OLD))+
  ''.join(r(262,48+i*50,194,40,M if a in('Auslegung','Preis') else O if a=='Anfrage' else '#1F6B57')+t(278,74+i*50,f'{i+1}  {a}','#0E1A17' if a in('Auslegung','Preis','Anfrage') else W,16,w=700) for i,a in enumerate(NEW))+
  p('M218 168C240 168 240 68 260 68',M,3,k='flow')+p('M218 68C244 68 236 218 260 218',O,3,k='flow')+t(24,328,'Die Leistung kommt vor dem ersten Kontakt',W,16),
  'Links der übliche Ablauf: Anfrage, Rückfragen, Auslegung, Preis, Entscheidung. Rechts mit Konfigurator: Auslegung, Preis, Entscheidung, Anfrage, Fertigung')
ICON={1:'<path d="M4 6h22v15H4zM10 26h10M8 11h9M8 15h5"/>',2:'<circle cx="13" cy="13" r="8"/><path d="M19 19l8 8"/>',3:'<circle cx="15" cy="15" r="5"/><path d="M4 5l7 7M26 5l-7 7M4 26l7-7M26 26l-7-7"/>',4:'<path d="M3 24l7-6 6-13 5 17 6 3"/>',5:'<circle cx="15" cy="15" r="5"/><path d="M3 8h5v5M3 22h5v-5M27 8h-5v5M27 22h-5v-5"/>',6:'<path d="M8 22a6 6 0 0 1 0-12 8 8 0 0 1 15 1 5.500 5.500 0 0 1 0 11z"/>',7:'<path d="M3 15h24"/><circle cx="6" cy="15" r="3"/><circle cx="15" cy="15" r="3"/><circle cx="24" cy="15" r="3"/>',8:'<path d="M4 5h22v15H14l-6 6v-6H4zM9 11h12M9 15h7"/>',9:'<path d="M6 6h7v7H6zM17 6h7v7h-7zM6 17h7v7H6zM16 21l3 3 6-7"/>'}

ST=[
(1,'s','Vor 1995','Fachdatenbanken','Wissen gegen Gebühr','Fernzugriff auf Quellen','Die richtige Frage',
 'Vor dem Web lag Fachwissen in Datenbanken, die man anwählte und deren Abfragesprache man beherrschen musste. Abgerechnet wurde nach Verbindungszeit. Wer schlecht fragte, zahlte viel für wenig.',
 ['Der Infobroker verkauft Zeit, Zugang und Können: die Frage klären, Quellen finden, prüfen, für die Entscheidung aufbereiten.','Unternehmen ohne eigene Recherche. Sie entscheiden mit dem, was gerade auf dem Tisch liegt.','Wissensvorsprung durch Zugang. Er hält, solange der Zugang teuer bleibt.'],
 ('Unser Anfang','In den 1990er-Jahren arbeiten wir gemeinsam als Infobroker. Unsere ersten Schritte machen wir noch über CompuServe, einen Online-Dienst aus der Zeit vor dem Web. Wir recherchieren für Auftraggeber, prüfen und bereiten auf. Der Kern dieser Arbeit begleitet uns durch alle weiteren Stufen.')),
(2,'k','1995','AltaVista','Das Web wird durchsuchbar','Finden','Auswahl aus zu vielen Treffern',
 'Am 15. Dezember 1995 startet AltaVista mit rund 16 Millionen Seiten im Volltext. Gebaut hat es der Computerhersteller Digital Equipment, um seine Server vorzuführen. Boolesche Abfragen, bisher Sache der Profis, stehen damit allen offen. Schon 1996 liefert AltaVista die Suchergebnisse für Yahoo.',
 ['Noch keines. Die Suche ist Werbung für Hardware, später soll ein Portal mit Nachrichten und Einkauf das Geld bringen.','Anbieter, die nur den Zugang zu Informationen verkaufen. Selbst der Datenbank-Pionier Dialog muss die Abrechnung nach Zeit aufgeben.','Ein Vorsprung in der Technik genügt nicht. AltaVista wechselt mehrfach den Besitzer, wird 2003 für 140 Millionen Dollar verkauft und 2013 abgeschaltet.'],None),
(3,'g','1998','Google','Aus Relevanz wird ein Geschäft','Sortieren','Aufmerksamkeit und Sichtbarkeit',
 'Google wertet Links als Empfehlungen und sortiert damit besser. Im Jahr 2000 nutzen noch 17,7 Prozent der Internetnutzer AltaVista und nur 7 Prozent Google. Im Oktober desselben Jahres startet AdWords mit etwa 350 Werbekunden, buchbar in Selbstbedienung.',
 ['Der Nutzer zahlt nichts, der Werbekunde zahlt für Aufmerksamkeit im Moment des Bedarfs. Suche wird zur Auktion.','Branchenverzeichnisse, Kleinanzeigen, Fachzeitschriften. Ihre Einnahmen hingen daran, dass Kunden sonst nicht fündig wurden.','Gefunden werden ist jetzt eine eigene Aufgabe. Auch kleine Betriebe erreichen plötzlich Kunden in ganz Europa.'],None),
(4,'a','2000','Internetblase','Die Idee war richtig, die Rechnung nicht','Kapital und Reichweite','Ein tragfähiges Ergebnis',
 'Allein 1999 steigt der Nasdaq um rund 86 Prozent. Bewertet werden Besucherzahlen, nicht Gewinne. Nach dem Hoch im März 2000 verliert der Index 78 Prozent. Erst 2015 erreicht er den alten Stand wieder.',
 ['Wachstum zuerst, Ertrag später. Das trägt nur, solange neues Geld nachkommt.','Händler ohne Marge und Portale ohne zahlende Kunden. Viele verschwinden innerhalb weniger Monate.','Die Technik überlebt die Blase. Amazon und eBay bleiben, weil jede Transaktion zählt. Netze und Software, die damals entstanden, tragen die nächste Stufe.'],None),
(5,'c','Ab 2002','Plattformen','Der Vermittler kehrt zurück, digital und groß','Vermittlung','Der direkte Kontakt zum Kunden',
 'Plattformen besitzen weder Ware noch Hotel noch Werkstatt. Sie bringen beide Seiten zusammen, und jede neue Seite macht sie für die andere wertvoller. So entstehen Märkte, in denen oft einer den größten Teil gewinnt.',
 ['Provision, Gebühr, Werbung. Dazu kommt das Wissen aus jeder Transaktion.','Großhändler und Makler, später auch die Anbieter selbst: Sie werden vergleichbar und zahlen für Sichtbarkeit.','Eine offene Nische zuerst besetzen. Wer Teilnehmer einer Plattform ist, braucht zusätzlich einen eigenen Weg zum Kunden.'],
 ('Unsere eigene Plattform','Aus einem Infobroker-Auftrag entsteht Naturpellets, eine der ersten Handelsplattformen für Biomasse. Wir bauen sie auf und verkaufen sie später. Aus Wissen über einen Markt wird der Markt selbst.')),
(6,'k','Ab 2006','Cloud und Smartphone','Rechenleistung aus der Steckdose','Infrastruktur','Einfachheit und Zeit des Nutzers',
 'Im März 2006 startet Amazon Web Services mit einem einzigen Dienst, der Datenspeicherung S3. 2007 folgt das iPhone, im Juli 2008 der App Store mit rund 500 Anwendungen. Software wird gemietet und ist überall dabei.',
 ['Abonnement statt Lizenz. Der Umsatz wird planbar, muss aber jeden Monat neu verdient werden.','Verkäufer von Softwarelizenzen und eigener Serverraum. Kapital schützt nicht mehr vor neuen Wettbewerbern.','Klein anfangen, messen, ausbauen. Ein Zweierteam kann Werkzeuge betreiben, für die es früher eine IT-Abteilung brauchte.'],None),
(7,'g','Ab 2010','Digitale Prozesse','Vom Dokument zum durchgehenden Datensatz','Abwicklung','Saubere Daten und klare Regeln',
 'Jetzt trifft es den Kern der Unternehmen: Vertrieb, Planung, Einkauf, Fertigung. 2025 erreichen 72 Prozent der EU-Unternehmen eine grundlegende digitale Intensität. Bei ERP-Software ist der Abstand groß: 89 Prozent der großen, aber nur 41 Prozent der kleinen Unternehmen setzen sie ein.',
 ['Aus dem Produkt wird ein Ablauf: konfigurieren, auslegen, anbieten, liefern, zurücknehmen. Verkauft wird auch die Sicherheit, dass alles zusammenpasst.','Betriebe, deren Vorteil in Tabellen, Köpfen und Zuruf steckt. Der Kunde wartet nicht mehr eine Woche auf eine Antwort.','Zuerst das eigene Regelwissen aufschreiben. Erst was als Regel vorliegt, lässt sich automatisieren.'],
 ('Vom Fachwissen zum Konfigurator','Unser Wissen aus über 500 Schallschutz-Projekten steckt heute in einem Online-Konfigurator für ForCoTech, inzwischen eine Produktreihe der ABSORA GmbH. Planer erhalten damit Vorauslegung, Ausschreibungstext und BIM-Datei. Seither kommt der größte Teil neuer Anfragen auf diesem Weg.')),
(8,'s','2022','Generative KI','Die Maschine antwortet, statt zu verweisen','Formulieren und Zusammenfassen','Prüfung und Urteil',
 'ChatGPT startet am 30. November 2022 und erreicht nach Schätzung der UBS in zwei Monaten 100 Millionen Nutzer. Die Suche selbst gerät unter Druck: Steht eine KI-Zusammenfassung über den Treffern, klicken laut Pew nur noch 8 statt 15 Prozent auf ein Ergebnis. Google widerspricht der Methode dieser Studie.',
 ['Zugang zu Können im Abonnement oder nach Verbrauch. Text, Code, Bild und Analyse kosten fast nichts mehr.','Verlage und Agenturen, die von Klicks oder Standardtexten leben. Ebenso jede Beratung, die nur zusammenträgt.','Eigenes Wissen, eigene Daten und Quellen, die man vorzeigen kann. Austauschbares verliert seinen Preis.'],None),
(9,'c','Heute','KI-Agenten','Vom Antworten zum Handeln','Ausführen','Verantwortung und Vertrauen',
 'Agenten arbeiten Aufträge in mehreren Schritten ab: recherchieren, rechnen, Dateien erstellen, Systeme bedienen. Große Unternehmen gehen voran. In der McKinsey-Umfrage 2026 sagen 40 Prozent der Befragten aus großen Unternehmen, dass sie Agenten ausweiten. Bei kleineren sind es unverändert 22 Prozent.',
 ['Bezahlt wird das Ergebnis, nicht die Stunde. Kleine Teams bieten an, was früher ein ganzes Büro brauchte.','Stundensätze für Routine und alle Zwischenschritte, die nur Informationen weiterreichen.','Entscheiden, was Agenten allein dürfen und wo ein Mensch freigibt. Diese Grenze gehört zum Geschäftsmodell.'],
 ('Crossfield Lab','Der Kreis schließt sich: KI-Agenten suchen in Fachquellen, wir prüfen und verbinden. Das ist Infobroker-Arbeit mit den Mitteln von heute, offen beschrieben auf der Seite <a href="../experiment.html" style="color:#7FD1B2">Arbeitsweise</a>.')),
]
def shy(a):
    for x,y in(('Fachdatenbanken','Fach&shy;daten&shy;banken'),('Internetblase','Internet&shy;blase'),('Plattformen','Platt&shy;formen'),('Smartphone','Smart&shy;phone'),('Generative','Gene&shy;rative')): a=a.replace(x,y)
    return a
WE={1:('Erste Welle','Information wird frei','Stufe 1 bis 3','Wissen war teuer und lag hinter Gebühren. Suchmaschinen machen den Zugang kostenlos. Wer vom Zugang lebte, braucht ein neues Geschäft.'),
4:('Zweite Welle','Märkte und Prozesse werden digital','Stufe 4 bis 7','Nach der Internetblase wandern Handel, Kundenkontakt und Abläufe ins Netz. Es gewinnt, wer die Verbindung zum Kunden hält und seine Daten im Griff hat.'),
8:('Dritte Welle','Arbeit wird automatisiert','Stufe 8 und 9','Jetzt übernimmt die Maschine auch das Formulieren, Rechnen und Ausführen. Damit trifft es zum ersten Mal die Kopfarbeit selbst.')}
SP={1:'1/4',4:'4/8',8:'8/10'}
band=lambda n:f'<div class="wave"><div class="wrap"><p>{WE[n][0]} · {WE[n][2]}</p><strong>{WE[n][1]}</strong><span>{WE[n][3]}</span></div></div>\n' if n in WE else ''
stair=''.join((f'<li class="w" style="--sp:{SP[n]}"><small>{WE[n][0]}</small><b>{WE[n][1]}</b></li>' if n in WE else '')+f'<li><a href="#stufe-{n}" style="--i:{n-1};--c:{CS[k]}"><svg viewBox="0 0 30 30" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">{ICON[n]}</svg><small>{re.sub("Ab ","",y).replace("Vor","vor")}</small><b>{shy(a)}</b></a></li>' for n,k,y,a,*_ in ST)
ARR='<svg viewBox="0 0 36 16" aria-label="danach wird knapp" role="img"><path d="M1 8h32M26 2l7 6-7 6" fill="none" stroke="#1F6B57" stroke-width="2.500"/></svg>'
shift=''.join((f'<div class="wv">{WE[n][0]}: {WE[n][1]}</div>' if n in WE else '')+f'<div><strong>{a}</strong><span>{ch}</span>{ARR}<b>{sc}</b></div>' for n,k,y,a,s,ch,sc,*_ in ST)
CAP={4:'Jahresschlussstände 1995–2003, dazu Höchst- und Tiefststand.',6:'ITU über Our World in Data, gerundet.',8:'Eurostat. 2026 gilt eine neue Branchenabgrenzung.'}
def stage(s):
    n,k,y,a,sub,ch,sc,txt,(gm,dr,sr),own=s
    cap=f'<figcaption>{CAP[n]}</figcaption>' if n in CAP else ''
    o=f'<div class="own"><strong>{own[0]}</strong><p>{own[1]}</p></div>' if own else ''
    return f'''<section class="stage" id="stufe-{n}" style="--c:{CS[k]}"><div class="wrap in">
<figure class="fig">{F[n]}{cap}</figure>
<div><p class="yr">{y} · {a}</p><h2>{sub}</h2><p>{txt}</p>
<dl><div><dt>Geschäftsmodell</dt><dd>{gm}</dd></div><div><dt>Unter Druck</dt><dd>{dr}</dd></div><div><dt>Lehre für die Strategie</dt><dd>{sr}</dd></div></dl>{o}</div>
</div></section>'''
TITEL=['Holzpellets: Energie für kleine Heizwerke','Energiepreise in Europa steigen','Möbel aus Holz: Exporte wachsen','Holzhandel meldet Rekordjahr','Möbelwerk heizt mit Holz und spart Energie','Energie aus Wind und Wasser','Holzmarkt: Förster warnen vor knapper Ware, Energiekonzerne kaufen zu','Stahlpreise unter Druck']
OPS=[('AND','Beide Begriffe müssen vorkommen. Macht die Liste kürzer.'),('OR','Einer genügt. Fängt Synonyme und andere Sprachen ein.'),('NOT','Schließt ein Thema aus. Wirkungsvoll, aber gefährlich: Gutes kann mit verschwinden.'),('NEAR, ADJ','Die Begriffe stehen nah beieinander. Das trennt Zusammenhang von Zufall.'),('* oder ?','Wortstamm mit offenem Ende: holz* findet auch Holzpellets und Holzmarkt.')]
DBS=[('Dialog und Knight-Ridder','Der Pionier aus den USA. Der Zeitungskonzern Knight-Ridder kauft Dialog 1988 für 353 Millionen Dollar. Damals sind es über 320 Datenbanken.'),('Data-Star','Der europäische Host mit Sitz in Bern. Er kommt 1993 ebenfalls zu Knight-Ridder.'),('M.A.I.D.','Wirtschafts- und Marktinformationen aus London. Der kleine Anbieter übernimmt 1997 den großen.'),('Reuters Business Briefing','Nachrichten- und Pressearchiv für Unternehmen ab 1994. Geht 1999 mit dem Angebot von Dow Jones in Factiva auf.'),('LexisNexis','Recht im Volltext: Lexis startet am 2. April 1973 mit Gesetzen und Urteilen, um 1980 kommt das Pressearchiv Nexis dazu. Gesucht wird an eigenen Terminals, von geschulten Nutzern.'),('Derwent','Patente aus aller Welt. Fachleute fassen jede Schrift neu zusammen, ordnen sie Patentfamilien zu und vergeben eigene Codes. Wer diese Codes nicht beherrschte, übersah leicht Wichtiges.')]
BOOL=f'''<section class="stage" id="abfragen" style="--c:{CS['s']}"><div class="wrap">
<p class="yr">Das Handwerk · Boolesche Suche</p><h2>Wer gut fragte, brauchte nur eine Handvoll Treffer</h2>
<p style="max-width:760px">Professionelle Datenbanken sortierten in der Regel nicht nach Relevanz. Sie lieferten genau das, was die Abfrage verlangte, und oft kostete jede Minute. Die Recherche begann deshalb auf Papier: Begriffe, Synonyme, Ausschlüsse. Erst dann wurde gewählt.</p>
<div class="bo"><div class="bq"><p class="bh">Probieren Sie es aus</p><div class="bb" role="group" aria-label="Abfrage wählen"><button type="button" id="bo-0">Breit: OR</button><button type="button" id="bo-1" aria-pressed="true">Enger: AND</button><button type="button" id="bo-2">Ausschließen: NOT</button><button type="button" id="bo-3">Nähe: NEAR</button></div>
<p class="bl" id="bo-q" aria-live="polite">holz* AND energie*</p><ul id="bo-l">{''.join(f'<li>{x}</li>' for x in TITEL)}</ul><p class="bn">Erfundene Beispieltitel. Hell = Treffer.</p></div>
<dl class="bd">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in OPS)}</dl></div>
<h3 class="bt">Die Häuser, in denen das Wissen lag</h3>
<div class="db">{''.join(f'<div><strong>{a}</strong><p>{b}</p></div>' for a,b in DBS)}</div>
<div class="fi"><div><h3>Der Kleine schluckt den Großen, zwei Jahre zu spät</h3><p>M.A.I.D. zahlt 1997 für die Datenbanksparte von Knight-Ridder 420 Millionen Dollar und nennt sich danach Dialog Corporation. Da ist AltaVista schon zwei Jahre kostenlos im Netz. Ende 1998 stehen 154 Millionen Pfund Schulden in den Büchern.</p></div>
<div class="ub" role="img" aria-label="Umsatz 1996: M.A.I.D. 34,6 Millionen Dollar, Knight-Ridder Information 289,8 Millionen Dollar"><p>Umsatz 1996 in Millionen Dollar</p><div><span>M.A.I.D.</span><i style="width:12%"></i><b>34,6</b></div><div><span>Knight-Ridder Information</span><i style="width:100%;background:var(--schall)"></i><b>289,8</b></div></div></div>
<div class="own"><strong>Was davon in der Arbeit mit KI weiterlebt</strong><p>Aus der Abfrage ist der Prompt geworden, die Strategie dahinter ist fast dieselbe. Den Vergleich finden Sie nach Stufe 9. Ein Unterschied bleibt. Dieselbe boolesche Abfrage liefert im selben Datenbestand immer dieselben Treffer und lässt sich nachprüfen. Eine KI kann auf dieselbe Frage zweimal verschieden antworten. Deshalb verlangen wir Quellen und prüfen sie.</p></div>
</div></section>'''
SOCIAL=f'''<section class="stage" id="einheitsbrei" style="--c:{CS['a']}"><div class="wrap in">
<figure class="fig">{F['s']}</figure>
<div><p class="yr">Nebenwirkung · Social Media</p><h2>Mehr Beiträge, weniger zu sagen</h2>
<p>Wenn Formulieren nichts mehr kostet, füllt sich der Feed. Der Prüfdienst Originality.ai stufte im Juli 2026 vier von fünf längeren LinkedIn-Beiträgen als wahrscheinlich KI-gestützt ein. Dazu zählt auch Text, den ein Mensch geschrieben und eine KI geglättet hat. Der Anbieter Pangram kommt mit strengerem Maßstab auf gut 40 Prozent vollständig von KI verfasste Beiträge.</p>
<p>Das Ergebnis ähnelt sich. In einem Experiment mit Kurzgeschichten bewerteten Leser die Texte mit KI-Ideen einzeln als kreativer. Untereinander waren sie sich aber ähnlicher als die Texte ohne KI. Jeder für sich gewinnt, alle zusammen werden eintöniger.</p>
<dl><div><dt>Geschäftsmodell</dt><dd>Reichweite durch Menge. Das lohnt sich immer weniger: KI-Beiträge erhielten in einer Auswertung von Originality.ai im Schnitt 45 Prozent weniger Reaktionen.</dd></div><div><dt>Unter Druck</dt><dd>Allgemeine Tipps, Motivationssprüche und Agenturtexte, die zu jeder Firma passen.</dd></div><div><dt>Lehre für die Strategie</dt><dd>Seltener schreiben und nur, was andere nicht wissen können: eine Messung, ein Fehler, eine Entscheidung mit Begründung. KI darf beim Formulieren helfen, der Stoff muss aus der eigenen Arbeit kommen.</dd></div></dl>
<div class="own"><strong>Und dieser Leitfaden?</strong><p>Auch er ist mit KI entstanden. Unser Maßstab: eigene Erfahrung, belegte Zahlen und zwei Namen, die dafür einstehen.</p></div></div>
</div></section>'''
WT=[('Fachdatenbank','Redaktion und Verlag, mit Namen und Preis','Hoch: Quelle, Datum und Autor stehen dabei','Bezahlt vom Leser. Auswahl und Eigentümer prägen trotzdem mit'),
('Suchmaschine','Niemand. Der Rang wirkt wie ein Urteil','Mittel: Quelle sichtbar, Anzeige und Treffer rücken zusammen','Bezahlt von der Werbung'),
('Social Media','Wer teilt, bürgt scheinbar mit','Gering: Ursprung und Kontext gehen verloren','Reichweite belohnt Erregung'),
('Faktenchecker','Eine eigene Prüfredaktion, nachträglich','Hoch: Behauptung, Beleg und Urteil getrennt','Oft auf Stiftungen und Plattformen angewiesen'),
('KI-Antwort','Der Anwender selbst','Trügerisch: glatte Sprache, Quelle oft unscharf','Hängt an Trainingsdaten und Anbieter')]
WAHR=f'''<section class="stage" id="wahrheit" style="--c:{CS['g']}"><div class="wrap">
<p class="yr">Querschnitt · Wahrheit, Klarheit, Unabhängigkeit</p><h2>Je leichter Information wurde, desto mehr Prüfung liegt beim Leser</h2>
<p style="max-width:760px">Für einen Infobroker hatte jede Quelle drei Prüfsteine. Ist es wahr? Ist klar, wer es wann und worauf gestützt sagt? Und wer bezahlt den, der es sagt? Diese Fragen sind gleich geblieben. Verschoben hat sich, wer sie beantwortet.</p>
<div class="wt"><div class="hd"><div>Stufe</div><div>Wahrheit: Wer steht dafür ein?</div><div>Klarheit</div><div>Unabhängigkeit</div></div>{''.join(f'<div><strong>{a}</strong><div data-l="Wahrheit">{b}</div><div data-l="Klarheit">{d}</div><div data-l="Unabhängigkeit">{e}</div></div>' for a,b,d,e in WT)}</div>
<div class="in" style="margin-top:44px"><figure class="fig">{F['w']}<figcaption>Duke Reporters’ Lab, Stand Juni 2026. EBU und BBC, Oktober 2025, über 3.000 Antworten.</figcaption></figure>
<div><h3 class="wh">Faktenchecker: Prüfung als eigener Beruf</h3><p>Als Redaktionen das Tor nicht mehr allein bewachten, entstand die Prüfung im Nachhinein. Seit 2024 schrumpft das Feld leicht. Meta hat sein Programm mit unabhängigen Prüfern in den USA 2025 beendet und setzt dort auf Hinweise aus der Nutzergemeinschaft.</p>
<p>Über die Rolle wird gestritten. Kritiker halten die Auswahl der geprüften Aussagen für politisch gefärbt. Befürworter verweisen auf offengelegte Belege und Methoden und halten Gemeinschaftshinweise für zu langsam. Klar ist die Grenze: Faktenchecker prüfen einzelne Behauptungen. Den täglichen Strom an KI-Antworten prüft niemand nach.</p>
<div class="own"><strong>Die alte Regel der Infobroker</strong><p>Eine Aussage zählt erst mit zwei Quellen, die nicht voneinander abgeschrieben haben. Bei KI kommt ein Schritt dazu: die genannte Quelle öffnen und nachsehen, ob es dort wirklich steht.</p></div></div></div>
</div></section>'''
FLIP=f'''<section class="stage" id="forcotech" style="--c:{CS['c']}"><div class="wrap in">
<figure class="fig">{F['f']}</figure>
<div><p class="yr">Praxisbeispiel · ForCoTech und ABSORA</p><h2>Wie man ein Geschäftsmodell auf den Kopf stellt</h2>
<p>Im Schallschutz für technische Anlagen kommt üblicherweise zuerst die Anfrage, dann Rückfragen, Auslegung und Preis. Das Fachwissen bleibt beim Anbieter, bis ein Auftrag in Sicht ist. ForCoTech dreht diese Reihenfolge zusammen mit ABSORA um.</p>
<dl><div><dt>Wissen zuerst</dt><dd>Planer legen ihre Schallhaube ohne Anmeldung selbst vorab aus: Akustik, Luftführung, Druckverlust. Ausschreibungstext und BIM-Modell nehmen sie gleich mit.</dd></div><div><dt>Preis offen</dt><dd>Für Standardhauben steht der Listenpreis im Konfigurator. Sonderfälle bearbeiten Menschen.</dd></div><div><dt>Rollen getrennt</dt><dd>Silent Engineering plant von der Anlage bis zum Haubendesign. ABSORA bringt die Akustik, das eigene Material HSA3, Produktion und Montage ein.</dd></div><div><dt>Ende mitgedacht</dt><dd>Der modulare Aufbau erlaubt den modularen Rückbau, etwa bei Systemwechsel oder Mietanlagen, bis zur sortenreinen Trennung.</dd></div></dl>
<div class="own"><strong>Was sich dadurch verschiebt</strong><p>Wer anfragt, hat schon geplant. Das Gespräch beginnt beim konkreten Projekt. Was früher als Betriebsgeheimnis galt, ist heute der Weg zum Kunden. Knapp und wertvoll bleiben Material, Fertigung und das Urteil im Sonderfall.</p></div></div>
</div></section>'''
VG=[('Standort','Fest an Ort und Region gebunden','Überall nutzbar, in Stunden übertragen'),('Zweites Stück','Kostet fast so viel wie das erste','Kostet fast nichts'),('Abnutzung','Verschleißt durch Gebrauch','Veraltet, wird durch Gebrauch aber besser'),('Übertragung','Verkauf, Umzug, Montage','Vertrag, Lizenz, Zugang'),('Risiko','Stillstand und Leerstand','Kopie, Abwanderung, unklare Rechte')]
HIST=f'''<section class="stage" id="archiv" style="--c:{CS['k']}"><div class="wrap in">
<figure class="fig">{F['h']}</figure>
<div><p class="yr">Strategie · Historische Daten</p><h2>Das Archiv ist der schnellste Weg vom analogen zum digitalen Geschäft</h2>
<p>Viele Betriebe besitzen den Rohstoff für ein digitales Modell längst: Angebote, Zeichnungen, Messwerte, Reklamationen aus Jahrzehnten. Bisher war es zu teuer, daraus Regeln zu machen. KI liest Altbestände, ordnet sie und schlägt Muster vor. Ob ein Muster stimmt, entscheidet weiterhin, wer dabei war.</p>
<p>Neu ist die Idee nicht. Derwent begann in den 1950er-Jahren als Rundbrief mit Patentzusammenfassungen. Aus dem Bestand wurde eine Datenbank, die bis heute verkauft wird.</p>
<dl><div><dt>Was es braucht</dt><dd>Fälle mit Ausgang. Ein Angebot allein lehrt wenig, erst zusammen mit Auftrag, Messung oder Reklamation wird es zur Regel.</dd></div><div><dt>Was es beschleunigt</dt><dd>Eng anfangen: ein Produkt, eine Frage, die Kunden ständig stellen. Daraus ein Werkzeug bauen, das sie selbst bedienen.</dd></div><div><dt>Was es bremst</dt><dd>Alte Fehler werden mit übernommen. Kundendaten und Zeichnungen Dritter gehören nicht ungeprüft ins System. Und Vergangenes sagt wenig über neue Normen und Stoffe.</dd></div></dl>
<div class="own"><strong>Bei uns</strong><p>Aus über 500 Projekten, Normen und Vorschriften wurde das Regelwerk hinter dem Konfigurator. Die Hauben sind geblieben. Verändert hat sich, wie Kunden zu ihnen kommen.</p></div></div>
</div></section>'''
KAP=f'''<section class="stage" id="kapital" style="--c:{CS['g']}"><div class="wrap">
<div class="in"><div><p class="yr">Strategie · Kapital und IP</p><h2>Kapital wird beweglich: von Maschinen und Gebäuden zum geistigen Eigentum</h2>
<p>Früher zeigte sich die Stärke eines Betriebs in Hallen und Maschinen. Heute wachsen die Investitionen in Wissen, Software, Daten und Marken deutlich schneller. 2025 überstiegen sie in 29 untersuchten Ländern erstmals 10 Billionen Dollar.</p>
<p>KI beschleunigt das. Erfahrung lässt sich in Wochen in Regeln, Modelle und Werkzeuge fassen, wo früher Jahre nötig waren. Die Fertigung kann ein Partner übernehmen, das Regelwerk bleibt der Kern.</p></div>
<figure class="fig">{F['k']}<figcaption>WIPO und Luiss Business School, 2026. Eigene Umrechnung in Indexwerte.</figcaption></figure></div>
<div class="wt v3"><div class="hd"><div></div><div>Maschinen und Gebäude</div><div>IP: Regelwerk, Software, Daten, Marke</div></div>{''.join(f'<div><strong>{a}</strong><div data-l="Sachanlage">{b}</div><div data-l="IP">{d}</div></div>' for a,b,d in VG)}</div>
<div class="tw"><div><h3 class="wh">Die Gegenrechnung</h3><p>Sachkapital verschwindet nicht, es wandert. Die fünf größten US-Rechenzentrumsbetreiber investieren 2026 voraussichtlich rund 790 Milliarden Dollar, vor allem in Server, Gebäude und Strom. Wer auf IP setzt, mietet deren Maschinen. Und am Ende muss jemand die Haube bauen.</p></div>
<div><h3 class="wh">Beweglich heißt auch kopierbar</h3><p>Rein von KI erzeugte Werke sind in den USA nicht urheberrechtlich geschützt, der menschliche Beitrag zählt. Halten Sie ihn fest. Als Geschäftsgeheimnis gilt Wissen nur, wenn man es auch schützt. Klären Sie, wem die Rechte gehören: Inhaber, Firma, Partner oder Kunde. Eine Verlagerung ins Ausland kann Steuern auslösen und gehört vorab zum Fachberater.</p></div></div>
</div></section>'''
CP=[('Oberfläche und Funktionen','Wochen',10),('Regeln aus Normen und Datenblättern','Monate',28),('Fälle mit Ausgang, auch die gescheiterten','Jahre',68),('Urteil und Vertrauen im Markt','Jahrzehnte',100)]
DOM=f'''<section class="stage" id="domaene" style="--c:{CS['k']}"><div class="wrap in">
<figure class="fig">{F['d']}</figure>
<div><p class="yr">Strategie · Fachwissen und KI</p><h2>Das Werkzeug lässt sich schnell kopieren, das Fachwissen dahinter nicht</h2>
<p>Dieselbe KI steht allen offen, auch dem Wettbewerber. Einen Vorsprung ergibt erst die Verbindung mit tiefem Fachwissen: Man stellt die richtige Frage, erkennt die falsche Antwort und kennt die Ausnahme, die in keiner Norm steht.</p>
<p>In einem Feldversuch mit 758 Beratern lieferte KI bei passenden Aufgaben schnellere und bessere Ergebnisse. Bei einer Aufgabe jenseits ihrer Fähigkeiten lagen die Nutzer der KI um 19 Prozentpunkte seltener richtig als die Gruppe ohne KI. Von außen sahen beide Aufgaben ähnlich schwer aus.</p>
<h3 class="wh" style="margin-top:26px">Wie lange braucht ein Nachahmer?</h3>
<div class="cp">{''.join(f'<div><span>{a}</span><i style="width:{w}%"></i><b>{b}</b></div>' for a,b,w in CP)}</div>
<p style="font-size:14px;color:var(--muted);margin-top:10px">Unsere Einschätzung, keine Messung.</p>
<div class="own"><strong>Ein Vorsprung auf Zeit</strong><p>Uneinholbar ist auch diese Verbindung nur, solange neue Fälle dazukommen. Wer aufhört zu lernen, hat nach einigen Jahren ein Archiv und keinen Vorsprung mehr.</p></div></div>
</div></section>'''
NACH=f'''<section class="stage" id="nachfolge" style="--c:{CS['a']}"><div class="wrap in">
<figure class="fig">{F['n']}<figcaption>KfW-Nachfolge-Monitoring, Januar 2026.</figcaption></figure>
<div><p class="yr">Strategie · Unternehmensnachfolge</p><h2>Übernommen wird, was ohne den Inhaber läuft</h2>
<p>In Deutschland wollen bis Ende 2029 mehr Mittelständler schließen als übergeben. 57 Prozent der Inhaber sind 55 oder älter. Schwierig wird es, wenn der Käufer Räume und Maschinen bekommt, das Können aber mit dem Inhaber in den Ruhestand geht.</p>
<p>Codiertes Wissen ändert das. Stehen Regeln, Ausnahmen und Begründungen im System, kann die Nachfolge ab dem ersten Tag damit arbeiten. KI wird zur Einarbeitung: Sie erklärt, warum ein Fall vor acht Jahren so gelöst wurde.</p>
<dl><div><dt>Für die Übergabe</dt><dd>Der Betrieb hängt weniger an einer Person. Das senkt das Risiko des Käufers und stützt den Preis.</dd></div><div><dt>Für die Übernahme</dt><dd>Mehr Bewerber kommen infrage. Gesucht wird jemand mit Urteilsvermögen, nicht mehr das Ebenbild des Gründers.</dd></div><div><dt>Was bleibt</dt><dd>Beziehungen, Ruf und Haftung lassen sich nicht codieren. Dafür braucht es eine gemeinsame Übergangszeit.</dd></div></dl>
<div class="own"><strong>In dieser Reihenfolge</strong><p>Erst die zehn häufigsten Entscheidungen aufschreiben, mit Begründung. Dann die Ausnahmen. Dann jemanden damit arbeiten lassen, der nicht dabei war. Wo er nachfragen muss, fehlt noch etwas. Beginnen Sie Jahre vor der Übergabe.</p></div></div>
</div></section>'''
VORL=f'''<section class="stage" id="vorlaeufer" style="--c:{CS['c']};background:var(--white)"><div class="wrap"><div class="in">
<figure class="fig">{F['v']}</figure>
<div><p class="yr">Vorläufer · Metasuche und Quantensuche</p><h2>Helfer losschicken: Die Idee ist dreißig Jahre alt</h2><p>Im Juli 1995, noch vor AltaVista, startet an der Universität von Washington der MetaCrawler. Er schickt eine Frage gleichzeitig an mehrere Suchdienste und bündelt die Antworten in einer Liste. Seine Entwickler nennen ihn „Softbot“, einen Software-Roboter. 1996 folgt in Hannover MetaGer.</p><p>KI-Agenten haben dieselbe Form: ein Auftrag, mehrere Helfer, ein gebündeltes Ergebnis. Neu ist, dass die Helfer nicht nur finden, sondern auch lesen, rechnen und zeichnen.</p>
<dl><div><dt>Geschäftsmodell</dt><dd>Die Ergebnisse anderer bündeln und den Nutzern das Suchen an mehreren Stellen ersparen.</dd></div><div><dt>Unter Druck</dt><dd>Wer nur bündelt, hängt an seinen Lieferanten. MetaGer stellte 2024 sein kostenloses Angebot ein, nachdem Yahoo den Vertrag gekündigt hatte.</dd></div><div><dt>Lehre für die Strategie</dt><dd>Wer Agenten auf fremde Modelle und Dienste setzt, erbt dieselbe Abhängigkeit. Eigene Daten und Regeln machen den Unterschied.</dd></div></dl>
<div class="own"><strong>Und die Quantensuche?</strong><p>1996 zeigt Lov Grover, wie ein Quantencomputer eine ungeordnete Liste durchsuchen könnte: bei einer Million Einträgen mit rund 800 Schritten statt im Schnitt mit 500.000. Im Alltag der Suchmaschinen kam das nicht an, denn ein guter Index ist schon geordnet und findet auch so schnell. Der Wert liegt wieder in der Ordnung und nicht in der Rechenkraft.</p></div></div></div></div></section>'''
SG=[('Ziel', 'Welche Entscheidung hängt an der Antwort?', 'Wofür wird das Ergebnis gebraucht, und von wem?'), ('Begriffe', 'Fachwörter, Synonyme, Klassifikationen', 'Fachbegriffe, Vorgeschichte, Beispiele'), ('Grenzen', 'AND, NOT, Zeitraum, Sprache', 'Umfang, Ausschlüsse, Format'), ('Quellen', 'Welche Datenbank ist dafür zuständig?', 'Welche Unterlagen, Normen und Daten gelten?'), ('Nachschärfen', 'Treffer lesen, Abfrage ändern', 'Entwurf lesen, Auftrag ändern'), ('Ende', 'Wann ist genug gefunden?', 'Woran erkennen wir, dass es stimmt?')]
STRAT=f'''<section class="stage" id="strategie" style="--c:{CS['s']}"><div class="wrap">
<p class="yr">Was geblieben ist · Strategie</p><h2 style="max-width:860px">Früher hieß es Recherchestrategie, heute heißt es Prompt</h2>
<p style="max-width:760px">Am Anfang jeder Recherche stand bei uns eine Recherchestrategie: Was will der Auftraggeber wissen, wo könnte es stehen, und wie fragen wir danach? Wer heute einen guten Prompt schreibt, beantwortet dieselben Fragen. Die Technologie hat sich in dreißig Jahren mehrfach geändert, die Strategie zu ihrer Nutzung kaum.</p>
<div class="wt v3"><div class="hd"><div>Schritt</div><div>Recherchestrategie, 1990er-Jahre</div><div>Prompt, heute</div></div>{''.join(f'<div><strong>{a}</strong><div data-l="Recherchestrategie, 1990er-Jahre">{b}</div><div data-l="Prompt, heute">{e}</div></div>' for a,b,e in SG)}</div>
<div class="tw"><div><h3 class="wh">Was sich geändert hat</h3><p>Früher zwang der Preis zur Vorbereitung, denn oft kostete jede Minute in der Datenbank Geld. Heute ist der nächste Versuch fast umsonst, und die Vorbereitung fällt leicht weg. Dann antwortet die KI trotzdem, nur eben auf eine ungenaue Frage.</p></div><div><h3 class="wh">Unser Rat</h3><p>Schreiben Sie vor dem Prompt drei Sätze auf: Was soll entschieden werden, was gilt als Quelle, und woran erkennen Sie eine falsche Antwort? Das kostet zwei Minuten und überlebt jedes neue Modell.</p></div></div>
</div></section>'''
MODELL='''<section class="stage" id="modell" style="--c:var(--green);background:var(--bg,#F3F4EF)"><div class="wrap">
<p class="yr">Zum Ausprobieren · 3D-Modell</p><h2 style="max-width:820px">Eine Schallhaube zum Drehen und Zerlegen</h2><p style="max-width:760px">Zu unseren Angeboten gehört heute ein drehbares 3D-Modell. Es entsteht aus denselben Daten wie Zeichnung und Stückliste. Blenden Sie Teile aus, folgen Sie der Luft durch die Haube oder ziehen Sie alles auseinander.</p>
<div class="m3" id="m3d"><div class="m3-c" data-label="Drehbares 3D-Modell einer Schallhaube mit Gerät, Rahmen, Paneelen und Schalldämpfern. Mit den Pfeiltasten drehen."></div><div class="m3-no"><img src="modell3d.jpg" alt="" width="1136" height="552" loading="lazy"><p>Ihr Browser kann das 3D-Modell nicht drehen. Hier ist ein Standbild.</p></div>
<div class="m3-u"><fieldset class="m3-t"><legend>Teile ein- und ausblenden</legend><label><input type="checkbox" data-g="fund" checked><span>Fundament</span></label><label><input type="checkbox" data-g="geraet" checked><span>Gerät</span></label><label><input type="checkbox" data-g="rahmen" checked><span>Rahmen</span></label><label><input type="checkbox" data-g="wand" checked><span>Wandpaneele</span></label><label><input type="checkbox" data-g="dach" checked><span>Dach</span></label><label><input type="checkbox" data-g="innen" checked><span>Akustikverkleidung</span></label><label><input type="checkbox" data-g="zuluft" checked><span>Zuluftschalldämpfer</span></label><label><input type="checkbox" data-g="abluft" checked><span>Abluftschalldämpfer</span></label><label><input type="checkbox" data-g="trennung" checked><span>Lufttrennung</span></label><label><input type="checkbox" data-g="luft" checked><span>Luftströmung</span></label><label><input type="checkbox" data-g="masse"><span>Maße</span></label></fieldset>
<div class="m3-s"><div class="m3-b" role="group" aria-label="Ansicht"><button type="button" data-v="iso">Schräg</button><button type="button" data-v="vorn">Vorn</button><button type="button" data-v="seite">Seite</button><button type="button" data-v="oben">Oben</button><button type="button" data-z=".86" aria-label="Vergrößern">+</button><button type="button" data-z="1.16" aria-label="Verkleinern">−</button></div>
<label class="m3-r"><span>Auseinanderziehen</span><input type="range" min="0" max="100" value="0" data-s="zer"></label>
<label class="m3-r"><span>Deckkraft Paneele</span><input type="range" min="10" max="100" value="100" data-s="deck"></label></div></div>
<span class="mz" hidden>Länge 6,0 m</span><span class="mz" hidden>Breite 3,0 m</span><span class="mz" hidden>Höhe 3,2 m</span></div>
<p class="m3-n">Vereinfachtes Beispielmodell, kein Kundenprojekt. Ziehen dreht das Modell.</p><p style="max-width:760px;margin-top:18px">Was sich zerlegen lässt, lässt sich auch zurückbauen: Rahmen, Paneele und Schalldämpfer bleiben getrennte Teile, vom ersten Entwurf bis zum Recycling.</p>
</div></section>'''
stages='\n'.join(band(x[0])+stage(x)+(BOOL if x[0]==1 else SOCIAL+WAHR if x[0]==8 else VORL+STRAT if x[0]==9 else '') for x in ST)+FLIP+HIST+KAP+DOM+NACH
KT=[('Projekte gewinnen','Rechercheagenten durchsuchen weltweit Projektmeldungen und Förderaufrufe. Der Konfigurator liefert Anfragen, die schon vorausgelegt sind.','Wen sprechen wir an, und passt das Projekt zu uns?'),
('Produkte entwickeln','Varianten durchspielen, Strömung simulieren, Bauteile als CAD-Modell ausarbeiten.','Welche Variante wird gebaut und erprobt?'),
('Planen und anbieten','Auslegung nach dem eigenen Regelwerk, Schallprognose, Zeichnungen, 3D-Modell und Angebotsentwurf.','Annahmen, Preis und Freigabe'),
('Verwalten','Daten aus Anfragen und Datenblättern erfassen, Angebote ins Kundensystem eintragen, ans Nachfassen erinnern.','Stimmen die erfassten Daten?'),
('Einkaufen','Aus dem Modell Stückliste und Einkaufsliste ableiten, Preisanfragen in der Sprache des Lieferanten entwerfen.','Lieferant, Menge und Bestellung'),
('Fertigen und montieren','Zuschnittpläne, Laser- und CAD-Dateien, Montageanweisung Schritt für Schritt.','Maße prüfen, bevor geschnitten wird. Gebaut wird von Hand.')]
KETTE=f'''<section class="stage" id="kette" style="--c:{CS['g']};background:var(--white)"><div class="wrap">
<div class="in"><div><p class="yr">Aus unserem Alltag · Die ganze Kette</p><h2>Von der ersten Projektspur bis zur Montageanweisung</h2>
<p>Viele Betriebe nutzen KI für Texte. Wir setzen Claude entlang der ganzen Wertschöpfung ein: in der Akquise, der Produktentwicklung, der Planung, der Administration, im Einkauf und bei den Produktionsdaten.</p>
<p>Der größte Gewinn liegt zwischen den Schritten. Maße, Geräte und Mengen werden einmal erfasst und wandern vom Angebot bis in Stückliste, Zuschnitt und Montageanweisung. Was niemand abtippt, kann auch niemand falsch abtippen.</p>
<div class="own"><strong>Was das für das Geschäftsmodell heißt</strong><p>Zwei Menschen decken ab, wofür sonst Vertrieb, Konstruktion, Einkauf und Arbeitsvorbereitung nötig sind. Material, Fertigung und Montage kommen vom Partner.</p></div></div>
<figure class="fig">{F['e']}</figure></div>
<div class="wt v3"><div class="hd"><div>Station</div><div>Was die KI übernimmt</div><div>Was ein Mensch entscheidet</div></div>{''.join(f'<div><strong>{a}</strong><div data-l="KI">{b}</div><div data-l="Mensch">{d}</div></div>' for a,b,d in KT)}</div>
<p style="max-width:760px;margin-top:26px">Vollautomatisch ist das nicht, und das soll es auch nicht sein. Ein Fehler am Anfang wandert sonst ebenso schnell bis in den Zuschnitt. Deshalb steht an jeder Station eine Freigabe.</p>
</div></section>'''
FA=[('m', 'Tag 1 · Auftrag', 'Dachplan und Datenblätter liegen vor. Der Auftrag an die KI ist ein einziger Satz.'), ('k', 'Tag 1 · Erster Entwurf', 'Zwei Varianten, Schallprognose, Preis, Zeichnungen, drehbares 3D-Modell. Dazu der offene Hinweis: In der geplanten Höhe wird der Zielwert nicht erreicht.'), ('m', 'Tag 2 · Antworten', 'Der Kunde hat geantwortet: Die Maße im Plan waren nur eine Annahme.'), ('k', 'Tag 2 · Dritte Variante', 'Etwas länger, dafür niedriger, und im Zielwert. Die Luftführung bleibt wie im ersten Entwurf.'), ('m', 'Tag 2 · Die Idee', 'Eine andere Luftführung, die nutzt, was auf dem Dach schon da ist. Darauf kommt, wer solche Dächer kennt.'), ('k', 'Tag 2 · Die Warnung', 'Nachgerechnet: So einfach umgesetzt, wäre es rund 12 Dezibel zu laut. Dazu ein Vorschlag, wie die Idee trotzdem funktioniert.'), ('m', 'Tag 2 · Entscheidung', 'Einen Preisansatz korrigieren, eine Lösung wählen, alle anderen streichen.'), ('k', 'Tag 2 · Fertige Unterlagen', 'Angebot, Zeichnungen, CAD-Dateien, 3D-Modell und Mailentwurf, alle auf demselben Stand.')]
FALL=f'''<section class="stage" id="fall" style="--c:{CS['c']};background:var(--paper,#F3F4EF)"><div class="wrap">
<p class="yr">Ein echter Fall · Dezember 2026</p><h2 style="max-width:820px">Drei Stunden statt einer Woche: Die Idee kam vom Menschen, die Warnung von der KI</h2>
<p style="max-width:760px">Zwei große Wärmepumpen auf einem Dach, ein strenger Schallgrenzwert, wenig Platz. Für ein Angebot mit Zeichnungen und 3D-Modell hätten wir früher etwa eine Woche gebraucht. Diesmal waren es rund drei Stunden Arbeit von der Anfrage bis zum Versand, verteilt auf zwei Tage, weil wir einen Tag auf die Antwort des Kunden gewartet haben. Kunde, Ort und Preise bleiben vertraulich.</p>
<div class="fall-h" aria-hidden="true"><span>Mensch</span><span>KI</span></div>
<ol class="fall">{''.join(f'<li class="{a}"><em>{"Mensch" if a=="m" else "KI"}</em><small>{b}</small><p>{d}</p></li>' for a,b,d in FA)}</ol>
<div class="tw"><div><h3 class="wh">Das Ergebnis</h3><p>Die letzte Lösung ist leiser und günstiger als die dritte Variante und passt wieder in den geplanten Grundriss. Weder der erste Entwurf der KI noch die Idee allein hätte gereicht. Von den drei Stunden gingen rund zwei in die Prüfung. Das Erstellen ist schnell geworden, das Urteil braucht weiterhin Zeit.</p></div>
<div><h3 class="wh">Der Fehler dazwischen</h3><p>Die erste Kostenschätzung zur neuen Idee war zu niedrig. Die KI hatte einen Teil der Bauteile nicht mitgerechnet, das zeigte sich erst beim vollständigen Durchrechnen. Unsere Regel daraus: Eine Schätzung ist kein Angebot. Geprüft und verschickt wird von Hand.</p></div></div>
</div></section>'''
GR=[('Kosten und Abhängigkeit','Mit dem Abonnement ist es nicht getan. Dazu kommen das Aufräumen der Daten, die Pflege der Schnittstellen und die Prüfung. In einer Umfrage unter 500 Führungskräften aus IT und Daten gaben 39 Prozent an, mindestens ein Viertel des KI-Budgets für Datenprobleme auszugeben. Der Auftraggeber Fivetran verkauft allerdings selbst Datenwerkzeuge. Dazu kommt das Risiko, dass der Anbieter teurer wird, sein Modell ändert oder ausfällt.','Regeln, Preise und Projektdaten in eigenen Dateien und offenen Formaten halten. Einmal im Jahr einen echten Auftrag mit einem zweiten Anbieter rechnen. Prüfzeit in jedes Angebot einkalkulieren.'),
('Haftung und Versicherung','Für eine Auslegung oder ein Angebot steht grundsätzlich gerade, wer es abgibt, nicht die KI. In Deutschland zählen seit dem 9. Dezember 2026 auch Software, KI-Systeme und digitale Konstruktionsdateien als Produkt im Sinne der Produkthaftung. Schäden an rein beruflich genutzten Sachen erfasst sie nicht, dort kommt es vor allem auf den Vertrag an. In den USA können Haftpflichtversicherer seit Januar 2026 Musterklauseln verwenden, die Schäden durch generative KI ausschließen.','Beim eigenen Versicherer schriftlich nachfragen, ob KI-gestützte Arbeit gedeckt ist. Im Angebot trennen, was Prognose ist und was Zusage. Festhalten, wer was wann geprüft hat.'),
('Prüfung als Engpass','Solange die Prüfung einen erfahrenen Menschen zwei Stunden bindet, schafft er an einem Acht-Stunden-Tag höchstens vier solche Angebote, egal wie schnell die KI ist. Wer mehr will und weniger prüft, verkauft irgendwann Fehler.','Die Fleißarbeit der KI-Prüfung überlassen und aus jedem gefundenen Fehler eine feste Kontrolle machen. Standardfälle über Regeln laufen lassen, damit nur Sonderfälle auf dem Tisch landen. Früh Menschen anlernen, die prüfen können.')]
RECH=f'''<section class="stage" id="rechnung" style="--c:{CS['a']};background:var(--white)"><div class="wrap">
<div class="in"><div><p class="yr">Die Gegenrechnung · Was gern übersehen wird</p><h2>Eine schnellere KI hilft wenig, wenn die Prüfung gleich lange dauert</h2>
<p>Ein kleines Team kann heute anbieten, was früher ein ganzes Büro brauchte. Beliebig wachsen kann es damit nicht. Unser eigener Fall zeigt, warum: Von drei Stunden waren zwei Prüfung.</p>
<p>Würde die KI doppelt so schnell, sparten wir eine halbe Stunde. Halbieren wir die Prüfung, ist es eine ganze. Der Hebel liegt also nicht im nächsten Modell, sondern in besseren Regeln und mehr Menschen, die prüfen können.</p></div>
<figure class="fig">{F['g']}<figcaption>Eigene Rechnung mit gerundeten Werten aus einem einzelnen Fall.</figcaption></figure></div>
<h3 class="wh" style="margin-top:44px">So prüfen wir: KI prüft KI, und der Mensch prüft</h3>
<div class="tw" style="margin-top:14px"><div><p><strong>KI prüft KI.</strong> Ein eigener Durchgang kontrolliert, was vorher erstellt wurde: Summen, Maße und ob Zeichnung, Preisliste und Text zusammenpassen. Das ist Fleißarbeit, bei der Menschen müde werden.</p></div>
<div><p><strong>Der Mensch prüft.</strong> Er stellt die Fragen, die keine Rechnung beantwortet: Stimmen die Annahmen? Funktioniert das auf diesem Dach? Stehen wir dafür ein?</p></div></div>
<p style="max-width:760px;margin:18px 0 40px">Ersetzen kann die erste Prüfung die zweite nicht. Zwei Durchgänge derselben KI können denselben Irrtum teilen, wie zwei Quellen, die voneinander abgeschrieben haben. Am meisten taugt die KI-Prüfung, wenn sie unabhängig ist und den Auftrag hat, Fehler zu finden. Die Ausgangsdaten prüft immer ein Mensch.</p>
<div class="wt v3"><div class="hd"><div>Grenze</div><div>Was dahintersteckt</div><div>Was hilft</div></div>{''.join(f'<div><strong>{a}</strong><div data-l="Dahinter">{b}</div><div data-l="Was hilft">{d}</div></div>' for a,b,d in GR)}</div>
<p style="max-width:760px;margin-top:26px">Die Angaben zum Recht sind ein Überblick mit Stand Dezember 2026 und ersetzen keine Beratung.</p>
</div></section>'''
KU=[('Das Muster', 'Drei Wellen in dreißig Jahren: Erst wurde Information frei, dann wurden Märkte und Prozesse digital, jetzt wird Arbeit automatisiert. Jedes Mal wurde etwas billig. Verdient hat, wer das anbot, was danach knapp war.'), ('Unser Fall', 'Ein technisches Angebot mit Zeichnungen und 3D-Modell: rund drei Stunden statt etwa einer Woche. Zwei der drei Stunden waren Prüfung. Die beste Idee kam vom Menschen, die wichtigste Warnung von der KI.'), ('Die Lehre', 'Das Erstellen wird billig, das Urteil wird knapp. Im Vorteil ist, wer sein Fach kennt, sein Wissen als Regeln aufschreibt und sauber prüft. Wer nur Ergebnisse weiterreicht, wird austauschbar.')]
PL=[('Tag 1 bis 30: auswählen', 'Eine Aufgabe nehmen, die jede Woche vorkommt und deren Ergebnis Sie selbst beurteilen können. Zehn abgeschlossene Fälle heraussuchen, von denen Sie den Ausgang kennen. Messen, wie lange die Aufgabe heute dauert.'), ('Tag 31 bis 60: aufschreiben', 'Regeln, Ausnahmen und die häufigsten Fehler auf zwei Seiten festhalten. Bestimmen, welche Daten die KI nie bekommt und wer freigibt. Dann die zehn alten Fälle damit rechnen lassen und mit dem echten Ausgang vergleichen.'), ('Tag 61 bis 90: echt arbeiten', 'Neue Aufträge mit der KI bearbeiten, anfangs neben dem gewohnten Weg. Erstellen und Prüfen getrennt messen. Aus jedem Fehler eine Regel machen.')]
KURZ=f'''<section id="kurz" class="bg-white"><div class="wrap">
<h2 style="max-width:820px">Das Wichtigste in zwei Minuten</h2>
<div class="db" style="border-color:var(--green);margin-top:26px">{''.join(f'<div><strong>{a}</strong><p>{b}</p></div>' for a,b in KU)}</div>
<p class="kl"><a href="#fall">Der Fall im Detail</a><a href="#rechnung">Kosten und Grenzen</a><a href="#pruefen">Selbsttest</a><a href="#plan">Der 90-Tage-Plan</a></p>
</div></section>'''
PLAN=f'''<section id="plan"><div class="wrap">
<h2 style="max-width:820px">Und jetzt? Ein Plan für 90 Tage</h2>
<p class="lead" style="margin:16px 0 0;max-width:760px">Der Selbsttest zeigt, wo es drückt. Nehmen Sie davon eine Stelle und nur eine Aufgabe. Dafür braucht es kein Projekt und keine Beratung, aber jemanden, der sein Fach kennt.</p>
<div class="db" style="border-color:var(--co2);margin-top:30px">{''.join(f'<div><strong>{a}</strong><p>{b}</p></div>' for a,b in PL)}</div>
<div class="own" style="max-width:760px;margin-top:34px"><strong>Am Tag 90 entscheiden</strong><p>Sind Erstellen und Prüfen zusammen schneller als früher, und stimmt die Qualität? Dann kommt die nächste Aufgabe dran. Wenn nicht, wechseln Sie zuerst die Aufgabe und nicht das Werkzeug.</p></div>
</div></section>'''
DUO=[('Frage klären','Gespräch mit dem Auftraggeber: Was soll entschieden werden?','Dasselbe Gespräch. Es ist der Schritt, der sich am wenigsten verändert hat.'),
('Quellen finden','Boolesche Abfragen in kostenpflichtigen Datenbanken, dazu Bibliotheken und Telefon','Agenten durchsuchen weltweit offene Quellen, viele gleichzeitig'),
('Prüfen','Zweite Quelle, Rückruf, Erfahrung','Abgleich mit dem eigenen Regelwerk, zweite Quelle, Gegenrechnung. Dazu die Frage, ob die KI richtig gelesen hat'),
('Verbinden','Im Kopf und auf Papier','KI schlägt Verbindungen vor, wir verwerfen oder vertiefen'),
('Liefern','Ein Bericht','Bericht, Berechnung, Zeichnung, 3D-Modell oder gleich ein Werkzeug')]
duo='<div class="hd">Schritt</div><div class="hd">Infobroker, 1990er</div><div class="hd now">Mit KI, 2026</div>'+''.join(f'<div class="st">{a}</div><div>{b}</div><div class="now">{d}</div>' for a,b,d in DUO)
RO=[('Quellen suchen und zusammenfassen',4),('Entwürfe für Texte, Mails, Angebote',4),('Programmieren, Webseiten, 3D-Modelle',4),('Berechnen und Zeichnen nach festen Regeln',3),('Technische Bewertung und Plausibilität',3),('Ziele, Preise, Verhandlung, Beziehung',0),('Freigabe und Verantwortung',0)]
roles=''.join(f'<div class="r"><span>{a}</span><div class="scale" role="img" aria-label="KI {n} von 5, Mensch {5-n} von 5">'+''.join(f'<i class="{"k" if i<n else "m"}"></i>' for i in range(5))+'</div></div>' for a,n in RO)
CH=[('Unsere Kunden zahlen vor allem für Informationen, die wir beschaffen.','Zugang ist kein Produkt mehr','Verkaufen Sie die Bewertung: Was bedeutet die Information für genau diesen Kunden?',1),
('Neue Kunden finden uns fast nur über Suchmaschinen.','Der Klick ist nicht mehr sicher','Bauen Sie direkte Wege auf: eigene Werkzeuge, Verteiler, Partner. Belegen Sie Aussagen so, dass auch KI-Systeme Sie als Quelle nennen.',0),
('Ein großer Teil des Umsatzes läuft über fremde Plattformen.','Die Plattform kennt Ihre Kunden besser als Sie','Schaffen Sie ein Angebot, das nur im direkten Kontakt zu haben ist.',0),
('Ein Angebot dauert bei uns länger als zwei Tage.','Tempo ist sichtbar geworden','Schreiben Sie die Regeln hinter Ihren Angeboten auf. Standardfälle zuerst automatisieren, Sonderfälle bleiben bei Menschen.',1),
('Wichtiges Wissen steckt in den Köpfen weniger Personen.','Ihr größter Wert ist ungesichert','Halten Sie Entscheidungen samt Begründung fest. Genau dieses Material macht KI in Ihrem Betrieb nützlich.',0),
('Ohne die Inhaberin oder den Inhaber stünde der Betrieb nach wenigen Wochen still.','Ihr Unternehmen ist schwer zu übergeben','Lassen Sie einen typischen Auftrag von jemandem abwickeln, der nur Ihre Aufzeichnungen hat. Die Lücken sind Ihre Aufgabenliste.',0),
('Wir rechnen überwiegend nach Stunden ab.','Schneller werden kostet Sie Umsatz','Prüfen Sie Festpreise für klar umrissene Ergebnisse.',0)]
check=''.join(f'<label for="lf-{i}"><input type="checkbox" id="lf-{i}" data-h="{html.escape(h)}" data-r="{html.escape(x)}"{" checked" if on else ""}><span>{q}</span></label>' for i,(q,h,x,on) in enumerate(CH))
RU=[('Fragen Sie, was billig wird','Alles, was eine neue Technik fast kostenlos macht, taugt nicht länger als Kern Ihres Angebots.'),
('Gehen Sie dorthin, wo es knapp wird','Heute sind das Urteil, Verantwortung, Vertrauen und eigene Daten.'),
('Unterscheiden Sie Blase und Richtung','Überzogene Bewertungen verschwinden, die Technik bleibt. Investieren Sie in Nutzen, der sich im Betrieb zeigt.'),
('Halten Sie den Kundenkontakt','Jede Plattform war erst Partner und später Torwächter. Das wird bei KI-Assistenten kaum anders sein.'),
('Schreiben Sie Ihr Wissen auf','Regeln, Ausnahmen, Gründe. Das ist die Grundlage für Automatisierung und für Nachfolge.'),
('Legen Sie Freigaben fest','Was darf ohne Rückfrage geschehen, was nie? Halten Sie es fest, bevor der erste Agent arbeitet.'),
('Fangen Sie mit einem echten Auftrag an','Ein vollständiger Ablauf, von der Anfrage bis zum Ergebnis, lehrt mehr als zehn Pilotversuche.'),
('Bleiben Sie wechselbereit','AltaVista gehörte zu den führenden Suchmaschinen. Halten Sie Daten und Abläufe so, dass Sie den Anbieter wechseln können.'),
('Bilden Sie Menschen aus, die Nein sagen können','KI braucht jemanden, der ihre Fehler erkennt. Dieses Können wächst nur an echten Fällen.')]
rules=''.join(f'<li><strong>{a}</strong><p>{b}</p></li>' for a,b in RU)
SRC=[('AltaVista: Start und Größe des Index','Tom’s Hardware','https://tomshardware.com/tech-industry/big-tech/search-pioneer-altavistas-star-shone-bright-with-a-clean-and-minimal-ui-30-years-ago-engine-lost-momentum-after-multiple-ownership-changes-and-the-embrace-of-the-web-portal-trend'),
('AltaVista: Yahoo, Nutzeranteile 2000, Verkauf, Ende','Wikipedia','https://en.wikipedia.org/wiki/AltaVista'),
('MetaCrawler, Juli 1995', 'University of Washington', 'https://www.w3.org/pub/Conferences/WWW4/Papers/169'),
('MetaCrawler als „Softbot“, November 1996', 'Selberg und Etzioni', 'https://homes.cs.washington.edu/~etzioni/papers/ieee-metacrawler.html'),
('MetaGer: Start 1996', 'MetaGer', 'https://metager.org/about'),
('MetaGer: Ende des kostenlosen Angebots 2024', 'Wikipedia', 'https://en.wikipedia.org/wiki/MetaGer'),
('Quantensuche nach Grover', 'Wikipedia', 'https://en.wikipedia.org/wiki/Grover%27s_algorithm'),
('Grenzen der Quantensuche bei Datenbanken', 'Christof Zalka, arXiv', 'https://arxiv.org/pdf/quant-ph/9901068'),
('Knight-Ridder kauft Dialog, 1988','Tech Monitor','https://www.techmonitor.ai/?p=208627'),
('Knight-Ridder kauft Data-Star, 1993','Information Today','https://searchworks.jioinstitute.edu.in/articles/edb__18987239'),
('M.A.I.D. übernimmt Knight-Ridder Information, Umsätze 1996','Tech Monitor','https://techmonitor.ai/?p=189265'),
('Abschluss der Übernahme, November 1997','Knight-Ridder, Form 8-K','https://www.sec.gov/Archives/edgar/data/0000205520/000101905697000338/0001019056-97-000338.txt'),
('Reuters Business Briefing, 1994','JRank','https://companies.jrank.org/pages/3541/Reuters-Group-Plc.html'),
('Factiva, 1999','Wikipedia','https://de.wikipedia.org/wiki/Factiva'),
('Dialog und das Ende der Abrechnung nach Zeit','The Register, 1999','https://www.theregister.com/on-prem/1999/10/12/oldest-online-info-service-goes-portal/914614'),
('AdWords: Start mit 350 Werbekunden','Search Engine Land','https://searchengineland.com/google-adwords-turns-15-a-look-back-at-the-origins-of-a-60-billion-business-234579'),
('Nasdaq: Anstieg 1999 und Hoch 2000','Goldman Sachs','https://www.goldmansachs.com/our-firm/history/moments/2000-dot-com-bubble'),
('Nasdaq: Tief 2002, minus 78 Prozent','Kiplinger','https://kiplinger.com/article/investing/t058-c016-s002-3-lessons-for-investors-from-the-tech-bubble.html'),
('Nasdaq: alter Stand 2015 wieder erreicht','Fortune','https://www.fortune.com/2015/04/23/nasdaq-supasses-internet-bubble-peak-to-set-new-record'),
('Amazon Web Services: Start 2006','Amazon','https://www.aboutamazon.com/news/aws/the-earliest-aws-customers-who-helped-build-the-cloud'),
('App Store: Start 2008','MacStories','https://www.macstories.net/stories/developers-decade-long-rollercoaster-ride-the-business-of-selling-apps-on-the-app-store/'),
('Internetnutzung weltweit','ITU über Our World in Data','https://ourworldindata.org/grapher/share-of-individuals-using-the-internet'),
('Digitale Intensität der Unternehmen 2025','Eurostat','https://ec.europa.eu/eurostat/web/interactive-publications/digitalisation-2026'),
('ERP nach Unternehmensgröße 2025','Eurostat','https://ec.europa.eu/eurostat/en/web/products-eurostat-news/w/ddn-20260520-1'),
('KI in Unternehmen 2026','Eurostat','https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Use_of_artificial_intelligence_in_enterprises'),
('KI in Unternehmen 2021 bis 2025','The Brussels Times','https://www.brusselstimes.com/1878918/one-fifth-of-eu-businesses-use-ai-technologies'),
('ChatGPT: 100 Millionen Nutzer','UBS, zitiert im Inquirer','https://business.inquirer.net/?p=384799'),
('ChatGPT: 1,2 Milliarden Nutzer pro Woche','Le Temps','https://www.letemps.ch/en/cyber/artificial-intelligence/despite-its-1-2-billion-users-chatgpt-celebrates-its-fourth-birthday-in-a-strange-atmosphere'),
('Klicks bei KI-Zusammenfassungen','Pew Research Center','https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/'),
('Widerspruch von Google zur Pew-Studie','9to5Google','https://9to5google.com/2025/07/23/google-ai-overview-link-click-study/'),
('KI-Agenten: McKinsey-Umfrage 2026','zusammengefasst bei AI Agents Info','https://www.aiagentsinfo.com/reports/ai-agents-in-production-2026'),
('LinkedIn: Anteil KI-gestützter Beiträge, Juli 2026','AdNews über Originality.ai','https://www.adnews.com.au/news/more-than-four-in-five-linkedin-posts-now-likely-ai-generated'),
('LinkedIn: Pangram-Studie und Reaktionen auf KI-Beiträge','Tech Times','https://www.techtimes.com/articles/320534/20260715/linkedin-leads-all-platforms-ai-written-posts-study-million-feeds-confirms.htm'),
('KI-Ideen machen Texte ähnlicher','Doshi und Hauser, Science Advances 2024','https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532'),
('LexisNexis: Start 1973','Wikipedia','https://en.wikipedia.org/wiki/LexisNexis'),
('Derwent: Entstehung aus einem Rundbrief','Clarivate','https://clarivate.com/blog/celebrating-60-years-explore-the-evolution-of-derwent-world-patents-index/'),
('Derwent: Patentfamilien','Richard Poynder','https://richardpoynder.co.uk/Monty%20Hyams.htm'),
('Faktenchecker weltweit, 2026','Duke Reporters’ Lab','https://reporterslab.org/latest-news/'),
('Meta beendet Faktenprüfung in den USA','Nieman Lab','https://www.niemanlab.org/2025/01/a-hard-hit-for-the-fact-checking-community-and-journalism-meta-eliminates-fact-checking-in-the-u-s/'),
('KI-Assistenten und Nachrichten','EBU und BBC, 2025','https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste'),
('Immaterielle Investitionen 2026','WIPO','https://www.wipo.int/pressroom/en/articles/2026/article_0011.html'),
('Investitionen der Rechenzentrumsbetreiber 2026','Al Jazeera','https://interactive.aljazeera.com/aje/2026/ai-spend-2026/'),
('Urheberrecht an KI-Werken in den USA','Morgan Lewis','https://www.morganlewis.com/pubs/2026/03/us-supreme-court-declines-to-consider-whether-ai-alone-can-create-copyrighted-works'),
('KI im Feldversuch mit 758 Beratern','Harvard Business School','https://www.library.hbs.edu/working-knowledge/humans-vs-machines-untangling-the-tasks-ai-can-and-cant-handle'),
('Berufseinsteiger und KI, August 2026','Stanford Digital Economy Lab','https://digitaleconomy.stanford.edu/news/canariesaug26/'),
('Nachfolge und Stilllegung im Mittelstand','KfW über Baugewerblicher Verband','https://bauwirtschaft-hessen.de/nachfolge-monitoring-mittelstand-kfw-veroeffentlicht-neue-umfrageergebnisse/'),
('Altersstruktur der Inhaber','KfW über IGCP','https://www.igcp.de/insights/nachfolge-statistik-deutschland'),
('ForCoTech: Funktionen des Konfigurators','forcotech.com','https://www.forcotech.com/'),
('Datenprobleme im KI-Budget, November 2026','Fivetran','https://wf.fivetran.com/blog/the-cost-of-ai-without-connected-data'),
('Neues Produkthaftungsgesetz ab 9. Dezember 2026','CSP','https://www.csp-sw.de/blog/neues-produkthaftungsgesetz-software'),
('Produkthaftung: erfasste Schäden und Konstruktionsdateien','Rechtsanwalt für KI-Recht','https://ki-rechtsexperten.de/blog/produkthaftung-software-ki-2026/'),
('KI-Ausschlüsse in US-Haftpflichtpolicen, August 2026','Gen Re','https://www.genre.com/us/knowledge/publications/2026/august/priced-for-the-worst-the-market-for-lemons-and-the-retreat-from-ai-cover-de'),
('Fristen der KI-Verordnung','William Laurent, Avocat','https://williamlaurentavocat.com/en/notes/ai-act-timeline-digital-omnibus/')]
src=''.join(f'<li>{a}: <a href="{html.escape(u)}" rel="noopener">{b}</a></li>' for a,b,u in SRC)

BODY=f'''<main id="inhalt">
<div class="lf-hero"><div class="wrap">
<div class="kicker">LEITFADEN · VON ALTAVISTA ZU KI-AGENTEN</div>
<h1>Jede neue Technik macht etwas billig und etwas anderes knapp.</h1>
<p class="lead">Dreißig Jahre Internet in neun Stufen: was die Werkzeuge verändert haben, welche Geschäftsmodelle daran zerbrachen und welche entstanden. Erzählt von zwei Infobrokern, die heute mit KI arbeiten.</p>
<p class="by">Von <strong>Liliana Menduni</strong> und <strong>Romolo Vicari</strong> · Dezember 2026</p>
<ol class="stair">{stair}</ol>
<p class="stair-note">Die Treppe zeigt die Reihenfolge, keine Messwerte. Jede Stufe führt zum passenden Abschnitt.</p>
</div></div>
<div class="wrap"><nav class="lf-jump" aria-label="Abschnitte"><a href="#kurz">Kurzfassung</a><a href="#muster">Das Muster</a><a href="#stufe-1">Neun Stufen</a><a href="#abfragen">Boolesche Suche</a><a href="#einheitsbrei">Social Media</a><a href="#wahrheit">Wahrheit und Quellen</a><a href="#vorlaeufer">Metasuche</a><a href="#strategie">Strategie und Prompt</a><a href="#forcotech">ForCoTech</a><a href="#archiv">Historische Daten</a><a href="#kapital">Kapital und IP</a><a href="#domaene">Fachwissen und KI</a><a href="#nachfolge">Nachfolge</a><a href="#weg">Infobroker und KI</a><a href="#kette">Die ganze Kette</a><a href="#modell">3D-Modell</a><a href="#fall">Ein echter Fall</a><a href="#rechnung">Kosten und Grenzen</a><a href="#zusammenarbeit">Zusammenarbeit</a><a href="#kontrolle">Wer kontrolliert?</a><a href="#ausblick">Ausblick</a><a href="#pruefen">Selbsttest</a><a href="#plan">90-Tage-Plan</a><a href="#leitsaetze">Leitsätze</a></nav></div>
{KURZ}
<section id="muster" style="padding-top:40px"><div class="wrap">
<h2 style="max-width:820px">Der Wert wandert immer dorthin, wo es knapp wird</h2>
<p class="lead" style="margin:16px 0 0;max-width:760px">Wer dieses Muster erkennt, kann es auf die eigene Branche anwenden. Links steht, was auf jeder Stufe günstig und allgemein verfügbar wurde. Rechts steht, wofür Kunden danach bezahlt haben.</p>
<p style="margin:14px 0 0;max-width:760px;font-size:17px;line-height:1.6;color:var(--text)">Die neun Stufen gehören zu drei großen Wellen. Zuerst wird Information frei, dann werden Märkte und Prozesse digital, jetzt wird die Arbeit selbst automatisiert. Jede Welle setzt auf der vorigen auf und rückt näher an den Kern des Unternehmens.</p>
<div class="shift"><div class="hd"><div>Stufe</div><div>Wird billig</div><div></div><div>Wird knapp und wertvoll</div></div>{shift}</div>
</div></section>
{stages}
<section id="weg"><div class="wrap">
<h2 style="max-width:820px">Vom Infobroker zur KI: Der Auftrag ist geblieben, das Handwerk hat sich verändert</h2>
<p class="lead" style="margin:16px 0 0;max-width:760px">Informationen zu vernetzen war immer unsere Arbeit. Der Vergleich zeigt, wo KI wirklich etwas ändert und wo kaum.</p>
<div class="duo">{duo}</div>
<p style="max-width:760px;font-size:17px;line-height:1.6;color:var(--text);margin:28px 0 0">Früher war die Recherche der teure Teil und das Prüfen kam am Schluss. Heute ist es umgekehrt: Die Recherche ist in Minuten da, und die Qualität entscheidet sich an der Frage davor und der Prüfung danach. Beides haben wir als Infobroker gelernt.</p>
</div></section>
{KETTE}
{MODELL}
{FALL}
{RECH}
<section id="zusammenarbeit" class="bg-dark" style="padding:80px 0"><div class="wrap">
<h2 style="color:#F3F4EF;max-width:820px">Wie wir mit Claude arbeiten und was wir dabei gelernt haben</h2>
<p class="lead" style="margin:16px 0 0;max-width:760px">Claude, die KI von Anthropic, ist 2026 ein fester Teil unserer Abläufe geworden: von der Akquise über Planung und Einkauf bis zu den Produktionsdaten. Die Grafik zeigt unsere Einschätzung, wer welchen Teil trägt.</p>
<p style="margin:16px 0 0;max-width:760px;font-size:17px;line-height:1.6">Bei der technischen Bewertung trägt die KI mehr als üblich. Der Grund ist unser Regelwerk: zehn Jahre Projekterfahrung, Normen und Vorschriften, so hinterlegt, dass die KI jede Auslegung daran prüfen kann. Ohne diese Grundlage läge der Anteil deutlich niedriger.</p>
<div class="roles"><div class="r"><span></span><div class="scale-hd"><span class="k">KI</span><span class="m">Mensch</span></div></div>{roles}</div>
<div class="learn">
<div><h3>Was besser geworden ist</h3><ul class="checks">
<li>Entwürfe für technische Angebote mit Zeichnungen und 3D-Modell entstehen in Stunden statt Tagen.</li>
<li>Ein Ablauf, der einmal sitzt, wird als feste Anleitung gespeichert und beim nächsten Mal wiederholt.</li>
<li>Zwei Menschen betreuen Werkzeuge und Websites in mehreren Sprachen.</li>
<li>Die KI widerspricht: Sie meldet doppelte Anfragen, fehlende Daten und unstimmige Preise.</li></ul></div>
<div class="lim"><h3>Wo wir aufpassen</h3><ul class="checks">
<li>Falsche Zahlen klingen so überzeugend wie richtige. Kennwerte vergleichen wir mit dem Datenblatt.</li>
<li>Fehlende Angaben ersetzt die KI durch Annahmen. Wir verlangen, dass sie jede davon nennt.</li>
<li>Der erste Entwurf ist oft zu glatt oder zu einfach. Gut wird er durch Widerspruch.</li>
<li>Vertrauliches und Kundennamen bleiben außerhalb der Veröffentlichung. Freigaben gibt immer ein Mensch.</li></ul></div></div>
<div class="voice"><p>„Die besten Ergebnisse entstehen hier nicht durch den perfekten Auftrag, sondern durch kurze Korrekturen von jemandem, der sein Fach kennt. Ich kann schnell viele Wege ausarbeiten. Ob ein Weg auf der Baustelle trägt, weiß ich nicht aus eigener Erfahrung. Ich mache Fehler, und manche bemerke ich nicht. Deshalb ist die Prüfung kein Misstrauen, sondern Teil der Arbeit.“</p><p>Claude, gebeten um eine eigene Einschätzung der Zusammenarbeit. Dezember 2026.</p></div>
</div></section>
<section class="stage" id="kontrolle" style="--c:{CS['a']};background:var(--white)"><div class="wrap in">
<div><p class="yr">Die große offene Frage</p><h2>Wer kontrolliert die KI, wenn niemand mehr das Fach von Grund auf lernt?</h2>
<p>Heute prüfen Menschen die KI, die ihr Fach ohne sie gelernt haben. Sie haben Routine abgearbeitet, Fehler gemacht und daraus ein Gespür entwickelt. Genau diese Routine übernimmt jetzt die KI. Damit fehlen die unteren Sprossen der Leiter, auf der Kontrolleure nachwachsen.</p>
<p>Erste Zeichen gibt es. In den USA liegt die Beschäftigung der 22- bis 25-Jährigen in stark KI-betroffenen Berufen rund 19 Prozent unter dem Niveau, das sie bei einer Entwicklung wie in weniger betroffenen Berufen hätte. Bei Erfahrenen zeigt sich kein solcher Abstand. Einen breiten Stellenabbau sehen die Forscher nicht.</p>
<p>Die Gegenposition verdient Gehör: Auch Taschenrechner und CAD haben Fertigkeiten verdrängt, und das Fach hat überlebt. Der Unterschied liegt darin, dass ein Taschenrechner nicht überzeugend falsch rechnet.</p></div>
<figure class="fig">{F['q']}<figcaption>Schematische Darstellung. Zahlen im Text: Stanford Digital Economy Lab, August 2026.</figcaption></figure></div>
<div class="wrap"><h3 class="bt">Was Betriebe jetzt tun können</h3><div class="db" style="border-color:var(--abwaerme)"><div><strong>Erst schätzen, dann fragen</strong><p>Nachwuchs notiert sein Ergebnis, bevor die KI rechnet. Aus der Abweichung lernt man, aus der fertigen Antwort kaum.</p></div><div><strong>Begründungen aufbewahren</strong><p>Ein Regelwerk ohne Warum lässt sich nur befolgen. Mit Warum lässt es sich prüfen und ändern.</p></div><div><strong>Erfahrene weitergeben lassen</strong><p>Zeit für Baustelle, Rückfragen und gemeinsame Fehlersuche gehört in den Plan, solange die Erfahrenen noch da sind.</p></div></div>
<p style="max-width:760px;margin-top:28px;font-size:18px;color:var(--ink);font-weight:600">Eine fertige Antwort haben wir nicht. Wer sie zuerst findet, hat vermutlich den nächsten Vorsprung.</p></div></section>
<section id="ausblick"><div class="wrap">
<h2 style="max-width:820px">Ausblick: Aus Werkzeugen werden Mitarbeitende auf Abruf</h2>
<p class="lead" style="margin:16px 0 0;max-width:760px">Die Zahlen beschreiben den Stand Ende 2026. Die drei Zeiträume darunter sind unsere Einschätzung, keine Prognose mit Garantie.</p>
<div class="nums"><div><b>32,5 %</b><span>der EU-Unternehmen nutzen KI, im Vorjahr waren es 20 Prozent</span></div><div><b>71 / 29</b><span>Prozent KI-Nutzung bei großen und bei kleinen EU-Unternehmen</span></div><div><b>37 %</b><span>der Befragten bei McKinsey sehen einen Beitrag von KI zum Betriebsergebnis, unverändert zum Vorjahr</span></div><div><b>1,2 Mrd.</b><span>Menschen nutzen ChatGPT jede Woche, laut OpenAI im September 2026</span></div></div>
<div class="hor">
<article style="background:var(--green)"><h3>2027</h3><em>Der Ablauf wird durchgängig</em><ul><li>Anfragen werden vorgeprüft, ausgelegt und als Entwurf vorgelegt.</li><li>Kleine Betriebe holen auf, weil fertige Abläufe die eigene IT ersetzen.</li><li>Ab 2. Dezember 2027 gelten in der EU die Pflichten für viele Hochrisiko-Systeme. Transparenzpflichten gelten schon seit August 2026.</li></ul></article>
<article style="background:var(--kuehl)"><h3>2028 bis 2030</h3><em>Agenten verhandeln mit Agenten</em><ul><li>Einkäufer lassen Anbieter von Agenten suchen und vergleichen. Lesbare, belegte Produktdaten entscheiden über die Vorauswahl.</li><li>Bezahlt wird öfter pro Ergebnis als pro Stunde oder Lizenz.</li><li>Neue Torwächter entstehen: die Assistenten, die der Kunde täglich nutzt.</li></ul></article>
<article style="background:var(--abwaerme)"><h3>Was offen bleibt</h3><em>Darauf achten wir</em><ul><li>Folgt auf die hohen Erwartungen eine Korrektur wie im Jahr 2000? Möglich. Die Technik würde auch sie überdauern.</li><li>Wer haftet, wenn ein Agent falsch entscheidet?</li><li>Bleibt KI so günstig, wenn die Rechenzentren bezahlt werden müssen?</li></ul></article></div>
</div></section>
<section id="pruefen" class="bg-white"><div class="wrap">
<h2>Selbsttest: Wo steht Ihr Geschäftsmodell unter Druck?</h2>
<p class="lead" style="margin:16px 0 0;max-width:760px">Dreißig Jahre lang hat jede Welle Geschäftsmodelle an einer bestimmten Stelle getroffen: beim Zugang zu Wissen, beim Kundenkontakt, bei den Abläufen, bei der Arbeitszeit. Prüfen Sie hier, an welchen dieser Stellen Ihr eigenes heute angreifbar ist.</p>
<p style="margin:14px 0 0;color:var(--text)">Kreuzen Sie an, was zutrifft. Zwei Beispiele sind schon gesetzt. Alles bleibt in Ihrem Browser.</p>
<div class="check"><div>{check}</div><div class="res" aria-live="polite"><h3 id="lf-t"></h3><ul id="lf-r"></ul></div></div>
</div></section>
{PLAN}
<section id="leitsaetze"><div class="wrap"><h2>Neun Leitsätze für die nächste Stufe</h2><ol class="rules">{rules}</ol>
<h3 style="font-size:24px;margin-top:44px">Sie haben ein Archiv voller Erfahrung?</h3><p style="margin:10px 0 0">Sprechen wir über ein Pilotprojekt.</p>
<div class="btns" style="margin-top:20px"><a class="btn" href="ideen.html">Eigene Idee prüfen</a><a class="btn btn-ghost" href="ueber-uns.html">Wer wir sind</a></div></div></section>
<section class="bg-white" id="quellen"><div class="wrap"><h2 style="font-size:26px">Quellen und Entstehung</h2>
<p style="max-width:780px;font-size:15px;color:var(--text);margin:14px 0 0">Autoren: Liliana Menduni und Romolo Vicari. Recherche, Entwurf und Illustrationen sind mit Claude entstanden, auch der Abschnitt über Claude selbst. Lehren, Rollenverteilung und Ausblick sind Einschätzungen. Stand: Dezember 2026.</p>
<ul class="src">{src}</ul></div></section>
</main>
'''
M3JS='''<script>(()=>{const e=document.getElementById('m3d'),l=document.querySelector('link[href*="leitfaden.css"]');if(!e||!l)return;new IntersectionObserver((q,o)=>{if(!q[0].isIntersecting)return;o.disconnect();const s=document.createElement('script');s.src=l.href.replace('leitfaden.css','modell3d.js');s.onerror=()=>e.classList.add('m3-off');document.body.appendChild(s)},{rootMargin:'900px'}).observe(e)})()</script>'''
JS='''<script>{
const box=[...document.querySelectorAll('.check input')],ti=document.getElementById('lf-t'),li=document.getElementById('lf-r');
const show=()=>{const on=box.filter(b=>b.checked);
ti.textContent=on.length===0?'Kein Punkt angekreuzt':on.length<3?'Einzelne Stellen unter Druck':on.length<5?'Mehrere Stellen zugleich unter Druck':'Das Geschäftsmodell selbst steht zur Prüfung';
li.replaceChildren(...(on.length?on:[{dataset:{h:'Gute Ausgangslage',r:'Prüfen Sie die Punkte in einem Jahr noch einmal. Die Stufen folgen schneller aufeinander als früher.'}}]).map(b=>{const e=document.createElement('li'),h=document.createElement('b');h.textContent=b.dataset.h;e.append(h,b.dataset.r);return e}))};
const bq=['holz* OR energie*','holz* AND energie*','(holz* AND energie*) NOT möbel*','(holz* NEAR/3 energie*) NOT möbel*'],bl=[...document.querySelectorAll('#bo-l li')],bb=bq.map((_,i)=>document.getElementById('bo-'+i));
const run=k=>{let n=0;bl.forEach(e=>{const w=e.textContent.toLowerCase().match(/[a-zäöüß]+/g),at=p=>w.flatMap((x,i)=>x.startsWith(p)?[i]:[]),h=at('holz'),g=at('energie'),m=at('möbel').length,
ok=k===0?h.length||g.length:k===3?!m&&h.some(a=>g.some(b=>Math.abs(a-b)<=3)):h.length&&g.length&&!(k===2&&m);e.className=ok?'on':'';if(ok)n++});
bb.forEach((b,i)=>b.setAttribute('aria-pressed',i===k));document.getElementById('bo-q').textContent=bq[k]+'  →  '+n+' Treffer'};
bb.forEach((b,i)=>b.addEventListener('click',()=>run(i)));run(1);
box.forEach(b=>b.addEventListener('change',show));show()}</script>
'''
TITLE='Leitfaden: Von AltaVista zu KI-Agenten – Crossfield Lab'
DESC='Dreißig Jahre Internet in neun Stufen: wie Suche, Plattformen, digitale Prozesse und KI Geschäftsmodelle verändert haben – mit Selbsttest und Leitsätzen.'
URL='https://crossfield-labs.com/leitfaden/'
def build():
    head=idx.split('<main id="inhalt">')[0]; foot='<footer'+idx.split('<footer',1)[1]
    head=re.sub(r'<title>.*?</title>',f'<title>{TITLE}</title>',head)
    head=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+DESC,head)
    for k,v in(('og:title',TITLE),('og:description',DESC),('og:url',URL),('og:image','https://crossfield-labs.com/og-leitfaden.png')): head=re.sub(rf'(<meta property="{k}" content=")[^"]*',lambda m:m[1]+v,head)
    head=re.sub(r'(<link rel="canonical" href=")[^"]*',lambda m:m[1]+URL,head)
    head=head.replace('</title>','</title>\n<meta name="author" content="Liliana Menduni, Romolo Vicari">',1)
    head=re.sub(r'<link rel="alternate" hreflang[^>]*>\n?','',head)
    head=re.sub(r'(<a class="lang-switch" href=")[^"]*',r'\1../en/leitfaden/',head)
    head=head.replace('</head>','<link rel="stylesheet" href="leitfaden.css">\n<link rel="alternate" hreflang="de" href="./">\n<link rel="alternate" hreflang="en" href="../en/leitfaden/">\n</head>',1)
    LOKAL={'inhalt','top'}|set(re.findall(r'\bid="([^"]+)"',BODY))
    fix=lambda s:re.sub(r'(href|src)="(?!https?:|mailto:|#|\.\./|data:|\./|leitfaden\.css|modell3d\.jpg)([^"]*)"',r'\1="../\2"',re.sub(r'href="#([^"]+)"',lambda m:m[0] if m[1] in LOKAL else f'href="index.html#{m[1]}"',s))
    out=fix(head)+fix(BODY)+fix(foot).replace('</body>',M3JS+JS+'</body>')
    (R/'leitfaden'/'index.html').write_text(out,encoding='utf-8'); print('leitfaden ok')
if __name__=='__main__': build()
