# Crossfield Lab – Aktualisierung alle zwei Wochen

Diese Anleitung gilt für jeden automatischen Lauf. Ziel: neue Entwicklungen in den
**vier Feldern** (Schall, Abwärme, Kühlung, CO₂) finden, prüfen und als Vorschlag einreichen.
Die Querschnittsthemen Sensorik & KI und Kreislauf sind Schlagworte an den Einträgen.
Seit Dezember 2026 gibt es die Felder Boden und Wasser nicht mehr: dazu keine Einträge aufnehmen.
Wasser ist nur noch als Teil der Kühlung relevant (z. B. wasserarme Adiabatik, Wasserbedarf von Rechenzentren).
Live geht nichts ohne Freigabe von Romolo Vicari.

## Ablauf

1. **Vorbereiten**
   - Repository klonen, neuen Zweig `aktualisierung-JJJJ-MM-TT` anlegen.
   - `_data/meta.json` lesen: `letzte_aktualisierung` ist der Stichtag.
   - Alle Einträge aus `_data/*.json` lesen und eine Liste aller `url` und `titel` bilden (für den Abgleich auf Doppelungen).

2. **Drei Recherche-Agenten parallel starten** – je einer für *Sensorik & KI*, *Kreislauf* und *Abwärme* (Abwärme ist zugleich eigenes Feld).
   Jeder Agent erhält: das Thema, den Stichtag, die Liste der vorhandenen URLs/Titel und die Regeln unten.
   Auftrag je Agent: **2–4 neue Entwicklungen seit dem Stichtag** (Forschung, Material, Konzepte, Regulierung, KI),
   möglichst auf verschiedene Felder verteilt, jede mit einer Synergie-Idee zu einem anderen Feld.

   **Suchraum: weltweit – das Beste gewinnt.** Es gibt keine Quote nach Regionen. Jeder Agent sucht ausdrücklich
   über Europa hinaus, u. a. in Nordamerika, Japan, Korea, China, Singapur, Australien, Israel, den Golfstaaten,
   Indien und Lateinamerika. Gesucht wird auf Englisch und Deutsch, zusätzlich mit landesüblichen Fachbegriffen
   (z. B. Chinesisch, Japanisch, Koreanisch, Spanisch, Portugiesisch), wo das Thema dort stark ist.
   Ausgewählt wird nach Qualität, nicht nach Herkunft:
   1. Neuheit und Substanz (echte Ergebnisse, Messdaten, Pilotanlagen vor Ankündigungen),
   2. Belastbarkeit der Quelle (begutachtete Studie, Institut, Behörde vor Pressemitteilung),
   3. Nutzen für eine Synergie zwischen zwei Feldern,
   4. Übertragbarkeit auf Projekte in Europa (Klima, Normen, Verfügbarkeit).
   Fremdsprachige Quellen werden auf Deutsch zusammengefasst; verlinkt wird immer die Originalquelle.

2b. **Feste Prüfung ABSORA-Blech** – bei jedem Lauf zusätzlich prüfen, ob es Neues zum ABSORA-Blech (HSA3) gibt: absora.eco, Fachpresse, Förderprojekte, Messergebnisse, neue Anwendungen. Belastbare Neuigkeiten als Eintrag im Feld `schall` (oder passend) aufnehmen – immer mit `"hinweis": "Silent Engineering arbeitet bei Schallhauben mit ABSORA zusammen."` und vorzugsweise mit einer unabhängigen Quelle.

3. **Prüfen** – Ergebnisse gegenlesen: Doppelungen entfernen (gleiche URL oder gleiche Studie), Aussagen mit der
   Quelle abgleichen, unsichere Einträge lieber streichen. Höchstens 10 neue Einträge pro Lauf.

4. **Eintragen** – jeden Eintrag an die passende Datei `_data/<feld>.json` anhängen (Schema unten).

5. **Stand setzen** – in `_data/meta.json`:
   - `stand` = Monat und Jahr (z. B. „Dezember 2026“)
   - `letzte_aktualisierung` = heutiges Datum (ISO, JJJJ-MM-TT)
   - an `aktualisierungen` anhängen: `{"datum": …, "neu": <Anzahl>, "hinweis": "<kurz>"}`

6. **Bauen und prüfen**
   - `python3 _tools/build.py` – erzeugt die deutschen Seiten und danach automatisch die englische Fassung unter `en/`.
   - Die Ausgabe muss mit `en: … 0 fehlende Übersetzungen` enden. Sonst steht in `_tools/i18n/missing.json`, welche
     Texte fehlen: bei Einträgen das Feld `en` ergänzen, bei Seitentexten das Paar Deutsch → Englisch in
     `_tools/i18n/en.json` eintragen (Schlüssel exakt wie in `missing.json`). Danach erneut bauen.
   - Alle HTML-Dateien mit `python3 -c "import html.parser,glob;[html.parser.HTMLParser().feed(open(f).read()) for f in glob.glob('*.html')]"` prüfen.
   - Kontrollieren, dass Radar, Querschnitt, Anwendungsorte und Ideen-Konfigurator die neuen Einträge zeigen.

