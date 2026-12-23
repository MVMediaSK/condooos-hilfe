"""Kategorie „Kalender & Termine“ – Runde 1 (nur Text + Bilder).
Neu bauen: python3 werkzeug/kalender.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='kalender', kat_name='Kalender')
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='buchungskalender-erstellen', kurz='Buchungskalender erstellen',
    seitentitel='Einen Buchungskalender in condooOS erstellen',
    titel='Einen <span>Buchungskalender</span> erstellen',
    beschreibung='So erstellst du in condooOS einen Buchungskalender mit Terminart, Zeiten und Formular – damit Kunden selbst Termine bei dir buchen.',
    lead='Schluss mit E-Mail-Pingpong: Mit einem Buchungskalender suchen sich deine Kunden selbst einen freien Termin aus.',
    pills=['⏱ ca. 8 Minuten', 'Bereich: Kalender', 'Für Administratoren'],
    inhalt=[
        ('schritt', 1, 'Neuen Kalender anlegen', 'Klicke links im Menü auf <span class="ui">Kalender</span> und dann rechts oben auf <span class="ui">Neuer Kalender</span>.'),
        ('bild', '01-kalender-leer.jpg', 'Kalender-Übersicht mit dem Knopf Neuer Kalender', [[88.9, 9.0, 9.2, 4.6]]),
        ('schritt', 2, 'Grundeinstellung', 'Im ersten Reiter gibst du einen <b>Kalendernamen</b> ein (z.&nbsp;B. „Erstgespräch“), prüfst die <b>Zeitzone</b> (für Deutschland: <i>Europe/Berlin</i>) und schreibst eine kurze <b>Beschreibung</b> – die sehen deine Kunden später.<br>'
            'Unter <b>Teammitglieder</b> schaltest du bei jeder Person den Schalter ein, die Termine aus diesem Kalender übernehmen soll. Bei <b>Max. Buchungen / Tag</b> bedeutet 0: unbegrenzt.'),
        ('bild', '02-grundeinstellung.jpg', 'Reiter Grundeinstellung mit Name, Zeitzone, Beschreibung und Teammitglied', [[17.9, 36.6, 39.4, 5.6], [58.4, 36.6, 39.0, 5.0], [17.9, 64.4, 39.4, 29.4]]),
        ('schritt', 3, 'Verfügbarkeit', 'Im Reiter <span class="ui">Verfügbarkeit</span> legst du fest, an welchen Tagen und zu welchen Zeiten gebucht werden kann. Standard ist Montag bis Freitag, 9 bis 18 Uhr. Mit dem Schalter schaltest du einen Tag an oder aus, mit dem <b>+</b> fügst du eine zweite Zeitspanne hinzu (z.&nbsp;B. für die Mittagspause). Einzelne Tage wie Feiertage trägst du über <span class="ui">Datumsausnahmen</span> ein. Schau danach auf deiner Buchungsseite nach, ob der Tag wirklich gesperrt ist: Im Moment werden solche Tage teilweise noch angeboten.'),
        ('bild', '03-verfuegbarkeit.jpg', 'Reiter Verfügbarkeit mit Wochentagen und Uhrzeiten', [[17.9, 44.4, 39.2, 49.4], [17.9, 33.0, 7.4, 3.6]]),
        ('tipp', 'Rechts erklärt condooOS, wie die Zeiten zusammenspielen: Ein Termin ist nur buchbar, wenn <b>der Kalender</b>, <b>die Terminart</b> und <b>mindestens ein Teammitglied</b> zu dieser Zeit frei sind. Die eigenen Arbeitszeiten stellst du so ein: <a href="../arbeitszeiten-kalender/">Arbeitszeiten &amp; Kalender verbinden</a>.'),
        ('schritt', 4, 'Terminart hinzufügen', 'Wechsle zum Reiter <span class="ui">Buchungsarten</span> und klicke auf <span class="ui">Typ hinzufügen</span>. Gib einen <b>Namen</b> ein, z.&nbsp;B. „Erstgespräch 30 Min.“, und optional eine Beschreibung.'),
        ('bild', '05-typ-oben.jpg', 'Fenster New Booking Type mit Name, Beschreibung und Buchungsart', [[67.7, 19.6, 30.4, 7.2], [67.7, 58.0, 30.4, 11.4]]),
        ('schritt', 5, 'Ort und Dauer', 'Weiter unten wählst du bei <b>Ort</b>, ob der Termin <i>Vor Ort</i>, <i>Online</i> oder <i>Hybrid</i> stattfindet. Bei <b>Dauer (Minuten)</b> trägst du die Länge ein. Mit <b>Mindestvorlaufzeit</b> verhinderst du Buchungen auf den letzten Drücker, mit <b>Puffer davor/danach</b> planst du Luft zwischen zwei Terminen ein. Klicke dann auf <span class="ui">Speichern</span>.'),
        ('bild', '06-typ-dauer.jpg', 'Dauer, Mindestvorlaufzeit und Puffer der Terminart', [[67.7, 38.6, 30.4, 10.4], [67.7, 49.8, 30.4, 8.2]]),
        ('bild', '07-typ-angelegt.jpg', 'Angelegte Terminart Erstgespräch 30 Min. in der Liste', [[17.9, 37.4, 80.2, 8.4]]),
        ('schritt', 6, 'Buchungsformular wählen', 'Im Reiter <span class="ui">Booking rules</span> wählst du bei <b>Buchungsformular</b> ein Formular aus. Das füllen deine Kunden beim Buchen aus (Name, E-Mail …). <b>Ohne Formular lässt sich der Kalender nicht speichern.</b> Noch keins da? Lege zuerst eins unter <span class="ui">Formulare</span> an.'),
        ('bild', '08-formular-waehlen.jpg', 'Auswahl des Buchungsformulars im Reiter Booking rules', [[18.6, 39.2, 78.4, 16.4]]),
        ('schritt', 7, 'Speichern und veröffentlichen', 'Klicke oben rechts auf <span class="ui">Änderungen speichern</span>. Es erscheint <b>„Kalender erstellt“</b> und daneben der Knopf <span class="ui">Veröffentlichen</span>. Erst nach dem Veröffentlichen ist deine Buchungsseite für Kunden erreichbar.'),
        ('bild', '09-gespeichert.jpg', 'Gespeicherter Kalender mit dem Knopf Veröffentlichen', [[88.8, 9.4, 9.4, 4.6], [76.2, 2.8, 22.4, 5.4]]),
        ('schritt', 8, 'Link teilen', 'In der Kalender-Übersicht hat jeder Kalender rechts kleine Symbole: <b>Link</b> (Buchungslink kopieren), <b>&lt;&gt;</b> (Code zum Einbauen auf deiner Website), <b>Stift</b> (bearbeiten), <b>Pfeil</b> (Buchungsseite ansehen) und <b>Papierkorb</b> (löschen). Den kopierten Link schickst du deinen Kunden oder setzt ihn in deine E-Mail-Signatur.'),
        ('bild', '10-liste.jpg', 'Kalender-Übersicht mit den Symbolen für Link, Einbetten, Bearbeiten, Ansehen und Löschen', [[86.4, 31.8, 11.0, 4.6]]),
        ('hinweis', 'Das Löschen eines Kalenders ist endgültig – die Buchungsseite ist dann sofort weg. Wenn du ihn nur pausieren willst, stell den <b>Status</b> in der Übersicht auf <i>Inaktiv</i>.'),
    ],
    faq=[
        ('Was ist der Unterschied zwischen 1-zu-1 und den anderen Arten?', '<b>1-zu-1</b>: eine Person bucht einen Termin bei einer Person – der Normalfall. Bei <b>1-zu-Viele</b> können mehrere Teilnehmer denselben Termin buchen (z.&nbsp;B. ein Kurs). Die Art legst du in der Terminart unter <b>Buchungsart</b> fest.'),
        ('Kann ich für eine Terminart Geld verlangen?', 'Ja, über das Formular der Terminart lässt sich ein Produkt mit Bezahlung verbinden. Dazu brauchst du eingerichtete Zahlungen.'),
        ('Bekommen Kunden eine Bestätigung?', 'Ja. Im Reiter <b>Settings</b> ist <b>Bestätigungs-E-Mail senden</b> standardmäßig eingeschaltet. Dort richtest du auch Erinnerungen ein (z.&nbsp;B. 24 Stunden vorher).'),
    ],
    weiter=[('termin-eintragen/', 'Nächster Schritt', 'Einen Termin selbst eintragen')],
))

ARTIKEL.append(dict(K,
    ordner='termin-eintragen', kurz='Termin selbst eintragen',
    seitentitel='Einen Termin für einen Kunden selbst in condooOS eintragen',
    titel='Einen Termin <span>selbst eintragen</span>',
    beschreibung='So trägst du in condooOS einen Termin für einen Kunden selbst ein – etwa nach einem Telefonat – und behältst alle Buchungen im Blick.',
    lead='Ein Kunde ruft an und will einen Termin? Dann trägst du ihn in einer Minute selbst ein – und er landet im selben Kalender wie alle Online-Buchungen.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Kalender', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Buchungen öffnen', 'Klicke links auf <span class="ui">Kalender</span> und oben auf den Reiter <span class="ui">Buchungen</span>. Hier siehst du alle Termine – als <b>Liste</b> oder als <b>Kalender</b>. Links blendest du einzelne Kalender ein oder aus.'),
        ('bild', '01-buchungen.jpg', 'Seite Buchungen mit Listenansicht und dem Knopf Neue Buchung', [[51.4, 7.6, 13.4, 4.8], [86.2, 7.6, 8.4, 5.0], [17.9, 17.0, 13.4, 6.4]]),
        ('schritt', 2, 'Kontakt und Kalender wählen', 'Klicke rechts oben auf <span class="ui">Neue Buchung</span>. Suche den Kontakt über Name oder E-Mail und klicke ihn an. Darunter wählst du den Kalender, z.&nbsp;B. „Erstgespräch“.'),
        ('bild', '02-kontakt-kalender.jpg', 'Fenster Neue Buchung mit gewähltem Kontakt und Kalender', [[66.4, 19.6, 32.2, 7.0], [66.4, 33.2, 32.2, 7.2]]),
        ('tipp', 'Der Kontakt ist noch nicht angelegt? Lass das Feld einfach leer – dann wird er beim Ausfüllen des Buchungsformulars automatisch neu angelegt.'),
        ('schritt', 3, 'Tag und Uhrzeit', 'Wähle im Kalender den Tag. Rechts erscheinen alle freien Zeiten. Klicke auf die gewünschte Uhrzeit.'),
        ('bild', '03-datum-zeit.jpg', 'Monatskalender mit gewähltem Tag und freien Uhrzeiten', [[60.8, 74.2, 3.6, 5.6], [80.6, 63.4, 15.4, 7.0]]),
        ('schritt', 4, 'Angaben prüfen und buchen', 'Oben siehst du Datum und Uhrzeit. Darunter ist das Buchungsformular schon mit den Daten des Kontakts ausgefüllt. Ergänze, was fehlt, und schicke das Formular unten mit dem blauen Knopf ab.'),
        ('bild', '04-angaben.jpg', 'Zusammenfassung mit Datum, Uhrzeit und vorausgefülltem Formular', [[53.0, 39.4, 43.4, 4.0], [53.0, 46.8, 43.4, 47.0]]),
        ('schritt', 5, 'Im Kalender ansehen', 'Wechsle oben auf <span class="ui">Kalender</span>, um deine Termine nach <b>Monat</b>, <b>Woche</b> oder <b>Tag</b> zu sehen. Praktisch: Ein Klick auf eine <b>freie Stelle</b> im Kalender startet direkt eine neue Buchung zu dieser Uhrzeit.'),
        ('bild', '05-kalenderansicht.jpg', 'Tagesansicht der Buchungen mit Monat, Woche und Tag', [[60.8, 19.6, 17.4, 5.0]]),
    ],
    faq=[
        ('Wie sehe ich abgesagte Termine?', 'Schalte oben <b>Show cancelled</b> ein.'),
        ('Ein Kunde hat gebucht, aber ich sehe den Termin nicht.', 'Prüfe links, ob der Schalter bei diesem Kalender eingeschaltet ist, und ob der Termin vielleicht unter <b>Genehmigung ausstehend</b> wartet.'),
        ('Warum sind manche Uhrzeiten nicht wählbar?', 'Es werden nur Zeiten angezeigt, zu denen Kalender, Terminart und ein Teammitglied gleichzeitig frei sind – siehe <a href="../buchungskalender-erstellen/">Buchungskalender erstellen</a>.'),
    ],
    weiter=[('buchungskalender-erstellen/', 'Grundlagen', 'Einen Buchungskalender erstellen'), ('arbeitszeiten-kalender/', 'Auch wichtig', 'Arbeitszeiten &amp; Kalender verbinden')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
