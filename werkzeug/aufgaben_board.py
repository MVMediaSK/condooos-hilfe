import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(kat_id='pipelines', kat_name='Pipelines',
    ordner='aufgaben-board', kurz='Aufgaben-Board einrichten',
    seitentitel='Aufgaben-Board einrichten – condooOS',
    titel='<span>Aufgaben-Board</span> einrichten',
    beschreibung='Zu erledigen, in Arbeit, erledigt: So baust du dir in condooOS ein Board für deine Aufgaben, mit Fälligkeitsdatum und Verbindung zum Kunden.',
    lead='Zettel am Bildschirm, Notizen im Handy und trotzdem etwas vergessen? Mit einem Aufgaben-Board siehst du auf einen Blick, was ansteht, woran du gerade arbeitest und was fertig ist. Du brauchst dafür kein weiteres Programm.',
    pills=pills(5, 'Pipelines'),
    inhalt=[
        ('html', '  <p><b>So funktioniert es:</b> Ein Aufgaben-Board ist eine normale Pipeline, nur mit Aufgaben statt Verkäufen. Jede Aufgabe ist eine Karte. Sie wandert von links nach rechts, bis sie erledigt ist.</p>'),
        ('schritt', 1, 'Neue Pipeline hinzufügen', f'Klicke links auf {ui("Pipelines")}. Öffne oben die Auswahl mit den Namen deiner Pipelines und klicke auf {ui("Neue Pipeline hinzufügen")}.'),
        ('bild', '01-neu.jpg', 'Auswahl der Pipelines mit dem Eintrag Neue Pipeline hinzufügen', P((313, 104, 212, 27), (335, 57, 167, 33))),
        ('schritt', 2, 'Den Typ „Tasks“ wählen', f'Gib dem Board einen Namen, zum Beispiel „Aufgaben“. Wähle bei <b>Pipeline-Typ</b> den Eintrag {ui("Tasks")}, das ist Englisch für Aufgaben. Dieser Schritt ist wichtig: Nur dann erscheinen die Karten später beim Kunden als Aufgaben und nicht als Verkäufe.'),
        ('bild', '02-typ.jpg', 'Name und Pipeline-Typ Tasks', P((660, 327, 591, 36), (660, 151, 591, 36))),
        ('schritt', 3, 'Status umbenennen und erstellen', f'Scrolle zu <b>Status Labels</b>. „Gewonnen“ und „Verloren“ passen nicht zu Aufgaben. Schreibe stattdessen zum Beispiel „Offen“, „Erledigt“ und „Abgebrochen“. Klicke dann auf {ui("Pipeline erstellen")}.'),
        ('bild', '03-status.jpg', 'Eigene Namen für die drei Status', P((965, 653, 288, 39), (660, 269, 591, 121))),
        ('schritt', 4, 'Spalten auf Deutsch umbenennen', 'Drei Spalten sind schon da, allerdings auf Englisch. Klicke auf einen Namen, schreibe den neuen und drücke die <b>Enter-Taste</b>. Bewährt haben sich „Zu erledigen“, „In Arbeit“ und „Erledigt“.'),
        ('bild', '04-spalten.jpg', 'Spaltenname wird geändert', P((260, 109, 183, 23), (605, 107, 85, 22), (957, 107, 80, 22))),
        ('schritt', 5, 'Eine Aufgabe anlegen', f'Klicke oben rechts auf {ui("Hinzufügen Task")}. Schreibe einen klaren Titel, am besten mit einem Tätigkeitswort: „Angebot für Herrn Lenz schreiben“ statt nur „Lenz“. Trage auch gleich das <b>Fälligkeitsdatum</b> ein.'),
        ('bild', '05-aufgabe.jpg', 'Neue Aufgabe mit Titel, Beschreibung und Fälligkeitsdatum', P((673, 232, 269, 36), (969, 513, 269, 36))),
        ('schritt', 6, 'Mit einem Kunden verbinden', f'Gehört die Aufgabe zu einem Kunden, scrolle nach unten und klappe <b>Kontakte</b> auf. Klicke auf {ui("Kontakte hinzufügen")}, suche den Namen und wähle ihn aus. Dann klickst du auf {ui("Add Task")}. Für rein interne Aufgaben lässt du das Feld leer.'),
        ('bild', '06-kontakt.jpg', 'Suche nach einem Kontakt in der Aufgabe', P((680, 442, 270, 32), (965, 653, 288, 39))),
        ('schritt', 7, 'Die Aufgabe weiterziehen', 'Fängst du mit einer Aufgabe an, ziehst du die Karte nach „In Arbeit“. Klicke die Karte an, halte die Maustaste etwa eine Sekunde gedrückt und ziehe sie dann hinüber.'),
        ('bild', '07-verschieben.jpg', 'Karte in der Spalte In Arbeit', P((602, 157, 311, 92),)),
        ('schritt', 8, 'Alle Termine in der Liste sehen', f'Auf der Karte steht das Fälligkeitsdatum nicht. Klicke deshalb oben rechts auf das <b>Listen-Symbol</b>. Dort siehst du alle Aufgaben untereinander. Mit einem Klick auf {ui("Due Date")}, also Fälligkeit, sortierst du sie nach Datum.'),
        ('bild', '08-liste.jpg', 'Listenansicht mit Fälligkeitsdatum', P((960, 156, 72, 22), (1082, 62, 19, 23))),
        ('schritt', 9, 'Aufgaben beim Kunden finden', f'Öffne den Kontakt und klicke oben auf den Reiter {ui("Tasks")}. Hier stehen alle Aufgaben zu diesem Kunden. Mit {ui("Create Task")} legst du direkt eine neue an.'),
        ('bild', '09-beim-kontakt.jpg', 'Aufgabe im Reiter Tasks beim Kontakt', P((808, 61, 60, 24), (434, 157, 625, 201), (963, 117, 97, 26))),
        ('hinweis', '<b>Halte „In Arbeit“ kurz.</b> Zieh nur hinein, woran du wirklich gerade sitzt. Liegen dort zehn Karten, siehst du nicht mehr, was dran ist.'),
        ('tipp', 'Schau jeden Morgen zwei Minuten auf das Board: Was ist heute fällig? Was kann nach „Erledigt“? So bleibt es aktuell und du vergisst nichts.'),
    ],
    faq=[
        ('Kann ich Aufgaben an mein Team verteilen?', 'Ja. In der Aufgabe klickst du oben rechts auf <b>Teammitglied zuweisen</b> und wählst die Person aus.'),
        ('Was ist der Unterschied zu einem Ticket?', 'Ein Ticket ist das Anliegen eines Kunden, zum Beispiel eine Frage oder eine Reklamation. Eine Aufgabe ist etwas, das du oder dein Team erledigen müssen, ganz egal ob für einen Kunden oder intern.'),
        ('Manche Aufgaben kommen jeden Monat wieder. Geht das automatisch?', 'Dafür gibt es eine eigene Anleitung: <a href="../wiederkehrende-aufgaben/">Wiederkehrende Aufgaben</a>.'),
        ('Warum ist die Zeitleiste leer?', 'Sie zeigt am Anfang nur den heutigen Tag. Klicke auf das <b>Zahnrad</b> neben dem Namen der Pipeline und stelle unter <b>Zeitachsenansicht</b> ein, wie viele Tage vor und nach heute du sehen möchtest.'),
        ('Brauche ich für jeden Mitarbeiter ein eigenes Board?', 'Meist nicht. Ein gemeinsames Board ist übersichtlicher, weil jeder sieht, wer woran arbeitet.'),
    ],
    weiter=[('pipeline-ansichten/', 'Passt dazu', 'Ansichten und Filter'), ('wiederkehrende-aufgaben/', 'Auch hilfreich', 'Wiederkehrende Aufgaben')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
