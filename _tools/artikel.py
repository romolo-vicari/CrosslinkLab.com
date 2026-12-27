"""Artikel (artikel-geraeusche.html, artikel-vernetzte-technik.html) und Artikel-Karten auf der Startseite.

Jeder Text steht hier als Paar (Deutsch, Englisch). build() schreibt die deutschen Seiten und trägt die englischen
Texte in _tools/i18n/en.json ein; translate.py erzeugt daraus en/. Kopf und Fuß stammen aus index.html.
Die Grafiken sind Prinzipskizzen, die Pegel im Spektrum frei gewählte Beispielwerte.
"""
import html, json, math, pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
INK, QUIET, EDGE, GREY = "#0E1A17", "#5A635E", "#87918B", "#B4BAB2"
ACC, BAD, CARD = "#1F6B57", "#C2410C", "#FFFFFF"
EN = {}


def T(de, en):
    """Textpaar merken, deutschen Text zurückgeben."""
    EN[re.sub(r"\s+", " ", de).strip()] = en
    return de


TX_DE = {"pf": "Erst ändert sich der Klang, dann kommen Hitze und Stillstand", "zust": "Zustand", "zeit": "Zeit",
  "plan": "Zeit, um die Reparatur zu planen", "not": "Notfall", "us": "Ultraschall", "us2": "feine Reibung, unhörbar",
  "sw": "Schwingung", "sw2": "Muster im Körperschall", "ge": "Hörbares Geräusch", "ge2": "Mahlen, Pfeifen, Klappern",
  "wa": "Wärme", "wa2": "Lager wird heiß", "aus": "Ausfall",
  "sp": "Unwucht zeigt sich tief, ein Lagerschaden hoch im Spektrum", "ok": "gesunde Anlage", "def": "mit Unwucht und Lagerschaden",
  "ax": "Frequenz (logarithmisch), Balkenhöhe: Pegel", "un": "Unwucht", "un2": "Drehfrequenz 15 Hz", "fl": "Flügelton",
  "fl2": "105 Hz, bleibt fast gleich", "la": "Lagerschaden", "la2": "breites Rauschen",
  "ha": "Die Haube hält Umgebungslärm vom Mikrofon fern", "abl": "Abluft", "zul": "Zuluft", "um": "Umgebungslärm", "hau": "Schallhaube", "ven": "Ventilator", "ver": "Verdichter",
  "k": ("Mikrofon innen: hört Ventilator, Verdichter und Strömung", "Körperschallsensor: sitzt direkt am Verdichter", "Mikrofon außen: erfasst den Umgebungslärm zum Vergleich")}
TX_EN = {"pf": "First the sound changes, then come heat and standstill", "zust": "Condition", "zeit": "Time",
  "plan": "Time to plan the repair", "not": "Emergency", "us": "Ultrasound", "us2": "fine friction, inaudible",
  "sw": "Vibration", "sw2": "patterns in the structure", "ge": "Audible noise", "ge2": "grinding, whistling, rattling",
  "wa": "Heat", "wa2": "bearing runs hot", "aus": "Failure",
  "sp": "Imbalance shows up low, bearing damage high in the spectrum", "ok": "healthy unit", "def": "with imbalance and bearing damage",
  "ax": "Frequency (logarithmic), bar height: level", "un": "Imbalance", "un2": "rotation at 15 Hz", "fl": "Blade tone",
  "fl2": "105 Hz, almost unchanged", "la": "Bearing damage", "la2": "broadband noise",
  "ha": "The enclosure keeps ambient noise away from the microphone", "abl": "Exhaust air", "zul": "Supply air", "um": "Ambient noise", "hau": "Enclosure", "ven": "Fan", "ver": "Compressor",
  "k": ("Microphone inside: hears fan, compressor and airflow", "Vibration sensor: sits directly on the compressor", "Microphone outside: records ambient noise for comparison")}
SPEK = [(15, 22, 62), (30, 14, 24), (105, 48, 50), (210, 28, 29), (400, 16, 17), (800, 13, 15), (1600, 10, 22), (2500, 9, 40), (3200, 9, 52), (4000, 8, 44), (6300, 6, 20)]


def t(x, y, s, size=13, w=400, fill=None, a="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill or INK}" text-anchor="{a}">{html.escape(s, quote=False)}</text>'


def svg(h, title, inner, uid, w=760, y0=0, font="Arial, Helvetica, sans-serif"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0} {w} {h}" role="img" aria-label="{html.escape(title)}" font-family="{font}">'
            f'<defs><marker id="{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{EDGE}"/></marker></defs>'
            f'<rect y="{y0}" width="{w}" height="{h}" fill="{CARD}"/>{inner}</svg>')


