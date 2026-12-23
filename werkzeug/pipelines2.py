"""Kategorie „Pipelines“, Teil 2: Einstellungen, Ansichten, Felder, Tags, Typen, Schnellaktionen, Import, Routen.
Neu bauen: python3 werkzeug/pipelines2.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='pipelines', kat_name='Pipelines')
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m: [f'⏱ ca. {m} Minuten', 'Bereich: Pipelines', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='pipeline-einstellungen', kurz='Pipeline-Einstellungen',
    seitentitel='Pipeline-Einstellungen in condooOS: Währung, Ansicht und Zugriff',
    titel='<span>Pipeline-Einstellungen</span> im Überblick',
    beschreibung='Name, Typ, Währung, Startansicht, eigene Status-Namen und wer die Pipeline sehen darf: alle Pipeline-Einstellungen in condooOS einfach erklärt.',
    lead='Hinter dem Zahnrad neben dem Pipeline-Namen steckt mehr, als man denkt. Hier stellst du Währung, Ansicht und Zugriff ein.',
    pills=pills(3),
    inhalt=[
        ('schritt', 1, 'Einstellungen öffnen', f'Klicke links auf {ui("Pipelines")} und wähle oben die Pipeline aus. Klicke dann auf das <b>Zahnrad</b> daneben.'),
        ('bild', '01-start.jpg', 'Zahnrad neben dem Namen der Pipeline', P((350, 57, 34, 34), (177, 57, 167, 34))),
        ('schritt', 2, 'Name, Typ, Ansicht und Währung', 'Hier änderst du Name und Beschreibung. Bei <b>Standardansicht</b> legst du fest, womit sich die Pipeline öffnet. Die <b>Währung</b> steht am Anfang meist auf Dollar, stelle sie auf Euro um.'),
        ('bild', '02-grund.jpg', 'Name, Typ, Standardansicht und Währung einer Pipeline', P((664, 547, 581, 44), (664, 159, 581, 44), (664, 371, 581, 44), (664, 459, 581, 44))),
        ('schritt', 3, 'Farbe und eigene Status-Namen', 'Etwas weiter unten gibst du allen Karten eine Farbe. Und du benennst den Status um, zum Beispiel „Auftrag bekommen“ statt „Als gewonnen markieren“.'),
        ('bild', '03-status.jpg', 'Kartenfarbe und eigene Namen für den Status', P((681, 452, 547, 40), (689, 282, 24, 24))),
        ('schritt', 4, 'Zugriff festlegen', f'Bei <b>Pipeline-Zugriffskontrolle</b> bestimmst du, welche Rollen oder Personen diese Pipeline sehen. Ohne Auswahl sehen sie alle. Klicke zum Schluss auf {ui("Änderungen speichern")}.'),
        ('bild', '04-zugriff.jpg', 'Zugriff nach Rolle oder Teammitglied', P((664, 351, 175, 40), (962, 351, 175, 40), (992, 640, 256, 48))),
        ('schritt', 5, 'Fertig', 'Die Beträge auf den Karten stehen jetzt in Euro. Der Zahlenwert bleibt dabei gleich, condooOS rechnet nichts um.'),
        ('bild', '05-fertig.jpg', 'Pipeline mit Beträgen in Euro', P((426, 268, 50, 16), (848, 268, 50, 16))),
        ('hinweis', 'Das rote <b>Papierkorb-Symbol</b> unten löscht die ganze Pipeline. Klicke es nur an, wenn du sie wirklich nicht mehr brauchst.'),
    ],
    faq=[
        ('Kann ich die Einstellungen später ändern?', 'Ja, jederzeit. Deine Deals bleiben dabei erhalten.'),
        ('Wofür ist die „Zeitachsenansicht“?', 'Damit bestimmst du, wie viele Tage vor und nach heute die Zeitleiste zeigt. Mehr dazu unter <a href="../pipeline-ansichten/">Ansichten und Filter</a>.'),
        ('Kann ich eine Pipeline kopieren?', 'Ja. Öffne die Auswahl mit allen Pipelines und klicke neben dem Namen auf das Kopier-Symbol.'),
    ],
    weiter=[('pipeline-ansichten/', 'Danach', 'Ansichten und Filter'), ('pipeline-anlegen/', 'Vorher', 'Deine erste Pipeline anlegen')],
))

ARTIKEL.append(dict(K,
    ordner='pipeline-ansichten', kurz='Ansichten und Filter',
    seitentitel='Pipeline in condooOS als Board, Tabelle oder Zeitleiste ansehen und filtern',
    titel='Ansichten <span>und Filter</span>',
    beschreibung='Board, Tabelle oder Zeitleiste: So wechselst du in condooOS die Ansicht deiner Pipeline und filterst nach offenen, gewonnenen oder verlorenen Deals.',
    lead='Das Board ist gut für den Alltag. Aber manchmal brauchst du eine Liste oder willst wissen, was heute fällig ist. Dafür gibt es drei Ansichten und einen Filter.',
    pills=pills(3),
    inhalt=[
        ('schritt', 1, 'Zwischen den Ansichten wechseln', 'Rechts oben sind drei kleine Symbole: <b>Board</b>, <b>Tabelle</b> und <b>Zeitleiste</b>. Ein Klick genügt, an deinen Deals ändert sich nichts.'),
        ('bild', '01-kanban.jpg', 'Symbole für Board, Tabelle und Zeitleiste', P((1060, 60, 62, 26))),
        ('schritt', 2, 'Tabelle', f'In der Tabelle stehen alle Deals untereinander, mit Phase, Wert, Status und Fälligkeit. Ein Klick auf eine Überschrift sortiert. Mit {ui("Benutzerdefinierte Spalten")} blendest du Spalten ein oder aus.'),
        ('bild', '02-tabelle.jpg', 'Pipeline als Tabelle', P((98, 181, 1150, 329), (497, 124, 247, 40))),
        ('schritt', 3, 'Zeitleiste', 'Die Zeitleiste ordnet deine Deals nach dem <b>Fälligkeitsdatum</b>. So siehst du sofort, was heute dran ist.'),
        ('bild', '03-zeitleiste.jpg', 'Zeitleiste mit den Deals von heute', P((520, 125, 398, 495), (1066, 74, 24, 28))),
        ('schritt', 4, 'Filtern', f'Das <b>Trichter-Symbol</b> neben der Suche öffnet den Filter. Zeige nur offene, nur gewonnene oder nur verlorene Deals. Du kannst auch nach Teammitglied und Wert filtern. Klicke dann auf {ui("Filter anwenden")}.'),
        ('bild', '04-filter.jpg', 'Filter nach Status', P((931, 244, 299, 52), (619, 308, 299, 52), (931, 308, 299, 52), (962, 640, 286, 48))),
        ('tipp', 'Mit <b>Stapelmodus</b> und <b>Alle einklappen</b>, den Symbolen neben dem Trichter, wird das Board bei vielen Karten übersichtlicher.'),
    ],
    faq=[
        ('In der Zeitleiste fehlt ein Deal.', 'Die Zeitleiste zeigt am Anfang nur den heutigen Tag und Deals ohne Datum. Mehr Tage stellst du beim Zahnrad unter <b>Zeitachsenansicht</b> ein.'),
        ('Kann ich eine Ansicht als Standard setzen?', 'Ja, in den <a href="../pipeline-einstellungen/">Pipeline-Einstellungen</a> unter <b>Standardansicht</b>.'),
        ('Ich sehe den Trichter nicht.', 'Auf kleinen Bildschirmen kann das Suchfeld die Symbole verdecken. Mach das Browserfenster breiter oder klappe das Menü links ein.'),
    ],
    weiter=[('pipeline-einstellungen/', 'Passt dazu', 'Pipeline-Einstellungen'), ('deals-bearbeiten/', 'Grundlagen', 'Deals verschieben und abschließen')],
))

ARTIKEL.append(dict(K,
    ordner='pipelines-importieren', kurz='Pipelines und Deals importieren',
    seitentitel='Deals und Pipelines in condooOS aus einer Tabelle importieren',
    titel='Pipelines und Deals <span>importieren</span>',
    beschreibung='So importierst du bestehende Deals aus einer CSV- oder Excel-Datei in condooOS: Datei vorbereiten, Spalten zuordnen, prüfen und übernehmen.',
    lead='Du hast deine Anfragen bisher in einer Tabelle gepflegt? Dann musst du nichts abtippen. condooOS baut daraus eine fertige Pipeline mit Phasen und Deals.',
    pills=pills(4),
    inhalt=[
        ('html', '  <p><b>So bereitest du deine Tabelle vor:</b> Die erste Zeile enthält die Überschriften, zum Beispiel Name, Wert, Phase und Beschreibung. Darunter steht pro Zeile ein Deal. Sortiere die Zeilen nach Phase, denn condooOS legt die Spalten in dieser Reihenfolge an. Speichere sie als CSV- oder Excel-Datei.</p>'),
        ('schritt', 1, 'Importer öffnen', f'Klicke links auf {ui("Pipelines")} und dann oben auf {ui("Importieren")}.'),
        ('bild', '01-start.jpg', 'Knopf Importieren über dem Board', P((872, 57, 97, 34))),
        ('schritt', 2, 'Datei auswählen', f'Lass {ui("Generic CSV")} ausgewählt. Ziehe deine Datei in das Feld oder klicke hinein und suche sie auf deinem Computer. Unterstützt werden CSV, XLS und XLSX.'),
        ('bild', '02-datei.jpg', 'Feld zum Hochladen der Datei', P((624, 467, 632, 195), (946, 347, 310, 72))),
        ('schritt', 3, 'Spalten zuordnen', 'Links steht, was condooOS braucht, rechts deine Spalte. Vieles wird automatisch erkannt. <b>Elementtitel</b> und <b>Phase</b> sind Pflicht.'),
        ('bild', '03-zuordnen.jpg', 'Zuordnung der Spalten aus der Datei', P((963, 376, 267, 36), (963, 571, 267, 36), (963, 441, 267, 36), (963, 506, 267, 36))),
        ('schritt', 4, 'Name der neuen Pipeline', f'Scrolle nach unten und gib der neuen Pipeline einen Namen. Die Phasen entstehen aus deiner Tabelle. Klicke auf {ui("Weiter zur Überprüfung")}.'),
        ('bild', '04-name.jpg', 'Name der neuen Pipeline eintragen', P((941, 656, 304, 40), (624, 564, 621, 40))),
        ('schritt', 5, 'Prüfen und importieren', f'In der Vorschau siehst du deine ersten Zeilen. Stimmt alles, klicke auf {ui("Import abschließen")}.'),
        ('bild', '05-pruefen.jpg', 'Vorschau der Daten vor dem Import', P((854, 656, 402, 40), (624, 462, 632, 166))),
        ('schritt', 6, 'Fertig', 'Deine neue Pipeline ist da, mit allen Phasen und Deals. Die Beträge stehen zuerst in Dollar. Stelle beim <b>Zahnrad</b> die Währung auf Euro um.'),
        ('bild', '06-fertig.jpg', 'Importierte Pipeline mit vier Deals', P((82, 104, 1036, 574), (350, 57, 34, 34))),
        ('hinweis', f'Benutze den Knopf {ui("Importieren")} auf dem Board. Der Menüpunkt <b>Pipelines importieren</b> ganz oben führt zurzeit auf eine Fehlerseite.'),
        ('tipp', 'Teste zuerst mit einer kleinen Datei mit drei oder vier Zeilen. Wenn alles richtig ankommt, nimmst du die ganze Tabelle.'),
    ],
    faq=[
        ('Kann ich in eine bestehende Pipeline importieren?', 'Der Importer legt immer eine neue Pipeline an.'),
        ('Werden auch Kontakte angelegt?', 'Der Importer übernimmt Titel, Beschreibung, Wert, Phase, Status und Fälligkeit. Kontakte importierst du getrennt, siehe <a href="../kontakte-importieren/">Kontakte importieren</a>.'),
        ('Kann ich aus HighLevel umziehen?', 'Ja. Wähle bei der Plattform <b>HighLevel (GHL)</b> für eine Datei oder oben den Reiter <b>GHL (API)</b> für eine direkte Verbindung.'),
    ],
    weiter=[('pipeline-einstellungen/', 'Danach', 'Währung auf Euro umstellen'), ('kontakte-importieren/', 'Passt dazu', 'Kontakte importieren')],
))

ARTIKEL.append(dict(K,
    ordner='pipeline-tags', kurz='Pipeline-Tags',
    seitentitel='Pipeline-Tags in condooOS anlegen und auf der Karte zeigen',
    titel='<span>Pipeline-Tags</span> anlegen',
    beschreibung='So legst du in condooOS farbige Pipeline-Tags wie Stammkunde oder Eilig an und zeigst sie direkt auf der Deal-Karte.',
    lead='Stammkunde, Empfehlung, eilig: Mit farbigen Tags erkennst du auf dem Board sofort, was an einem Deal besonders ist.',
    pills=pills(2),
    inhalt=[
        ('schritt', 1, 'Tags öffnen', f'Klicke links auf {ui("Pipelines")}, oben auf {ui("Tags")} und dann auf {ui("Neuer Tag")}.'),
        ('bild', '01-start.jpg', 'Seite Pipeline-Tags mit dem Knopf Neuer Tag', P((1134, 80, 115, 40), (489, 15, 56, 32))),
        ('schritt', 2, 'Name, Farbe und Anzeige', f'Gib den Namen ein und wähle weiter unten eine Farbe. Wichtig: Schalte <b>Auf Karte anzeigen</b> ein, sonst siehst du den Tag nur im geöffneten Deal. Klicke auf {ui("Erstellen Tag")}.'),
        ('bild', '02-neu.jpg', 'Neuer Tag Stammkunde mit eingeschalteter Anzeige auf der Karte', P((1196, 497, 32, 18), (764, 312, 481, 44), (1015, 640, 233, 48))),
        ('schritt', 3, 'Tag im Deal setzen', f'Öffne einen Deal, klicke bei <b>Tags</b> auf {ui("Tags auswählen")} und wähle den passenden aus. Klicke danach auf {ui("Update Deal")}.'),
        ('bild', '03-zuordnen.jpg', 'Tag-Auswahl im Deal', P((684, 483, 250, 32), (679, 390, 260, 44), (992, 640, 256, 48))),
        ('schritt', 4, 'Fertig', 'Der Tag steht jetzt farbig auf der Karte.'),
        ('bild', '04-karte.jpg', 'Deal-Karte mit dem grünen Tag Stammkunde', P((119, 288, 78, 21))),
        ('tipp', 'Nimm kräftige Farben nur für das, was wirklich auffallen soll, zum Beispiel Rot für „Eilig“.'),
    ],
    faq=[
        ('Sind das dieselben Tags wie bei Kontakten?', 'Nein. Kontakt-Tags, Ticket-Tags und Pipeline-Tags sind voneinander getrennt.'),
        ('Kann ein Deal mehrere Tags haben?', 'Ja.'),
        ('Kann ich einen Tag später umbenennen?', 'Ja, mit dem Stift in der Liste. Der neue Name erscheint dann bei allen Deals.'),
    ],
    weiter=[('pipeline-felder/', 'Danach', 'Eigene Pipeline-Felder'), ('tags-vergeben/', 'Passt dazu', 'Tags bei Kontakten')],
))

ARTIKEL.append(dict(K,
    ordner='pipeline-felder', kurz='Eigene Pipeline-Felder',
    seitentitel='Eigene Pipeline-Felder in condooOS anlegen',
    titel='Eigene <span>Pipeline-Felder</span>',
    beschreibung='So legst du in condooOS eigene Felder für deine Deals an, zum Beispiel die Teilnehmerzahl, und zeigst den Wert auf der Karte.',
    lead='Titel, Wert und Datum reichen dir nicht? Mit eigenen Feldern hältst du bei jedem Deal genau das fest, was für dich wichtig ist, etwa die Teilnehmerzahl.',
    pills=pills(3),
    inhalt=[
        ('schritt', 1, 'Pipeline-Felder öffnen', f'Klicke links auf {ui("Pipelines")}, oben auf {ui("Pipeline-Felder")} und dann auf {ui("Neues Feld")}.'),
        ('bild', '01-start.jpg', 'Seite Pipeline-Felder mit dem Knopf Neues Feld', P((1128, 80, 121, 40), (239, 15, 125, 32))),
        ('schritt', 2, 'Name und Feldtyp', 'Gib dem Feld einen Namen und wähle den <b>Feldtyp</b>. Für eine Anzahl passt „Nummer“, für eine feste Auswahl „Dropdown“.'),
        ('bild', '02-typ.jpg', 'Auswahl der Feldtypen', P((768, 394, 474, 32), (764, 181, 481, 44), (764, 277, 481, 40))),
        ('schritt', 3, 'Auf der Karte anzeigen', f'Schalte <b>Auf Board-Karte anzeigen</b> ein. Soll das Feld nur bei bestimmten Pipelines erscheinen, wähle darüber den Pipeline-Typ. Klicke auf {ui("Neues Feld erstellen")}.'),
        ('bild', '03-karte.jpg', 'Schalter Auf Board-Karte anzeigen', P((1196, 512, 32, 18), (764, 413, 481, 40), (1016, 640, 232, 48))),
        ('schritt', 4, 'Im Deal ausfüllen', f'Öffne einen Deal und klappe {ui("Deal Details")} auf. Dort steht dein neues Feld. Trage den Wert ein und klicke auf {ui("Update Deal")}.'),
        ('bild', '04-ausfuellen.jpg', 'Feld Teilnehmerzahl im Deal', P((679, 536, 260, 44), (665, 468, 579, 44), (992, 640, 256, 48))),
        ('schritt', 5, 'Fertig', 'Der Wert steht unten auf der Karte. Siehst du ihn noch nicht, lade die Seite einmal neu.'),
        ('bild', '05-fertig.jpg', 'Deal-Karten mit der Teilnehmerzahl', P((111, 320, 372, 18), (533, 295, 372, 18))),
        ('tipp', 'Zeig nur ein oder zwei Felder auf der Karte. Alles andere findest du im geöffneten Deal.'),
    ],
    faq=[
        ('Was bedeutet „Pflichtfeld“?', 'Der Deal lässt sich dann nur speichern, wenn das Feld ausgefüllt ist.'),
        ('Kann ich die Reihenfolge ändern?', 'Ja. Ziehe die Felder in der Liste an den sechs Punkten.'),
        ('Gibt es solche Felder auch bei Kontakten?', 'Ja, siehe <a href="../kontaktfelder-anlegen/">Eigene Kontaktfelder anlegen</a>.'),
    ],
    weiter=[('pipeline-typen/', 'Danach', 'Eigene Pipeline-Typen'), ('pipeline-tags/', 'Passt dazu', 'Pipeline-Tags anlegen')],
))

ARTIKEL.append(dict(K,
    ordner='pipeline-typen', kurz='Eigene Pipeline-Typen',
    seitentitel='Eigene Pipeline-Typen in condooOS: Vorlagen mit deutschen Phasen',
    titel='Eigene <span>Pipeline-Typen</span>',
    beschreibung='Ein Pipeline-Typ ist eine Vorlage: So legst du in condooOS eigene Typen mit deutschen Phasen an und nutzt sie für neue Pipelines.',
    lead='Eine Pipeline kann mehr als Verkauf: Bewerbungen, Projekte oder Aufträge. Mit einem eigenen Typ legst du die Phasen einmal fest und nutzt sie immer wieder.',
    pills=pills(3),
    inhalt=[
        ('schritt', 1, 'Pipeline-Typen öffnen', f'Klicke links auf {ui("Pipelines")}, oben auf {ui("Pipeline-Typen")} und dann auf {ui("Neuer Typ")}. Die drei vorhandenen Typen haben englische Phasen.'),
        ('bild', '01-start.jpg', 'Liste der Pipeline-Typen mit dem Knopf Neuer Typ', P((1133, 80, 116, 40), (365, 15, 122, 32), (98, 297, 1150, 146))),
        ('schritt', 2, 'Name und Beschreibung', 'Gib dem Typ einen Namen, zum Beispiel <b>Bewerbungen</b>. Der Name erscheint später auch auf den Knöpfen in der Pipeline. Farbe und Symbol helfen beim Wiedererkennen.'),
        ('bild', '02-name.jpg', 'Neuer Pipeline-Typ Bewerbungen', P((792, 151, 453, 40), (792, 229, 453, 40), (792, 467, 453, 40))),
        ('schritt', 3, 'Phasen festlegen', f'Klicke auf {ui("Phase hinzufügen")} und trage deine Phasen der Reihe nach ein. An den sechs Punkten verschiebst du sie. Klicke auf {ui("Typ erstellen")}.'),
        ('bild', '03-phasen.jpg', 'Eigene Phasen Eingegangen, Gespräch, Probetag und Zusage', P((1098, 325, 147, 28), (832, 399, 373, 168), (1030, 640, 218, 48))),
        ('schritt', 4, 'Pipeline mit diesem Typ anlegen', f'Gehe zu {ui("Pipelines")}, öffne die Auswahl neben der Überschrift und klicke auf {ui("Neue Pipeline hinzufügen")}. Wähle unter <b>Pipeline-Typ</b> deinen neuen Typ. Stelle auch hier die Währung auf Euro.'),
        ('bild', '04-pipeline.jpg', 'Neue Pipeline mit dem Typ Bewerbungen', P((664, 393, 581, 44), (217, 125, 191, 32), (966, 640, 282, 48))),
        ('schritt', 5, 'Fertig', 'Alle Phasen sind schon da. Du kannst sofort den ersten Eintrag hinzufügen.'),
        ('bild', '05-fertig.jpg', 'Neue Pipeline mit allen Phasen aus dem Typ', P((82, 104, 332, 574), (433, 104, 332, 574), (785, 104, 332, 574))),
        ('hinweis', 'Die Währung des Typs wird beim Anlegen der Pipeline zurzeit nicht übernommen. Prüfe sie deshalb in der neuen Pipeline.'),
    ],
    faq=[
        ('Ändert sich meine Pipeline, wenn ich den Typ später anpasse?', 'Die Phasen werden nur beim Anlegen übernommen. Bestehende Pipelines änderst du direkt auf dem Board.'),
        ('Kann ich die Typen Deals, Tasks und Jobs löschen?', 'Nein, sie gehören zum System. Bearbeiten kannst du sie mit dem Stift.'),
        ('Wozu brauche ich Typen noch?', 'Du kannst <a href="../pipeline-felder/">eigene Felder</a> und <a href="../schnellaktionen-pipeline/">Schnellaktionen</a> auf bestimmte Typen beschränken.'),
    ],
    weiter=[('pipeline-felder/', 'Passt dazu', 'Eigene Pipeline-Felder'), ('pipeline-anlegen/', 'Grundlagen', 'Deine erste Pipeline anlegen')],
))

ARTIKEL.append(dict(K,
    ordner='schnellaktionen-pipeline', kurz='Schnellaktionen auf der Karte',
    seitentitel='Schnellaktionen in condooOS: eigene Knöpfe auf der Deal-Karte',
    titel='<span>Schnellaktionen</span> auf der Karte',
    beschreibung='So legst du in condooOS eigene Knöpfe für deine Deal-Karten an, zum Beispiel um mit einem Klick ein Support-Ticket zu erstellen.',
    lead='Eine Schnellaktion ist ein eigener Knopf auf jeder Karte. Ein Klick, und condooOS erstellt ein Ticket, öffnet ein Formular oder startet eine Automatisierung.',
    pills=pills(4),
    inhalt=[
        ('schritt', 1, 'Schnellaktionen öffnen', f'Klicke links auf {ui("Pipelines")}, oben auf {ui("Schnellaktionen")} und dann auf {ui("Aktionsschaltfläche hinzufügen")}.'),
        ('bild', '01-start.jpg', 'Knopf Aktionsschaltfläche hinzufügen', P((1007, 156, 242, 40), (547, 15, 131, 32))),
        ('schritt', 2, 'Name, Symbol und Aktion', 'Gib dem Knopf einen Namen und wähle ein Symbol. Bei <b>Aktionstyp</b> legst du fest, was passieren soll. Wir nehmen hier <b>Support-Ticket erstellen</b>.'),
        ('bild', '02-name.jpg', 'Name, Symbol und Aktionstyp der Schnellaktion', P((764, 486, 481, 40), (764, 211, 481, 40), (764, 297, 232, 40), (1105, 285, 48, 48))),
        ('schritt', 3, 'Board und Phase wählen', f'Wähle das Ticket-Board und unbedingt auch die <b>Phase</b>. Ohne Phase meldet der Knopf später einen Fehler. Klicke auf {ui("Aktion speichern")}.'),
        ('bild', '03-ziel.jpg', 'Board Standard-Support und Phase Neu ausgewählt', P((764, 350, 481, 40), (764, 264, 481, 40), (1016, 640, 232, 48))),
        ('schritt', 4, 'Der Knopf auf der Karte', f'Gehe zurück zu {ui("Pipelines")}. Jede Karte hat jetzt unten deinen Knopf. Klicke darauf.'),
        ('bild', '04-karte.jpg', 'Blauer Ticket-Knopf auf den Deal-Karten', P((99, 291, 20, 20), (451, 270, 20, 20), (803, 270, 20, 20), (803, 422, 20, 20))),
        ('schritt', 5, 'Ticket erstellen', f'Der Name des Deals ist schon eingetragen. Ändere ihn bei Bedarf und klicke auf {ui("Erstellen")}.'),
        ('bild', '05-ticket.jpg', 'Fenster Ticket erstellen', P((731, 431, 108, 40), (441, 359, 398, 40))),
        ('schritt', 6, 'Fertig', 'Das neue Ticket liegt sofort auf deinem Ticket-Board, in der Phase, die du gewählt hast.'),
        ('bild', '06-board.jpg', 'Neues Ticket Workshop Atempause auf dem Ticket-Board', P((110, 381, 294, 101))),
        ('tipp', 'Weitere nützliche Aktionen: Tag hinzufügen, zur Pipeline hinzufügen, Formular öffnen oder Automatisierung auslösen.'),
    ],
    faq=[
        ('Kann ich den Knopf nur bei manchen Pipelines zeigen?', 'Ja. Setze unten bei <b>Auf Pipeline-Typen anwenden</b> einen Haken beim passenden Typ. Ohne Haken erscheint er überall.'),
        ('Was bedeutet „Konfigurieren für“?', 'Damit richtest du die Knöpfe je nach Rolle ein. Mit <b>Kontostandard</b> gelten sie für alle.'),
        ('Ich bekomme eine Meldung, dass Board oder Phase fehlt.', 'Bearbeite die Schnellaktion mit dem Stift und wähle Board und Phase aus. Beim Speichern weist condooOS darauf nicht hin.'),
    ],
    weiter=[('ticket-ueberblick/', 'Passt dazu', 'So funktioniert Ticketing'), ('pipeline-typen/', 'Mehr dazu', 'Eigene Pipeline-Typen')],
))

ARTIKEL.append(dict(K,
    ordner='routen-planen', kurz='Routen zu Kunden planen',
    seitentitel='Routen in condooOS planen: die beste Reihenfolge für Kundenbesuche',
    titel='<span>Routen</span> zu deinen Kunden planen',
    beschreibung='Mehrere Kundentermine an einem Tag? condooOS sortiert die Stopps deiner Pipeline zur kürzesten Route und zeigt sie auf der Karte.',
    lead='Du fährst zu mehreren Kunden? condooOS nimmt die Adressen aus deinen Deals und berechnet die beste Reihenfolge, mit Karte, Kilometern und Fahrzeit.',
    pills=pills(4),
    inhalt=[
        ('schritt', 1, 'Adresse im Deal eintragen', f'Öffne jeden Deal, den du besuchen möchtest. Trage bei <b>Ort</b> die Adresse ein, am besten mit Straße, Postleitzahl und Stadt. Klicke auf {ui("Update Deal")}.'),
        ('bild', '01-ort.jpg', 'Feld Ort im Deal', P((679, 390, 260, 44), (992, 640, 256, 48))),
        ('schritt', 2, 'Stopps auswählen', f'Klicke über dem Board auf {ui("Routen")}. Deals mit Adresse haben eine rote Nadel. Setze Haken bei den gewünschten Stopps und klicke auf {ui("Add Selected")}. Oben kannst du nach Phase oder Datum filtern.'),
        ('bild', '02-stopps.jpg', 'Vier Stopps ausgewählt', P((1121, 341, 124, 28), (505, 378, 731, 178), (505, 154, 740, 167))),
        ('schritt', 3, 'Start und Ende festlegen', f'Scrolle nach unten. Wähle das <b>Datum</b>, dazu <b>Start</b> und <b>Ende</b> der Route. Klicke dann auf {ui("Route optimieren")}.'),
        ('bild', '03-start.jpg', 'Datum, Start und Ende der Route', P((890, 644, 358, 44), (521, 150, 227, 36), (521, 272, 123, 40), (521, 394, 130, 40))),
        ('schritt', 4, 'Karte ansehen', f'Nach ein paar Sekunden siehst du die Strecke. Stelle rechts auf {ui("KM")} um. Darüber stehen Kilometer und Fahrzeit.'),
        ('bild', '04-karte.jpg', 'Berechnete Route auf der Karte mit Kilometern und Fahrzeit', P((1183, 129, 61, 25), (504, 131, 118, 20))),
        ('schritt', 5, 'Reihenfolge prüfen', f'Unter der Karte stehen die Stopps in der besten Reihenfolge. Möchtest du die Route speichern, wähle vorher oben einen <b>Fahrer</b> aus.'),
        ('bild', '05-stopps.jpg', 'Optimierte Reihenfolge der Stopps', P((504, 371, 726, 190), (1075, 339, 59, 20))),
        ('tipp', 'Plane die Route am Abend vorher. Trage bei den Deals ein Fälligkeitsdatum ein, dann filterst du mit einem Klick auf die Termine von morgen.'),
    ],
    faq=[
        ('Ein Deal hat keine Nadel.', 'Dann fehlt bei ihm die Adresse. Trage sie im Deal unter <b>Ort</b> ein.'),
        ('Berücksichtigt die Route meine Uhrzeiten?', 'Nein, sie sortiert nach der kürzesten Strecke. Hast du feste Termine, prüfe die Reihenfolge selbst.'),
        ('Warum ist „Route speichern“ grau?', 'Es fehlt vermutlich noch eine Angabe, meistens der Fahrer. Zum reinen Ansehen brauchst du nicht zu speichern.'),
    ],
    weiter=[('deal-anlegen/', 'Grundlagen', 'Einen Deal anlegen'), ('pipeline-ansichten/', 'Passt dazu', 'Ansichten und Filter')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
