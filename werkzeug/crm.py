"""Kategorie „CRM & Kontakte“ – Runde 1 (nur Text + Bilder, Videos folgen).
Neu bauen: python3 werkzeug/crm.py   (aus dem Ordner condooOS-Hilfe)"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='crm', kat_name='CRM &amp; Kontakte')
LISTE = '../../kontaktliste-anpassen/bilder/01-kontaktliste.jpg'
ARTIKEL = []

# ---------------------------------------------------------------- Kontaktliste anpassen
ARTIKEL.append(dict(K,
    ordner='kontaktliste-anpassen', kurz='Kontaktliste anpassen',
    seitentitel='Die Kontaktliste anpassen: Spalten ein- und ausblenden, Reihenfolge ändern',
    titel='Die Kontaktliste <span>anpassen</span>',
    beschreibung='So stellst du in condooOS ein, welche Spalten die Kontaktliste zeigt und in welcher Reihenfolge – und wie du Kontakte schnell findest.',
    lead='Zeig nur die Spalten, die du wirklich brauchst – in der Reihenfolge, die zu deiner Arbeit passt.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Kontakte', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Kontaktliste öffnen', 'Klicke links im Menü auf <span class="ui">Kontakte</span>. Du siehst alle Kontakte als Tabelle. Oben findest du die Reiter <b>Kontakte</b>, <b>Kontakttypen</b>, <b>Kontaktfelder</b>, <b>Tags</b>, <b>Smart-Listen</b> und <b>Schnellaktionen</b>.'),
        ('bild', '01-kontaktliste.jpg', 'Kontaktliste mit Suchfeld und dem Knopf Benutzerdefinierte Spalten', [[21.4, 1.6, 39.0, 3.8], [17.9, 21.3, 24.2, 4.6], [77.4, 21.3, 14.7, 4.6]]),
        ('schritt', 2, 'Kontakte suchen', 'Tippe einfach in das Feld <span class="ui">Kontakte durchsuchen…</span> – zum Beispiel einen Namen, eine E-Mail oder eine Stadt. Die Liste zeigt sofort nur noch passende Kontakte. Ein Klick auf eine Zeile öffnet die Kontaktseite.'),
        ('schritt', 3, 'Spalten ein- und ausblenden', 'Klicke auf <span class="ui">Benutzerdefinierte Spalten</span>. Es öffnet sich eine Liste mit allen Feldern. Ein <b>Häkchen</b> bedeutet: Die Spalte wird angezeigt. Klicke auf einen Eintrag, um das Häkchen zu entfernen – die Spalte verschwindet aus der Liste. Noch ein Klick, und sie ist wieder da.'),
        ('bild', '02-spalten-menue.jpg', 'Geöffnetes Menü Benutzerdefinierte Spalten mit Häkchen bei jeder Spalte', [[74.9, 26.2, 17.0, 73.6]]),
        ('bild', '03-spalte-ausgeblendet.jpg', 'Kontaktliste ohne die Spalte Company Name', [[17.9, 27.6, 79.6, 4.8]]),
        ('tipp', 'Deine Auswahl bleibt gespeichert – auch wenn du die Seite neu lädst. Blende zum Beispiel leere Spalten wie „Address Line 2“ aus, dann wird die Liste viel übersichtlicher.'),
        ('schritt', 4, 'Reihenfolge der Spalten ändern', 'Die Spalten stehen in der Liste in <b>genau der Reihenfolge</b>, in der die Felder unter <span class="ui">Kontaktfelder</span> sortiert sind. Willst du die Reihenfolge ändern, öffnest du oben den Reiter <span class="ui">Kontaktfelder</span>.'),
        ('bild', '04-kontaktfelder.jpg', 'Seite Kontaktfelder mit der Reihenfolge aller Felder', [[34.2, 1.6, 7.4, 3.8]]),
        ('schritt', 5, 'Feld an die neue Stelle ziehen', 'Links neben jedem eigenen Feld siehst du einen <b>Griff mit sechs Punkten</b> (⠿). Klicke auf den Griff, <b>halte die Maustaste etwa eine Sekunde gedrückt</b> und ziehe das Feld dann nach oben oder unten an die gewünschte Stelle. Lass los – fertig. In der Kontaktliste steht die Spalte jetzt an der neuen Position.'),
        ('bild', '05-reihenfolge.jpg', 'Eigene Kontaktfelder mit Griff zum Verschieben', [[21.3, 40.0, 2.2, 47.0]]),
        ('hinweis', 'Felder mit einem <b>Schloss</b> statt Griff sind Systemfelder (z.&nbsp;B. Vorname, Nachname). Sie stehen fest und lassen sich nicht verschieben.'),
    ],
    faq=[
        ('Gilt meine Spaltenauswahl auch für mein Team?', 'Die Auswahl der Spalten machst du für dich. Die <b>Reihenfolge</b> unter Kontaktfelder gilt dagegen für das ganze Konto – ändere sie am besten in Absprache.'),
        ('Kann ich einen Wert direkt in der Liste ändern?', 'Bei vielen Spalten erscheint beim Darüberfahren ein kleiner Stift. Damit änderst du den Wert direkt. Für alles andere öffnest du die Kontaktseite mit einem Klick auf die Zeile.'),
        ('Mir fehlt eine Spalte, z.&nbsp;B. „Geburtstag“.', 'Dann lege ein eigenes Feld an – so geht’s: <a href="../kontaktfelder-anlegen/">Eigene Kontaktfelder anlegen</a>.'),
    ],
    weiter=[('kontaktprofil/', 'Nächster Schritt', 'Die Kontaktseite nutzen')],
))

# ---------------------------------------------------------------- Kontaktprofil
ARTIKEL.append(dict(K,
    ordner='kontaktprofil', kurz='Kontaktseite nutzen',
    seitentitel='Die Kontaktseite nutzen: Details, Notizen und Verlauf',
    titel='Die <span>Kontaktseite</span> nutzen',
    beschreibung='Auf der Kontaktseite in condooOS siehst du alles zu einer Person: Daten, Tags, Notizen, Nachrichten, Deals und mehr. So arbeitest du damit.',
    lead='Alles zu einer Person auf einen Blick: Kontaktdaten, Notizen, Nachrichten, Deals, Rechnungen und Termine.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Kontakte', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Kontaktseite öffnen', 'Klicke in der Kontaktliste auf einen Kontakt. Die Kontaktseite hat drei Bereiche:<br>'
            '<b>Links</b> – die Daten: Kontakt-Besitzer, Abteilung, Tags, E-Mails, Telefonnummern, Adressen, Sprache und ganz unten <b>Weitere Infos</b> mit deinen eigenen Feldern.<br>'
            '<b>Mitte</b> – die Reiter <b>Aktivität</b>, <b>Nachrichten</b>, <b>Notizen</b>, <b>Dateien</b>, <b>Formulare</b>, <b>Deals</b>, <b>Tasks</b> und <b>Jobs</b>.<br>'
            '<b>Rechts</b> – eine Übersicht zum Aufklappen, z.&nbsp;B. Automatisierungen, Rechnungen, Zahlungen und Buchungen.'),
        ('bild', '01-profil.jpg', 'Kontaktseite mit Daten links, Reitern in der Mitte und Übersicht rechts', [[16.9, 7.0, 15.0, 92.6], [34.8, 7.4, 46.5, 4.6], [83.5, 7.0, 15.0, 92.8]]),
        ('schritt', 2, 'Daten ändern', 'Klicke links auf einen Bereich, zum Beispiel <b>Telefonnummern</b>, um ihn aufzuklappen. Mit dem <b>+</b> fügst du eine weitere Nummer, E-Mail oder Adresse hinzu.'),
        ('schritt', 3, 'Änderungen speichern', 'Sobald du etwas änderst, erscheint links oben ein gelber Hinweis <b>„Unsaved changes“</b>. Klicke auf <span class="ui">Änderungen speichern</span>. Mit <span class="ui">Discard</span> verwirfst du die Änderung wieder.'),
        ('bild', '03-speichern.jpg', 'Hinweis Unsaved changes mit dem Knopf Änderungen speichern', [[16.7, 7.4, 15.5, 8.4]]),
        ('hinweis', 'Automatisierungen, die auf eine Änderung reagieren (zum Beispiel auf ein neues Tag), starten <b>erst nach dem Speichern</b>.'),
        ('schritt', 4, 'Notiz schreiben', 'Öffne in der Mitte den Reiter <span class="ui">Notizen</span>. Schreib deine Notiz in das Feld, zum Beispiel was im letzten Telefonat besprochen wurde. Mit <b>@</b> erwähnst du ein Teammitglied – es bekommt dann eine Benachrichtigung. Klicke auf <span class="ui">Notiz hinzufügen</span>.'),
        ('bild', '04-notiz-schreiben.jpg', 'Reiter Notizen mit einer Beispiel-Notiz im Eingabefeld', [[33.2, 17.6, 49.6, 11.6], [72.5, 30.1, 10.0, 4.8]]),
        ('schritt', 5, 'Notiz wiederfinden', 'Die Notiz steht jetzt unter <b>Bisherige Notizen</b> – mit Name und Uhrzeit. So weiß jeder im Team, wer wann was eingetragen hat.'),
        ('bild', '05-notiz-gespeichert.jpg', 'Gespeicherte Notiz mit Name und Datum', [[33.3, 41.3, 49.5, 12.8]]),
        ('tipp', 'Im Reiter <b>Aktivität</b> siehst du den ganzen Verlauf eines Kontakts – Nachrichten, Formulare, Termine und mehr – in zeitlicher Reihenfolge.'),
    ],
    faq=[
        ('Ein Reiter ist leer, obwohl es Daten geben müsste.', 'Manche Bereiche laden erst, wenn du sie öffnest. Warte einen Moment oder klicke kurz auf einen anderen Reiter und wieder zurück.'),
        ('Wie lösche ich einen Kontakt?', 'Das geht in der Kontaktliste: Kontakt anhaken und über <span class="ui">Massenaktionen</span> › <span class="ui">Löschen</span>. Siehe <a href="../sammelaktionen/">Mehrere Kontakte auf einmal bearbeiten</a>.'),
        ('Ich sehe „Kontakt-Besitzer“ und „Abteilung“ nur grau.', 'Diese Bereiche sind nur nutzbar, wenn in eurem Konto Abteilungen eingerichtet sind und deine Rolle das erlaubt.'),
    ],
    weiter=[('tags-vergeben/', 'Nächster Schritt', 'Tags anlegen und vergeben')],
))

# ---------------------------------------------------------------- Tags
ARTIKEL.append(dict(K,
    ordner='tags-vergeben', kurz='Tags anlegen und vergeben',
    seitentitel='Tags in condooOS anlegen und Kontakten zuweisen',
    titel='Tags <span>anlegen und vergeben</span>',
    beschreibung='Mit Tags markierst du Kontakte in condooOS, zum Beispiel als „Heißer Lead“ oder „Newsletter“. So legst du Tags an und weist sie zu.',
    lead='Tags sind kleine Etiketten für deine Kontakte – zum Beispiel „Heißer Lead“, „Stammkunde“ oder „Newsletter“. Damit kannst du später filtern und Automatisierungen starten.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Kontakte', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Tags-Seite öffnen', 'Klicke links auf <span class="ui">Kontakte</span> und oben auf den Reiter <span class="ui">Tags</span>. Dann klickst du rechts oben auf <span class="ui">Neuer Tag</span>.'),
        ('schritt', 2, 'Tag gestalten', 'Gib einen <b>Tag-Namen</b> ein. Wähle die <b>Form</b> (Pille oder Square) und eine <b>Farbe</b> – entweder über das Farbfeld oder mit einem Farbcode wie <b>#E8590C</b>. Oben siehst du sofort eine Vorschau.'),
        ('bild', '01-tag-erstellen.jpg', 'Formular Tag erstellen mit Vorschau, Name, Form und Farbe', [[67.6, 13.7, 31.0, 52.4]]),
        ('schritt', 3, 'Speichern', 'Klicke auf <span class="ui">Tag erstellen</span>. Das neue Tag steht jetzt in der Liste.'),
        ('bild', '02-tag-erstellt.jpg', 'Tag-Liste mit dem neuen Tag', [[17.9, 32.8, 80.2, 5.6]]),
        ('tipp', 'Viele Tags? Lege mit <span class="ui">Neuer Ordner</span> Ordner an, zum Beispiel „Interessen“ oder „Status“, und ziehe die Tags hinein.'),
        ('schritt', 4, 'Tag einem Kontakt zuweisen', 'Öffne den Kontakt. Links klappst du den Bereich <b>Tags</b> auf und klickst auf das <b>+</b>. Wähle das Tag aus der Liste aus – oder tippe einen neuen Namen ein und drücke <b>Enter</b>, dann wird das Tag gleich neu angelegt.'),
        ('bild', '03-tag-auswaehlen.jpg', 'Bereich Tags auf der Kontaktseite mit Auswahlliste', [[16.9, 42.2, 15.0, 10.8], [29.5, 49.1, 12.6, 9.0]]),
        ('schritt', 5, 'Änderung speichern', 'Das Tag erscheint farbig beim Kontakt. Klicke oben links auf <span class="ui">Änderungen speichern</span> – erst dann ist das Tag wirklich gespeichert.'),
        ('bild', '04-speichern.jpg', 'Tag beim Kontakt und Knopf Änderungen speichern', [[16.7, 7.4, 15.5, 8.4], [17.5, 58.1, 9.4, 3.9]]),
        ('tipp', 'Ein Tag gleich vielen Kontakten geben? Das geht in der Liste mit den <a href="../sammelaktionen/">Massenaktionen</a>.'),
    ],
    faq=[
        ('Wie entferne ich ein Tag von einem Kontakt?', 'Klicke beim Kontakt auf das kleine <b>×</b> im Tag und speichere die Änderung.'),
        ('Kann ich ein gelöschtes Tag zurückholen?', 'Nein. Das Löschen eines Tags oder Ordners ist endgültig. condooOS fragt vorher noch einmal nach.'),
        ('Wofür sind Tags gut?', 'Du kannst Kontakte nach Tags <a href="../smart-listen/">filtern</a>, Smart-Listen bauen und Automatisierungen starten, sobald ein Kontakt ein bestimmtes Tag bekommt.'),
    ],
    weiter=[('smart-listen/', 'Nächster Schritt', 'Kontakte filtern & Smart-Listen')],
))

# ---------------------------------------------------------------- Smart-Listen
ARTIKEL.append(dict(K,
    ordner='smart-listen', kurz='Filtern & Smart-Listen',
    seitentitel='Kontakte filtern und als Smart-Liste speichern',
    titel='Kontakte filtern &amp; <span>Smart-Listen</span>',
    beschreibung='So filterst du in condooOS deine Kontakte nach Stadt, Tag oder anderen Feldern und speicherst den Filter als Smart-Liste.',
    lead='Finde genau die Kontakte, die du brauchst – zum Beispiel alle Kunden aus einer Stadt. Und speichere den Filter, damit du ihn mit einem Klick wieder hast.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Kontakte', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Filter öffnen', 'Klicke in der Kontaktliste rechts oben auf <span class="ui">Filter</span>. Rechts öffnet sich das Fenster <b>Kontakte filtern</b>.'),
        ('bild', LISTE, 'Kontaktliste mit dem Knopf Filter', [[92.4, 21.3, 5.2, 4.6]]),
        ('schritt', 2, 'Regel festlegen', 'Jede Regel hat drei Teile:<br>'
            '<b>Feld</b> – wonach gefiltert wird, z.&nbsp;B. <i>Stadt</i>, <i>E-Mail</i> oder ein Tag.<br>'
            '<b>Operator</b> – wie verglichen wird, z.&nbsp;B. <i>Enthält</i>.<br>'
            '<b>Wert</b> – was gesucht wird, z.&nbsp;B. <i>Dresden</i>.'),
        ('bild', '01-filter-regel.jpg', 'Filterregel Stadt enthält Dresden', [[57.6, 25.1, 40.4, 27.6]]),
        ('schritt', 3, 'Mehrere Regeln kombinieren (optional)', 'Mit <span class="ui">Bedingung</span> fügst du eine weitere Regel hinzu. Oben wählst du, ob <span class="ui">Alle erfüllen</span> (jede Regel muss passen) oder <span class="ui">Beliebige erfüllen</span> (eine Regel reicht) gelten soll.'),
        ('schritt', 4, 'Als Filter speichern', 'Gib unten einen Namen ein, zum Beispiel „Kunden aus Dresden“, und klicke auf <span class="ui">Als Filter speichern</span>. Mit <span class="ui">Ergebnisse aktualisieren</span> wendest du den Filter an.'),
        ('bild', '02-filter-name.jpg', 'Name des gespeicherten Filters und Knopf Als Filter speichern', [[58.6, 82.6, 39.2, 5.2]]),
        ('schritt', 5, 'Filter mit einem Klick nutzen', 'Dein gespeicherter Filter erscheint als eigener Reiter direkt über der Liste – neben <b>Alle Kontakte</b>. Ein Klick darauf, und du siehst nur noch die passenden Kontakte.'),
        ('bild', '03-gefiltert.jpg', 'Kontaktliste mit gespeichertem Filter als Reiter, nur Kontakte aus Dresden', [[25.2, 15.9, 12.4, 3.8], [79.5, 32.0, 9.8, 60.4]]),
        ('schritt', 6, 'Smart-Listen verwalten', 'Alle gespeicherten Filter findest du auch oben im Reiter <span class="ui">Smart-Listen</span>. Dort kannst du sie umbenennen (Stift) oder löschen (Papierkorb).'),
        ('bild', '04-smart-listen.jpg', 'Seite Intelligente Listen mit der gespeicherten Liste', [[45.2, 1.6, 7.2, 3.8], [17.9, 32.8, 80.2, 5.6]]),
        ('tipp', 'Eine Smart-Liste aktualisiert sich von selbst: Kommt ein neuer Kontakt aus Dresden dazu, ist er automatisch in der Liste.'),
    ],
    faq=[
        ('Wie komme ich zurück zu allen Kontakten?', 'Klicke über der Liste auf den Reiter <b>Alle Kontakte</b>.'),
        ('Kann ich einen Filter nur kurz nutzen, ohne ihn zu speichern?', 'Ja. Lege die Regel fest und klicke direkt auf <span class="ui">Ergebnisse aktualisieren</span>. Mit <span class="ui">Filter löschen</span> ist alles wieder zurückgesetzt.'),
    ],
    weiter=[('kontaktfelder-anlegen/', 'Nächster Schritt', 'Eigene Kontaktfelder anlegen')],
))

# ---------------------------------------------------------------- Kontaktfelder
ARTIKEL.append(dict(K,
    ordner='kontaktfelder-anlegen', kurz='Eigene Kontaktfelder',
    seitentitel='Eigene Kontaktfelder in condooOS anlegen',
    titel='Eigene <span>Kontaktfelder</span> anlegen',
    beschreibung='So legst du in condooOS eigene Felder für Kontakte an – zum Beispiel Geburtstag, Branche oder Kundennummer – und sortierst sie.',
    lead='Du willst Geburtstag, Branche oder Kundennummer speichern? Lege dafür einfach ein eigenes Feld an.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Kontakte', 'Für Administratoren'],
    inhalt=[
        ('schritt', 1, 'Kontaktfelder öffnen', 'Klicke links auf <span class="ui">Kontakte</span> und oben auf den Reiter <span class="ui">Kontaktfelder</span>. Hier siehst du alle Felder, die ein Kontakt haben kann. Felder mit einem <b>Schloss</b> sind Systemfelder, die immer da sind.'),
        ('bild', '01-kontaktfelder.jpg', 'Seite Kontaktfelder mit dem Knopf Feld hinzufügen', [[87.8, 8.8, 9.8, 4.8]]),
        ('schritt', 2, 'Neues Feld anlegen', 'Klicke rechts oben auf <span class="ui">Feld hinzufügen</span>. Gib eine <b>Bezeichnung</b> ein (z.&nbsp;B. „Geburtstag“) und wähle den <b>Feldtyp</b>. Zur Auswahl stehen u.&nbsp;a. Texteingabe, Textbereich, Zahl, Datumsauswahl, Dropdown, Kontrollkästchen, Website-URL, E-Mail, Telefonnummer und Datei-Upload.'),
        ('bild', '03-feld-erstellen.jpg', 'Formular Feld erstellen mit Bezeichnung und Feldtyp Datumsauswahl', [[67.6, 16.5, 30.2, 40.6], [67.6, 59.8, 21.6, 23.4]]),
        ('schritt', 3, 'Optionen wählen', 'Darunter legst du fest, wie sich das Feld verhält:<br>'
            '<b>Pflichtfeld</b> – muss immer ausgefüllt werden.<br>'
            '<b>Sichtbar im Popup „Neuer Kontakt“</b> – erscheint gleich beim Anlegen eines Kontakts.<br>'
            '<b>Als eindeutig markieren</b> – kein Wert darf doppelt vorkommen (gut für Kundennummern).<br>'
            'Oben bei <b>Kontakttypen</b> kannst du das Feld auf bestimmte Typen beschränken, z.&nbsp;B. nur Personen. Leer lassen heißt: für alle.'),
        ('schritt', 4, 'Erstellen', 'Klicke auf <span class="ui">Erstellen</span>. Das neue Feld steht jetzt unten in der Liste. Bei jedem Kontakt findest du es links unter <b>Weitere Infos</b> – und in der Kontaktliste als Spalte.'),
        ('bild', '04-feld-hinzugefuegt.jpg', 'Neues Feld am Ende der Liste und Meldung Feld hinzugefügt', [[18.0, 82.0, 79.5, 5.0], [76.2, 3.2, 22.4, 5.0]]),
        ('schritt', 5, 'Reihenfolge festlegen', 'Die Reihenfolge hier ist auch die Reihenfolge der Spalten in der Kontaktliste. Um ein Feld zu verschieben: Griff mit den <b>sechs Punkten</b> (⠿) anklicken, <b>etwa eine Sekunde gedrückt halten</b> und dann an die neue Stelle ziehen.'),
        ('bild', '02-eigene-felder.jpg', 'Eigene Felder mit Griff zum Verschieben', [[21.3, 40.0, 2.2, 47.0]]),
    ],
    faq=[
        ('Kann ich ein Feld wieder löschen?', 'Ja, über das Menü in der Zeile. Aber Vorsicht: Das Löschen ist endgültig – auch alle Werte, die in diesem Feld gespeichert waren, sind dann weg.'),
        ('Wofür ist der „Merge-Key“, z.&nbsp;B. {{contact.geburtstag}}?', 'Das ist ein Platzhalter. Schreibst du ihn in eine E-Mail, setzt condooOS dort automatisch den Wert des Kontakts ein.'),
        ('Warum kann ich ein Systemfeld nicht verschieben?', 'Systemfelder wie Vorname oder Nachname sind fest eingebaut. Sie lassen sich nicht umbenennen, verschieben oder löschen.'),
    ],
    weiter=[('kontakte-importieren/', 'Nächster Schritt', 'Kontakte importieren')],
))

# ---------------------------------------------------------------- Import
ARTIKEL.append(dict(K,
    ordner='kontakte-importieren', kurz='Kontakte importieren',
    seitentitel='Kontakte aus einer CSV-Datei in condooOS importieren',
    titel='Kontakte <span>importieren</span>',
    beschreibung='So holst du viele Kontakte auf einmal in condooOS – aus einer CSV-Datei, zum Beispiel aus Excel oder einem anderen CRM.',
    lead='Du hast deine Kontakte schon in Excel oder einem anderen Programm? Dann holst du sie mit einer CSV-Datei in wenigen Minuten nach condooOS.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Kontakte', 'Für Administratoren'],
    inhalt=[
        ('schritt', 1, 'Datei vorbereiten', 'Du brauchst eine <b>CSV-Datei</b>. In Excel geht das über <b>Datei › Speichern unter › CSV</b>. Wichtig: In der <b>ersten Zeile</b> müssen die Spaltenüberschriften stehen, also z.&nbsp;B. Vorname, Nachname, E-Mail, Telefon. Mehrere Tags schreibst du in eine Spalte, getrennt durch Kommas.'),
        ('html', '  <div class="tipp"><b>Vorlage:</b> Lade dir unsere <a href="beispiel-import.csv" download>Beispiel-Datei (CSV)</a> herunter und ersetze die Beispielzeilen durch deine Kontakte.</div>'),
        ('schritt', 2, 'Import öffnen', 'Klicke in der Kontaktliste rechts oben auf <span class="ui">Importieren</span>.'),
        ('bild', LISTE, 'Kontaktliste mit dem Knopf Importieren', [[69.8, 8.8, 7.6, 4.8]]),
        ('schritt', 3, 'Datei auswählen', 'Klicke auf <span class="ui">Datei auswählen</span> und wähle deine Datei (bis 25&nbsp;MB). Darunter stehen noch einmal die wichtigsten Tipps. Klicke dann auf <span class="ui">Weiter: Felder zuordnen</span>.'),
        ('bild', '02-datei-gewaehlt.jpg', 'Ausgewählte Datei und Knopf Weiter Felder zuordnen', [[76.2, 29.4, 13.8, 5.2], [83.4, 90.9, 14.8, 5.6]]),
        ('schritt', 4, 'Einwilligung und Dubletten', 'condooOS zeigt dir, wie viele Zeilen und Spalten gefunden wurden. Darunter wählst du:<br>'
            '<b>Opt-in List</b> – zu welcher Liste die Kontakte ihre Einwilligung gegeben haben.<br>'
            '<b>Doppelte Kontakte</b> – was passieren soll, wenn ein Kontakt schon existiert. Am sichersten ist <i>Zeile überspringen</i>.'),
        ('bild', '03-zuordnen-oben.jpg', 'Bereiche Opt-in List und Doppelte Kontakte', [[67.6, 24.5, 30.4, 15.5], [67.6, 42.6, 30.4, 21.2]]),
        ('hinweis', 'Importiere nur Kontakte, die dir ihre Einwilligung gegeben haben (DSGVO). Eine frühere Abmeldung eines Kontakts wird beim Import nie überschrieben.'),
        ('schritt', 5, 'Spalten zuordnen', 'Für jede Spalte deiner Datei siehst du links den Namen und ein Beispiel. Rechts steht, in welches condooOS-Feld sie kommt. Meistens erkennt condooOS das von selbst. Steht irgendwo <b>Nicht importieren</b>, wähle das passende Feld von Hand aus – im Beispiel wird die Spalte „Stadt“ dem Feld <b>City</b> zugeordnet.'),
        ('bild', '05-stadt-zugeordnet.jpg', 'Zuordnung der Spalte Stadt zum Feld City und Knopf Import starten', [[67.6, 61.9, 30.4, 9.8], [88.5, 90.9, 9.8, 5.6]]),
        ('schritt', 6, 'Import starten', 'Klicke auf <span class="ui">Import starten</span>. Oben rechts siehst du das Ergebnis, z.&nbsp;B. <b>„2 importiert, 0 aktualisiert, 0 übersprungen“</b>. Die neuen Kontakte stehen ganz oben in der Liste.'),
        ('bild', '06-importiert.jpg', 'Meldung 2 importiert und die neuen Kontakte oben in der Liste', [[76.2, 2.8, 22.4, 7.0], [17.9, 32.0, 79.6, 11.2]]),
    ],
    faq=[
        ('Kann ich Kontakte aus HighLevel übernehmen?', 'Ja. Kontakt-Exporte aus HighLevel (GHL) werden direkt unterstützt, die Spalten ordnet condooOS dabei automatisch zu.'),
        ('Woran erkennt condooOS doppelte Kontakte?', 'Welche Felder dafür zählen (z.&nbsp;B. E-Mail oder Telefon), legt ein Administrator unter <b>Einstellungen › Kontaktabgleich (CSV-Importe)</b> fest.'),
        ('Meine Umlaute sehen nach dem Import komisch aus.', 'Speichere die Datei in Excel als <b>„CSV UTF-8“</b> und importiere sie noch einmal.'),
    ],
    weiter=[('sammelaktionen/', 'Nächster Schritt', 'Mehrere Kontakte auf einmal bearbeiten')],
))

# ---------------------------------------------------------------- Sammelaktionen
ARTIKEL.append(dict(K,
    ordner='sammelaktionen', kurz='Massenaktionen',
    seitentitel='Mehrere Kontakte auf einmal bearbeiten (Massenaktionen)',
    titel='Mehrere Kontakte <span>auf einmal bearbeiten</span>',
    beschreibung='Mit den Massenaktionen in condooOS vergibst du Tags, startest Abläufe oder löschst viele Kontakte auf einmal.',
    lead='Tags vergeben, Kontakte in einen Ablauf schicken oder aufräumen – für viele Kontakte gleichzeitig, mit wenigen Klicks.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Kontakte', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Kontakte auswählen', 'Setze in der Kontaktliste links das <b>Häkchen</b> bei allen Kontakten, die du bearbeiten willst. Mit dem Kästchen ganz oben in der Kopfzeile wählst du alle auf einmal aus. Tipp: Halte die <b>Umschalttaste</b> gedrückt und klicke, um einen ganzen Bereich auszuwählen.'),
        ('bild', '01-auswahl.jpg', 'Drei ausgewählte Kontakte und der Knopf Massenaktionen', [[18.4, 43.0, 79.2, 16.6], [65.1, 21.3, 12.0, 4.6]]),
        ('schritt', 2, 'Massenaktion wählen', 'Sobald etwas ausgewählt ist, erscheint oben der Knopf <span class="ui">Massenaktionen (3)</span> – die Zahl zeigt, wie viele Kontakte gewählt sind. Ein Klick öffnet das Menü. Du kannst unter anderem:<br>'
            '<b>Tags hinzufügen / entfernen</b> · <b>Kontakttyp festlegen</b> · <b>Zu Flow hinzufügen</b> oder <b>Aus Flow entfernen</b> (Automatisierung) · <b>KI-Agent zuweisen</b> · <b>Nachricht senden</b> · <b>Zur Liste hinzufügen</b> · <b>Mitgliedschaft &amp; Zugriff</b> · <b>Zum Dialer senden</b> · <b>Löschen</b>'),
        ('bild', '02-menue.jpg', 'Geöffnetes Menü Massenaktionen', [[64.2, 26.2, 13.8, 37.8]]),
        ('schritt', 3, 'Beispiel: Tag an viele Kontakte vergeben', 'Wähle <span class="ui">Tags hinzufügen / entfernen</span>. Bei <b>Aktion</b> steht <i>Tags hinzufügen</i> – hier kannst du auch auf <i>entfernen</i> umstellen. Wähle unter <b>Tags</b> das gewünschte Tag und klicke auf <span class="ui">Änderungen übernehmen</span>.'),
        ('bild', '03-tags-dialog.jpg', 'Fenster Tags hinzufügen oder entfernen für 3 ausgewählte Kontakte', [[34.0, 30.5, 32.2, 39.0]]),
        ('hinweis', '<b>Löschen</b> ist endgültig und lässt sich nicht rückgängig machen. condooOS fragt vorher noch einmal nach – prüfe deine Auswahl gut.'),
        ('tipp', 'Kombiniere Massenaktionen mit einem <a href="../smart-listen/">Filter</a>: erst z.&nbsp;B. alle Kontakte aus Dresden filtern, dann oben alle auswählen und ihnen ein Tag geben.'),
    ],
    faq=[
        ('Was bedeutet „Zum Dialer senden“?', 'Die ausgewählten Kontakte kommen in die Anrufliste des Wählprogramms, das sie dann nacheinander anruft.'),
        ('Was ist ein „Flow“?', 'Ein Flow ist eine Automatisierung, zum Beispiel eine E-Mail-Serie. Mit <b>Zu Flow hinzufügen</b> startest du sie für alle ausgewählten Kontakte.'),
    ],
    weiter=[('kontakt-anlegen/', 'Grundlagen', 'Einen neuen Kontakt anlegen'), ('kontaktliste-anpassen/', 'Zurück zum Anfang', 'Die Kontaktliste anpassen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