def head(s):
    return t(24, 30, s, 16, 700)


def verlauf(L, **k):
    f = lambda x: 100 + 200 * ((x - 60) / 620) ** 3.5
    d = "M" + "L".join(f"{x} {f(x):.1f}" for x in range(60, 681, 10))
    o = head(L["pf"]) + f'<path d="M44 320V64M44 320H724" fill="none" stroke="{EDGE}" stroke-width="1.25"/><path d="M44 70V60" stroke="{EDGE}" marker-end="url(#pfa)"/><path d="M715 320H726" stroke="{EDGE}" marker-end="url(#pfa)"/>'
    o += t(54, 70, L["zust"], 12, fill=QUIET) + t(724, 338, L["zeit"], 12, fill=QUIET, a="end")
    o += f'<rect x="200" y="344" width="390" height="30" fill="{ACC}" fill-opacity=".12" stroke="{ACC}"/><rect x="594" y="344" width="86" height="30" fill="{BAD}"/>'
    o += f'<path d="M200 {f(200):.1f}V344M590 {f(590):.1f}V344" stroke="{EDGE}" stroke-dasharray="4 4"/>'
    o += t(395, 364, L["plan"], 13, 700, a="middle") + t(637, 364, L["not"], 13, 700, "#fff", "middle")
    o += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    o += "".join(f'<circle cx="{x}" cy="{f(x):.1f}" r="6" fill="{ACC if x < 590 else BAD}"/>' for x in (200, 360, 480, 590, 680))
    for x, y, a, b, an in ((200, 70, "us", "us2", "middle"), (360, 80, "sw", "sw2", "middle"), (492, 120, "ge", "ge2", "start"), (606, 196, "wa", "wa2", "start")):
        o += t(x, y, L[a], 13, 700, a=an) + t(x, y + 16, L[b], 12, fill=QUIET, a=an)
    return svg(396, L["pf"], o + t(664, 308, L["aus"], 13, 700, a="end"), "pfa", **k)


def balken(x0=60, w=660, y0=310, s=3.0, b=9):
    X = lambda hz: x0 + (math.log10(hz) - 1) / 3 * w
    return "".join(f'<rect x="{X(h)-b-1:.1f}" y="{y0-g*s:.1f}" width="{b}" height="{g*s:.1f}" fill="{GREY}"/><rect x="{X(h)+1:.1f}" y="{y0-d*s:.1f}" width="{b}" height="{d*s:.1f}" fill="{ACC}"/>' for h, g, d in SPEK)


def spektrum(L, **k):
    o = head(L["sp"]) + f'<rect x="24" y="46" width="12" height="12" fill="{GREY}"/><rect x="194" y="46" width="12" height="12" fill="{ACC}"/>'
    o += t(42, 57, L["ok"], 12, fill=QUIET) + t(212, 57, L["def"], 12, fill=QUIET) + f'<path d="M60 310H720" stroke="{EDGE}"/>'
    for i, n in enumerate(("10 Hz", "100 Hz", "1 kHz", "10 kHz")):
        o += f'<path d="M{60+i*220} 310v6" stroke="{EDGE}"/>' + t(60 + i * 220, 332, n, 12, fill=QUIET, a="middle")
    o += t(390, 354, L["ax"], 12, fill=QUIET, a="middle") + balken()
    for x, y, a, an in ((70, 92, "un", "start"), (285, 128, "fl", "middle"), (611, 122, "la", "middle")):
        o += t(x, y, L[a], 13, 700, a=an) + t(x, y + 16, L[a + "2"], 12, fill=QUIET, a=an)
    return svg(368, L["sp"], o, "spa", **k)



def dot(x, y, n):
    return f'<circle cx="{x}" cy="{y}" r="11" fill="{ACC}"/>' + t(x, y + 4.5, str(n), 13, 700, "#fff", "middle")


