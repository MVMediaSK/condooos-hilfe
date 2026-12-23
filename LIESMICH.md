# condooOS Hilfe-Center (geplant: hilfe.condoo.io)

Reines HTML, kein Server-Code nötig. Noch NICHT online – Hochladen/Domain vorher mit Marco klären.

- `index.html` – Startseite: Suche (sucht in Titel, Text, Stichworten), 12 Themen-Kacheln, „Neue Anleitungen“.
  Direktlinks: `hilfe.condoo.io/#crm` (Thema) oder `/#suche=kontakt`.
- `assets/artikel.js` – Liste aller Themen + Artikel. **Neuer Artikel = ein Eintrag hier**, dann erscheint er in Suche und Kategorien.
- **Unterkategorien:** Zuordnung nur in `werkzeug/unterkategorien.py` (Liste UNTER) pflegen, dann `python3 werkzeug/unterkategorien.py`. Setzt kat/sub in artikel.js und die Pfadanzeige aller Artikel. Leere Unterkategorien zeigt die Startseite nicht. Direktlink: `/#webseiten/kurse`.
- `assets/hilfe.css` – gemeinsame CI (von condoo.io): Space Grotesk, Blau #2a4dd1, Verlauf Blau → Himmelblau → Türkis.
  Hell + Dunkel: folgt dem Gerät, Umschalter oben (merkt sich die Wahl). Logo wechselt automatisch (condooos-logo.svg / condooos-logo-light.svg).
- `assets/hilfe.js` – Umschalter Hell/Dunkel.
- Ein Artikel pro Ordner: `<thema>/index.html` + `bilder/` + Video `<thema>.mp4`. Vorlage: `kontakt-anlegen/`.
- Videos entstehen in `Videos/NN_condooOS-Hilfe-…` (Vorlage Projekt 39), `mix.sh` kopiert das fertige Video in den Artikel-Ordner.

Lokal ansehen: im Ordner `python3 -m http.server 8772`, dann http://127.0.0.1:8772/

## Werkzeug (Ordner `werkzeug/`)
- `vorlage.py` – gemeinsame Artikel-Vorlage (Kopf, Hero, Schritte, Bilder mit Markierungen, Tipp/Wichtig, FAQ, „Wie geht es weiter?“).
- Ein Skript pro Kategorie – Texte IMMER dort ändern, dann neu bauen (überschreibt die index.html der Ordner):
  `erste_schritte.py` (7), `crm.py` (7), `pipelines.py` (3), `kalender.py` (2) + `kalender2.py` (6), `formulare.py` (2) + `formulare2.py` (5: Checkout, Verwalten, Gestalten & Logik, Gespeicherte Felder, Signaturen; Checkout ohne Produkt-Bild, weil das Produktnamen-Feld in condooOS sich sofort leert – Bild nachreichen, wenn behoben), `webseiten.py` (3) + `webseiten2.py` (5: Kurs, Mitgliederbereich, Webinar, Community, Besucher-Tracking), `automatisierungen.py` (2) + `automatisierungen2.py` (5: Mit KI erstellen, Logik-Bausteine, Testen & Versionen, Verwalten, Flow Maps), `ki_agenten.py` (2) + `ki_agenten2.py` (4: Werkzeuge, Kanäle & Erreichbarkeit, Stimme & Sprach-Orb, KI-Assistent Aria), `konto.py` (3), `posteingang.py` (3), `marketing.py` (1) + `marketing2.py` (5; QR-Code-Artikel zurückgestellt wegen Listenfehler, Bilder liegen in qr-code-erstellen/bilder; Broadcasts gehören zu Runde 2).
  Beispiel: `python3 werkzeug/crm.py`
- `kontakte-importieren/beispiel-import.csv` – Vorlage zum Herunterladen für Leser.
- `abdecken.py` – private Daten in Screenshots übermalen: `python3 werkzeug/abdecken.py bild.jpg x0 y0 x1 y1 "Ersatztext"`.
- Markierungen: `[links, oben, breite, höhe]` in Prozent des 1280×720-Screenshots.
- In `assets/artikel.js` steuert `reihe` die Reihenfolge innerhalb einer Kategorie. „Neue Anleitungen“ auf der Startseite zeigt je Bereich (Nutzer bzw. White Label) die 6 neuesten Videos quer durch alle Kategorien, sortiert nach `neu:` (Datum der ersten Veröffentlichung, setzt `werkzeug/neuheiten.py`, läuft in live.sh mit).

## Preise: täglicher automatischer Abgleich
- `werkzeug/kosten.py` baut `kosten-erklaert/` aus den Preisen auf https://condoo.io/gebuehren/ (Liste, Rechenbeispiele, Grundgebühr, Guthaben; „im Schnitt 10 €“ in den Wallet-Anleitungen zieht mit). Texte nur dort ändern, nie in der index.html.
- `.github/workflows/preise.yml` läuft zweimal täglich bei GitHub (ohne Mac) und lädt nur bei Änderungen hoch. Alle 14 Tage frischt es das Stand-Datum auf (sonst schaltet GitHub Zeitpläne nach 60 Tagen ohne Aktivität ab).
- Weicht ein Preis vom Video ab, erscheint unter dem Video automatisch ein Hinweis; Bilder mit alten Preisen verschwinden.
- Aufbau der Gebührenseite geändert → Lauf schlägt fehl, Hilfe-Center bleibt unverändert.
- Weil GitHub selbst hochlädt: vor eigenem Push immer `git pull --rebase` (live.sh macht das).
