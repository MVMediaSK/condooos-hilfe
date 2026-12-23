"""Kategorie „Zahlungen & Rechnungen“ (22.12.2026, nach Behebung des Produktfeld-Fehlers).
Neu bauen: python3 werkzeug/zahlungen.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='zahlungen', kat_name='Zahlungen')
ui = lambda t: f'<span class="ui">{t}</span>'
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
    weiter=[('produktarten-felder/', 'Weiter', 'Produktarten anlegen'),
            ('checkout-formular/', 'Verkaufen', 'Ein Checkout-Formular bauen')],
))

# ---------------------------------------------------------------- Produkttypen & Felder
ARTIKEL.append(dict(K,
    ordner='produktarten-felder', kurz='Produktarten anlegen',
    seitentitel='Produktarten in condooOS anlegen und nutzen',
    titel='<span>Produktarten</span> anlegen',
    beschreibung='So sortierst du deine Produkte in condooOS nach Art: fertige Typen nutzen, eigene anlegen, Steuersatz vorgeben und im Produkt auswählen.',
    lead='Produktarten sortieren dein Angebot. Außerdem gibst du damit einen Steuersatz vor und legst fest, welche eigenen Felder ein Produkt bekommt.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Zahlungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Produktarten öffnen', f'Klicke links auf {ui("Zahlungen")} und oben auf {ui("Produktarten")}. Drei Typen sind schon da: <b>Digital</b>, <b>Physisch</b> und <b>Dienstleistung</b>. Die Spalte <b>Anzahl</b> zeigt, wie viele Produkte dazugehören. Für einen eigenen Typ klickst du auf {ui("Neuer Produkttyp")}.'),
        ('bild', '01-produkttypen.jpg', 'Liste der Produkttypen mit dem Knopf Neuer Produkttyp', P((1088, 80, 161, 40), (98, 298, 1150, 153), (583, 14, 111, 34))),
        ('schritt', 2, 'Eigenen Typ anlegen', f'Gib einen <b>Typnamen</b> ein, zum Beispiel „Workshop vor Ort“, und eine kurze Beschreibung. Bei <b>Default tax rate</b> wählst du den Steuersatz, mit dem neue Preise dieses Typs starten. „Standard rate“ ist der normale Satz, „Reduced rate“ der ermäßigte. Klicke auf {ui("Produkttyp erstellen")}.'),
        ('bild', '02-typ-anlegen.jpg', 'Fenster Produkttyp erstellen mit Typname und Steuersatz', P((768, 151, 484, 40), (768, 237, 484, 64), (768, 347, 484, 40), (1016, 640, 232, 48))),
        ('schritt', 3, 'Im Produkt auswählen', 'Wenn du ein Produkt anlegst oder bearbeitest, wählst du deinen Typ im Feld <b>Produkttyp</b> aus.'),
        ('bild', '03-im-produkt.jpg', 'Produkttyp Workshop vor Ort in einem neuen Produkt', P((768, 361, 473, 40))),
        ('tipp', 'Brauchen nur manche Produkte eine Zusatzangabe, etwa die Kursdauer? Dann lege ein <a href="../produktfelder/">eigenes Produktfeld</a> an und ordne es einem Produkttyp zu.'),
    ],
    faq=[
        ('Kann ich die drei fertigen Typen löschen?', 'Nein, sie sind fest eingebaut. Du kannst sie aber mit dem Schalter in der Spalte <b>Status</b> ausschalten.'),
        ('Was passiert, wenn ich einen Typ ausschalte?', 'Dann kannst du ihn neuen Produkten nicht mehr zuweisen.'),
        ('Kann ein einzelner Preis einen anderen Steuersatz haben?', 'Ja. Der Satz aus dem Produkttyp ist nur der Startwert. Beim Preis kannst du ihn ändern.'),
        ('Warum steht der Typ im Produkt auf Englisch?', 'In der Auswahl heißen die fertigen Typen „Physical“ und „Service“. Gemeint sind Physisch und Dienstleistung.'),
    ],
    weiter=[('produktfelder/', 'Danach', 'Eigene Produktfelder anlegen'), ('produkt-anlegen/', 'Passt dazu', 'Ein Produkt anlegen')],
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
    beschreibung='So schreibst du in condooOS eine Rechnung: Empfänger, Produkte als Positionen, Ratenplan, Hinweise, Zahlungsoptionen und Vorschau.',
    lead='Rechnungen schreibst du direkt in condooOS: Kunde auswählen, Produkt auswählen, fertig. Auf Wunsch mit Ratenplan und Online-Bezahlung.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Zahlungen', 'Für alle Nutzer'],
    inhalt=[
        ('html', '  <p>Schreibst du deine erste Rechnung? Dann richte vorher deine <a href="../rechnungsnummern/">Rechnungsnummern</a> und deine <a href="../firmendaten-hinterlegen/">Firmendaten</a> ein.</p>'),
        ('schritt', 1, 'Neue Rechnung öffnen', f'Klicke links auf {ui("Zahlungen")}, oben auf {ui("Rechnungen")} und dann auf {ui("Neue Rechnung")}.'),
        ('bild', '01-liste.jpg', 'Rechnungsliste mit Knopf Neue Rechnung', P((1100, 86, 149, 40), (697, 14, 109, 34))),
        ('schritt', 2, 'Empfänger wählen', 'Wähle bei <b>Rechnungsempfänger</b> deinen Kunden aus. Mit dem <b>Plus</b> daneben legst du einen neuen Kontakt an. Die Rechnungsnummer steht schon grau im Feld. Lass sie so, und auch das Feld ganz oben links. condooOS vergibt die Nummer beim Speichern.'),
        ('bild', '02-empfaenger.jpg', 'Neue Rechnung mit Nummer und Feld Rechnungsempfänger', P((680, 253, 489, 40), (1177, 253, 36, 36), (122, 253, 533, 40))),
        ('schritt', 3, 'Positionen hinzufügen', f'Klicke bei <b>Positionen</b> auf {ui("Posten auswählen")}. Du siehst alle Produkte mit ihren Preisen. Weitere Zeilen fügst du mit {ui("Position hinzufügen")} hinzu. Das kleine Plus neben der Zeile legt direkt ein neues Produkt an.'),
        ('bild', '03-positionen.jpg', 'Auswahlliste der Posten mit Preisen', P((114, 528, 667, 40), (257, 400, 382, 122), (1060, 413, 161, 32))),
        ('schritt', 4, 'Menge und Betrag prüfen', 'Trage die <b>Menge</b> ein. Mit dem Schalter <b>Steuer</b> legst du fest, ob die Position versteuert wird. Vergleiche den <b>Betrag</b> rechts mit dem Preis, den du ausgewählt hast. Bei Abo-Preisen erscheint zusätzlich die <b>Anzahl der Zahlungen</b>.'),
        ('bild', '04-summe.jpg', 'Position mit Menge, Steuer und Betrag', P((853, 530, 64, 36), (977, 541, 24, 15), (1090, 538, 72, 21))),
        ('schritt', 5, 'Raten, Hinweise und Zahlung', f'Unter <b>Ratenplan</b> teilst du den Betrag mit {ui("Rate hinzufügen")} auf mehrere Termine auf. Bei <b>Zusätzliche Informationen</b> schreibst du einen Hinweis an den Kunden und deine Zahlungsbedingungen. Unter <b>Zahlungsoptionen</b> wählst du, wie online bezahlt werden kann. Dort stehen nur Anbieter, die du verbunden hast. Siehe <a href="../zahlungsanbieter-verbinden/">Zahlungsanbieter verbinden</a>.'),
        ('bild', '05-zahlungsoptionen.jpg', 'Ratenplan, Hinweise und Zahlungsoptionen', P((1081, 155, 140, 32), (122, 458, 505, 206), (708, 484, 505, 173))),
        ('schritt', 6, 'Vorschau ansehen', f'Mit {ui("Vorschau")} siehst du die Rechnung mit deinen Firmendaten, Nummer, Datum und Fälligkeit.'),
        ('bild', '06-vorschau.jpg', 'Dokumentvorschau der Rechnung RE-2026-0001', P((1064, 222, 126, 146), (464, 486, 390, 180))),
        ('schritt', 7, 'Speichern', f'Klicke auf {ui("Änderungen speichern")}. Die Rechnung steht jetzt mit ihrer Nummer in der Liste. Über die drei Punkte öffnest du sie wieder, siehst die Kundenseite oder änderst den Status.'),
        ('bild', '07-menue.jpg', 'Gespeicherte Rechnung in der Liste mit geöffnetem Menü', P((1208, 319, 32, 32), (98, 310, 900, 50), (1003, 355, 236, 314))),
        ('hinweis', 'Ganz oben links keinen eigenen Namen eintragen: Was dort steht, sieht dein Kunde als <b>Rechnungsnummer</b>.'),
    ],
    faq=[
        ('Wie bekommt mein Kunde die Rechnung?', 'Du schickst ihm den Link zur Rechnung. Schritt für Schritt steht das unter <a href="../rechnung-senden/">Rechnung senden</a>.'),
        ('Der Betrag passt nicht zum ausgewählten Preis.', 'Hat ein Produkt mehrere Preise, vergleiche den Betrag rechts in der Zeile immer mit deiner Auswahl. Stimmt er nicht, lege für diesen Preis ein eigenes Produkt an und gib unserem Support Bescheid.'),
        ('Bei „USt.“ steht 0,00 €. Fehlt die Steuer?', 'Ist die Steuer schon im Preis enthalten, weist condooOS sie erst auf der fertigen Rechnung aus. Prüfe das vor dem Senden auf der Kundenseite.'),
        ('Ich finde meinen Kunden über die Suche nicht.', 'Lass das Suchfeld leer, warte kurz und wähle den Kunden direkt aus der Liste.'),
        ('Wie storniere ich eine Rechnung?', 'Setze den Status auf „Nichtig“. So bleibt sie nachvollziehbar in der Liste.'),
    ],
    weiter=[('rechnung-senden/', 'Danach', 'Rechnung an den Kunden senden'),
            ('rechnungsdesign/', 'Passt dazu', 'Das Design deiner Rechnungen')],
))

# ---------------------------------------------------------------- Angebot
ARTIKEL.append(dict(K,
    ordner='angebot-erstellen', kurz='Angebot erstellen',
    seitentitel='Ein Angebot in condooOS erstellen und den Status verfolgen',
    titel='Ein <span>Angebot</span> erstellen',
    beschreibung='So erstellst du in condooOS ein Angebot für einen Kunden: Angebotsnummern einrichten, Empfänger und Positionen wählen, speichern.',
    lead='Angebote funktionieren wie Rechnungen, nur bevor der Kunde Ja gesagt hat. Du siehst jederzeit, welche offen, angenommen oder abgelehnt sind.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Zahlungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Angebote öffnen', f'Klicke links auf {ui("Zahlungen")} und oben auf {ui("Quotes")}. So heißen die Angebote im Menü. Beim ersten Mal klickst du zuerst auf das Symbol mit den zwei Reglern.'),
        ('bild', '01-liste.jpg', 'Angebotsliste mit Symbol für die Nummerierung', P((912, 86, 40, 40), (927, 14, 67, 34))),
        ('schritt', 2, 'Einmalig: Angebotsnummern einrichten', f'Schalte die Nummerierung rechts oben ein und trage ein <b>Präfix</b> ein, zum Beispiel <b>AN</b>. Darunter siehst du die nächste Nummer. Klicke auf {ui("Nummerierung speichern")}. Das machst du nur einmal.'),
        ('bild', '02-nummern.jpg', 'Angebotsnummerierung mit Präfix AN', P((1212, 28, 40, 27), (764, 195, 148, 40), (764, 395, 304, 22), (1016, 648, 232, 40))),
        ('schritt', 3, 'Angebot ausfüllen', f'Klicke auf {ui("Neues Angebot")}. Wähle bei <b>Rechnungsempfänger</b> deinen Kunden und bei <b>Positionen</b> dein Produkt. Die Angebotsnummer lässt du, wie sie ist.'),
        ('bild', '03-angebot.jpg', 'Angebot mit Empfänger und einer Position über 690 Euro', P((680, 253, 489, 40), (114, 528, 667, 40), (122, 253, 533, 40))),
        ('schritt', 4, 'Neues Produkt direkt anlegen', f'Gibt es das Produkt noch nicht, klicke auf das kleine <b>Plus</b> neben der Position. Es öffnet sich das Fenster <b>Neues Produkt hinzufügen</b>. Nach {ui("Produkt erstellen")} kannst du es im Angebot verwenden.'),
        ('bild', '04-produkt-direkt.jpg', 'Fenster Neues Produkt hinzufügen aus dem Angebot heraus', P((768, 283, 473, 40), (1016, 640, 232, 48))),
        ('schritt', 5, 'Speichern', f'Klicke auf {ui("Änderungen speichern")}. Das Angebot steht als Entwurf in der Liste. Über die drei Punkte öffnest du es wieder, siehst die Kundenseite oder änderst den Status.'),
        ('bild', '05-menue.jpg', 'Gespeichertes Angebot AN-2026-0001 mit geöffnetem Menü', P((1208, 319, 32, 32), (98, 310, 900, 50), (1003, 355, 236, 346))),
        ('hinweis', 'Ganz oben links keinen eigenen Namen eintragen: Was dort steht, sieht dein Kunde als Nummer des Angebots.'),
    ],
    faq=[
        ('Wird das Angebot beim Speichern verschickt?', 'Nein. Es ist zunächst ein Entwurf. Wie es zum Kunden kommt, steht unter <a href="../angebot-senden/">Angebot senden</a>.'),
        ('Kann ich aus einem Angebot eine Rechnung machen?', 'Ja, sogar automatisch, sobald der Kunde annimmt. So geht’s: <a href="../angebot-wird-rechnung/">Angebot wird Rechnung</a>.'),
        ('Kann ich das Aussehen ändern?', 'Ja. Angebote nutzen dieselben Stile wie Rechnungen. Siehe <a href="../rechnungsdesign/">Rechnungsdesign auswählen</a>.'),
    ],
    weiter=[('angebot-senden/', 'Danach', 'Angebot senden und annehmen lassen'), ('angebot-wird-rechnung/', 'Passt dazu', 'Angebot wird Rechnung')],
))

# ---------------------------------------------------------------- Überblick
ARTIKEL.append(dict(K,
    ordner='zahlungen-ueberblick', kurz='Transaktionen im Blick',
    seitentitel='Transaktionen, Rückbuchungen und Abgleich in condooOS',
    titel='<span>Transaktionen</span> im Blick',
    beschreibung='So findest du in condooOS alle Zahlungen, Rückbuchungen (Disputes) und den Abgleich mit Gebühren und Auszahlungen, mit CSV-Export für die Buchhaltung.',
    lead='Was ist reingekommen? Gab es Rückbuchungen? Was hat der Zahlungsanbieter abgezogen? Diese Ansichten geben dir die Antwort.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Zahlungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Transaktionen öffnen', f'Klicke links auf {ui("Zahlungen")} und oben auf {ui("Transaktionen")}. Oben siehst du den <b>Gesamtumsatz</b>, die Zahl der erfolgreichen Zahlungen und den Durchschnitt pro Zahlung.'),
        ('bild', '01-transaktionen.jpg', 'Transaktionen mit Kennzahlen', P((374, 14, 119, 34), (98, 157, 1150, 148))),
        ('schritt', 2, 'Zahlung finden und exportieren', f'Darunter steht jede einzelne Zahlung mit Datum, Rechnung, Kunde, Betrag, Zahlungsart und Status. Über das Suchfeld findest du eine bestimmte. Mit {ui("CSV exportieren")} lädst du alles für deine Buchhaltung herunter.'),
        ('bild', '01-transaktionen.jpg', 'Suche und CSV-Export bei den Transaktionen', P((1098, 86, 151, 40), (102, 331, 383, 39), (98, 387, 1150, 136))),
        ('schritt', 3, 'Rückbuchungen (Disputes)', f'Klicke oben auf {ui("Disputes")}. Hier stehen Rückbuchungen, die dein Zahlungsanbieter meldet, und welche Rechnung betroffen ist. Den Fall selbst klärst du beim Anbieter. Zurück kommst du über {ui("Zahlungen")} im Menü links.'),
        ('bild', '02-disputes.jpg', 'Seite Disputes ohne offene Fälle', P((98, 157, 1150, 64))),
        ('schritt', 4, 'Abgleich (Reconciliation)', f'Unter {ui("Reconciliation")} stehen für die letzten 30 Tage Umsatz, Gebühren, Netto-Betrag, Erstattungen und Auszahlungen. So vergleichst du schnell mit deinem Kontoauszug.'),
        ('bild', '03-abgleich.jpg', 'Seite Reconciliation für die letzten 30 Tage', P((98, 157, 1150, 64))),
        ('hinweis', 'Damit hier Zahlungen auftauchen, muss ein Zahlungsanbieter verbunden sein. Wie das geht, steht unter <a href="../zahlungsanbieter-verbinden/">Zahlungsanbieter verbinden</a>.'),
    ],
    faq=[
        ('Warum sehe ich keine Zahlungen?', 'Entweder ist noch kein Zahlungsanbieter verbunden oder es wurde noch nichts bezahlt. Kommt das Geld per Überweisung, markierst du die Rechnung von Hand als bezahlt.'),
        ('Warum steht da ein Dollar-Zeichen?', 'Die Währung kommt aus deinen Kontoeinstellungen. Wie du sie änderst, steht unter <a href="../firmendaten-hinterlegen/">Firmendaten hinterlegen</a>.'),
        ('Wo finde ich laufende Abos?', 'Im eigenen Reiter daneben. Siehe <a href="../abonnements/">Abos verkaufen und verwalten</a>.'),
    ],
    weiter=[('abonnements/', 'Passt dazu', 'Abos verkaufen und verwalten'), ('zahlungsanbieter-verbinden/', 'Vorher', 'Zahlungsanbieter verbinden')],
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