def haube_bild():
    o = f'<path d="M24 370H736" stroke="{EDGE}" stroke-width="2"/><path d="M210 130H610V370H594V146H226V370H210Z" fill="{GREY}" fill-opacity=".5" stroke="{EDGE}"/>'
    o += f'<g stroke="{EDGE}"><rect x="366" y="92" width="88" height="38" fill="{CARD}"/><rect x="166" y="270" width="44" height="80" fill="{CARD}"/><g stroke-width="4">'
    o += "".join(f'<path d="M{x} 96V126"/>' for x in (384, 402, 420, 438)) + "".join(f'<path d="M170 {y}H206"/>' for y in (286, 302, 318, 334))
    o += f'</g><path d="M410 88V62M124 310H162" stroke-width="1.5" fill="none"/><path d="M410 70V61" marker-end="url(#haa)"/><path d="M154 310H163" marker-end="url(#haa)"/></g>'
    o += f'<path d="M60 164q20 28 0 56M84 156q26 36 0 72M108 148q32 44 0 88" fill="none" stroke="{QUIET}" stroke-width="2"/>'
    o += f'<g fill="none" stroke="{INK}" stroke-width="1.5"><rect x="300" y="226" width="220" height="144"/><rect x="350" y="206" width="120" height="20"/><path d="M362 216H458" stroke-width="4"/><circle cx="356" cy="326" r="26"/></g>'
    return o + dot(262, 186, 1) + dot(336, 304, 2) + dot(672, 220, 3)


def haube(L, **k):
    o = head(L["ha"]) + haube_bild() + t(424, 74, L["abl"], 12, fill=QUIET) + t(116, 314, L["zul"], 12, fill=QUIET, a="end") + t(24, 134, L["um"])
    o += t(584, 170, L["hau"], fill=QUIET, a="end") + t(410, 248, L["ven"], a="middle") + t(396, 331, L["ver"])
    for i, s in enumerate(L["k"]):
        o += dot(36, 400 + 30 * i, i + 1) + t(58, 404.5 + 30 * i, s)
    return svg(484, L["ha"], o, "haa", **k)


def grafik(f):
    """Grafik auf Deutsch, Beschriftungen ins Wörterbuch."""
    def paare(a, b):
        if isinstance(a, str): T(html.escape(a, quote=False), html.escape(b, quote=False)); EN.setdefault(a, b)
        elif isinstance(a, dict): [paare(a[k], b[k]) for k in a]
        else: [paare(x, y) for x, y in zip(a, b)]
    paare(TX_DE, TX_EN)
    for n in ("10 Hz", "100 Hz", "1 kHz", "10 kHz"): T(n, n)
    s = f(TX_DE, font="Inter, Arial, sans-serif")
    return re.sub(r' xmlns="[^"]*"', "", s, count=1)


def kasten(x, y, w, h, c=None):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c or "#ECEEE7"}" fill-opacity="{.14 if c else 1}" stroke="{c or EDGE}" stroke-width="{2 if c else 1.25}"/>'


def target():
    ti = T("Ein gestohlenes Passwort reichte bis zur Kasse", "One stolen password was enough to reach the tills")
    o = head(ti) + f'<path d="M174 116H200M352 116H378M530 116H584" stroke="{EDGE}" stroke-width="1.5"/>' + "".join(f'<path d="M{x-4} 116H{x}" stroke="{EDGE}" marker-end="url(#tga)"/>' for x in (201, 379, 585))
    B = [(99, T("Phishing-Mail", "Phishing email"), T("trifft die", "hits the HVAC"), T("Klimatechnikfirma", "contractor")),
         (277, T("Zugangsdaten", "Credentials"), T("der Firma werden", "of the contractor"), T("gestohlen", "are stolen")),
         (455, T("Target-Netz", "Target network"), T("Zutritt am", "entered on"), T("15. November 2013", "15 November 2013")),
         (661, T("Kassensysteme", "Payment tills"), T("rund 40 Millionen", "around 40 million"), T("Karten betroffen", "cards affected"))]
    for x, n, a, b in B:
        o += kasten(x - 75, 78, 150, 76, BAD if x == 661 else None) + t(x, 104, n, 13, 700, a="middle") + t(x, 122, a, 12, fill=QUIET, a="middle") + t(x, 138, b, 12, fill=QUIET, a="middle")
    o += f'<path d="M558 62V176" stroke="{BAD}" stroke-width="2" stroke-dasharray="5 5"/>' + t(558, 196, T("Hier fehlte eine wirksame Trennung", "No effective separation here"), 13, 700, a="middle")
    return re.sub(r' xmlns="[^"]*"', "", svg(214, ti, o, "tga", font="Inter, Arial, sans-serif"), count=1)


