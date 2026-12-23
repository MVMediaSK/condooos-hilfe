"""Kategorie „Konto & Einstellungen“ – Wallet-Anleitungen für Nutzer.
Neu bauen: python3 werkzeug/wallet.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='konto', kat_name='Einstellungen')
ARTIKEL = []
WEG = '<span class="ui">Einstellungen</span> › <span class="ui">Abrechnung &amp; Sicherheit</span> › <span class="ui">Wallet</span>'
INKLUSIVE = ('tipp', '<b>Jeden Monat Guthaben von uns:</b> Je nach Plan sind im Schnitt 10 € im Monat schon dabei. Erst wenn du mehr verbrauchst, bezahlst du den Rest aus deinem eigenen Guthaben. Was du vom Monatsguthaben nicht verbrauchst, verfällt, sobald sich dein Plan verlängert. Es wird nicht in den nächsten Monat mitgenommen. <a href="../kosten-erklaert/">Warum es Grundgebühr und Verbrauch gibt</a>')

ARTIKEL.append(dict(K,
    ordner='karte-hinterlegen', kurz='Karte hinterlegen',
    seitentitel='Karte oder Zahlungsmethode in condooOS hinterlegen',
    titel='Deine <span>Karte hinterlegen</span>',
    beschreibung='So speicherst du deine Karte im Wallet von condooOS, damit E-Mails, SMS, Telefon und KI ohne Unterbrechung laufen.',
    lead='Manches in condooOS kostet nach Verbrauch, zum Beispiel E-Mails, SMS, Telefon und KI. Mit einer hinterlegten Karte kannst du dein Guthaben jederzeit aufladen und alles ohne Unterbrechung nutzen.',
    pills=['⏱ ca. 2 Minuten', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        INKLUSIVE,
        ('schritt', 1, 'Wallet öffnen', f'Gehe zu {WEG}. Das Wallet ist dein Guthabenkonto in condooOS.'),
        ('bild', '01-wallet.jpg', 'Menü Abrechnung und Sicherheit mit dem Punkt Wallet', P((756, 113, 238, 36), (747, 15, 188, 32))),
        ('schritt', 2, 'Methode hinzufügen', 'Klicke rechts bei <b>Zahlungsmethoden</b> auf <span class="ui">Methode hinzufügen</span>.'),
        ('bild', '02-methode.jpg', 'Knopf Methode hinzufügen im Wallet', P((1049, 269, 172, 40))),
        ('schritt', 3, 'Kartendaten eintragen', 'Trage den Namen auf der Karte, die Kartennummer, das Ablaufdatum und den Sicherheitscode ein. Klicke dann unten auf <span class="ui">Änderungen speichern</span>. Die unteren Felder mit „Optional“ kannst du leer lassen.'),
        ('bild', '03-karte.jpg', 'Felder für Kartennummer, Ablaufdatum und Sicherheitscode', P((781, 230, 447, 123), (1016, 640, 232, 48))),
    ],
    faq=[
        ('Sind meine Kartendaten sicher?', 'Ja. Der Zahlungsdienst Stripe verarbeitet sie. condooOS speichert deine vollständigen Kartendaten nicht auf den eigenen Servern.'),
        ('Wird mein Guthaben dadurch aufgeladen?', 'Nein, die Karte ist erst einmal nur gespeichert. Du lädst danach <a href="../wallet-aufladen/">selbst auf</a> oder schaltest die <a href="../automatisch-aufladen/">automatische Aufladung</a> ein.'),
        ('Muss ich überhaupt etwas zahlen?', 'Nicht extra, solange dein Verbrauch im monatlichen Guthaben deines Plans bleibt. Das sind je nach Plan im Schnitt 10 €. Erst darüber hinaus brauchst du eigenes Guthaben.'),
    ],
    weiter=[('wallet-aufladen/', 'Nächster Schritt', 'Wallet aufladen'),
            ('automatisch-aufladen/', 'Passt dazu', 'Wallet automatisch aufladen')],
))

ARTIKEL.append(dict(K,
    ordner='wallet-aufladen', kurz='Wallet aufladen',
    seitentitel='Das Wallet in condooOS aufladen',
    titel='Dein <span>Wallet aufladen</span>',
    beschreibung='So zahlst du einmalig Guthaben in dein condooOS-Wallet ein: mit gespeicherter Karte, per Bank oder mit Klarna.',
    lead='Du verbrauchst mehr, als in deinem Plan enthalten ist? Dann lädst du mit wenigen Klicks Guthaben nach.',
    pills=['⏱ ca. 2 Minuten', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        INKLUSIVE,
        ('schritt', 1, 'Guthaben prüfen', f'Gehe zu {WEG}. Links siehst du, wie viel Guthaben du noch hast.'),
        ('bild', '01-guthaben.jpg', 'Aktuelles Guthaben im Wallet', P((98, 253, 557, 316))),
        ('schritt', 2, 'Betrag eintragen', 'Scrolle nach unten zu <b>Einmalige Einzahlung</b> und trage ein, wie viel du aufladen möchtest.'),
        ('bild', '02-betrag.jpg', 'Feld für den Einzahlungsbetrag', P((122, 545, 611, 48))),
        ('schritt', 3, 'Einzahlen', 'Wähle deine gespeicherte Karte aus und klicke auf <span class="ui">Jetzt einzahlen</span>. Oder nimm den Knopf <span class="ui">Karte / Bank / Klarna</span> darunter, wenn du anders bezahlen möchtest.'),
        ('bild', '03-einzahlen.jpg', 'Zahlungsmethode auswählen und Jetzt einzahlen', P((1037, 489, 176, 104), (757, 545, 256, 48))),
    ],
    faq=[
        ('Warum ist „Jetzt einzahlen“ blass?', 'Du hast noch keine Karte gespeichert oder ausgewählt. So geht’s: <a href="../karte-hinterlegen/">Karte hinterlegen</a>.'),
        ('Wann ist das Guthaben da?', 'Zahlungen per Bank werden erst später gutgeschrieben. Wenn es eilt, nimm am besten eine Karte.'),
        ('Welches Guthaben wird zuerst verbraucht?', 'Zuerst das Guthaben, das du von uns bekommst. Danach das, was du selbst aufgeladen hast.'),
        ('Was passiert, wenn das Wallet leer ist?', 'Dann können zum Beispiel E-Mails oder Anrufe stehen bleiben. Am sichersten ist die <a href="../automatisch-aufladen/">automatische Aufladung</a>.'),
    ],
    weiter=[('karte-hinterlegen/', 'Vorher', 'Deine Karte hinterlegen'),
            ('automatisch-aufladen/', 'Nächster Schritt', 'Wallet automatisch aufladen')],
))

ARTIKEL.append(dict(K,
    ordner='automatisch-aufladen', kurz='Automatisch aufladen',
    seitentitel='Das Wallet in condooOS automatisch aufladen',
    titel='Wallet <span>automatisch aufladen</span>',
    beschreibung='Automatische Aufladung in condooOS einrichten: Mindestguthaben und Betrag festlegen, damit E-Mails, SMS und KI nie stehen bleiben.',
    lead='Nichts ist ärgerlicher, als wenn mitten in einer Kampagne das Guthaben ausgeht. Mit der automatischen Aufladung passiert das nicht.',
    pills=['⏱ ca. 2 Minuten', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        INKLUSIVE,
        ('html', '<p>Voraussetzung: Du hast schon <a href="../karte-hinterlegen/">eine Karte hinterlegt</a>.</p>'),
        ('schritt', 1, 'Beträge festlegen', f'Gehe zu {WEG} und scrolle zu <b>Einstellungen für autom. Aufladung</b>. Trage <b>Mindestguthaben</b> und <b>Aufladebetrag</b> ein. In unserem Beispiel gilt: Fällt das Guthaben unter 5 €, werden 20 € aufgeladen.'),
        ('bild', '01-betraege.jpg', 'Mindestguthaben 5 Euro und Aufladebetrag 20 Euro', P((122, 244, 353, 44), (491, 244, 353, 44))),
        ('schritt', 2, 'Karte wählen und einschalten', 'Wähle rechts deine Karte aus. Schalte dann den Schalter oben rechts im selben Kasten ein.'),
        ('bild', '02-einschalten.jpg', 'Zahlungsmethode und Schalter für die automatische Aufladung', P((1187, 111, 36, 24), (860, 244, 353, 44))),
        ('schritt', 3, 'Speichern', 'Scrolle nach oben und klicke auf <span class="ui">Änderungen speichern</span>. Ohne diesen Klick ist die Aufladung nicht aktiv.'),
        ('bild', '03-speichern.jpg', 'Knopf Änderungen speichern', P((1057, 86, 181, 40))),
    ],
    faq=[
        ('Welche Beträge sind sinnvoll?', 'Für den Anfang reichen kleine Beträge wie im Beispiel. Verschickst du viele E-Mails oder SMS auf einmal, wähle beides etwas höher.'),
        ('Wird jeden Monat etwas abgebucht?', 'Nein. Aufgeladen wird nur, wenn dein Guthaben unter dein Mindestguthaben fällt.'),
        ('Kann ich das wieder abschalten?', 'Ja, jederzeit. Schalter ausmachen und oben auf <b>Änderungen speichern</b> klicken.'),
    ],
    weiter=[('karte-hinterlegen/', 'Vorher', 'Deine Karte hinterlegen'),
            ('ausgaben-ansehen/', 'Passt dazu', 'Ausgaben und Preise ansehen')],
))

ARTIKEL.append(dict(K,
    ordner='ausgaben-ansehen', kurz='Ausgaben ansehen',
    seitentitel='Ausgaben und Nutzungspreise in condooOS ansehen',
    titel='<span>Ausgaben und Preise</span> ansehen',
    beschreibung='Wofür wird mein Guthaben verbraucht? So siehst du in condooOS deine täglichen Ausgaben und die Preise für E-Mails, SMS, Telefon und KI.',
    lead='Du möchtest wissen, wohin dein Guthaben geht? Im Wallet siehst du jeden Tag genau, was verbraucht wurde und was die einzelnen Dinge kosten.',
    pills=['⏱ ca. 2 Minuten', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        INKLUSIVE,
        ('schritt', 1, 'Guthaben verstehen', f'Gehe zu {WEG}. Unter der großen Zahl stehen zwei Werte. <b>Bezahlt</b> hast du selbst aufgeladen. <b>Guthaben</b> bekommst du von uns.'),
        ('bild', '01-guthaben.jpg', 'Bezahltes und geschenktes Guthaben im Wallet', P((280, 340, 196, 132))),
        ('schritt', 2, 'Ausgaben pro Tag', 'Klicke oben auf den Reiter <span class="ui">Ausgaben</span> und scrolle zu <b>Ausgabendetails</b>. Dort steht für jeden Tag, wie viel verbraucht wurde. Rechts kannst du einen Monat oder eigenen Zeitraum wählen.'),
        ('bild', '02-ausgaben.jpg', 'Tabelle mit den Ausgaben pro Tag', P((986, 220, 235, 29), (98, 307, 1139, 405))),
        ('schritt', 3, 'Preise nachsehen', 'Klicke auf den Reiter <span class="ui">Nutzungstarife</span>. Öffne eine Gruppe oder tippe in die Suche, zum Beispiel „SMS“.'),
        ('bild', '03-tarife.jpg', 'Reiter Nutzungstarife mit Suche', P((688, 339, 224, 32), (437, 162, 166, 28), (98, 401, 1139, 57))),
    ],
    faq=[
        ('Warum stehen die Preise in Dollar?', 'Die Nutzungspreise werden in US-Dollar berechnet. Abgezogen wird in Euro, zum Kurs des Tages.'),
        ('Gibt es die Preise auch auf einen Blick?', 'Ja, auf <a href="https://condoo.io/gebuehren/">condoo.io/gebuehren</a> findest du eine Übersicht mit Rechner.'),
        ('Wo sehe ich einzelne Buchungen?', 'Im Reiter <b>Guthaben &amp; Aufladung</b> ganz unten bei <b>Letzte Aktivitäten</b>. Dort kannst du nach Aufladungen, Kosten und Gutschriften filtern.'),
    ],
    weiter=[('wallet-aufladen/', 'Passt dazu', 'Dein Wallet aufladen'),
            ('automatisch-aufladen/', 'Mehr dazu', 'Wallet automatisch aufladen')],
))

ARTIKEL.append(dict(K,
    ordner='abo-rechnungen', kurz='Abo & Rechnungen',
    seitentitel='Dein condooOS-Abo und deine Rechnungen finden',
    titel='Dein <span>Abo und deine Rechnungen</span>',
    beschreibung='Welchen Plan habe ich, seit wann läuft er und wo stehen meine Zahlungen? So findest du dein condooOS-Abo und deinen Rechnungsverlauf.',
    lead='Welchen Plan habe ich? Mit welcher Karte wird bezahlt? Und wo sind meine Rechnungen? Das alles steht auf einer einzigen Seite.',
    pills=['⏱ ca. 2 Minuten', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        ('schritt', 1, 'Abrechnung öffnen', 'Gehe zu <span class="ui">Einstellungen</span>, fahre oben auf <span class="ui">Abrechnung &amp; Sicherheit</span> und klicke auf <span class="ui">Abrechnung</span>.'),
        ('bild', '01-menue.jpg', 'Menü Abrechnung und Sicherheit mit dem Punkt Abrechnung', P((756, 74, 238, 36), (747, 15, 188, 32))),
        ('schritt', 2, 'Deinen Plan ansehen', 'Links steht dein <b>Abonnement-Plan</b> mit Name und Preis. Darunter siehst du, ob er aktiv ist und seit wann. Den Preis haben wir im Bild unkenntlich gemacht.'),
        ('bild', '02-plan.jpg', 'Abonnement-Plan mit Status und Startdatum', P((98, 157, 758, 299))),
        ('schritt', 3, 'Karte für das Abo hinterlegen', 'Klicke rechts bei <b>Zahlungsmethoden</b> auf das Plus. Trage deine Karte ein und klicke auf <span class="ui">Änderungen speichern</span>.'),
        ('bild', '03-karte.jpg', 'Fenster Methode hinzufügen', P((1016, 640, 232, 48), (764, 304, 481, 287))),
        ('schritt', 4, 'Rechnungsverlauf ansehen', 'Unten steht der <b>Rechnungsverlauf</b>. Zu jedem Eintrag siehst du Zeitpunkt, Details, Typ und Betrag. In einem neuen Konto ist die Liste noch leer.'),
        ('bild', '04-rechnungen.jpg', 'Rechnungsverlauf in den Abrechnungseinstellungen', P((98, 490, 1150, 89))),
        ('html', '''  <h2>Abo oder Wallet: Was steht wo?</h2>
  <p>Auf der Seite <b>Abrechnung</b> geht es um deinen festen Monats- oder Jahrespreis. Was E-Mails, SMS, Telefon und KI nach Verbrauch kosten, steht im <b>Wallet</b>. Warum das getrennt ist, erklären wir dir unter <a href="../kosten-erklaert/">Warum zahle ich für E-Mails extra?</a>.</p>'''),
    ],
    faq=[
        ('Wo finde ich die Rechnungen, die ich meinen Kunden schreibe?', 'Die stehen im Menü <b>Zahlungen</b> unter <b>Rechnungen</b>. Wie das geht, liest du unter <a href="../rechnung-erstellen/">Rechnung erstellen</a>.'),
        ('Kann ich mein Abo jederzeit kündigen?', 'Ja, zum Ende des laufenden Abrechnungszeitraums: bei monatlicher Zahlung zum Ende deines Abo-Monats, bei jährlicher Zahlung zum Ende deines Abo-Jahres.'),
        ('Was kosten die Pläne im Moment?', 'Die aktuellen Preise stehen immer auf <a href="https://condoo.io/preise/">condoo.io/preise</a>.'),
    ],
    weiter=[('kosten-erklaert/', 'Passt dazu', 'Warum zahle ich für E-Mails extra?'),
            ('ausgaben-ansehen/', 'Mehr dazu', 'Ausgaben und Preise ansehen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
