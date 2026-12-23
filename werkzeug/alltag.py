"""Alltagsfragen: Gruppentermine, Kundendaten löschen, Passwort vergessen, Community begrüßen.
Neu bauen: python3 werkzeug/alltag.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(kat_id='kalender', kat_name='Kalender',
    ordner='gruppentermine', kurz='Gruppentermine und Workshops anbieten',
    seitentitel='Gruppentermine und Workshops buchen lassen – condooOS',
    titel='Gruppentermine und <span>Workshops</span> anbieten',
    beschreibung='Mehrere Personen buchen denselben Termin: So legst du einen Gruppentermin mit begrenzten Plätzen, festen Zeiten und Warteliste an.',
    lead='Bei einem normalen Termin ist die Uhrzeit nach einer Buchung weg. Bei einem Kurs oder Workshop sollen aber viele zur gleichen Zeit kommen. Dafür gibt es die Gruppenbuchung: Du legst fest, wie viele Plätze es gibt, und condooOS zählt mit.',
    pills=pills(10, 'Kalender'),
    inhalt=[
        ('schritt', 1, 'Eigenen Kalender anlegen', f'Klicke links auf {ui("Kalender")} und dann auf {ui("Neuer Kalender")}. Gib ihm einen Namen und eine kurze Beschreibung, beides sehen deine Kunden. Unter <b>Teammitglieder</b> schaltest du ein, wer den Workshop leitet.'),
        ('bild', '01-kalender.jpg', 'Kalender Garten-Workshop mit Name, Beschreibung und Teammitgliedern', P((287, 354, 463, 48), (287, 454, 951, 64), (287, 602, 469, 72))),
        ('schritt', 2, 'Terminart hinzufügen', f'Wechsle auf den Reiter {ui("Buchungsarten")} und klicke auf {ui("Typ hinzufügen")}. Trage im Fenster zuerst den Namen ein, zum Beispiel „Hecken richtig schneiden“.'),
        ('bild', '02-typ.jpg', 'Reiter Buchungsarten mit dem Knopf Typ hinzufügen', P((1100, 280, 149, 40), (611, 194, 155, 38))),
        ('schritt', 3, 'Gruppenbuchung wählen', 'Scrolle zu <b>Buchungsart</b>. Dort steht „1-zu-1“. Klicke darauf und wähle <b>Gruppenbuchung</b>: ein Gastgeber, mehrere Teilnehmer.'),
        ('bild', '03-gruppe.jpg', 'Auswahl der Buchungsart mit Gruppenbuchung', P((768, 377, 473, 70))),
        ('html', '  <p><b>Welche Buchungsart passt wofür?</b></p>\n  <ul>\n    <li><b>1-zu-1:</b> Beratung oder Erstgespräch. Eine Person bucht, die Uhrzeit ist weg.</li>\n    <li><b>Gruppenbuchung:</b> Kurs, Workshop, Webinar. Viele Personen, eine Uhrzeit.</li>\n    <li><b>Kollektiv:</b> Mehrere aus deinem Team nehmen gemeinsam teil, ein Kunde bucht.</li>\n    <li><b>Round Robin:</b> Mehrere Kollegen, der Kunde landet bei einem davon.</li>\n    <li><b>Miete:</b> Ein Zeitraum über Tage, etwa für eine Ferienwohnung oder ein Gerät.</li>\n    <li><b>Termin:</b> Eine Veranstaltung mit festem Datum und eigenen Zeiten.</li>\n  </ul>'),
        ('schritt', 4, 'Anzahl der Plätze festlegen', 'Scrolle weiter zu <b>Kapazität pro Slot</b>. Slot heißt Zeitfenster. Trage ein, wie viele Personen höchstens mitmachen können. Wir nehmen 8.'),
        ('bild', '04-plaetze.jpg', 'Feld Kapazität pro Slot mit dem Wert 8', P((754, 326, 500, 76))),
        ('schritt', 5, 'Dauer eintragen', 'Bei <b>Dauer</b> trägst du die Minuten ein, für zwei Stunden also 120. Mit <b>Mindestvorlaufzeit</b> verhinderst du, dass sich jemand fünf Minuten vorher anmeldet: Stell zum Beispiel einen Tag ein.'),
        ('bild', '05-dauer.jpg', 'Dauer 120 Minuten und Mindestvorlaufzeit', P((754, 160, 166, 76), (923, 160, 332, 76))),
        ('schritt', 6, 'Nur die Kurszeiten freigeben', f'Ganz unten stehen die Wochentage. Schalte alle Tage aus, an denen kein Kurs stattfindet. Beim Kurstag trägst du genau die Kurszeit ein, hier Freitag (Friday) von 15 bis 17 Uhr. So gibt es nur eine einzige Startzeit. Klicke auf {ui("Speichern")}.'),
        ('bild', '06-zeiten.jpg', 'Nur Freitag von 15 bis 17 Uhr ist eingeschaltet', P((764, 398, 481, 60), (1016, 648, 232, 40))),
        ('hinweis', f'<b>Kein Termin zu sehen?</b> Der Kalender selbst hat auch Öffnungszeiten, im Reiter {ui("Verfügbarkeit")}. Samstag und Sonntag sind dort am Anfang geschlossen. Findet dein Kurs am Wochenende statt, musst du den Tag an <b>beiden</b> Stellen einschalten.'),
        ('schritt', 7, 'Formular und Warteliste', f'Wechsle auf {ui("Booking rules")}, das sind die Buchungsregeln. Wähle ein <b>Buchungsformular</b>, ohne Formular kann niemand buchen. Schalte <b>Waitlist</b> ein, die Warteliste: Ist der Kurs voll, können sich Leute eintragen. Wird ein Platz frei, wird er für die nächste Person 30 Minuten reserviert. Klicke auf {ui("Änderungen speichern")}.'),
        ('bild', '07-regeln.jpg', 'Buchungsregeln mit Formular und eingeschalteter Warteliste', P((308, 403, 909, 40), (298, 548, 929, 50), (1060, 96, 189, 40))),
        ('schritt', 8, 'Ausprobieren', f'Geh oben auf {ui("Buchungen")}, klicke auf {ui("Neue Buchung")} und melde eine Testperson an. Öffne danach das Buchungsfenster noch einmal: Statt „8 left“ steht jetzt „7 left“, also noch 7 Plätze frei. Die Uhrzeit bleibt buchbar, bis alle Plätze weg sind.'),
        ('bild', '08-buchen.jpg', 'Freitag, 15. Januar, 15 Uhr mit noch 7 freien Plätzen', P((972, 296, 241, 56), (815, 447, 54, 54))),
        ('schritt', 9, 'Teilnehmerliste ansehen', f'Unter {ui("Buchungen")} schaltest du links alle anderen Kalender aus. Übrig bleibt deine Teilnehmerliste. Ein Klick auf einen Namen zeigt E-Mail und Telefonnummer.'),
        ('bild', '09-teilnehmer.jpg', 'Buchungsliste nur mit den Teilnehmern des Workshops', P((543, 285, 706, 98), (277, 218, 226, 68))),
        ('tipp', 'Damit Kunden selbst buchen können, veröffentlichst du den Kalender und teilst den Link oder baust ihn in deine Website ein. So geht es: <a href="../kalender-einbinden/">Kalender teilen &amp; einbinden</a>.'),
    ],
    faq=[
        ('Kann ich für den Workshop Geld nehmen?', 'Ja. Das läuft über das Buchungsformular: Nimm dafür ein <a href="../checkout-formular/">Checkout-Formular</a> mit deinem Produkt. Dann wird beim Buchen gleich bezahlt. Schritt für Schritt: <a href="../termin-bezahlen/">Termine gegen Bezahlung anbieten</a>.'),
        ('Wie erinnere ich alle Teilnehmer?', 'Genau wie bei anderen Terminen, jeder bekommt seine eigene Nachricht: <a href="../termin-erinnerungen/">Termin-Erinnerungen einrichten</a>.'),
        ('Wie ändere ich später die Anzahl der Plätze?', f'Öffne den Kalender, geh auf {ui("Buchungsarten")} und klicke bei der Terminart auf den Stift. Dort änderst du Plätze, Dauer und Zeiten.'),
        ('Der Workshop findet nur einmal statt. Was dann?', f'Dann nimm als Buchungsart <b>Termin</b>. Dort legst du ein festes Datum fest statt eines Wochentags.'),
    ],
    weiter=[('kalender-einbinden/', 'Nächster Schritt', 'Kalender teilen &amp; einbinden'), ('termin-erinnerungen/', 'Passt dazu', 'Termin-Erinnerungen einrichten')],
))

ARTIKEL.append(dict(kat_id='crm', kat_name='Kontakte',
    ordner='kontakt-loeschen', kurz='Kundendaten löschen',
    seitentitel='Kontakt löschen: Kundendaten auf Wunsch entfernen (DSGVO) – condooOS',
    titel='Kundendaten auf Wunsch <span>löschen</span>',
    beschreibung='Ein Kunde möchte, dass du seine Daten löschst? So entfernst du einen Kontakt aus condooOS und denkst auch an Rechnungen, Listen und andere Orte.',
    lead='„Bitte löschen Sie meine Daten.“ Dieses Recht hat jeder nach der DSGVO. Den Kontakt selbst entfernst du in einer Minute. Wichtig ist, dass du vorher kurz nachdenkst: Gelöscht ist gelöscht.',
    pills=pills(4, 'Kontakte'),
    inhalt=[
        ('html', '  <p><b>Vorher kurz prüfen:</b></p>\n  <ul>\n    <li><b>Ist es wirklich diese Person?</b> Vergleiche die E-Mail-Adresse der Anfrage mit der beim Kontakt.</li>\n    <li><b>Will sie nur keine Werbung mehr?</b> Dann reicht das Abmelden. Der Kontakt darf bleiben.</li>\n    <li><b>Gibt es Rechnungen?</b> Die musst du gesetzlich aufbewahren, auch wenn der Kunde die Löschung wünscht. Lade sie vorher als PDF herunter und lege sie sicher ab.</li>\n    <li><b>Läuft noch ein Auftrag oder ein Abo?</b> Dann kläre das zuerst.</li>\n  </ul>'),
        ('schritt', 1, 'Kontakt suchen', f'Klicke links auf {ui("Kontakte")} und tippe den Namen oder die E-Mail-Adresse in das Suchfeld. Schau genau hin, ob es die Person doppelt gibt.'),
        ('bild', '01-suchen.jpg', 'Kontaktliste mit Suchfeld', P((287, 193, 383, 40))),
        ('schritt', 2, 'Kontakt anhaken', f'Setze links den Haken vor den Namen. Oben erscheint der Knopf {ui("Massenaktionen (1)")}. Die Zahl zeigt, wie viele Kontakte ausgewählt sind. Hier muss eine 1 stehen.'),
        ('bild', '02-anhaken.jpg', 'Kontakt Jonas Winter ist angehakt, oben steht Massenaktionen 1', P((288, 389, 948, 48), (724, 193, 187, 40))),
        ('schritt', 3, 'Löschen wählen', f'Klicke auf {ui("Massenaktionen")} und ganz unten im Menü auf das rote {ui("Löschen")}.'),
        ('bild', '03-loeschen.jpg', 'Menü Massenaktionen mit Löschen ganz unten', P((710, 540, 215, 32))),
        ('schritt', 4, 'Bestätigen', f'condooOS fragt auf Englisch noch einmal nach: „Willst du wirklich 1 Kontakt endgültig löschen?“ Lies die Zahl. Stimmt sie, klickst du auf {ui("Delete")}. Mit {ui("Cancel")} brichst du ab, dann passiert nichts.'),
        ('bild', '04-bestaetigen.jpg', 'Sicherheitsabfrage Delete Contacts mit Cancel und Delete', P((800, 381, 71, 40), (384, 272, 512, 174))),
        ('hinweis', '<b>Wichtig:</b> Löschen lässt sich <b>nicht</b> rückgängig machen. Es gibt keinen Papierkorb.'),
        ('html', '  <p><b>Danach noch erledigen:</b></p>\n  <ul>\n    <li>Suche den Namen oben links über „Alles durchsuchen“. Taucht er noch in Buchungen, Tickets oder Deals auf, entferne ihn auch dort.</li>\n    <li>Denk an Orte außerhalb von condooOS: dein E-Mail-Postfach, Excel-Listen, Google Sheets, andere Programme.</li>\n    <li>Antworte der Person kurz, dass ihre Daten gelöscht sind. Dafür hast du einen Monat Zeit.</li>\n    <li>Notiere dir Datum und Art der Anfrage. Mehr nicht, sonst speicherst du die Daten ja wieder.</li>\n  </ul>'),
        ('tipp', 'Diese Seite erklärt die Bedienung und ersetzt keine Rechtsberatung. Bist du unsicher, was du aufbewahren musst, frag deine Steuerberatung oder deinen Datenschutzbeauftragten.'),
    ],
    faq=[
        ('Die Person will nur keine Newsletter mehr. Muss ich sie löschen?', 'Nein. Dann reicht es, wenn sie von der Liste abgemeldet ist. Wie das mit den Zustimmungen funktioniert, steht hier: <a href="../opt-in-listen/">Opt-in-Listen</a>.'),
        ('Kann ich auch mehrere Kontakte auf einmal löschen?', 'Ja, hake einfach mehrere an. Kontrolliere vor dem Löschen unbedingt die Zahl. Mehr dazu: <a href="../sammelaktionen/">Mehrere Kontakte auf einmal bearbeiten</a>.'),
        ('Kommt der Kontakt von allein wieder?', 'Nur wenn die Person sich selbst wieder meldet, zum Beispiel über ein Formular. Oder wenn du eine alte Liste importierst. Lösche sie deshalb auch dort.'),
        ('Der Kontakt ist nur doppelt. Soll ich einen löschen?', 'Besser nicht, sonst gehen Notizen verloren. Führe die beiden zusammen: <a href="../doppelte-kontakte/">Doppelte Kontakte zusammenführen</a>.'),
    ],
    weiter=[('opt-in-listen/', 'Passt dazu', 'Opt-in-Listen verwalten'), ('sammelaktionen/', 'Auch hilfreich', 'Mehrere Kontakte auf einmal bearbeiten')],
))

ARTIKEL.append(dict(kat_id='start', kat_name='Erste Schritte',
    ordner='passwort-vergessen', kurz='Passwort vergessen',
    seitentitel='Passwort vergessen? So kommst du wieder in dein Konto – condooOS',
    titel='Passwort vergessen? <span>So kommst du wieder rein</span>',
    beschreibung='Neues Passwort in zwei Minuten: per Link an deine E-Mail-Adresse oder, wenn du an das Postfach nicht mehr kommst, über deine Ersatz-Adresse.',
    lead='Das passiert jedem einmal. Du brauchst niemanden anzurufen: condooOS schickt dir einen Link, und damit vergibst du selbst ein neues Passwort.',
    pills=pills(2, 'Anmeldung'),
    inhalt=[
        ('schritt', 1, 'Auf „Passwort vergessen?“ klicken', f'Öffne die Anmeldeseite <a href="https://app.condoo.io/login/" target="_blank" rel="noopener">app.condoo.io</a>. Rechts unter dem Passwortfeld steht {ui("Passwort vergessen?")}. Klicke darauf.'),
        ('bild', '01-anmelden.jpg', 'Anmeldeseite mit dem Link Passwort vergessen', P((682, 355, 156, 30))),
        ('schritt', 2, 'E-Mail-Adresse eintragen', f'Trage die Adresse ein, mit der du dich sonst anmeldest, und klicke auf {ui("Passwort-Reset-E-Mail senden")}. Öffne danach dein Postfach und klicke in der E-Mail auf den Link. Dort vergibst du dein neues Passwort.'),
        ('bild', '02-adresse.jpg', 'Seite Passwort vergessen mit E-Mail-Feld', P((448, 368, 384, 40), (448, 420, 384, 44))),
        ('hinweis', '<b>Keine E-Mail da?</b> Warte fünf Minuten und schau in den Spam-Ordner. Prüfe dann, ob du dich vertippt hast oder dich mit einer anderen Adresse angemeldet hast.'),
        ('schritt', 3, 'Kein Zugriff mehr auf dieses Postfach?', f'Klicke auf der gleichen Seite auf den blauen Satz „Cannot access this inbox? …“. Auf der nächsten Seite trägst du deine <b>Ersatz-Adresse</b> (Backup email) ein. Der Link kommt dann dorthin. Das klappt nur, wenn du sie vorher in deinem Konto hinterlegt hast.'),
        ('bild', '03-ersatz.jpg', 'Seite Recover with your backup email', P((448, 367, 384, 40), (448, 419, 384, 44))),
        ('schritt', 4, 'Für das nächste Mal vorsorgen', f'Bist du wieder drin, hinterlege gleich eine Ersatz-Adresse. Klicke unten links auf deinen Namen und auf {ui("Sicherheit")}. Unter <b>Backup email</b> trägst du eine zweite, am besten private Adresse ein.'),
        ('bild', '04-vorsorgen.jpg', 'Persönliche Sicherheit mit hinterlegter Backup-E-Mail', P((239, 287, 698, 76))),
        ('tipp', 'Ein Passwort-Manager merkt sich alle Passwörter für dich. In Chrome, Safari und auf dem Handy ist schon einer eingebaut.'),
    ],
    faq=[
        ('Ich habe keine Ersatz-Adresse und komme nicht ins Postfach. Was nun?', 'Dann frag den Administrator eures Kontos. Er kann deine Anmelde-Adresse ändern. Bist du selbst der Administrator, melde dich beim Support.'),
        ('Ich weiß das Passwort noch, will es aber ändern.', 'Das geht direkt in deinem Konto: <a href="../konto-absichern/">Dein Konto absichern</a>.'),
        ('Ich habe mein Handy mit der Authenticator-App verloren.', 'Dann hilft ein neues Passwort allein nicht. Wende dich an den Administrator eures Kontos oder an den Support.'),
        ('Ich habe eine solche E-Mail bekommen, aber nichts angefordert.', 'Klicke nicht auf den Link. Dein altes Passwort gilt weiter. Kommt das öfter vor, schalte die Zwei-Faktor-Anmeldung ein.'),
    ],
    weiter=[('konto-absichern/', 'Nächster Schritt', 'Dein Konto absichern'), ('erste-schritte/', 'Grundlagen', 'Erste Schritte')],
))

KI_TEXT = '''Wenn jemand neu in meine Community „[Name deiner Community]“ kommt:
1. Schreibe einen Beitrag in die Community mit dem Titel „Willkommen, [Vorname]!“ und bitte die anderen, kurz Hallo zu sagen.
2. Schicke dem neuen Mitglied eine freundliche E-Mail auf Deutsch in Du-Form mit drei Schritten für den Start: sich vorstellen, den angehefteten Beitrag lesen, den nächsten Live-Termin ansehen.'''

ARTIKEL.append(dict(kat_id='praxis', kat_name='Automationen in der Praxis',
    ordner='community-begruessen', kurz='Neue Community-Mitglieder begrüßen',
    seitentitel='Neue Community-Mitglieder automatisch begrüßen – condooOS',
    titel='Neue Community-Mitglieder <span>automatisch begrüßen</span>',
    beschreibung='Jedes neue Mitglied bekommt sofort einen Willkommensbeitrag in der Community und eine persönliche E-Mail mit den ersten Schritten.',
    lead='Wer neu in eine Community kommt, schaut sich kurz um und ist oft wieder weg. Eine Begrüßung mit Namen ändert das: Die anderen sagen Hallo, und das neue Mitglied weiß, womit es anfangen soll.',
    pills=pills(6, 'Automatisierungen'),
    inhalt=[
        ('schritt', 1, 'Auslöser: neues Mitglied', f'Lege eine neue Automatisierung an und klicke auf {ui("Trigger auswählen")}. Suche nach „community“ und wähle {ui("Community Member Joined")}, das heißt: Jemand ist beigetreten. Wähle rechts bei <b>Mitgliedschaft</b> den Bereich, zu dem deine Community gehört, und klicke auf {ui("Speichern")}.'),
        ('bild', '01-ausloeser.jpg', 'Auslöser Community Member Joined mit gewählter Mitgliedschaft', P((925, 464, 331, 40), (16, 368, 287, 42), (1095, 664, 170, 40))),
        ('schritt', 2, 'Willkommensbeitrag schreiben', f'Wechsle auf {ui("Aktionen")} und füge {ui("Create Community Post")} hinzu. Wähle dieselbe Mitgliedschaft und schreib Titel und Text. Den Vornamen setzt du mit <b>{{{{contact.first_name}}}}</b> ein. Stell am Ende eine Frage, dann antwortet das neue Mitglied eher.'),
        ('bild', '02-beitrag.jpg', 'Willkommensbeitrag mit Titel und Text', P((915, 446, 340, 196), (925, 392, 320, 40), (16, 276, 287, 42))),
        ('html', '  <p><b>In welchem Raum erscheint der Beitrag?</b> Lässt du das Feld <b>Kanal-ID</b> leer, landet er im ersten Raum deiner Community. Lass „Diesen Beitrag anpinnen“ aus, sonst hängen bald lauter Begrüßungen oben fest.</p>'),
        ('schritt', 3, 'Persönliche E-Mail schicken', f'Füge {ui("E-Mail senden")} hinzu und wähle weiter oben deine Opt-in-Liste. Schreib drei kleine Schritte für den Anfang hinein, mehr nicht. Klicke auf {ui("Speichern")}.'),
        ('bild', '03-email.jpg', 'Willkommens-E-Mail mit drei ersten Schritten', P((925, 410, 320, 236), (925, 230, 320, 40))),
        kasten('Hallo {{contact.first_name}},\n\nschön, dass du da bist! So startest du am besten:\n\n1. Stell dich kurz vor, zwei Sätze reichen.\n2. Lies den angehefteten Beitrag im Ankündigungsraum.\n3. Schau, wann die nächste Live-Übung ist.\n\nBis gleich in der Community!'),
        ('schritt', 4, 'Verbinden und live schalten', f'Ziehe vom Punkt unten an jedem Kasten eine Linie zum nächsten, bis oben das grüne Häkchen erscheint. Klicke dann auf den Pfeil neben dem Speichern-Symbol und auf {ui("Save &amp; Publish Live")}.'),
        ('bild', '04-live.jpg', 'Fertiger Ablauf mit drei Kästen und Speichern-Menü', P((1014, 106, 252, 40), (640, 86, 321, 604), (1234, 8, 34, 40))),
        ('hinweis', 'Teste den Ablauf einmal mit einer zweiten eigenen E-Mail-Adresse. Tritt damit deiner Community bei und prüfe, ob Beitrag und E-Mail kommen und der Vorname richtig drinsteht.'),
        ('html', '  <p><b>Lieber mit KI?</b> Klicke statt auf „Trigger auswählen“ auf <span class="ui">Mit KI erstellen</span> und füge diesen Text ein. Die KI baut die Kästen, du prüfst danach nur noch Mitgliedschaft, Opt-in-Liste und Texte.</p>'),
        kasten(KI_TEXT),
        ('tipp', 'Wie du einen von der KI gebauten Ablauf Schritt für Schritt anpasst, zeigt <a href="../ki-workflow/">Einen Ablauf mit KI bauen</a>.'),
    ],
    faq=[
        ('Stört es nicht, wenn für jeden ein Beitrag erscheint?', 'Bei ein paar neuen Mitgliedern am Tag wirkt es lebendig. Kommen sehr viele, lass den Beitrag weg und schick nur die E-Mail.'),
        ('Kann ich nach ein paar Tagen noch einmal nachfragen?', 'Ja. Füge aus dem Reiter <b>Logik</b> den Schritt <b>Warten</b> ein, zum Beispiel drei Tage, und danach eine zweite E-Mail.'),
        ('Bekommt mein Team auch Bescheid?', 'Wenn du möchtest: Füge <b>Benachrichtigung senden</b> hinzu und wähle, wer sie bekommt.'),
        ('Ich habe noch keine Community.', 'Dann fang hier an: <a href="../community-erstellen/">Eine Community aufbauen</a>.'),
    ],
    weiter=[('community-rollen/', 'Passt dazu', 'Rollen und Moderation in der Community'), ('kunden-begruessen/', 'Auch hilfreich', 'Neue Kunden begrüßen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