def netze():
    ti = T("Zwei Kontrollpunkte schützen die Gebäudetechnik", "Two checkpoints protect the building systems")
    o = head(ti) + f'<g fill="none" stroke="{EDGE}" stroke-width="1.5">' + "".join(f'<path d="{d}" marker-end="url(#nza)"/>' for d in ("M516 130H465", "M296 130H245", "M244 278H295", "M464 278H626V190")) + "</g>"
    o += kasten(24, 60, 220, 128) + kasten(516, 60, 220, 128) + kasten(24, 240, 220, 76) + kasten(296, 92, 168, 76, ACC) + kasten(296, 240, 168, 76, ACC)
    for x, y, z in ((40, 88, [("Büronetz (IT)", "Office network (IT)"), ("Arbeitsplätze und Server", "Workstations and servers"), ("Kassen, Buchhaltung", "Tills, accounting"), ("Auswertung der Messwerte", "Analysis of readings")]),
                    (532, 88, [("Gebäudetechnik (OT)", "Building systems (OT)"), ("Regler und Leittechnik", "Controllers and BMS"), ("Wärmepumpen, Lüftung", "Heat pumps, ventilation"), ("Messtechnik", "Sensors")]),
                    (40, 268, [("Externer Dienstleister", "External contractor"), ("Wartung aus der Ferne", "Remote maintenance")])):
        for i, p in enumerate(z): o += t(x, y + (28 + 20 * (i - 1) if i else 0), T(*p), 13 if not i else 12.5, 700 if not i else 400)
    for y, z in ((118, [("Firewall", "Firewall"), ("lässt nur freigegebene", "lets only approved"), ("Messwerte durch", "readings through")]),
                 (266, [("Wartungszugang", "Service access"), ("zweiter Faktor, befristet,", "second factor, limited,"), ("protokolliert", "logged")])):
        for i, p in enumerate(z): o += t(380, y + (18 + 16 * (i - 1) if i else 0), T(*p), 13 if not i else 12, 700 if not i else 400, a="middle")
    return re.sub(r' xmlns="[^"]*"', "", svg(336, ti, o, "nza", font="Inter, Arial, sans-serif"), count=1)


P = lambda de, en: f"<p>{T(de, en)}</p>"
H = lambda de, en: f"<h2>{T(de, en)}</h2>"
F = lambda s, de, en: f'<figure><div class="ar-svg">{s}</div><figcaption>{T(de, en)}</figcaption></figure>'
def LI(tag, *z): return f"<{tag}>" + "".join(f"<li>{T(*p)}</li>" for p in z) + f"</{tag}>"
def TAB(kopf, *z):
    c = lambda n, r: "<tr>" + "".join(f"<{n}>{T(*p)}</{n}>" for p in r) + "</tr>"
    return f'<div class="ar-tab"><table>{c("th", kopf)}{"".join(c("td", r) for r in z)}</table></div>'
A = lambda u, s: f'<a href="{u}">{s}</a>'
FC, FC_EN = "https://www.forcotech.com/news/", "https://www.forcotech.com/en/news/"
PH = "https://www.papers.phmsociety.org/index.php/ijphm/article/download/4585/2813"
ID = "https://www.idmt.fraunhofer.de/en/institute/projects-products/projects/industrial-acoustic-anomaly-detection.html"
DC = "https://arxiv.org/html/2503.10435v3"
PN = "https://www.pnnl.gov/projects/om-best-practices/maintenance-approaches"
PE = "https://www.pnnl.gov/news-media/cut-us-commercial-building-energy-use-29-widespread-controls"
KR = "https://krebsonsecurity.com/2014/02/target-hackers-broke-in-via-hvac-company/comment-page-1/"
CB = "https://www.cbsnews.com/amp/news/senate-report-details-targets-missed-chances-to-stop-data-breach"
WA = "https://www.wago.com/ch-de/branchen/gebaeudetechnik/smart-building/cyber-security-in-der-gebaeudeautomation/gebaeudeautomation-cybersecurity"
EU = "https://commission.europa.eu/news-and-media/news/safer-and-more-secure-digital-products-2026-09-11_de"
ES = "https://www.ebnerstolz.de/de/unser-angebot/leistungen/rechtsberatung/it-recht-und-datenschutz/cyber-resilience-act-108846.html"


