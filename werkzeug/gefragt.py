"""Oft gefragte Themen: Termin abgesagt, wiederkehrende Aufgaben, Visitenkarte, Fehlersuche.
Neu bauen: python3 werkzeug/gefragt.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
PRAXIS = dict(kat_id='praxis', kat_name='Automationen in der Praxis')
LIVE = f'Verbinde die Kästen von oben nach unten, bis oben das grüne Häkchen erscheint. Klicke auf den Pfeil neben dem Speichern-Symbol und auf {ui("Save &amp; Publish Live")}.'
ARTIKEL = []

ARTIKEL.append(dict(PRAXIS,
    ordner='termin-abgesagt', kurz='Nach einer Absage neuen Termin anbieten',
    seitentitel='Nach einer Terminabsage automatisch neuen Termin anbieten – condooOS',
    titel='Termin abgesagt? <span>Automatisch neu anbieten</span>',
    beschreibung='Sagt jemand seinen Termin ab, schickt condooOS automatisch eine freundliche E-Mail mit dem Link zu einem neuen Termin.',
    lead='Eine Absage heißt selten „kein Interesse“. Meist passt nur die Zeit nicht. Mit drei Kästen bekommt jeder, der absagt, sofort den Link zu einem neuen Termin.',
    pills=pills(5, 'Automatisierungen'),
    inhalt=[
        ('schritt', 1, 'Auslöser: Terminstatus geändert', f'Lege eine neue Automatisierung an, klicke auf {ui("Trigger auswählen")} und wähle {ui("Terminstatus geändert")}. Wähle deinen Kalender. Setze bei <b>Buchungsstatus</b> nur den Haken bei „Cancelled“. Das heißt: abgesagt. Klicke auf {ui("Speichern")}.'),
        ('bild', '01-status.jpg', 'Auslöser Terminstatus geändert mit Haken bei Cancelled', P((925, 471, 306, 32), (925, 323, 320, 40), (16, 276, 287, 42))),
        ('schritt', 2, 'Tag wieder entfernen', f'Vergibst du bei jeder Buchung einen Tag wie „Erstgespräch gebucht“, muss er jetzt wieder weg. Sonst denken deine anderen Abläufe, der Termin steht noch. Füge dazu {ui("Tag entfernen")} hinzu und wähle den Tag. Arbeitest du nicht mit so einem Tag, lässt du diesen Schritt einfach aus.'),
        ('bild', '02-tag.jpg', 'Schritt Tag entfernen mit dem Tag Erstgespräch gebucht', P((925, 338, 240, 40), (16, 276, 287, 42))),
        ('schritt', 3, 'Neuen Termin anbieten', f'Füge {ui("E-Mail senden")} hinzu und wähle weiter oben deine Opt-in-Liste. Schreib kurz und ohne Vorwurf. Den Buchungslink setzt du über {ui("Merge-Felder")} › {ui("Kalender")} ein. Klicke auf {ui("Speichern")}.'),
        ('bild', '03-email.jpg', 'E-Mail mit neuem Buchungslink', P((925, 334, 320, 256), (925, 245, 320, 32))),
        ('schritt', 4, 'Verbinden und live schalten', LIVE),
        ('bild', '04-live.jpg', 'Fertiger Ablauf mit drei Kästen und Speichern-Menü', P((1014, 106, 252, 40), (640, 86, 321, 604), (1234, 8, 34, 40))),
        ('tipp', 'Der Ablauf startet auch, wenn du den Termin selbst löschst oder auf „Cancelled“ stellst. Willst du dem Kunden dann lieber persönlich schreiben, schalte die Automatisierung vorher kurz aus.'),
    ],
    faq=[
        ('Und wenn jemand einfach nicht erscheint?', 'Dafür gibt es den Status „No Show“. So geht es: <a href="../termin-verpasst/">Verpassten Termin automatisch neu anbieten</a>.'),
        ('Startet der Ablauf auch, wenn jemand den Termin nur verschiebt?', 'Nein. Fürs Verschieben gibt es einen eigenen Auslöser: <b>Termin verschoben</b>.'),
        ('Kann ich vor der E-Mail etwas warten?', 'Ja. Füge zwischen Auslöser und E-Mail den Schritt <b>Warten</b> aus dem Reiter Logik ein, zum Beispiel mit einer Stunde.'),
    ],
    weiter=[('termin-verpasst/', 'Passt dazu', 'Verpassten Termin neu anbieten'), ('anfrage-komplett/', 'Das ganze Paket', 'Neue Anfrage komplett automatisieren')],
))

ARTIKEL.append(dict(PRAXIS,
    ordner='wiederkehrende-aufgaben', kurz='Wiederkehrende Aufgaben automatisch anlegen',
    seitentitel='Wiederkehrende Aufgaben automatisch anlegen – condooOS',
    titel='Wiederkehrende Aufgaben <span>automatisch anlegen</span>',
    beschreibung='Jeden Montag um 9 Uhr eine Checkliste fürs Team: So legt condooOS Aufgaben nach Zeitplan automatisch als Ticket an und sagt allen Bescheid.',
    lead='Jeden Montag offene Anfragen prüfen, jeden Monatsersten Rechnungen schreiben: Solche Dinge vergisst man leicht. Lass condooOS die Aufgabe zur festen Zeit selbst anlegen und dein Team erinnern.',
    pills=pills(5, 'Automatisierungen'),
    inhalt=[
        ('schritt', 1, 'Auslöser: Schedule', f'Lege eine neue Automatisierung an, klicke auf {ui("Trigger auswählen")} und wähle {ui("Schedule")}. Das heißt: Zeitplan. Bei <b>Frequency</b> stellst du ein, wie oft es losgeht: <b>Every day</b> (jeden Tag), <b>Selected weekdays</b> (bestimmte Wochentage), <b>Selected days of the month</b> (bestimmte Tage im Monat) oder <b>Every N minutes</b> (alle paar Minuten).'),
        ('bild', '01-zeitplan.jpg', 'Auslöser Schedule mit Auswahl Selected weekdays', P((925, 318, 320, 40), (16, 357, 287, 42))),
        ('schritt', 2, 'Tag und Uhrzeit wählen', f'Trage bei <b>Time</b> die Uhrzeit ein. Bei <b>Days</b> lässt du nur die Tage angehakt, die du brauchst, hier „Mon“ für Montag. Das Feld <b>Timezone</b> bleibt leer, dann gilt die Zeitzone deines Kontos. Klicke auf {ui("Speichern")}.'),
        ('bild', '02-tage.jpg', 'Uhrzeit 9 Uhr und nur Montag ausgewählt', P((925, 486, 320, 60), (925, 402, 320, 40), (1095, 664, 170, 40))),
        ('schritt', 3, 'Aufgabe als Ticket anlegen', f'Füge aus {ui("Aktionen")} den Schritt {ui("Ticket erstellen")} hinzu. Wähle Board und Phase. In den Betreff kommt die Aufgabe, in die Beschreibung deine Checkliste. Weiter unten kannst du die Aufgabe einer Person zuweisen.'),
        ('bild', '03-ticket.jpg', 'Ticket mit Betreff und Checkliste in der Beschreibung', P((925, 494, 320, 96), (925, 154, 320, 40), (925, 238, 320, 40), (925, 366, 320, 40))),
        ('schritt', 4, 'Team Bescheid geben', f'Füge {ui("Benachrichtigung senden")} hinzu. Wähle bei <b>Senden an</b> „Alle mit Zugang“ und schreib Titel und Nachricht. Benutze hier keine Platzhalter wie den Vornamen: Bei einem Zeitplan gibt es keinen Kontakt, dessen Name eingesetzt werden könnte.'),
        ('bild', '04-nachricht.jpg', 'Benachrichtigung an alle im Team', P((925, 558, 320, 64), (925, 310, 320, 40), (925, 426, 320, 40))),
        ('schritt', 5, 'Verbinden und live schalten', LIVE + ' Ab jetzt läuft die Uhr. Als Entwurf passiert nichts.'),
        ('bild', '05-live.jpg', 'Fertiger Ablauf mit Zeitplan, Ticket und Benachrichtigung', P((1014, 106, 252, 40), (636, 86, 328, 604), (1234, 8, 34, 40))),
        ('tipp', 'Stell die Uhrzeit für den ersten Versuch auf „in fünf Minuten“ und den Tag auf heute. So siehst du sofort, ob alles klappt. Danach stellst du die richtige Zeit ein.'),
    ],
    faq=[
        ('Kann ich damit Geburtstagsgrüße verschicken?', 'Nein. Der Zeitplan kennt keinen einzelnen Kontakt, er startet nur zur festen Uhrzeit. Er ist für Aufgaben und Erinnerungen im eigenen Team gedacht.'),
        ('Kann ich so regelmäßig einen Newsletter senden?', 'Dafür nimmst du einen Broadcast und planst ihn: <a href="../newsletter-versenden/">Einen Newsletter versenden</a>.'),
        ('Wo finde ich die angelegten Aufgaben?', 'Auf deinem Ticket-Board. Wie du damit arbeitest, steht unter <a href="../tickets-bearbeiten/">Tickets bearbeiten und lösen</a>.'),
        ('Wie stoppe ich das wieder?', 'Stell die Automatisierung in der Übersicht mit dem Schalter auf Entwurf.'),
    ],
    weiter=[('ticket-board/', 'Vorher', 'Dein Ticket-Board einrichten'), ('automatisierung-laeuft-nicht/', 'Falls es hakt', 'Automatisierung läuft nicht: Fehler finden')],
))

ARTIKEL.append(dict(kat_id='crm', kat_name='Kontakte',
    ordner='visitenkarte-scannen', kurz='Visitenkarte scannen',
    seitentitel='Visitenkarte scannen und als Kontakt speichern – condooOS',
    titel='Visitenkarte scannen <span>statt abtippen</span>',
    beschreibung='Foto von der Visitenkarte machen, condooOS liest Name, Firma, Telefon und E-Mail aus und legt den Kontakt an. So geht es Schritt für Schritt.',
    lead='Zurück von der Messe mit einem Stapel Visitenkarten? Fotografiere sie einfach. condooOS liest alles aus und legt den Kontakt für dich an. Das dauert nur ein paar Sekunden pro Karte.',
    pills=pills(2, 'Kontakte'),
    inhalt=[
        ('schritt', 1, 'Scanner öffnen', f'Klicke links auf {ui("Kontakte")} und oben auf {ui("Visitenkarte scannen")}.'),
        ('bild', '01-start.jpg', 'Kontaktliste mit dem Knopf Visitenkarte scannen', P((924, 80, 173, 40))),
        ('schritt', 2, 'Foto auswählen oder aufnehmen', f'Mit {ui("Kamera")} fotografierst du die Karte direkt, das ist am Handy am bequemsten. Mit {ui("Bild auswählen")} nimmst du ein Foto, das du schon hast. Die Karte sollte gerade liegen, gut beleuchtet sein und das Bild ausfüllen.'),
        ('bild', '02-bild.jpg', 'Bild auswählen oder Kamera benutzen', P((510, 424, 159, 40), (677, 424, 93, 40))),
        ('schritt', 3, 'Felder auslesen', f'Du siehst eine Vorschau. Ist die Schrift gut lesbar? Dann klicke auf {ui("Felder extrahieren")}. Das heißt: Angaben herauslesen. Mit dem X im Bild nimmst du ein anderes Foto.'),
        ('bild', '03-auslesen.jpg', 'Vorschau der Visitenkarte mit dem Knopf Felder extrahieren', P((733, 547, 138, 40), (448, 278, 384, 256))),
        ('schritt', 4, 'Prüfen und speichern', f'Nach wenigen Sekunden sind alle Felder ausgefüllt. Vergleiche vor allem <b>E-Mail</b> und <b>Telefonnummer</b> mit der Karte, dort fällt ein falsches Zeichen besonders ins Gewicht. Du kannst jedes Feld ändern. Klicke dann auf {ui("Kontakt speichern")}.'),
        ('bild', '04-pruefen.jpg', 'Automatisch ausgefüllte Felder der Visitenkarte', P((731, 602, 140, 40), (409, 222, 462, 348))),
        ('schritt', 5, 'Kontakt ergänzen', 'Der neue Kontakt öffnet sich gleich. Schreib am besten sofort eine kurze <b>Notiz</b>, woher ihr euch kennt, und vergib einen <b>Tag</b> wie „Messe“. Das Foto der Karte liegt beim Kontakt unter <b>Dateien</b>. Schau auch bei <b>Adressen</b> nach und trage die Anschrift nach, falls sie dort fehlt.'),
        ('bild', '05-kontakt.jpg', 'Neuer Kontakt aus der Visitenkarte', P((712, 73, 86, 30), (272, 382, 171, 36), (803, 73, 84, 30), (272, 520, 171, 36))),
        ('hinweis', '<b>Eine Visitenkarte ist keine Erlaubnis für Werbung.</b> Eine persönliche Nachricht zum Gespräch ist in der Regel unproblematisch. Für den Newsletter brauchst du aber eine Einwilligung. Am besten lädst du die Person über ein Formular ein: <a href="../double-opt-in-einrichten/">Double-Opt-in einrichten</a>.'),
    ],
    faq=[
        ('Kann ich mehrere Karten hintereinander scannen?', f'Ja, eine nach der anderen. Speichere zuerst den Kontakt und öffne den Scanner dann erneut.'),
        ('Funktioniert das auch mit einem QR-Code auf der Karte?', 'Ja. Enthält der Code Kontaktdaten, liest condooOS ihn automatisch mit aus.'),
        ('Ich habe schon eine Liste mit Kontakten.', 'Dann geht es mit einer Datei schneller: <a href="../kontakte-importieren/">Kontakte importieren</a>.'),
    ],
    weiter=[('tags-vergeben/', 'Nächster Schritt', 'Tags anlegen und vergeben'), ('kontaktprofil/', 'Passt dazu', 'Die Kontaktseite nutzen')],
))

ARTIKEL.append(dict(kat_id='automation', kat_name='Automatisierungen',
    ordner='automatisierung-laeuft-nicht', kurz='Automatisierung läuft nicht',
    seitentitel='Automatisierung läuft nicht: Fehler finden – condooOS',
    titel='Automatisierung läuft nicht? <span>So findest du den Fehler</span>',
    beschreibung='Deine Automatisierung in condooOS startet nicht oder verschickt keine E-Mail? Diese sechs Prüfungen decken die häufigsten Ursachen auf.',
    lead='Alles gebaut, und nichts passiert? Keine Sorge, fast immer ist es eine Kleinigkeit. Geh diese sechs Punkte der Reihe nach durch. Meist hast du den Fehler nach zwei Minuten.',
    pills=pills(5, 'Automatisierungen'),
    inhalt=[
        ('schritt', 1, 'Ist sie überhaupt live?', f'Klicke links auf {ui("Automatisierungen")} und schau in die Spalte <b>Status</b>. Steht dort „Entwurf“, ist sie ausgeschaltet. Ein Klick auf den Schalter macht sie live. Das ist die häufigste Ursache. Besteht dein Ablauf aus mehreren Automatisierungen, müssen alle live sein.'),
        ('bild', '01-live.jpg', 'Übersicht mit der Spalte Status und Schaltern auf Entwurf', P((524, 361, 92, 20), (524, 262, 60, 24))),
        ('schritt', 2, 'Ist sie gestartet?', 'Klicke rechts in der Zeile auf die <b>Schriftrolle</b>. Das ist der Verlauf. Ist er leer, ist der Startschuss nie gefallen. Dann prüfe den Auslöser: Hast du wirklich dieses Formular ausgefüllt, diesen Kalender gebucht? Und zwar <b>nach</b> dem Einschalten? Was vorher passiert ist, holt die Automatisierung nicht nach.'),
        ('bild', '02-verlauf.jpg', 'Leerer Ausführungsverlauf', P((0, 370, 271, 96), (1170, 9, 97, 26))),
        ('schritt', 3, 'Meldet die Prüfliste etwas?', 'Öffne die Automatisierung. Leuchtet oben ein <b>rotes Ausrufezeichen</b>, klicke darauf. Du siehst jeden Schritt, an dem etwas fehlt. Ein Klick auf den Eintrag führt dich hin. Fehlt eine Verbindungslinie zwischen zwei Kästen, hört der Ablauf dort auf.'),
        ('bild', '03-pruefung.jpg', 'Prüfliste mit offenen Punkten', P((832, 10, 36, 36), (401, 129, 478, 132))),
        ('schritt', 4, 'E-Mail kommt nicht an: Opt-in-Liste', 'Klicke den E-Mail-Schritt an. Bei <b>Opt-in-Liste</b> muss eine Liste stehen, und der Kontakt muss auf genau dieser Liste sein. Am sichersten ist dieselbe Liste wie im Auslöser. Achtung: Fehlt sie, zeigt die Prüfliste das nicht an. Schau außerdem im Spam-Ordner nach.'),
        ('bild', '04-liste.jpg', 'Opt-in-Liste im E-Mail-Schritt', P((925, 526, 320, 40))),
        ('schritt', 5, 'Falscher Weg: Bedingung prüfen', 'Der Ablauf läuft, biegt aber falsch ab? Klicke die Bedingung an. Ist bei <b>Wert</b> wirklich etwas ausgewählt? Stimmt der Tag genau? Dann schau beim Kontakt nach, ob er diesen Tag auch hat. Und prüfe die Linien: „Wahr“ heißt ja, „Falsch“ heißt nein.'),
        ('bild', '05-bedingung.jpg', 'Bedingung mit Eigenschaft, Operator und Wert', P((942, 527, 286, 36), (942, 391, 286, 36), (942, 459, 286, 36))),
        ('schritt', 6, 'Testlauf machen', f'Klicke oben auf den <b>Glaskolben</b>, wähle einen Kontakt und klicke auf {ui("Run test")}. Du siehst Schritt für Schritt, welchen Weg der Kontakt nimmt. Verschickt wird dabei nichts, und Wartezeiten werden übersprungen.'),
        ('bild', '06-test.jpg', 'Testlauf mit Ergebnis je Schritt', P((781, 313, 468, 40), (781, 401, 468, 319))),
        ('html', '  <p><b>Was das Ergebnis bedeutet:</b> <b>OK</b> heißt erledigt. <b>Would send</b> heißt: Diese Nachricht würde verschickt. <b>Skipped</b> heißt: im Test ausgelassen, damit nichts verändert wird. <b>Wait</b> ist eine Wartezeit.</p>'),
        ('tipp', 'Hast du etwas geändert? Dann speichere noch einmal und achte darauf, dass die Automatisierung danach wieder auf „Live“ steht.'),
    ],
    faq=[
        ('Sie wartet schon seit Tagen. Ist das ein Fehler?', 'Meist nicht. Schau im Verlauf nach, bei welchem Schritt der Kontakt steht. Ist es ein Warten-Schritt, läuft es danach von allein weiter.'),
        ('Im Test klappt alles, in echt nicht. Warum?', 'Im Test wird nichts verschickt. In echt braucht jeder Kanal seine Einrichtung, zum Beispiel deine <a href="../eigene-mail-adresse/">eigene Mail-Adresse</a> oder einen <a href="../sms-kanal/">SMS-Kanal</a>. Prüfe auch, ob noch Guthaben im Wallet ist.'),
        ('Ich habe etwas kaputt gemacht. Kann ich zurück?', 'Ja, über die früheren Versionen: <a href="../automatisierung-testen/">Testen, Versionen &amp; Statistik</a>.'),
    ],
    weiter=[('automatisierung-testen/', 'Mehr dazu', 'Testen, Versionen &amp; Statistik'), ('automatisierung-verlauf/', 'Passt dazu', 'Einschalten &amp; Verlauf prüfen')],
))

if __name__ == '__main__':
    for a in ARTIKEL: bauen(a, WURZEL)
