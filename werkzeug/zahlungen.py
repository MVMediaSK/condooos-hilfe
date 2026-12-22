"""Kategorie „Zahlungen & Rechnungen“ (22.12.2026, nach Behebung des Produktfeld-Fehlers).
Neu bauen: python3 werkzeug/zahlungen.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='zahlungen', kat_name='Zahlungen &amp; Rechnungen')
ARTIKEL = []

# ---------------------------------------------------------------- Produkt anlegen
ARTIKEL.append(dict(K,
    ordner='produkt-anlegen', kurz='Produkt anlegen',
    seitentitel='Ein Produkt in condooOS anlegen – mit Preis, Abo und Kurszugang',
    titel='Ein <span>Produkt</span> anlegen',
    beschreibung='So legst du in condooOS ein Produkt an: Name, Typ, Beschreibung, Einmalpreis oder Abo, Steuer und automatischer Zugang zu Kursen oder Mitgliederbereichen.',
    lead='Produkte sind die Grundlage für alles, was du verkaufst: Checkout-Formulare, Rechnungen und Angebote greifen auf dieselben Produkte zu. Einmal sauber angelegt, nutzt du sie überall.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Zahlungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neues Produkt öffnen', 'Klicke links auf <span class="ui">Zahlungen</span> und oben auf den Reiter <span class="ui">Produkte</span>. Rechts oben klickst du auf <span class="ui">Neues Produkt</span>. Es öffnet sich das Fenster <b>Neues Produkt hinzufügen</b>. Trage den <b>Produktnamen</b> ein und wähle den <b>Produkttyp</b>: Digital, Physisch oder Service.'),
        ('bild', '01-neues-produkt.jpg', 'Fenster Neues Produkt hinzufügen mit Produktname und Produkttyp', [[68.0, 31.4, 29.6, 4.4], [68.0, 40.1, 29.6, 4.4]]),
        ('schritt', 2, 'Beschreibung und Artikelnummer', 'Schreibe eine kurze <b>Beschreibung</b> – sie erscheint später auf Rechnungen und im Checkout. Die <b>SKU</b> ist deine eigene Artikelnummer, z.&nbsp;B. ATEM-001. Der Schalter <b>Aktiv</b> oben rechts bestimmt, ob das Produkt verkauft werden kann.'),
        ('bild', '02-details.jpg', 'Ausgefüllte Produktdetails mit Beschreibung und SKU', [[68.0, 48.8, 29.6, 7.1], [68.0, 60.0, 29.6, 4.4], [93.0, 24.7, 4.7, 2.8]]),
        ('schritt', 3, 'Bilder, Kosten und Bestand', 'Weiter unten fügst du mit <span class="ui">Bild hinzufügen</span> Produktbilder aus deiner Medienbibliothek hinzu. Unter <b>Kostenverfolgung</b> trägst du deine eigenen Kosten ein – so siehst du später, was übrig bleibt. <b>Bestand verfolgen</b> brauchst du nur bei Ware mit begrenzter Stückzahl: Ist der Bestand leer, stoppt der Verkauf. <b>Vermietung</b> ist für Mietprodukte mit Dauer.'),
        ('bild', '03-bilder-kosten.jpg', 'Bereiche Bilder, Kostenverfolgung und Vermietung', [[88.9, 31.0, 8.7, 3.5], [68.0, 39.3, 29.6, 15.7], [68.0, 56.8, 29.6, 9.3]]),
        ('schritt', 4, 'Preis festlegen', 'Unter <b>Preisoptionen</b> wählst du die <b>Währung</b> (z.&nbsp;B. Euro). Jeder Preis hat einen <b>Preisnamen</b>, einen <b>Betrag</b> und einen <b>Typ</b>: <b>Einmalig</b>, <b>Wiederkehrend</b> oder <b>Ratenzahlungen</b>. Mit <b>Steuerpflichtig</b> und <b>Inklusive</b> legst du fest, ob Steuer berechnet wird und ob sie im Betrag schon enthalten ist.'),
        ('bild', '05-preis.jpg', 'Preisoption Einmalzahlung mit Betrag 49 Euro', [[69.1, 43.3, 27.4, 4.2], [69.1, 51.1, 13.3, 4.0], [69.1, 65.4, 27.4, 4.6]]),
        ('schritt', 5, 'Zweiten Preis als Abo anlegen', 'Ein Produkt kann mehrere Preise haben. Klicke auf <span class="ui">Preis hinzufügen</span>, gib z.&nbsp;B. „Monatsabo“ ein und stelle den Typ auf <b>Wiederkehrend</b>. Unter <b>Alle</b> und <b>Intervall</b> wählst du den Rhythmus, etwa alle 1 Monat(e). Mit <b>Kostenloser Testzeitraum</b> verschiebst du die erste Abbuchung nach hinten.'),
        ('bild', '06-abo-preis.jpg', 'Zweiter Preis Monatsabo, wiederkehrend jeden Monat', [[69.1, 43.3, 13.3, 4.0], [69.1, 54.7, 27.4, 4.0], [69.1, 73.2, 27.4, 3.5]]),
        ('schritt', 6, 'Zugang nach dem Kauf', 'Im Reiter <span class="ui">Zugriff</span> wählst du, was der Käufer automatisch freigeschaltet bekommt: einen <b>Mitgliederbereich</b>, eine <b>Community</b> oder einen <b>einzelnen Kurs</b>. Ein Klick auf den Kreis rechts setzt den Haken.'),
        ('bild', '04-zugriff.jpg', 'Reiter Zugriff mit ausgewähltem Kurs Atem-Grundkurs online', [[77.2, 17.6, 8.9, 3.1], [68.0, 77.8, 29.5, 7.8]]),
        ('schritt', 7, 'Speichern', 'Klicke unten auf <span class="ui">Produkt erstellen</span>. Das Produkt erscheint in der Liste mit Typ, allen Preisen und Status. Über den Stift rechts kannst du es jederzeit ändern.'),
        ('bild', '07-liste.jpg', 'Produktliste mit dem neuen Produkt und zwei Preisen', [[18.0, 33.3, 80.1, 6.4]]),
        ('tipp', 'Lege lieber mehrere Preise an einem Produkt an als mehrere fast gleiche Produkte. So bleiben Auswertungen und Zugänge übersichtlich.'),
    ],
    faq=[
        ('Wo nutze ich das Produkt danach?', 'In Checkout-Formularen, Rechnungen und Angeboten. Überall dort wählst du das Produkt mit dem passenden Preis aus.'),
        ('Was ist der Unterschied zwischen Wiederkehrend und Ratenzahlungen?', 'Wiederkehrend läuft als Abo weiter, bis es gekündigt wird. Ratenzahlungen teilen einen festen Betrag in eine bestimmte Anzahl Zahlungen auf.'),
        ('Kann ich ein Produkt vorübergehend nicht verkaufen?', 'Ja. Schalte im Produkt oder in der Liste den Schalter Aktiv aus.'),
    ],
    weiter=[('produktarten-felder/', 'Weiter', 'Produkttypen und eigene Produktfelder'),
            ('checkout-formular/', 'Verkaufen', 'Ein Checkout-Formular bauen')],
))

# ---------------------------------------------------------------- Produkttypen & Felder
ARTIKEL.append(dict(K,
    ordner='produktarten-felder', kurz='Produkttypen & Felder',
    seitentitel='Produkttypen und eigene Produktfelder in condooOS',
    titel='Produkttypen und eigene <span>Produktfelder</span>',
    beschreibung='So ordnest du Produkte in condooOS mit eigenen Produkttypen und ergänzt sie um eigene Felder wie Kursdauer oder Garantiezeit.',
    lead='Mit Produkttypen sortierst du dein Angebot, mit Produktfeldern hinterlegst du zusätzliche Angaben, die jedes Produkt braucht.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Zahlungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Die Produkttypen', 'Unter <span class="ui">Zahlungen</span> › <span class="ui">Produktarten</span> siehst du die drei fertigen Typen <b>Digital</b>, <b>Physisch</b> und <b>Dienstleistung</b> (markiert mit SYSTEM). Die Spalte <b>Anzahl</b> zeigt, wie viele Produkte jeweils dazugehören.'),
        ('bild', '01-produkttypen.jpg', 'Liste der Produkttypen Digital, Physisch und Dienstleistung', [[18.0, 33.3, 80.1, 16.7], [88.0, 8.9, 10.0, 4.4]]),
        ('schritt', 2, 'Eigenen Produkttyp anlegen', 'Klicke auf <span class="ui">Neuer Produkttyp</span>. Gib einen <b>Typnamen</b> ein, z.&nbsp;B. „Workshop vor Ort“, und eine kurze Beschreibung. Unter <b>Default tax rate</b> wählst du den Steuersatz, mit dem neue Preise dieses Typs starten (Standard, ermäßigt …). Klicke auf <span class="ui">Produkttyp erstellen</span>.'),
        ('bild', '02-typ-anlegen.jpg', 'Fenster Produkttyp erstellen mit Typname und Steuersatz', [[68.0, 16.8, 30.3, 4.3], [68.0, 38.6, 30.3, 4.3]]),
        ('schritt', 3, 'Produktfelder öffnen', 'Im Reiter <span class="ui">Produktfelder</span> legst du zusätzliche Angaben für deine Produkte an. Klicke auf <span class="ui">Feld hinzufügen</span>.'),
        ('bild', '03-felder-leer.jpg', 'Leere Liste der Produktfelder mit Knopf Feld hinzufügen', [[88.6, 8.9, 9.5, 4.4]]),
        ('schritt', 4, 'Feld anlegen', 'Wähle bei <b>Produkttypen</b>, für welche Typen das Feld gilt – leer lassen heißt: für alle. Gib die <b>Feldbeschriftung</b> ein, z.&nbsp;B. „Kursdauer“, und den <b>Feldtyp</b> (Text, Zahl, Datum, Auswahl und viele mehr). Mit <b>Erforderlich</b> wird das Feld Pflicht, <b>Im Formular sichtbar</b> zeigt es im Produktfenster an. Klicke auf <span class="ui">Erstellen</span>.'),
        ('bild', '04-feld-anlegen.jpg', 'Fenster zum Anlegen des Produktfelds Kursdauer', [[68.0, 19.4, 30.3, 4.3], [68.0, 31.5, 30.3, 4.4], [68.0, 41.1, 30.3, 4.3], [67.8, 58.3, 10.3, 6.7]]),
        ('schritt', 5, 'Fertig', 'Das Feld steht jetzt in der Liste. Über den Griff links änderst du die Reihenfolge, über den Stift rechts bearbeitest du es.'),
        ('bild', '05-feld-liste.jpg', 'Produktfeld Kursdauer in der Liste', [[18.0, 34.0, 80.1, 5.1]]),
    ],
    faq=[
        ('Kann ich die System-Typen löschen?', 'Die drei System-Typen sind fest eingebaut. Du kannst sie aber über den Schalter deaktivieren, wenn du sie nicht brauchst.'),
        ('Wofür brauche ich Produktfelder?', 'Für Angaben, die nicht in Name und Beschreibung passen, z. B. Kursdauer, Garantiezeit oder Liefertermin.'),
    ],
    weiter=[('gutscheine/', 'Weiter', 'Gutscheine anlegen')],
))

# ---------------------------------------------------------------- Gutscheine
ARTIKEL.append(dict(K,
    ordner='gutscheine', kurz='Gutscheine',
    seitentitel='Gutscheincodes in condooOS anlegen – Rabatt, Grenzen, Laufzeit',
    titel='<span>Gutscheine</span> anlegen',
    beschreibung='So erstellst du in condooOS Rabattcodes für Produkte, Formulare und Rechnungen – mit Prozent- oder Festbetrag, Nutzungsgrenzen und Ablaufdatum.',
    lead='Ein Gutscheincode ist das einfachste Verkaufs-Werkzeug: für Aktionen, Newsletter-Leser oder treue Kunden. In condooOS legst du genau fest, wofür und wie oft er gilt.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Zahlungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neuen Gutschein öffnen', 'Gehe zu <span class="ui">Zahlungen</span> › <span class="ui">Gutscheine</span> und klicke auf <span class="ui">Neuer Gutschein</span>.'),
        ('bild', '01-liste-leer.jpg', 'Leere Gutscheinliste mit Knopf Neuer Gutschein', [[88.4, 8.9, 9.6, 4.4]]),
        ('schritt', 2, 'Code und Rabatt', 'Gib den <b>Code</b> ein, den deine Kunden eintippen, z.&nbsp;B. ATEM10. Wähle den <b>Typ</b> – Prozentsatz oder fester Betrag – und den <b>Wert</b>. Bei Abos bestimmt <b>Wiederkehrender Rabatt</b>, ob der Rabatt bei jeder Abbuchung gilt oder nur beim ersten Mal. Unter <b>Gilt für</b> wählst du alle Produkte, bestimmte Produkte oder bestimmte Pläne.'),
        ('bild', '02-code.jpg', 'Gutschein ATEM10 mit 10 Prozent für ein bestimmtes Produkt', [[68.0, 19.4, 29.6, 4.3], [68.0, 29.0, 29.6, 4.3], [68.0, 36.1, 29.6, 6.9], [68.0, 48.3, 29.6, 13.8]]),
        ('schritt', 3, 'Grenzen und Laufzeit', 'Mit <b>Mindestzwischensumme</b> gilt der Code erst ab einem Bestellwert, <b>Maximaler Rabattbetrag</b> deckelt den Rabatt. <b>Maximale Nutzungen</b> begrenzt, wie oft der Code insgesamt eingelöst werden kann, <b>pro Kunde</b> wie oft je Person (0 = unbegrenzt). Mit <b>Gültig ab</b> und <b>Gültig bis</b> legst du den Aktionszeitraum fest. Gehört der Code einem Affiliate-Partner, trägst du dessen ID ein – dann wird ihm der Verkauf zugeschrieben.'),
        ('bild', '03-grenzen.jpg', 'Grenzen, Gültigkeit und Affiliate-Feld des Gutscheins', [[68.0, 29.9, 29.6, 8.6], [68.0, 41.1, 29.6, 8.5], [68.0, 52.2, 29.6, 6.9], [68.0, 61.7, 29.6, 7.1]]),
        ('schritt', 4, 'Speichern', 'Klicke auf <span class="ui">Gutschein speichern</span>. In der Liste siehst du Code, Rabatt, wofür er gilt und wie oft er schon genutzt wurde (z.&nbsp;B. 0 / 50). Mit dem Schalter in der Spalte Status pausierst du ihn.'),
        ('bild', '04-liste.jpg', 'Gutschein ATEM10 aktiv in der Liste', [[18.0, 20.8, 80.1, 5.0]]),
        ('hinweis', 'Damit Kunden den Code eingeben können, braucht dein Checkout-Formular ein Gutscheinfeld. Bei Rechnungen schaltest du dafür „Gutscheinfeld auf der öffentlichen Seite anzeigen“ ein.'),
    ],
    faq=[
        ('Kann ich einen Code nachträglich ändern?', 'Ja, über den Stift in der Liste. Bereits eingelöste Rabatte bleiben davon unberührt.'),
        ('Was passiert nach dem Ablaufdatum?', 'Der Code wird nicht mehr angenommen. Er bleibt aber in der Liste, damit du die Nutzung nachvollziehen kannst.'),
    ],
    weiter=[('rechnung-erstellen/', 'Weiter', 'Eine Rechnung erstellen')],
))

# ---------------------------------------------------------------- Rechnung
ARTIKEL.append(dict(K,
    ordner='rechnung-erstellen', kurz='Rechnung erstellen',
    seitentitel='Eine Rechnung in condooOS erstellen – Positionen, Raten, Zahlungsoptionen',
    titel='Eine <span>Rechnung</span> erstellen',
    beschreibung='So schreibst du in condooOS eine Rechnung: Empfänger aus dem CRM, Produkte als Positionen, Ratenplan, Hinweise, Zahlungsoptionen und Vorschau.',
    lead='Rechnungen schreibst du direkt in condooOS – mit deinen Produkten, deinem Kunden aus dem CRM und auf Wunsch mit Ratenplan und Online-Bezahlung.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Zahlungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neue Rechnung öffnen', 'Gehe zu <span class="ui">Zahlungen</span> › <span class="ui">Rechnungen</span> und klicke auf <span class="ui">Neue Rechnung</span>.'),
        ('bild', '01-liste.jpg', 'Rechnungsliste mit Knopf Neue Rechnung', [[88.8, 9.6, 9.3, 4.4]]),
        ('schritt', 2, 'Name und Empfänger', 'Oben links gibst du der Rechnung einen <b>Namen</b>, damit du sie in der Liste wiederfindest. Die <b>Rechnungsnummer</b> kannst du leer lassen – condooOS vergibt sie dann automatisch. Unter <b>Rechnungsempfänger</b> wählst du einen Kontakt aus deinem CRM; mit dem Plus legst du einen neuen an.'),
        ('bild', '02-empfaenger.jpg', 'Rechnung mit Name und ausgewählter Empfängerin', [[17.9, 8.3, 12.6, 3.9], [19.5, 28.1, 37.5, 4.4], [58.4, 28.1, 34.7, 4.4]]),
        ('schritt', 3, 'Positionen hinzufügen', 'Klicke bei <b>Positionen</b> auf <span class="ui">Posten auswählen</span>. Du siehst alle Produkte mit ihren Preisen. Weitere Zeilen fügst du mit <span class="ui">Position hinzufügen</span> hinzu; das Plus neben der Zeile legt direkt ein neues Produkt an.'),
        ('bild', '03-positionen.jpg', 'Auswahlliste der Posten mit Preisen', [[19.0, 56.1, 49.8, 4.4], [32.0, 61.1, 23.9, 12.2]]),
        ('schritt', 4, 'Menge und Summe prüfen', 'Trage die <b>Menge</b> ein. Bei Abo-Preisen erscheint zusätzlich <b>Anzahl der Zahlungen</b> (0 = läuft weiter). Mit dem Schalter <b>Steuer</b> legst du fest, ob die Zeile versteuert wird. Rechts unten rechnet condooOS Zwischensumme, Umsatzsteuer und Gesamtbetrag aus.'),
        ('bild', '04-summe.jpg', 'Position mit Menge, Steuer und Gesamtbetrag', [[19.0, 36.7, 77.5, 8.7], [79.3, 54.2, 17.2, 12.5]]),
        ('schritt', 5, 'Raten, Hinweise und Zahlung', 'Unter <b>Ratenplan</b> teilst du den Betrag mit <span class="ui">Rate hinzufügen</span> auf mehrere Fälligkeitstermine auf. Bei <b>Zusätzliche Informationen</b> schreibst du einen Hinweis an den Kunden und deine Zahlungsbedingungen. Unter <b>Zahlungsoptionen</b> wählst du, wie online bezahlt werden kann – angezeigt werden nur Zahlungsanbieter, die du verbunden hast (siehe <a href=\"../zahlungsanbieter-verbinden/\">Zahlungsanbieter verbinden</a>).'),
        ('bild', '05-zahlungsoptionen.jpg', 'Ratenplan, Hinweise und Zahlungsoptionen', [[18.0, 35.4, 79.4, 20.7], [19.5, 68.1, 35.6, 25.7], [60.2, 73.8, 35.5, 19.0]]),
        ('schritt', 6, 'Vorschau ansehen', 'Mit <span class="ui">Vorschau</span> oben siehst du die Rechnung so, wie dein Kunde sie bekommt – mit deinen Firmendaten, Rechnungs- und Fälligkeitsdatum. Die Firmendaten kommen aus den Einstellungen deines Kontos.'),
        ('bild', '06-vorschau.jpg', 'Dokumentvorschau der Rechnung', [[45.2, 16.7, 29.0, 2.2], [85.9, 25.0, 8.6, 16.0]]),
        ('schritt', 7, 'Speichern und weiter verwalten', 'Klicke auf <span class="ui">Änderungen speichern</span>. Die Rechnung steht danach in der Liste mit Betrag und Status <b>Offen</b>. Über die drei Punkte rechts kannst du sie bearbeiten, die öffentliche Rechnung ansehen, sie im Web veröffentlichen und den Status ändern: <b>Bezahlt</b>, <b>Teilweise bezahlt</b>, <b>Offen</b> oder <b>Nichtig</b>.'),
        ('bild', '07-menue.jpg', 'Menü einer Rechnung mit Statusoptionen', [[83.4, 35.8, 2.9, 2.6], [82.7, 39.6, 14.8, 34.7]]),
        ('hinweis', 'Prüfe deine Firmendaten (Adresse, USt-ID) unter Einstellungen, bevor du die erste Rechnung verschickst – sie stehen auf jeder Rechnung.'),
    ],
    faq=[
        ('Kann ich eine Rechnung als bezahlt markieren, die per Überweisung kam?', 'Ja. Über die drei Punkte in der Liste und „Markieren als › Bezahlt“.'),
        ('Wie storniere ich eine Rechnung?', 'Setze den Status auf „Nichtig“. So bleibt sie nachvollziehbar in der Liste.'),
    ],
    weiter=[('angebot-erstellen/', 'Weiter', 'Ein Angebot erstellen'),
            ('firmendaten-hinterlegen/', 'Vorher', 'Firmendaten hinterlegen')],
))

# ---------------------------------------------------------------- Angebot
ARTIKEL.append(dict(K,
    ordner='angebot-erstellen', kurz='Angebot erstellen',
    seitentitel='Ein Angebot in condooOS erstellen und den Status verfolgen',
    titel='Ein <span>Angebot</span> erstellen',
    beschreibung='So erstellst du in condooOS ein Angebot für einen Kunden, legst dabei bei Bedarf direkt ein neues Produkt an und verfolgst, ob es angenommen wurde.',
    lead='Angebote funktionieren wie Rechnungen – nur bevor der Kunde Ja gesagt hat. Du siehst jederzeit, welche Angebote offen, angenommen oder abgelehnt sind.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Zahlungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neues Angebot öffnen', 'Gehe zu <span class="ui">Zahlungen</span> › <span class="ui">Quotes</span> (Angebote) und klicke auf <span class="ui">Neues Angebot</span>.'),
        ('bild', '01-liste.jpg', 'Angebotsliste mit Knopf Neues Angebot', [[88.9, 9.6, 9.1, 4.4]]),
        ('schritt', 2, 'Angebot ausfüllen', 'Der Aufbau ist derselbe wie bei Rechnungen: oben ein <b>Name</b> für das Angebot, darunter die <b>Angebotsnummer</b> (leer lassen = automatisch) und der <b>Empfänger</b> aus deinem CRM. Bei <b>Positionen</b> wählst du deine Produkte aus.'),
        ('bild', '02-angebot.jpg', 'Angebot mit Empfänger und einer Position über 690 Euro', [[17.9, 8.3, 12.6, 3.9], [58.4, 28.1, 34.7, 4.4], [19.0, 56.1, 49.8, 4.4]]),
        ('schritt', 3, 'Neues Produkt direkt anlegen', 'Gibt es das Produkt noch nicht, klicke auf das <b>Plus</b> neben der Positionszeile. Es öffnet sich das bekannte Fenster <b>Neues Produkt hinzufügen</b>. Nach <span class="ui">Produkt erstellen</span> steht es sofort als Position im Angebot.'),
        ('bild', '03-produkt-direkt.jpg', 'Fenster Neues Produkt hinzufügen aus dem Angebot heraus', [[68.0, 31.4, 29.6, 4.4]]),
        ('schritt', 4, 'Speichern und Status verfolgen', 'Klicke auf <span class="ui">Änderungen speichern</span>. Das Angebot steht als <b>Entwurf</b> in der Liste. Über die drei Punkte rechts setzt du den Status: <b>Gesendet</b>, <b>Angenommen</b>, <b>Abgelehnt</b>, <b>Abgelaufen</b> oder <b>Nichtig</b>. Mit „Öffentliche Rechnung anzeigen“ siehst du die Seite, die dein Kunde bekommt.'),
        ('bild', '04-menue.jpg', 'Menü eines Angebots mit Statusoptionen', [[83.4, 36.0, 3.1, 2.4], [82.7, 47.9, 14.8, 25.0]]),
        ('tipp', 'Nutze aussagekräftige Namen wie „Firmen-Workshop Atmen“ – so findest du Angebote später schneller in der Suche.'),
    ],
    faq=[
        ('Wird das Angebot beim Speichern verschickt?', 'Nein. Gespeichert ist es zunächst ein Entwurf, den nur du siehst.'),
        ('Kann ich aus einem Angebot eine Rechnung machen?', 'Angenommene Angebote lassen sich laut condooOS in Rechnungen umwandeln. Alternativ legst du mit denselben Positionen eine neue Rechnung an.'),
    ],
    weiter=[('zahlungen-ueberblick/', 'Weiter', 'Zahlungen und Abos im Blick')],
))

# ---------------------------------------------------------------- Überblick
ARTIKEL.append(dict(K,
    ordner='zahlungen-ueberblick', kurz='Zahlungen im Blick',
    seitentitel='Transaktionen, Abonnements, Rückbuchungen und Abgleich in condooOS',
    titel='Zahlungen und <span>Abos</span> im Blick',
    beschreibung='So findest du in condooOS alle Zahlungen, Abonnements, Rückbuchungen (Disputes) und den Abgleich mit Gebühren und Auszahlungen – inklusive CSV-Export.',
    lead='Sobald Geld fließt, willst du wissen: Was ist reingekommen, welche Abos laufen, gab es Rückbuchungen? Diese vier Ansichten geben dir die Antwort.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Zahlungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Transaktionen', 'Ein Klick auf <span class="ui">Zahlungen</span> im Menü links öffnet die <b>Transaktionen</b>. Oben siehst du den <b>Gesamtumsatz</b>, die Zahl der erfolgreichen Zahlungen und den Durchschnitt pro Zahlung. Darunter steht jede einzelne Zahlung mit Datum, Rechnung, Kunde, Betrag, Zahlungsart und Status. Mit <span class="ui">CSV exportieren</span> lädst du alles für deine Buchhaltung herunter.'),
        ('bild', '01-transaktionen.jpg', 'Transaktionen mit Kennzahlen und Knöpfen oben rechts', [[18.0, 17.4, 80.1, 16.5], [75.0, 9.6, 23.0, 4.4]]),
        ('schritt', 2, 'Rückbuchungen (Disputes)', 'Über <span class="ui">Disputes</span> siehst du Rückbuchungen, die dein Zahlungsanbieter (z.&nbsp;B. Stripe) meldet. Den Fall selbst klärst du beim Anbieter – condooOS zeigt dir, was Aufmerksamkeit braucht und welche Rechnung betroffen ist.'),
        ('bild', '02-disputes.jpg', 'Seite Disputes ohne offene Fälle', [[17.9, 9.0, 56.4, 5.6]]),
        ('schritt', 3, 'Abgleich (Reconciliation)', 'Unter <span class="ui">Reconciliation</span> stehen für die letzten 30 Tage Brutto-Umsatz, Gebühren des Zahlungsanbieters, Netto-Betrag, Erstattungen und Auszahlungen – getrennt nach Währung. Praktisch, um Kontoauszug und Umsätze abzugleichen.'),
        ('bild', '03-abgleich.jpg', 'Seite Reconciliation für die letzten 30 Tage', [[17.9, 9.0, 33.0, 5.6]]),
        ('schritt', 4, 'Abonnements', 'Im Reiter <span class="ui">Abonnements</span> siehst du alle laufenden Kunden-Abos: Anzahl aktiver Abos, den <b>monatlich wiederkehrenden Umsatz</b> und die Gesamtzahl. Oben filterst du nach Zahlungsanbieter, holst mit <span class="ui">Vom Anbieter aktualisieren</span> den neuesten Stand und exportierst die Liste als CSV.'),
        ('bild', '04-abonnements.jpg', 'Abonnements mit Kennzahlen und Anbieter-Filter', [[18.0, 19.6, 80.1, 16.5], [67.7, 10.7, 30.4, 4.4]]),
        ('hinweis', 'Damit hier Zahlungen auftauchen, muss ein Zahlungsanbieter verbunden sein. Wie das geht, steht in der Anleitung <a href="../zahlungsanbieter-verbinden/">Zahlungsanbieter verbinden</a>.'),
    ],
    faq=[
        ('Warum sehe ich keine Zahlungen?', 'Entweder ist noch kein Zahlungsanbieter verbunden oder es wurde noch nichts bezahlt. Zahlungen per Überweisung erscheinen nicht automatisch – markiere die Rechnung dann von Hand als bezahlt.'),
        ('Kostet condooOS extra Gebühren für Abos?', 'Laut condooOS werden Abos als einzelne Zahlungen abgerechnet, ohne zusätzliche Stripe-Abo-Gebühren.'),
    ],
    weiter=[('zahlungsanbieter-verbinden/', 'Weiter', 'Zahlungsanbieter verbinden')],
))

# ---------------------------------------------------------------- Zahlungsanbieter
ARTIKEL.append(dict(K,
    ordner='zahlungsanbieter-verbinden', kurz='Zahlungsanbieter verbinden',
    seitentitel='Stripe, PayPal & Co. mit condooOS verbinden',
    titel='<span>Zahlungsanbieter</span> verbinden',
    beschreibung='So verbindest du Stripe, PayPal oder einen anderen Zahlungsanbieter mit condooOS, damit Kunden Rechnungen und Checkout-Formulare online bezahlen können.',
    lead='Damit Kunden online bezahlen können – per Karte, Lastschrift oder PayPal –, verbindest du einmalig deinen Zahlungsanbieter. Danach steht er in Rechnungen und Checkout-Formularen zur Auswahl.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        ('schritt', 1, 'Zahlungs-Integrationen öffnen', 'Klicke links auf <span class="ui">Einstellungen</span>, oben auf <span class="ui">Entwickler</span> und dann auf <span class="ui">Integrationen</span>. Der erste Reiter heißt <span class="ui">Zahlungen</span>. Ganz oben unter <b>Verbundene Gateways</b> stehen alle Anbieter, die schon verbunden sind.'),
        ('bild', '01-zahlungen-reiter.jpg', 'Reiter Zahlungen mit Verbundene Gateways', [[18.3, 17.9, 9.5, 3.6], [18.0, 28.6, 79.4, 18.5]]),
        ('schritt', 2, 'Anbieter auswählen', 'Darunter siehst du alle Anbieter als Karten: <b>Stripe</b>, <b>Stripe (API-Schlüssel)</b>, <b>PayPal</b>, <b>GoCardless</b> für Lastschriften und weitere. Für die meisten ist <b>Stripe</b> die beste Wahl: Ein Klick auf <span class="ui">Verbinden</span> leitet dich zu Stripe weiter. Dort meldest du dich an, wählst dein Konto und bestätigst den Zugriff. Karten, Lastschrift, Klarna und alle anderen Zahlarten, die du in Stripe eingeschaltet hast, stehen danach in condooOS bereit.'),
        ('bild', '02-anbieter.jpg', 'Karten der Zahlungsanbieter Stripe, PayPal, GoCardless und weitere', [[44.9, 26.1, 25.5, 28.2], [72.0, 26.1, 25.3, 28.2], [18.0, 57.3, 79.4, 39.2]]),
        ('schritt', 3, 'Alternative: Stripe mit API-Schlüssel', 'Möchtest du Stripe ohne Weiterleitung verbinden, klicke bei <b>Stripe (API-Schlüssel)</b> auf <span class="ui">Verbinden</span>. Trage den <b>öffentlichen</b> und den <b>geheimen Schlüssel</b> aus deinem Stripe-Dashboard ein (Entwickler › API-Schlüssel) und gib dem Konto eine Bezeichnung. Der geheime Schlüssel wird bei Stripe geprüft, verschlüsselt gespeichert und nie wieder angezeigt.'),
        ('bild', '03-api-schluessel.jpg', 'Fenster Stripe mit einem API-Schlüssel verbinden', [[68.0, 19.4, 30.3, 24.5]]),
        ('tipp', 'Zum Ausprobieren nimmst du die Test-Schlüssel aus Stripe (sie beginnen mit pk_test und sk_test). Damit kannst du Rechnungen und Checkouts mit Testkarten durchspielen, ohne dass echtes Geld fließt.'),
        ('schritt', 4, 'Nach dem Verbinden', 'Der Anbieter erscheint oben unter <b>Verbundene Gateways</b>. Du kannst mehrere Stripe-Konten verbinden und dort festlegen, welches das Hauptkonto ist. In jeder Rechnung wählst du dann unter <b>Zahlungsoptionen</b>, welche Anbieter der Kunde nutzen darf, und Checkout-Formulare nehmen Zahlungen entgegen.'),
        ('hinweis', 'Gib deinen geheimen Schlüssel nie per E-Mail oder Chat weiter – wer ihn hat, kann auf dein Stripe-Konto zugreifen. Trage ihn nur selbst direkt in condooOS ein.'),
    ],
    faq=[
        ('Was ist CRM Pay?', 'Ein eigener Zahlungsdienst, der laut condooOS bald kommt. Er ist derzeit als „Demnächst“ markiert und nur für die USA und Kanada vorgesehen.'),
        ('Welchen Weg soll ich bei Stripe nehmen?', 'Der normale Stripe-Knopf ist am einfachsten, weil du keine Schlüssel kopieren musst. Den Weg über API-Schlüssel nimmst du, wenn du Stripe genau so steuern willst oder die Weiterleitung nicht klappt.'),
    ],
    weiter=[('rechnung-erstellen/', 'Weiter', 'Eine Rechnung erstellen'),
            ('checkout-formular/', 'Verkaufen', 'Ein Checkout-Formular bauen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