def geraeusche():
    g = "geraeuschanalyse-vorausschauende-wartung/"
    return "".join([
        H("Maschinen kündigen Schäden an", "Machines announce damage"),
        P("Ein erfahrener Techniker hört nach wenigen Sekunden, dass eine Anlage nicht stimmt. Er vergleicht ihren Klang mit dem, den er kennt. Sensoren können dasselbe rund um die Uhr, und sie erfassen auch Frequenzen, die wir nicht wahrnehmen.",
          "An experienced technician hears within seconds that a unit is not right. He compares its sound with the one he knows. Sensors can do the same around the clock, and they also pick up frequencies we cannot hear."),
        F(grafik(verlauf), "Typischer Verlauf eines Lagerschadens, schematisch und ohne Zeitmaßstab", "Typical course of bearing damage, schematic and without a time scale"),
        P("Aufschlussreich ist, wo im Spektrum sich etwas ändert. Eine Unwucht verstärkt die Drehfrequenz, ein defektes Lager rauscht bei hohen Frequenzen. So gibt der Klang einen Hinweis auf die Ursache.",
          "What matters is where in the spectrum something changes. Imbalance strengthens the rotational frequency, a damaged bearing adds noise at high frequencies. The sound therefore hints at the cause."),
        F(grafik(spektrum), "Rechenbeispiel: Ventilator mit 900 U/min und 7 Flügeln. Pegel frei gewählt, keine Messung", "Worked example: fan at 900 rpm with 7 blades. Levels chosen freely, not a measurement"),
        H("Wo sich Schall, Kühlung und KI treffen", "Where sound, cooling and AI meet"),
        P(f"Aufnahmen von Schäden sind selten. Die Verfahren lernen deshalb meist {A(DC, 'nur aus normalen Geräuschen')} und melden Abweichungen. Im Labor klappt das gut: Eine Studie von 2026 ordnete an einem Kolbenverdichter {A(PH, 'rund 98 % der Aufnahmen')} dem richtigen von acht Zuständen zu.",
          f"Recordings of faults are rare. Most methods therefore learn {A(DC, 'from normal sounds only')} and report deviations. In the laboratory this works well: a 2026 study assigned {A(PH, 'around 98% of the recordings')} from a reciprocating compressor to the correct one of eight conditions."),
        P(f"In der Praxis stört fremder Lärm, denn frühe Schäden sind leise und gehen im {A(ID, 'Hintergrundgeräusch')} leicht unter. Hier kommt der Schallschutz ins Spiel: Eine Schallhaube hält nicht nur den Lärm der Maschine drinnen, sondern auch Verkehr und Nachbaranlagen draußen.",
          f"In practice, outside noise gets in the way, because early faults are quiet and easily disappear in the {A(ID, 'background noise')}. This is where noise control comes in: an acoustic enclosure keeps the machine’s noise in, and it also keeps traffic and neighbouring units out."),
        F(grafik(haube), "Schnitt durch eine Schallhaube mit drei Messpunkten, Prinzipskizze", "Section through an acoustic enclosure with three measuring points, schematic"),
        P("Aus einem Bauteil, das nur dämmen sollte, wird damit ein Messraum. Schall, Kühlung und Sensorik greifen ineinander.",
          "A component that was only meant to insulate becomes a measuring room. Sound, cooling and sensors work together."),
        H("Welche Fragen ein Pilotprojekt klären müsste", "Which questions a pilot project would have to answer"),
        LI("ol", ("<b>Wie viel bringt die Haube?</b> Dieselbe Anlage müsste mit und ohne Haube gemessen werden, bei gleichem Umgebungslärm.", "<b>How much does the enclosure help?</b> The same unit would have to be measured with and without the enclosure, in the same ambient noise."),
           ("<b>Hält das Verfahren dem Alltag stand?</b> Werkslärm und mehrere Fehler zugleich hat die Verdichterstudie nicht geprüft.", "<b>Does the method survive everyday use?</b> The compressor study did not test plant noise or several faults at once."),
           ("<b>Versteht es die Betriebszustände?</b> Teillast, Volllast und Abtauung einer Wärmepumpe klingen verschieden.", "<b>Does it understand operating states?</b> Part load, full load and defrosting of a heat pump sound different."),
           ("<b>Bleibt die Privatsphäre gewahrt?</b> Ausgewertet würde vor Ort, gespeichert nur Kennwerte statt Tonaufnahmen.", "<b>Is privacy protected?</b> Analysis would take place on site, storing only key figures instead of audio recordings."),
           ("<b>Rechnet es sich?</b> Für vorausschauende Wartung allgemein nennt das PNNL " + A(PN, "8 bis 12 % Ersparnis") + " gegenüber fester Wartung. Für die Akustik allein haben wir keine solchen Zahlen gefunden.", "<b>Does it pay off?</b> For predictive maintenance in general, PNNL cites " + A(PN, "savings of 8 to 12%") + " over fixed maintenance. For acoustics alone we have found no such figures.")),
        P("Interessant wären dafür ein Betreiber mit einer eingehausten Anlage, eine Forschungsgruppe für maschinelles Hören und ein Hersteller von Messtechnik.",
          "Useful partners would be an operator with an enclosed unit, a research group for machine listening and a manufacturer of measuring equipment."),
        f'<div class="btns"><a class="btn" href="mailto:info@crossfield-labs.com?subject=Pilot%20Ger%C3%A4uschanalyse">{T("Zum Pilotprojekt austauschen", "Talk to us about a pilot")}</a><a class="btn btn-ghost" href="{FC+g}">{T("Praxisartikel auf forcotech.com", "Practical article on forcotech.com")}</a></div>',
        f'<p class="ar-q"><b>{T("Quellen:", "Sources:")}</b> {A(PH, "PHM Society, 2026")} · {A(ID, "Fraunhofer IDMT")} · {A(DC, "DCASE")} · {A(PN, "PNNL")}</p>'])


