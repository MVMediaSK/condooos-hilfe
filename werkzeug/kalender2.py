"""Kategorie „Kalender & Termine“ – Runde 1b (Ausbau, nur Text + Bilder).
Neu bauen: python3 werkzeug/kalender2.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='kalender', kat_name='Kalender')
ARTIKEL = []

# ---------------------------------------------------------------- einbinden
ARTIKEL.append(dict(K,
    ordner='kalender-einbinden', kurz='Kalender teilen &amp; einbinden',
    seitentitel='Buchungskalender teilen und in die Webseite einbinden',
    titel='Kalender <span>teilen &amp; einbinden</span>',
    beschreibung='So teilst du deinen condooOS-Buchungskalender als Link oder baust ihn mit einem Code direkt in deine Webseite ein.',
    lead='Ein Buchungskalender bringt nur etwas, wenn Kunden ihn finden. Du kannst ihn als Link verschicken – oder direkt in deine Webseite einbauen, damit Besucher dort buchen.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Kalender', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Kalenderliste öffnen', 'Klicke links auf <span class="ui">Kalender</span>. In jeder Zeile siehst du rechts kleine Symbole: <b>Kette</b> = Link kopieren, <b>&lt;&gt;</b> = Einbettungscode, <b>Stift</b> = bearbeiten, <b>Pfeil</b> = Buchungsseite ansehen, <b>Mülleimer</b> = löschen.'),
        ('bild', '01-liste.jpg', 'Kalenderliste mit den Symbolen für Link, Code, Bearbeiten und Vorschau', [[86.4, 31.4, 10.8, 5.2]]),
        ('schritt', 2, 'Variante A: Link teilen', 'Klicke auf das <b>Ketten-Symbol</b>. Der Buchungslink liegt jetzt in deiner Zwischenablage. Füge ihn in deine E-Mail-Signatur, in dein Instagram-Profil oder in eine Nachricht ein.'),
        ('schritt', 3, 'Variante B: In die Webseite einbauen', 'Klicke auf <b>&lt;&gt;</b>. Rechts öffnet sich <span class="ui">Kalender einbetten</span> mit dem HTML-Code. Klicke auf <span class="ui">Code kopieren</span> und füge den Code auf deiner Webseite an der Stelle ein, wo der Kalender erscheinen soll – z.&nbsp;B. in einem HTML- oder Code-Block deines Baukastens.'),
        ('bild', '02-code.jpg', 'Fenster Kalender einbetten mit HTML-Code und Link', [[68.0, 22.4, 30.4, 11.4], [69.2, 49.6, 8.8, 3.6]]),
        ('schritt', 4, 'So sieht es für Kunden aus', 'Besucher wählen einen Tag, sehen die freien Uhrzeiten und buchen mit einem Klick. Mit dem <b>Pfeil-Symbol</b> in der Liste kannst du die Seite jederzeit selbst ansehen.'),
        ('bild', '03-buchungsseite.jpg', 'Öffentliche Buchungsseite mit Kalender und freien Uhrzeiten', []),
        ('tipp', 'Farben und Schriften der Buchungsseite passt du unter <a href="../kalender-gestalten/">Kalender gestalten</a> an – dann passt der eingebaute Kalender zu deiner Webseite.'),
    ],
    faq=[
        ('Muss ich den Code neu einbauen, wenn ich den Kalender ändere?', 'Nein. Der Code lädt immer die aktuelle Version deines Kalenders.'),
        ('Wo finde ich den Link noch?', 'Im Kalender selbst unter dem Reiter <span class="ui">Settings</span> › <b>Live-Link</b>.'),
        ('Sieht jeder mit dem Link meinen Kalender?', 'Ja, die Buchungsseite ist öffentlich. Deine internen Kalender- und Kontaktdaten sieht dort niemand – nur die freien Zeiten.'),
    ],
    weiter=[('kalender-gestalten/', 'Passend dazu', 'Kalender gestalten'), ('buchungskalender-erstellen/', 'Grundlagen', 'Einen Buchungskalender erstellen')],
))

# ---------------------------------------------------------------- gestalten
ARTIKEL.append(dict(K,
    ordner='kalender-gestalten', kurz='Kalender gestalten',
    seitentitel='Buchungskalender gestalten: Farben und Schriften anpassen',
    titel='Kalender <span>gestalten</span>',
    beschreibung='So passt du Farben, Schriften und Formen deiner condooOS-Buchungsseite an deine Marke an – mit Live-Vorschau für Computer und Handy.',
    lead='Standardmäßig ist deine Buchungsseite schwarz-weiß. Mit ein paar Klicks bekommt sie deine Farben und Schriften – und du siehst jede Änderung sofort in der Vorschau.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Kalender', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Kalenderstil öffnen', 'Öffne deinen Kalender (<span class="ui">Kalender</span> › Stift-Symbol) und klicke oben auf den Reiter <span class="ui">Kalenderstil</span>. Links stehen die Einstellungen, rechts siehst du die Vorschau.'),
        ('bild', '01-stil.jpg', 'Reiter Kalenderstil mit Einstellungen links und Vorschau rechts', [[71.4, 19.2, 13.2, 5.0], [17.8, 26.4, 24.2, 70.0]]),
        ('schritt', 2, 'Bereiche einzeln anpassen', 'Die Einstellungen sind nach Bereichen sortiert: <b>Monatstitel</b>, <b>Tagesnamen</b>, <b>Tageszahlen</b>, <b>Kopfzeile „Verfügbare Zeiten“</b> und <b>Zeitfenster</b>. Für jeden Bereich wählst du Schriftart, Größe, Stärke (Gewicht) und Farbe.'),
        ('schritt', 3, 'Die wichtigste Farbe: Zeitfenster', 'Die Knöpfe mit den Uhrzeiten fallen am meisten auf. Trage im Bereich <b>Zeitfenster</b> unter <b>Hintergrundfarbe</b> deine Markenfarbe ein (z.&nbsp;B. <code>#2f7d4f</code>) und prüfe, ob die <b>Textfarbe</b> gut lesbar bleibt. Klicke in der Vorschau auf einen Tag – dann siehst du die Knöpfe gleich in der neuen Farbe.'),
        ('bild', '02-farbe.jpg', 'Grüne Zeitfenster in der Vorschau nach Änderung der Hintergrundfarbe', [[18.8, 62.2, 22.2, 5.8], [75.0, 54.4, 20.6, 42.0]]),
        ('schritt', 4, 'Formen und Abstände', 'Weiter unten legst du unter <b>Datumszellen</b> fest, ob die Tage eckig, abgerundet oder rund sind. Unter <b>Allgemein</b> stellst du Ecken, Rahmen, Schatten und Abstände des ganzen Kalenders ein.'),
        ('schritt', 5, 'Auf dem Handy prüfen', 'Klicke rechts oben über der Vorschau auf <span class="ui">Mobil</span>. Viele Kunden buchen am Handy – dort muss alles gut lesbar sein.'),
        ('bild', '03-mobil.jpg', 'Mobile Vorschau des Buchungskalenders', [[94.0, 28.8, 3.8, 4.0]]),
        ('schritt', 6, 'Speichern', 'Klicke oben auf <span class="ui">Änderungen speichern</span>. Damit Besucher die neue Gestaltung sehen, veröffentlichst du den Kalender anschließend mit <span class="ui">Veröffentlichen</span>.'),
        ('tipp', 'Wer CSS kennt, findet ganz unten das Feld <b>Benutzerdefiniertes CSS</b> für Feinheiten, die es nicht als Einstellung gibt.'),
    ],
    faq=[
        ('Kann ich meine eigene Schrift verwenden?', 'Du wählst aus den Schriften in der Liste <b>Schriftfamilie</b>. Eine eigene Schriftdatei lässt sich dort nicht hochladen.'),
        ('Gilt die Gestaltung für alle meine Kalender?', 'Nein, jeder Kalender hat seinen eigenen Stil. So kannst du z.&nbsp;B. einen Kalender für Beratung und einen für Kurse unterschiedlich gestalten.'),
    ],
    weiter=[('kalender-einbinden/', 'Nächster Schritt', 'Kalender teilen &amp; einbinden')],
))

# ---------------------------------------------------------------- regeln
ARTIKEL.append(dict(K,
    ordner='buchungsregeln', kurz='Buchungsregeln &amp; Einstellungen',
    seitentitel='Buchungsregeln und Einstellungen eines Kalenders in condooOS',
    titel='Buchungsregeln <span>&amp; Einstellungen</span>',
    beschreibung='Welches Formular Kunden ausfüllen, ob es eine Warteliste gibt, wie die Buchungsbestätigung aussieht und wo du den Live-Link findest.',
    lead='In zwei Reitern steckt, wie dein Kalender sich verhält: <b>Booking rules</b> regelt den Ablauf einer Buchung, <b>Settings</b> die Veröffentlichung und die Nachrichten danach.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Kalender', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Booking rules öffnen', 'Öffne deinen Kalender und klicke oben auf den Reiter <span class="ui">Booking rules</span>.'),
        ('bild', '01-regeln.jpg', 'Reiter Booking rules mit Buchungsformular, Buchungsmodus und Dokument-Design', [[58.0, 19.2, 13.2, 5.0], [19.0, 41.8, 77.4, 5.6], [19.0, 84.2, 77.4, 5.6]]),
        ('schritt', 2, 'Buchungsformular', 'Hier wählst du, welche Angaben Kunden bei der Buchung machen. Ohne eigene Auswahl fragt condooOS nur Name und E-Mail ab. Eigene Formulare baust du unter <span class="ui">Formulare</span>.'),
        ('schritt', 3, 'Buchungsmodus und Warteliste', '<b>Buchungsmodus</b> „Slots“ bedeutet: Kunden wählen feste Uhrzeiten. Mit <b>Waitlist</b> (Warteliste) können sich Besucher für einen vollen Termin anstellen – wird ein Platz frei, bekommt die nächste Person ihn 30 Minuten lang reserviert.'),
        ('schritt', 4, 'Rechnung und Buchungsdokument', '<b>Automatisch eine bezahlte Rechnung erstellen</b> ist nur für Termine mit Bezahlung gedacht. Unter <b>Booking document design</b> wählst du das Aussehen der Buchungsübersicht, die Kunden aus ihrer Bestätigungsmail öffnen und als PDF speichern können – z.&nbsp;B. „Classic“, „Modern“ oder „Ticket“. Logo und Farbe kommen aus deinen Firmeneinstellungen.'),
        ('hinweis', '<b>Auslastung simulieren</b> blendet zufällig freie Zeiten aus, damit dein Kalender voller wirkt. Nutze das sparsam – sonst finden Kunden keinen passenden Termin.'),
        ('schritt', 5, 'Settings: Live-Link und Veröffentlichung', 'Im Reiter <span class="ui">Settings</span> steht ganz oben der <b>Live-Link</b> deiner Buchungsseite. Rechts daneben öffnest du die Seite oder veröffentlichst sie. Darunter folgen die Erinnerungen und die Bestätigungs-E-Mail.'),
        ('bild', '02-einstellungen.jpg', 'Reiter Settings mit Live-Link und Erinnerungs-Workflows', [[17.8, 46.6, 79.8, 15.2]]),
        ('tipp', 'Wie du Erinnerungen und die Bestätigungsmail auf Deutsch einstellst, zeigt <a href="../termin-erinnerungen/">Termin-Erinnerungen einrichten</a>.'),
    ],
    faq=[
        ('Wo stelle ich Arbeitszeiten und Vorlaufzeit ein?', 'Die Arbeitszeiten im Reiter <span class="ui">Verfügbarkeit</span>. Dauer und Mindestvorlauf gehören zur Terminart im Reiter <span class="ui">Buchungsarten</span>.'),
        ('Wie begrenze ich die Termine pro Tag?', 'Im Reiter <span class="ui">Grundeinstellung</span> beim Teammitglied unter <b>Max. Buchungen / Tag</b>. 0 bedeutet unbegrenzt.'),
    ],
    weiter=[('termin-erinnerungen/', 'Nächster Schritt', 'Termin-Erinnerungen einrichten'), ('buchungskalender-erstellen/', 'Grundlagen', 'Einen Buchungskalender erstellen')],
))

# ---------------------------------------------------------------- erinnerungen
ARTIKEL.append(dict(K,
    ordner='termin-erinnerungen', kurz='Termin-Erinnerungen',
    seitentitel='Termin-Erinnerungen und Bestätigungsmail in condooOS einrichten',
    titel='Termin-<span>Erinnerungen</span> einrichten',
    beschreibung='So schickt condooOS nach jeder Buchung eine Bestätigung und vor dem Termin automatisch eine Erinnerung – auf Deutsch und mit deinen Worten.',
    lead='Vergessene Termine kosten Geld. Mit einer Bestätigung direkt nach der Buchung und einer Erinnerung am Vortag erscheinen deutlich mehr Kunden pünktlich.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Kalender + Automatisierungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Erinnerung anlegen', 'Öffne deinen Kalender, klicke auf den Reiter <span class="ui">Settings</span> und scrolle zu <b>Erinnerungsworkflows</b>. Wähle eine Vorlage, z.&nbsp;B. <span class="ui">24h E-Mail</span> (einen Tag vorher). Es gibt auch <b>1h E-Mail</b>, <b>24h SMS</b>, <b>1h SMS</b>, <b>Nach dem Meeting</b> und <b>No-Show</b>. Die neue Erinnerung erscheint darunter in der Liste.'),
        ('bild', '01-erinnerung-erstellt.jpg', 'Erinnerungsworkflows mit Vorlagen und der angelegten 24-Stunden-Erinnerung', [[19.0, 40.4, 77.4, 14.4], [19.0, 57.4, 77.4, 6.2]]),
        ('hinweis', 'Die Vorlagen sind auf Englisch und die Erinnerung ist sofort <b>aktiv</b>. Passe den Text an (Schritt 4), bevor echte Buchungen kommen.'),
        ('schritt', 2, 'Bestätigungs-E-Mail auf Deutsch', 'Direkt darunter steht <b>Bestätigungs-E-Mail senden</b>. Lässt du die Felder leer, verschickt condooOS einen englischen Standardtext. Trage deshalb einen eigenen <b>Betreff</b> und eine <b>Nachricht</b> ein. Platzhalter wie <code>{{contact.first_name}}</code> (Vorname) oder <code>{{booking.when}}</code> (Termin) füllt condooOS automatisch. Kalendereinladung und Verwaltungslink hängt condooOS selbst unten an. Danach oben <span class="ui">Änderungen speichern</span>.'),
        ('bild', '02-bestaetigung.jpg', 'Bestätigungs-E-Mail mit deutschem Betreff und Text', [[19.0, 46.6, 77.4, 5.0], [19.0, 62.6, 77.4, 24.4]]),
        ('schritt', 3, 'Erinnerung öffnen', 'Jede Erinnerung ist eine echte Automatisierung. Du findest sie links unter <span class="ui">Automatisierungen</span> (Name beginnt mit „Calendar reminder“). Öffne sie mit dem Stift: Du siehst <b>Termin gebucht</b> › <b>Warten</b> (z.&nbsp;B. 1440 Minuten = 24 Stunden vor dem Termin) › <b>E-Mail senden</b>.'),
        ('bild', '03-workflow.jpg', 'Erinnerungs-Automatisierung mit Auslöser, Wartezeit und E-Mail', [[36.4, 40.6, 27.2, 23.4], [36.4, 70.8, 27.2, 25.0]]),
        ('schritt', 4, 'Text anpassen', 'Klicke auf den Schritt <b>Send Email</b>. Rechts ersetzt du <b>Betreff</b> und <b>Nachrichteninhalt</b> durch deinen Text. Wichtig ist der Platzhalter <code>{{booking.manage_url}}</code> – darüber können Kunden selbst verschieben oder absagen. Klicke unten auf <span class="ui">Speichern</span>.'),
        ('bild', '04-text-anpassen.jpg', 'E-Mail-Schritt mit deutschem Betreff und Erinnerungstext', [[77.4, 38.0, 20.6, 5.2], [77.4, 58.0, 20.6, 27.0], [88.0, 93.2, 11.2, 5.0]]),
        ('schritt', 5, 'Automatisierung speichern', 'Klicke rechts oben auf den Speichern-Pfeil. <b>Save &amp; Publish Live</b> schaltet die Erinnerung scharf. <b>Als Entwurf speichern</b> nimmt sie offline – dann wird nichts verschickt.'),
        ('bild', '05-speichern.jpg', 'Speichern-Menü mit Als Entwurf speichern und Save and Publish Live', [[83.0, 5.8, 16.6, 11.4]]),
        ('tipp', 'Kurz vor dem Termin wirkt eine <b>SMS</b> oft besser als eine E-Mail. Dafür muss in deinem Konto der SMS-Versand eingerichtet sein.'),
    ],
    faq=[
        ('Wie lösche ich eine Erinnerung?', 'Im Kalender unter <span class="ui">Settings</span> mit dem Mülleimer neben der Erinnerung – oder unter <span class="ui">Automatisierungen</span>.'),
        ('Ich verschicke die Bestätigung schon über eine eigene Automatisierung.', 'Dann schalte <b>Bestätigungs-E-Mail senden</b> aus, sonst bekommen Kunden zwei Mails.'),
    ],
    weiter=[('automatisierung-erstellen/', 'Mehr dazu', 'Deine erste Automatisierung'), ('buchungen-verwalten/', 'Nächster Schritt', 'Buchungen verwalten')],
))

# ---------------------------------------------------------------- buchungen
ARTIKEL.append(dict(K,
    ordner='buchungen-verwalten', kurz='Buchungen verwalten',
    seitentitel='Buchungen verwalten: verschieben, Status ändern, Übersicht',
    titel='Buchungen <span>verwalten</span>',
    beschreibung='So behältst du alle Termine im Blick, verschiebst eine Buchung, änderst ihren Status und legst eigene Status an.',
    lead='Unter Buchungen landet jeder Termin – egal ob der Kunde selbst gebucht hat oder du ihn eingetragen hast. Hier verschiebst du Termine, markierst No-Shows und siehst deine Woche auf einen Blick.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Kalender', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Buchungen öffnen', 'Klicke links auf <span class="ui">Kalender</span> und oben auf <span class="ui">Buchungen</span>. In der <b>Liste</b> siehst du Kontakt, Kalender, Startzeit und Status. Links filterst du nach Kalendern, mit dem Suchfeld nach Namen.'),
        ('bild', '01-liste.jpg', 'Buchungsliste mit einer Buchung', [[33.8, 28.0, 64.2, 6.0], [51.0, 7.2, 14.2, 5.4]]),
        ('schritt', 2, 'Details ansehen', 'Klicke auf eine Zeile. Rechts öffnen sich die <b>Buchungsdetails</b>: Kontakt, Kalender, Zeit, der <b>Meeting-Link</b> für den Videocall und der Status. Mit <span class="ui">Meeting beitreten</span> startest du den Videocall direkt.'),
        ('bild', '02-details.jpg', 'Buchungsdetails mit Zeit, Verschieben, Meeting-Link und Status', [[53.8, 42.4, 44.0, 12.6], [53.8, 55.8, 44.0, 9.4], [53.8, 71.6, 44.0, 5.2]]),
        ('schritt', 3, 'Termin verschieben', 'Klicke auf <span class="ui">Verschieben</span>, wähle die <b>neue Startzeit</b> – das Ende rechnet condooOS aus der Termindauer – und klicke auf <span class="ui">Speichern</span>. Es erscheint „Buchung verschoben“.'),
        ('bild', '03-verschieben.jpg', 'Feld Neue Startzeit beim Verschieben einer Buchung', [[53.8, 50.4, 44.0, 21.8]]),
        ('schritt', 4, 'Status ändern', 'Klicke im Bereich <b>Status</b> auf die Auswahl und wähle z.&nbsp;B. <b>Attended</b> (erschienen), <b>No Show</b> (nicht erschienen) oder <b>Cancelled</b> (abgesagt). Die Änderung wird sofort gespeichert.'),
        ('bild', '04-status.jpg', 'Liste der Buchungsstatus', [[53.8, 77.2, 44.0, 20.2]]),
        ('schritt', 5, 'Eigene Status anlegen', 'Klicke neben <b>Status</b> auf <span class="ui">Status verwalten</span> und dann auf <span class="ui">Status hinzufügen</span>. Gib einen Namen ein (z.&nbsp;B. „Rückruf vereinbart“), wähle eine Farbe und lege fest, was der Status bewirkt: <b>Gibt den Zeitslot frei</b> macht die Uhrzeit wieder buchbar, <b>Storniert die Buchung</b> entfernt den Eintrag aus verbundenen Kalendern. Dann <span class="ui">Hinzufügen</span>.'),
        ('bild', '06-neuer-status.jpg', 'Neuen Buchungsstatus mit Name, Farbe und Optionen anlegen', [[67.4, 55.6, 30.6, 42.0]]),
        ('hinweis', 'Legst du einen Status aus einer geöffneten Buchung heraus an, bekommt genau diese Buchung den neuen Status sofort. Prüfe den Status danach kurz.'),
        ('schritt', 6, 'Kalenderansicht', 'Oben schaltest du von <span class="ui">Liste</span> auf <span class="ui">Kalender</span> um und wählst <b>Monat</b>, <b>Woche</b> oder <b>Tag</b>. Klickst du auf eine leere Stelle, kannst du dort direkt einen Termin eintragen.'),
        ('bild', '07-woche.jpg', 'Wochenansicht der Buchungen', [[62.0, 18.8, 17.8, 5.0], [55.0, 40.8, 8.6, 4.2]]),
    ],
    faq=[
        ('Wie sehe ich abgesagte Termine?', 'Schalte oben <b>Show cancelled</b> ein.'),
        ('Wie sage ich einen Termin ab?', 'Unten in den Buchungsdetails über <span class="ui">Cancel Booking</span> oder über den Status <b>Cancelled</b>. Beides gibt die Uhrzeit wieder frei.'),
        ('Warum sind die Status-Namen Englisch?', 'Die vorgegebenen Status heißen Booked, Confirmed, Provisional, Cancelled, No Show und Attended. Eigene Status, die du unter <span class="ui">Status verwalten</span> anlegst, kannst du deutsch benennen.'),
    ],
    weiter=[('termin-eintragen/', 'Auch hilfreich', 'Einen Termin selbst eintragen'), ('besprechungsraeume/', 'Passend dazu', 'Videocalls mit Besprechungsräumen')],
))

# ---------------------------------------------------------------- besprechungsräume
ARTIKEL.append(dict(K,
    ordner='besprechungsraeume', kurz='Besprechungsräume (Video)',
    seitentitel='Videocalls in condooOS: Besprechungsräume anlegen und teilen',
    titel='Videocalls mit <span>Besprechungsräumen</span>',
    beschreibung='condooOS hat eigene Videoräume – ohne Zoom oder Teams. So legst du einen Raum an, teilst den Link und legst fest, wer hinein darf.',
    lead='Für Videotermine brauchst du kein Zoom: condooOS erstellt für gebuchte Termine automatisch einen Videoraum. Für Teamrunden oder spontane Calls legst du eigene Räume an.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Kalender', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Besprechungsräume öffnen', 'Klicke links auf <span class="ui">Kalender</span> und oben auf <span class="ui">Besprechungsräume</span>. Räume für gebuchte Termine legt condooOS automatisch an – sie stehen mit Datum und dem Status <b>Geplant</b> in der Liste.'),
        ('bild', '01-liste.jpg', 'Liste der Besprechungsräume mit einem automatisch angelegten Termin-Raum', [[17.8, 32.8, 80.2, 6.4]]),
        ('schritt', 2, 'Neuen Raum anlegen', 'Klicke rechts oben auf <span class="ui">Neues Meeting</span>. Gib einen <b>Raumnamen</b> ein und wähle den <b>Meeting-Typ</b>: <b>Sofortiges Live-Meeting</b> (der Link bleibt dauerhaft gültig – gut für wiederkehrende Runden) oder <b>Geplantes Live-Meeting</b> (mit Datum und Uhrzeit, öffnet kurz vor Beginn).'),
        ('bild', '02-neu.jpg', 'Neuer Meetingraum mit Raumname, Meeting-Typ und Zugangsoptionen', [[67.6, 18.2, 30.4, 5.2], [67.6, 28.4, 30.4, 12.0], [67.6, 42.6, 30.4, 17.4]]),
        ('schritt', 3, 'Zugang festlegen', '<b>Öffentlicher Zugang</b>: Jeder mit dem Link kommt hinein. <b>Warteraum</b>: Gäste warten, bis du sie hereinlässt – Teammitglieder kommen direkt rein. Bei <b>Aufnahme erlauben</b> entscheidest du, ob der Call aufgezeichnet werden darf.'),
        ('hinweis', 'Lass den <b>Warteraum</b> eingeschaltet, wenn du nicht genau weißt, wer den Link alles bekommt.'),
        ('schritt', 4, 'Teilnehmer auswählen', 'Weiter unten wählst du unter <b>Kontakte</b> oder <b>Team</b> aus, wer Zugang bekommt. In einen Raum passen bis zu 10 Personen (dich mitgezählt).'),
        ('bild', '03-einladen.jpg', 'Kontakte und Team für den Meetingraum auswählen', [[67.6, 40.2, 30.4, 38.4]]),
        ('schritt', 5, 'Erstellen und Link teilen', 'Klicke auf <span class="ui">Meeting erstellen</span>. In der Liste hat jeder Raum rechts Symbole: <b>Link kopieren</b>, <b>Beitreten</b>, <b>Duplizieren</b>, <b>Bearbeiten</b> und <b>Löschen</b>. Mit dem Schalter in der Spalte Status machst du einen Raum inaktiv.'),
        ('bild', '04-erstellt.jpg', 'Neuer Raum in der Liste mit Schalter und Aktions-Symbolen', [[17.8, 39.0, 80.2, 6.6], [86.0, 40.2, 11.8, 4.4]]),
        ('tipp', 'Ab sieben Personen schaltet condooOS die Kameras auf eine geringere Auflösung, damit der Call flüssig bleibt. Bildschirm teilen kann immer nur eine Person gleichzeitig.'),
    ],
    faq=[
        ('Brauchen meine Kunden ein Programm?', 'Nein, der Videoraum läuft im Browser. Ein Klick auf den Link genügt.'),
        ('Wo finde ich den Raum zu einer Buchung?', 'In den Buchungsdetails unter <b>Meeting-Link</b> oder über <span class="ui">Meeting beitreten</span>.'),
        ('Kann ich eine eigene Adresse für die Räume nutzen?', 'Oben rechts gibt es <span class="ui">Benutzerdefinierte Domain</span>. Dafür brauchst du eine eigene Domain, siehe <a href="../domain-verbinden/">Eigene Domain verbinden</a>.'),
    ],
    weiter=[('besprechung-durchfuehren/', 'Als Nächstes', 'Einen Videocall mit Kunden führen'), ('buchungen-verwalten/', 'Passend dazu', 'Buchungen verwalten')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
