"""Kategorie „Marketing“ – Runde 1 (nur Text + Bilder).
Neu bauen: python3 werkzeug/marketing.py
Offen: QR-Code-Artikel (Bilder liegen in qr-code-erstellen/bilder) – zurückgestellt,
weil neu erstellte QR-Codes in der Liste nicht erscheinen (Fehler gemeldet)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='marketing', kat_name='Marketing')
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='tracking-links', kurz='Tracking-Links',
    seitentitel='Tracking-Links in condooOS: Klicks zählen und Kampagnen auswerten',
    titel='<span>Tracking-Links</span>: sehen, was wirkt',
    beschreibung='So erstellst du in condooOS Kurzlinks, die jeden Klick zählen – für Flyer, Social Media oder E-Mails – und wertest sie aus.',
    lead='Welcher Flyer, welcher Post, welche E-Mail bringt wirklich Besucher? Mit Tracking-Links bekommst du für jede Aktion einen eigenen Kurzlink, der jeden Klick zählt.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Marketing', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Tracking-Links öffnen', 'Klicke links im Menü auf <span class="ui">Marketing</span> und oben auf den Reiter <span class="ui">Tracking-Links</span>. Dann rechts oben auf <span class="ui">Neuer Link</span>.'),
        ('bild', '01-leer.jpg', 'Seite Tracking-Links mit dem Knopf Neuer Link', [[54.0, 1.6, 7.4, 4.0], [90.6, 9.8, 7.6, 4.2]]),
        ('schritt', 2, 'Name und Ziel', 'Gib dem Link einen <b>Namen</b>, an dem du ihn wiedererkennst, z.&nbsp;B. „Flyer Gartenmesse“. Unter <b>Ziel</b> trägst du die vollständige Adresse ein, auf die der Link weiterleiten soll – mit <code>https://</code>.'),
        ('schritt', 3, 'Quelle, Medium, Kampagne', 'Diese drei Felder sind optional, helfen aber bei der Auswertung, z.&nbsp;B. in Google Analytics: <b>Quelle</b> = woher (flyer, instagram), <b>Medium</b> = welche Art (print, social, newsletter), <b>Kampagne</b> = welche Aktion (gartenmesse).'),
        ('bild', '02-neuer-link.jpg', 'Neuer Tracking-Link mit Name, Ziel, Quelle, Medium und Kampagne', [[67.8, 21.4, 30.6, 4.8], [67.8, 30.0, 30.6, 4.8], [67.8, 41.2, 30.6, 5.0]]),
        ('schritt', 4, 'Optionen', '<b>Läuft ab am:</b> leer lassen, wenn der Link nie ablaufen soll.<br><b>Bei Klick:</b> Standard ist „Klick nur zählen“. Alternativ kannst du einen bekannten Kontakt beim Klick von Marketing, E-Mail oder SMS abmelden – praktisch für Abmelde-Links.<br><b>Webhook-URL:</b> nur für Technik-Profis – condooOS meldet jeden Klick an eine andere Software.'),
        ('schritt', 5, 'Speichern und teilen', 'Klicke auf <span class="ui">Änderungen speichern</span>. Der Link erscheint in der Liste mit seiner Kurzadresse. Mit <span class="ui">Kopieren</span> holst du ihn in die Zwischenablage und fügst ihn in deinen Post, deine E-Mail oder deinen Flyer ein.'),
        ('bild', '03-liste.jpg', 'Fertiger Tracking-Link mit Kurzadresse und Klickzahl', [[18.0, 17.4, 80.0, 7.6], [83.4, 19.6, 5.2, 3.4]]),
        ('schritt', 6, 'Auswerten', 'Klicke in der Zeile auf das <b>Balken-Symbol</b>. Du siehst Klicks, eindeutige Besucher, erkannte Kontakte, QR-Scans und erkannte Bots – dazu Klicks pro Tag, Top-Quellen und die letzten Klicks. Mit <span class="ui">CSV herunterladen</span> nimmst du die Daten mit nach Excel.'),
        ('bild', '04-statistik.jpg', 'Statistik eines Tracking-Links', [[27.4, 38.0, 45.2, 8.8], [56.2, 64.2, 10.4, 5.0]]),
        ('tipp', 'Lege für jeden Kanal einen eigenen Link an (z.&nbsp;B. „Flyer“, „Instagram-Bio“, „Newsletter März“). Nur so siehst du später, was wirklich funktioniert.'),
    ],
    faq=[
        ('Kann ich aus einem Tracking-Link einen QR-Code machen?', 'Ja. Unter <span class="ui">Marketing › QR-Codes</span> wählst du beim Erstellen als Link-Typ <b>Tracking-Link</b>. In der Statistik des Links gibt es dafür das eigene Feld <b>QR-Scans</b>.'),
        ('Was bedeutet „eindeutig“?', 'Klickt dieselbe Person dreimal, sind das 3 Klicks, aber nur 1 eindeutiger Klick.'),
        ('Was zeigt das Feld „Bots“?', 'Dort weist condooOS Aufrufe aus, die als automatische Programme (z.&nbsp;B. Link-Vorschauen) erkannt wurden.'),
    ],
    weiter=[('formular-erstellen/', 'Passend dazu', 'Ein Formular erstellen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