def technik():
    c = "hvac-iot-cyberrisiken-waermepumpen/"
    return "".join([
        H("Der Segen: weniger Energie, weniger Ausfälle", "The blessing: less energy, fewer failures"),
        P(f"Eine Anlage, die weiß, ob jemand im Raum ist und wie das Wetter wird, läuft nur so viel wie nötig. Das US-Forschungsinstitut PNNL hat 34 Maßnahmen rund um die Gebäuderegelung simuliert. Im Mittel sank der Energieverbrauch von Gewerbebauten um {A(PE, 'rund 29 %')}. Bereits effiziente Gebäude kamen nur auf 4 bis 19 %.",
          f"A system that knows whether a room is occupied and what the weather will do runs only as much as it needs to. The US research institute PNNL simulated 34 measures for building controls. On average, energy use in commercial buildings fell by {A(PE, 'around 29%')}. Buildings that were already efficient reached only 4 to 19%."),
        P(f"Der zweite Gewinn liegt in der Wartung: Schwingung, Temperatur und {A('artikel-geraeusche.html', 'Geräusch')} verraten Verschleiß, bevor die Anlage stillsteht.",
          f"The second gain is in maintenance: vibration, temperature and {A('artikel-geraeusche.html', 'sound')} reveal wear before the system stops."),
        H("Der Fluch: das Beispiel Target", "The curse: the Target case"),
        P(f"Ende 2013 stahlen Angreifer beim US-Händler Target die Daten von {A(KR, 'rund 40 Millionen Karten')}. Ins Netz kamen sie mit den Zugangsdaten einer Firma für Kälte- und Klimatechnik, die offenbar per {A(CB, 'Phishing-Mail')} erbeutet wurden.",
          f"In late 2013, attackers stole the data of {A(KR, 'around 40 million cards')} from the US retailer Target. They entered the network with the credentials of a refrigeration and HVAC contractor, reportedly obtained through a {A(CB, 'phishing email')}."),
        F(target(), "Angriff auf den US-Händler Target 2013, nach Medienberichten", "Attack on the US retailer Target in 2013, according to media reports"),
        P("Oft heißt es, die Klimaanlage selbst sei gehackt worden. Das stimmt so nicht: Nach Angaben des Dienstleisters diente die Verbindung nur der Abrechnung und Projektverwaltung. Die Lehre reicht dadurch weiter. Jeder Zugang eines Dienstleisters zählt, auch der scheinbar harmlose.",
          "It is often said that the air conditioning itself was hacked. That is not accurate: according to the contractor, the connection was used only for billing and project management. This makes the lesson broader. Every contractor access counts, even one that seems harmless."),
        H("Warum Gebäudetechnik verwundbar ist", "Why building systems are vulnerable"),
        P(f"Viele Anlagen stammen aus einer Zeit, in der niemand sie von außen erreichen konnte. Klassisches BACnet, die verbreitete Sprache der Gebäudeautomation, überträgt {A(WA, 'weitgehend unverschlüsselt')} und erlaubt grundsätzlich Lesen und Schreiben ohne Berechtigung. Wer im Netz ist, kann also Befehle senden. Dazu laufen viele Anlagen 10 bis 20 Jahre, oft ohne Modernisierung.",
          f"Many systems date from a time when nobody could reach them from outside. Classic BACnet, the common language of building automation, transmits {A(WA, 'largely unencrypted')} and in principle allows reading and writing without authorisation. Anyone inside the network can send commands. Many systems also run for 10 to 20 years, often without being modernised."),
        TAB((("Bereich", "Area"), ("Segen", "Blessing"), ("Fluch", "Curse")),
            (("Fernzugriff", "Remote access"), ("Hilfe ohne Anfahrt", "Help without a site visit"), ("Offene Wartungszugänge laden Angreifer ein", "Open service access invites attackers")),
            (("Vernetzung", "Networking"), ("Viele Gebäude auf einer Oberfläche", "Many buildings in one interface"), ("Ohne Trennung breitet sich ein Angriff aus", "Without separation an attack spreads")),
            (("Messdaten", "Readings"), ("Kosten und CO₂ werden sichtbar", "Costs and CO₂ become visible"), ("Gefälschte Werte lösen falsche Befehle aus", "Forged values trigger wrong commands"))),
        H("So sieht eine saubere Trennung aus", "What clean separation looks like"),
        P("Die Gebäudetechnik bekommt ein eigenes Netz. Daten verlassen es nur über eine Firewall, und Dienstleister kommen nur über einen kontrollierten Zugang hinein.",
          "Building systems get their own network. Data leaves it only through a firewall, and contractors enter only through a controlled access point."),
        F(netze(), "Getrennte Netze mit kontrollierten Übergängen, Prinzipskizze", "Separate networks with controlled crossings, schematic"),
        H("Drei Regeln für Betreiber", "Three rules for operators"),
        LI("ol", ("<b>Netze trennen.</b> Getrennte virtuelle Netze (VLANs) sind ein Anfang. Schutz entsteht erst durch eine Firewall, die den Verkehr dazwischen filtert.", "<b>Separate the networks.</b> Virtual networks (VLANs) are a start. Protection comes only from a firewall that filters the traffic between them."),
           ("<b>Wartungszugänge befristen.</b> Externe erhalten Zugriff nur bei Bedarf, für begrenzte Zeit und mit zweitem Faktor. Jede Sitzung wird protokolliert.", "<b>Limit service access.</b> External contractors get access only when needed, for a limited time and with a second factor. Every session is logged."),
           ("<b>Sicher einkaufen.</b> Neue Anlagen sollten BACnet Secure Connect beherrschen, das mit Verschlüsselung und Zertifikaten arbeitet. Jemand muss diese Zertifikate verwalten und rechtzeitig erneuern.", "<b>Buy securely.</b> New systems should support BACnet Secure Connect, which uses encryption and certificates. Someone has to manage these certificates and renew them in time.")),
        P(f"Beim Einkauf hilft künftig das EU-Recht. Nach dem Cyber Resilience Act müssen Hersteller vernetzter Produkte ausgenutzte Schwachstellen {A(EU, 'seit dem 11. September 2026 melden')}. Ab dem 11. Dezember 2027 gelten die übrigen Hauptpflichten, darunter Sicherheitsupdates für {A(ES, 'in der Regel mindestens fünf Jahre')}. Für eine Anlage, die 15 Jahre laufen soll, reicht das nicht. Die Frage „Wie lange gibt es Updates?“ gehört deshalb in jede Ausschreibung.",
          f"EU law will help with purchasing. Under the Cyber Resilience Act, manufacturers of connected products have had to {A(EU, 'report exploited vulnerabilities since 11 September 2026')}. The other main obligations apply from 11 December 2027, including security updates for {A(ES, 'usually at least five years')}. For a system meant to run for 15 years, that is not enough. The question “How long will there be updates?” therefore belongs in every tender."),
        f'<div class="btns"><a class="btn" href="artikel-geraeusche.html">{T("Weiterlesen: Wartung nach Gehör", "Read on: maintenance by ear")}</a><a class="btn btn-ghost" href="{FC+c}">{T("Technik und Recht im Detail auf forcotech.com", "Technical and legal detail on forcotech.com")}</a></div>',
        f'<p class="ar-q"><b>{T("Quellen:", "Sources:")}</b> {A(PE, "PNNL")} · {A(KR, "Krebs on Security")} · {A(CB, "CBS News")} · {A(WA, "WAGO")} · {A(EU, T("EU-Kommission", "European Commission"))} · {A(ES, "Ebner Stolz")}</p>'])