7. **Einreichen**
   - Commit auf dem Zweig, Push, Pull Request „Radar-Aktualisierung JJJJ-MM-TT“.
   - Beschreibung: Tabelle der neuen Einträge (Titel, Feld, Querschnittsthema, Region, Quelle, Datum) und Unsicherheiten,
     dazu eine Zeile Statistik für das Experiment: Anzahl geprüfter Kandidaten, aufgenommen, verworfen – je Region.
   - **Nicht auf `main` mergen.** Romolo eine kurze Zusammenfassung mit Link zum Pull Request senden.

## Schema eines Eintrags

```json
{
  "feld": "schall|abwaerme|kuehl|co2",
  "typ": "Studie|Material|Konzept|Patent|KI|Regulierung|Produkt",
  "titel": "max. 80 Zeichen, deutsch",
  "text": "2 Sätze, max. 260 Zeichen, eigene Worte",
  "trl": "geschätzte Spanne, z. B. '4–5'; bei Regulierung/Übersicht '–'",
  "quelle": "Institution / Medium",
  "url": "https://…",
  "datum": "Monat Jahr",
  "synergie": "Idee: … (ein Satz)",
  "synergie_feld": "schall|abwaerme|kuehl|co2 (anderes Feld)",
  "querschnitt": ["Sensorik & KI" | "Kreislauf"],
  "orte_fix": ["rechenzentrum" | "dach" | "energie" | "quartier"],
  "region": "europa|nordamerika|asien-pazifik|nahost-afrika|lateinamerika|international",
  "partner": "Institution, die die Arbeit gemacht hat – oder weglassen",
  "hinweis": "nur bei eigener Beteiligung, z. B. ABSORA – sonst weglassen",
  "hinzugefuegt": "JJJJ-MM-TT (Datum dieses Laufs)",
  "en": {
    "titel": "englischer Titel, max. 90 Zeichen",
    "text": "englischer Text, 2 Sätze, eigene Worte (britisches Englisch)",
    "synergie": "Idea: … (ein Satz)"
  }
}
```

## Regeln

- Nur Quellen mit echter, per WebFetch geöffneter URL. Keine Zahl, die nicht in der Quelle steht.
- Alle Texte vollständig in eigenen Worten, keine wörtlichen Zitate.
- TRL ist eine Schätzung; Preprints und Konferenz-Kurzfassungen im Text als „noch nicht begutachtet“ kennzeichnen.
- `partner` nur für Forschungsinstitute oder Firmen, die die Arbeit selbst gemacht haben – nie für Fachmedien oder Behörden.
- `region` = Herkunft der Entwicklung (Sitz des forschenden Instituts oder der Firma), nicht des Mediums.
  Bei Kooperationen über Kontinente die federführende Einrichtung; ist das nicht erkennbar: `international`.
- Bei Partnern außerhalb Europas im Text erwähnen, ob sie in Europa bereits vertreten sind – nur wenn die Quelle das belegt.
- Jeder neue Eintrag braucht das Feld `en` (Titel, Text, Synergie auf Englisch). Die englische Fassung ist eine
  Übersetzung des deutschen Eintrags – keine zusätzlichen Aussagen.
- Keine Kundennamen oder Projektstandorte aus Projekten von Silent Engineering.
- Keine Änderungen an Texten außerhalb von `_data/`, `_tools/i18n/` und den von `build.py` erzeugten Seiten (inkl. `en/`).


## Förderaufrufe (bei jedem Lauf)

Ein vierter Agent prüft `_data/foerderung.json`:

1. **Abgelaufene Aufrufe** (Feld `frist_datum` liegt in der Vergangenheit) entfernen. Der Build blendet sie zwar
   automatisch aus, die Datei soll trotzdem sauber bleiben.
2. **Bestehende Aufrufe** gegen die Originalseite des Fördergebers prüfen: Fristen, Bedingungen, Link. `geprueft` auf
   das Datum des Laufs setzen.
3. **Neue Aufrufe** suchen, die zu den Projektideen passen (P-001 bis P-005 und neue): EU (Horizon Europe, LIFE, EIC,
   Innovation Fund, Interreg), national (Deutschland, Österreich, Schweiz, Italien) und regional. Höchstens 3 neue pro
   Lauf, nur mit konkreter Frist oder ausdrücklich laufender Einreichung.
4. Schema je Aufruf:

```json
{
  "titel": "kurzer Titel",
  "programm": "Programm und Fördergeber",
  "ebene": "EU | Deutschland | Österreich | Schweiz | Italien | Region …",
  "frist": "Frist in Worten",
  "frist_datum": "JJJJ-MM-TT (nächste Frist) oder null",
  "wer": "Antragsberechtigte",
  "text": "1–2 Sätze, was gefördert wird und warum es zu den Projekten passt",
  "passt_zu": ["P-001"],
  "url": "Originalseite des Fördergebers (bevorzugt) oder seriöse Übersicht",
  "quelle": "Name der Quelle",
  "geprueft": "JJJJ-MM-TT",
  "en": {"titel": "…", "programm": "…", "ebene": "…", "frist": "…", "wer": "…", "text": "…"}
}
```

5. Regeln: keine erfundenen Fristen oder Beträge, Antragsberechtigung genau aus der Quelle übernehmen, im
   Pull Request je Aufruf eine Zeile mit Frist und Quelle. Ein Aufruf ist kein Versprechen auf Förderung.
