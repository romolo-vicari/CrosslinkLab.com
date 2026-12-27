# Innovationsdrehscheibe – statische Website

Reines HTML + CSS, keine externen Dienste, keine Cookies, keine Fremd-Schriften (Inter liegt selbst gehostet in `fonts/`, Lizenz: `fonts/LICENSE-Inter.txt`).

## Dateien
- `experiment.html` – Arbeitsweise (was automatisiert läuft, was Menschen prüfen, Methode, was wir gelernt haben)
- `felder.html` – Themenfelder und Synergie-Matrix (Inhalt in `_tools/felder_body.html`)
- `index.html` – Startseite (Themenfelder, Synergie-Matrix, Projektideen, Radar, Mitmachen)
- `radar.html` – Innovationsradar mit recherchierten Einträgen in vier Feldern: Schall, Abwärme, Kühlung, CO₂ (seit Dez. 2026; Boden und Wasser entfallen), Suche, Filter nach Feld, Art und Querschnittsthema; die Startseite zeigt 10 davon
- `querschnitt.html` – Landingpage Querschnittsthemen (Sensorik & KI, Kreislauf, Abwärme) mit Hero-Animation und FAQ
- `ideen.html` + `ideen.js` – Ideen-Konfigurator: erkennt beim Tippen Felder, Querschnittsthemen und Anwendungsorte, zeigt passende Radar-Publikationen, Partnerrollen, Institutionen und verwandte Projektideen (läuft komplett im Browser, keine Datenübertragung)
- `ueber-uns.html` – Über uns (Liliana Menduni, Romolo Vicari)
- `orte.html` – Anwendungsorte (Rechenzentrum, Dach, Energiestandort, Quartier) mit passenden Radar-Einträgen und Projektideen
- `projekt-p001.html`, `p002`, `p003`, `p005` – Detailseiten der Projektideen (Vorlage für weitere: kopieren, umbenennen in `projekt-p002.html` usw.)
- `impressum.html`, `datenschutz.html` – Rechtstexte (Platzhalter ausfüllen, rechtlich prüfen lassen)
- `style.css` – gesamtes Layout
- `site.js` – Menü auf dem Handy, Radar-Suche und -Filter, Adresse kopieren, Nach-oben-Knopf
- `favicon.svg` – Symbol im Browser-Tab
- `projektradar/` – Projekt-Radar Europa & USA (Rechenzentren und Batteriespeicher), seit 20.12.2026 öffentlich und im Menü verlinkt (nur Deutsch; die englischen Seiten verlinken auf die deutsche Fassung); Daten in `projektradar/projekte.json`, Kartengrundlage `projektradar/karte.json` (Natural Earth über world-atlas, gemeinfrei). Wird von `_tools/build.py` und der englischen Übersetzung nicht berührt (nur der Eintrag in `sitemap.xml`).
- `artikel-geraeusche.html`, `artikel-vernetzte-technik.html` – Artikel (Deutsch und Englisch); Texte als Sprachpaare und Grafiken in `_tools/artikel.py`, Karten auf der Startseite zwischen den ARTIKEL-Markern
- `leitfaden/` – Leitfaden „Von AltaVista zu KI-Agenten“ (Deutsch und Englisch); Texte, Zahlen und Grafiken stehen in `_tools/leitfaden.py`, Englisch in `_tools/i18n/leitfaden_en.json`, Gestaltung in `leitfaden/leitfaden.css`

## Vor dem Veröffentlichen ersetzen (Suchen & Ersetzen in allen Dateien)
| Platzhalter | durch |
|---|---|
| `IT03833150133` | Partita IVA im Impressum |
| `[Straße, Hausnummer]`, `[PLZ Ort]` | Anschrift im Impressum/Datenschutz |
| `[Hosting-Anbieter …]` | tatsächlicher Hoster |
| `[x]`, `[Region]`, `[Programm]`, `[Quelle]` | echte Werte, sobald bekannt |
Die Markierung „Arbeitstitel“ in `index.html` (Kopfzeile) entfernen.

## Online stellen mit GitHub Pages (Repository romolo-vicari, Domain crossfield-labs.com)
1. Neues Repository anlegen, alle Dateien hochladen.
2. Settings → Pages → Branch `main`, Ordner `/ (root)` → Speichern.
3. Domain registrieren (z. B. bei Webland), unter Pages → Custom domain eintragen,
   beim Domain-Anbieter die DNS-Einträge für GitHub Pages setzen, „Enforce HTTPS“ aktivieren.

## Neue Projektidee hinzufügen
1. `projekt-p001.html` kopieren → `projekt-p00X.html`, Inhalte anpassen.
2. In `index.html` im Abschnitt „Offene Projektideen“ eine Karte (`<article class="card idea">`) kopieren und den Link auf die neue Datei setzen.

## Daten und Aktualisierung
- `_data/*.json` – Einträge des Radars je Feld; `_data/meta.json` – Stand und Verlauf der Aktualisierungen
- `_tools/build.py` – erzeugt Radar, Anwendungsorte, Querschnitt, Ideen-Konfigurator, Über uns und Experiment aus den Daten neu: `python3 _tools/build.py`
- `_tools/AKTUALISIERUNG.md` – Anleitung für die Aktualisierung alle zwei Wochen durch KI-Agenten (Vorschlag als Pull Request, Freigabe durch Romolo)
- Ordner mit Unterstrich (`_data`, `_tools`) veröffentlicht GitHub Pages nicht.
- Der Build setzt außerdem Vorschau-Tags (Open Graph, Bild `og.png` bzw. `og-en.png`) und kanonische Adressen in alle Seiten und erzeugt `sitemap.xml` und `robots.txt` neu. Förderaufrufe mit Frist in den nächsten 6 Wochen bekommen den Hinweis „Frist bald“ (`FRIST_BALD_TAGE` in `build.py`).

## Englische Fassung

Die englischen Seiten liegen unter `en/` und werden bei jedem `python3 _tools/build.py` automatisch aus den
deutschen Seiten erzeugt (`_tools/translate.py`). Übersetzungen stehen in

- `_data/<feld>.json` → Feld `en` je Radar-Eintrag,
- `_tools/i18n/en.json` → Seitentexte (Schlüssel = deutscher Text bzw. HTML-Inhalt eines Absatzes),
- `_tools/i18n/terms_en.json` → Begriffe in Quellen- und Institutionsnamen.

Wird ein deutscher Text geändert, meldet der Build ihn als fehlend (`_tools/i18n/missing.json`); dann das
englische Gegenstück in `en.json` ergänzen. Rechtstexte: Die englische Fassung ist eine Lesehilfe, maßgeblich
ist die deutsche. Oben rechts auf jeder Seite schaltet „EN“ / „DE“ zwischen den Sprachen um.