SEITEN = [
    ("artikel-geraeusche.html", ("Wenn die Maschine anders klingt", "When the machine sounds different"),
     ("Sensoren hören Schäden an Ventilatoren und Verdichtern, bevor die Anlage ausfällt. Warum eine Schallhaube dafür ein guter Messraum sein könnte.", "Sensors hear damage in fans and compressors before the unit fails. Why an acoustic enclosure could be a good measuring room for this."),
     ("SCHALL × SENSORIK &amp; KI", "SOUND × SENSORS &amp; AI"), geraeusche),
    ("artikel-vernetzte-technik.html", ("Vernetzte Klimatechnik: Segen mit Hintertür", "Connected HVAC: a blessing with a back door"),
     ("Sensoren machen Heizung, Lüftung und Kälte sparsamer. Dieselbe Verbindung kann Angreifern den Weg ins Haus öffnen. Getrennte Netze erschweren ihnen das.", "Sensors make heating, ventilation and cooling more efficient. The same connection can let attackers into the building. Separate networks make that harder."),
     ("KÜHLUNG × SENSORIK &amp; KI", "COOLING × SENSORS &amp; AI"), technik)]
CSS = """<style>
.ar{max-width:860px}.ar h2{font-size:clamp(25px,2.8vw,32px);margin:52px 0 14px}.ar>h2:first-child{margin-top:0}
.ar p,.ar li{font-size:18px;line-height:1.65;color:var(--text)}.ar p{margin:0 0 18px}.ar ol{padding-left:24px;margin:0 0 22px}.ar li{margin:0 0 12px}
.ar figure{margin:28px 0 32px}.ar figcaption{font-size:14px;color:var(--muted);margin-top:8px}.ar-svg{background:var(--white);border:1px solid var(--line);overflow-x:auto}.ar-svg svg{display:block;width:100%;min-width:560px;height:auto}
.ar-tab{overflow-x:auto;margin:0 0 22px}.ar table{width:100%;border-collapse:collapse;background:var(--white)}.ar th,.ar td{text-align:left;vertical-align:top;padding:12px 14px;border:1px solid var(--line);font-size:16px}
.ar .btns{margin:28px 0 32px}.ar p.ar-q{font-size:14px;color:var(--muted);margin:0}
</style>"""


def build():
    f = R / "index.html"
    idx = f.read_text(encoding="utf-8")
    karten = "".join(f'<a href="{d}"><small>{T(*k)}</small><strong>{T(*ti)}</strong><span>{T(*de)}</span></a>' for d, ti, de, k, _ in SEITEN)
    block = f'<!--ARTIKEL-->\n<section id="artikel"><div class="wrap"><h2 style="margin-bottom:24px">{T("Artikel", "Articles")}</h2></div><div class="wrap who">{karten}</div></section>\n<!--/ARTIKEL-->'
    if "<!--ARTIKEL-->" in idx: idx = re.sub(r"<!--ARTIKEL-->.*?<!--/ARTIKEL-->", lambda m: block, idx, flags=re.S)
    else: idx = idx.replace('<section id="radar-liste">', block + '\n\n<section id="radar-liste">', 1)
    f.write_text(idx, encoding="utf-8")
    fix = lambda s: re.sub(r'href="#(?!inhalt"|top")([^"]+)"', r'href="index.html#\1"', s)
    kopf, fuss = idx.split('<main id="inhalt">')[0], "<footer" + idx.split("<footer", 1)[1]
    kopf = re.sub(r"<!--OG-->.*?<!--/OG-->\n?", "", kopf, flags=re.S)
    for d, ti, de, k, body in SEITEN:
        T(ti[0] + " – Crossfield Lab", ti[1] + " – Crossfield Lab")
        h = re.sub(r"<title>.*?</title>", lambda m: f"<title>{ti[0]} – Crossfield Lab</title>", kopf, flags=re.S)
        h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m[1] + de[0], h)
        h = re.sub(r'<link rel="alternate" hreflang[^>]*>\n?', "", h)
        m = f'''<main id="inhalt">
<section class="bg-dark" style="padding:64px 0"><div class="wrap"><div class="kicker" style="color:var(--mint)">{k[0]}</div>
<h1 style="color:#F3F4EF;margin-bottom:18px;max-width:900px;font-size:clamp(34px,4.6vw,54px)">{ti[0]}</h1>
<p style="font-size:19px;max-width:740px;margin:0">{de[0]}</p></div></section>
<section><div class="wrap"><article class="ar">{body()}</article></div></section>
</main>
'''
        (R / d).write_text(fix(h).replace("</head>", CSS + "\n</head>", 1) + m + fix(fuss), encoding="utf-8")
    for g in ("geraeuschanalyse-vorausschauende-wartung/", "hvac-iot-cyberrisiken-waermepumpen/"):
        lf = R / "_tools/i18n/links_en.json"; l = json.loads(lf.read_text(encoding="utf-8")); l[FC + g] = FC_EN + g
        lf.write_text(json.dumps(l, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    ef = R / "_tools/i18n/en.json"; e = json.loads(ef.read_text(encoding="utf-8"))
    for a, b in EN.items():
        if a in e and e[a] != b: print("Hinweis, vorhandene Übersetzung bleibt:", a, "->", e[a]); continue
        e[a] = b
    ef.write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("artikel ok")


if __name__ == "__main__": build()
