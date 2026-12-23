"""Weitere Einstellungen: Rollen, Kontofelder, Schnellaktionen, Blueprints, Protokolle, 2FA-Pflicht, API, MCP.
Neu bauen: python3 werkzeug/einstellungen_mehr.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []


K = dict(kat_id='konto', kat_name='Einstellungen')
ADMIN = lambda m: [f'⏱ ca. {m} Minuten', 'Bereich: Einstellungen', 'Für Admins']

ARTIKEL.append(dict(K, ordner='rollen-rechte', kurz='Rollen und Rechte',
    seitentitel='Rollen und Rechte im Team festlegen – condooOS',
    titel='<span>Rollen und Rechte</span> festlegen',
    beschreibung='Wer darf was sehen, ändern oder löschen? So legst du in condooOS eigene Rollen an und gibst sie deinen Teammitgliedern.',
    lead='Deine Kraft am Empfang braucht Termine und Kontakte, aber keine Rechnungen. Und niemand soll versehentlich Kunden löschen. Mit einer eigenen Rolle legst du genau fest, was jemand sieht und darf.',
    pills=ADMIN(7),
    inhalt=[
        ('html', '  <p><b>So hängt es zusammen:</b> Eine Rolle ist wie ein Schlüsselbund. Du stellst ihn einmal zusammen und gibst ihn dann jedem, der ihn braucht. Änderst du die Rolle, gilt das für alle, die sie haben.</p>'),
        ('schritt', 1, 'Rollen öffnen', f'Gehe zu {ui("Einstellungen")} › {ui("Benutzer & Zugriff")} › {ui("Rollen")}. Zwei Rollen sind schon da. „Account Admin“ ist die Rolle mit sehr vielen Rechten, gib sie nur dir und sehr wenigen Vertrauten. Klicke auf {ui("Neue Rolle")}.'),
        ('bild', '01-rollen.jpg', 'Liste der Rollen mit dem Knopf Neue Rolle', P((1130, 88, 119, 40), (288, 258, 960, 188))),
        ('schritt', 2, 'Rolle benennen', f'Nenne die Rolle nach der Aufgabe, nicht nach der Person: „Empfang“ statt „Anna“. In die Beschreibung schreibst du kurz, wofür sie da ist. Klicke auf {ui("Rolle speichern")}.'),
        ('bild', '02-name.jpg', 'Name und Beschreibung der neuen Rolle', P((1016, 644, 232, 44), (764, 175, 492, 44))),
        ('schritt', 3, 'Abmelden und Startseite einstellen', 'Eine neue Rolle darf zuerst gar nichts. Oben legst du fest, nach welcher Zeit ohne Aktivität jemand <b>automatisch abgemeldet</b> wird. An einem Computer am Empfang, den viele benutzen, ist eine kurze Zeit sinnvoll. Weiter unten wählst du die Seite, die nach dem Anmelden erscheint.'),
        ('bild', '03-start.jpg', 'Sicherheitseinstellungen der Rolle', P((48, 345, 575, 38), (48, 676, 188, 38), (1187, 252, 36, 20))),
        ('schritt', 4, 'Bereiche freischalten', 'Scrolle zu den Berechtigungen. Mit dem Häkchen rechts schaltest du einen ganzen Bereich frei. Für den Empfang reichen Dashboard, Kalender, Nachrichten und Kontakte. Die Namen sind hier auf Englisch, die Übersetzung steht weiter unten.'),
        ('bild', '04-bereiche.jpg', 'Bereiche mit Häkchen zum Umschalten', P((1174, 378, 22, 20), (1174, 154, 22, 20), (1174, 266, 22, 20), (1174, 322, 22, 20))),
        ('schritt', 5, 'Genauer einstellen und speichern', f'Klicke auf den Pfeil rechts, um einen Bereich zu öffnen. Jetzt siehst du für jeden Punkt vier Rechte: Lesen, Erstellen, Aktualisieren und Löschen. Nimm in der Zeile <b>Contacts</b> das Häkchen bei <b>Löschen</b> weg. So kann der Empfang Kontakte pflegen, aber nicht entfernen. Klicke zum Schluss auf {ui("SAVE")}, das heißt Speichern.'),
        ('bild', '05-loeschen.jpg', 'Bereich Contacts ohne das Recht Löschen', P((1046, 450, 24, 24), (1184, 8, 84, 39), (24, 436, 1220, 51))),
        ('schritt', 6, 'Rolle einem Mitglied geben', f'Öffne {ui("Benutzer & Zugriff")} › {ui("Team")}. In der Spalte <b>Rolle</b> klickst du bei der Person auf die bisherige Rolle und wählst die neue aus.'),
        ('bild', '06-team.jpg', 'Teamliste mit der Auswahl der Rolle', P((585, 268, 146, 28), (288, 258, 960, 47))),
        ('html', """  <h2>Die englischen Namen auf Deutsch</h2>
  <ul>
    <li><b>Calendars</b> – Kalender und Termine</li>
    <li><b>Messages</b> – Nachrichten im Posteingang</li>
    <li><b>Contacts</b> – Kontakte</li>
    <li><b>Forms</b> – Formulare</li>
    <li><b>Payments</b> – Zahlungen und Rechnungen</li>
    <li><b>Media</b> – Bilder und Dateien</li>
    <li><b>Pipelines</b> – Verkaufschancen und Aufgaben</li>
    <li><b>Automations</b> – Automatisierungen</li>
    <li><b>Integrations</b> – Verbindungen zu anderen Diensten</li>
  </ul>"""),
        ('hinweis', '<b>Nimm dir nicht selbst die Rechte weg.</b> Ändere nie die Rolle, die du gerade hast, ohne dass eine zweite Person Admin ist. Sonst kommst du womöglich nicht mehr an die Einstellungen.'),
        ('tipp', 'Gib lieber zu wenig als zu viel frei. Fehlt etwas, meldet sich die Person sofort. Hat jemand zu viele Rechte, merkst du es oft erst, wenn etwas gelöscht ist.'),
    ],
    faq=[
        ('Muss ich jede Rolle von null anfangen?', 'Nein. In der Liste der Rollen hat jede Zeile ein <b>Kopier-Symbol</b>. Damit machst du eine Kopie und änderst nur, was anders sein soll.'),
        ('Was bedeutet „In zukünftige Funktionsupdates einbeziehen“?', 'Ist der Schalter an, bekommt die Rolle neue Funktionen von condooOS automatisch dazu. Für eingeschränkte Rollen wie den Empfang lässt du ihn besser aus.'),
        ('Wie prüfe ich, ob alles stimmt?', 'Bitte die Person, sich ab- und wieder anzumelden, und schaut gemeinsam kurz nach: Sind alle nötigen Menüpunkte da? Fehlt der Löschen-Knopf?'),
        ('Wie lade ich jemanden ins Team ein?', 'Das zeigt dir die Anleitung <a href="../team-einladen/">Team einladen</a>.'),
        ('Eine Person verlässt die Firma. Was mache ich?', 'Entferne sie in der Teamliste, statt nur die Rolle zu ändern. Prüfe danach auch, ob es <a href="../api-schluessel/">API-Schlüssel</a> gibt, die sie kannte.'),
    ],
    weiter=[('team-einladen/', 'Passt dazu', 'Team einladen'), ('zwei-faktor-pflicht/', 'Auch hilfreich', 'Zwei-Faktor-Pflicht fürs Team')],
))

ARTIKEL.append(dict(K, ordner='kontofelder', kurz='Kontofelder nutzen',
    seitentitel='Kontofelder: Firmenangaben einmal pflegen – condooOS',
    titel='<span>Kontofelder</span>: einmal ändern, überall aktuell',
    beschreibung='Öffnungszeiten, Telefonnummer oder Aktionscode an einer Stelle pflegen: So legst du in condooOS Kontofelder an und setzt sie in Texte ein.',
    lead='Deine Servicezeiten stehen in zwanzig Vorlagen, und jetzt ändern sie sich. Mit einem Kontofeld musst du nicht zwanzigmal suchen. Du änderst den Wert an einer Stelle, und in deinen Vorlagen steht nur ein Platzhalter dafür.',
    pills=ADMIN(4),
    inhalt=[
        ('html', '  <p><b>Der Unterschied zu Kontaktfeldern:</b> Ein <a href="../kontaktfelder-anlegen/">Kontaktfeld</a> ist bei jedem Kunden anders, zum Beispiel der Geburtstag. Ein Kontofeld gehört zu deiner Firma und ist für alle Kunden gleich, zum Beispiel deine Servicezeiten.</p>'),
        ('schritt', 1, 'Kontofelder öffnen', f'Gehe zu {ui("Einstellungen")} › {ui("Daten & Inhalte")} › {ui("Kontofelder")}. Die fünf Felder mit „System“ sind schon da, zum Beispiel der heutige Tag und das Jahr. Sie füllen sich von selbst. Klicke auf {ui("Feld hinzufügen")}.'),
        ('bild', '01-liste.jpg', 'Kontofelder mit dem Knopf Feld hinzufügen', P((1097, 80, 152, 40),)),
        ('schritt', 2, 'Feld ausfüllen', f'Bei <b>Beschriftung</b> steht der Name des Feldes, zum Beispiel „Servicezeiten“. Als Typ passt {ui("Texteingabe")}. Bei <b>Wert</b> trägst du ein, was später im Text erscheinen soll: „Mo bis Fr 9 bis 18 Uhr“. Klicke auf {ui("Erstellen")}.'),
        ('bild', '02-feld.jpg', 'Neues Kontofeld mit Beschriftung, Typ und Wert', P((1016, 640, 232, 48), (768, 175, 484, 40), (768, 394, 484, 44))),
        ('schritt', 3, 'Platzhalter kopieren', 'Dein Feld steht jetzt in der Liste. In der Spalte <b>Zusammenführungsschlüssel</b> siehst du den Platzhalter mit den doppelten geschweiften Klammern. Markiere ihn und kopiere ihn.'),
        ('bild', '03-platzhalter.jpg', 'Neues Feld mit seinem Platzhalter', P((920, 563, 162, 22), (1177, 552, 22, 24))),
        ('schritt', 4, 'In einen Text einsetzen', f'Öffne den Text, in dem die Angabe erscheinen soll. Hier ist es eine gespeicherte Antwort. Füge den Platzhalter dort ein, wo sonst die Servicezeiten stehen, und speichere.'),
        ('bild', '04-einsetzen.jpg', 'Gespeicherte Antwort mit dem Platzhalter für die Servicezeiten', P((764, 416, 481, 60), (1016, 640, 232, 48))),
        ('hinweis', '<b>Erst testen, dann verschicken.</b> Schicke dir den Text einmal selbst, bevor ihn Kunden bekommen. So siehst du, ob an der Stelle wirklich deine Servicezeiten stehen und nicht der Platzhalter.'),
        ('tipp', 'Ändern sich die Zeiten, klickst du in der Liste auf den <b>Stift</b> und trägst den neuen Wert ein. Deine Vorlagen musst du nicht anfassen.'),
        ('html', """  <h2>Was sich als Kontofeld lohnt</h2>
  <ul>
    <li>Servicezeiten oder Sprechzeiten</li>
    <li>Telefonnummer für Rückfragen</li>
    <li>Link zur Terminbuchung</li>
    <li>Link zu deiner Bewertungsseite</li>
    <li>Der aktuelle Aktionscode</li>
    <li>Name der Ansprechperson</li>
  </ul>"""),
    ],
    faq=[
        ('Mein Platzhalter sieht seltsam aus, ein Buchstabe fehlt.', 'Umlaute gehen im Platzhalter verloren. Aus „Öffnungszeiten“ wird „ffnungszeiten“. Das funktioniert, ist aber schwer zu lesen. Wähle lieber einen Namen ohne Umlaut, zum Beispiel „Servicezeiten“.'),
        ('Ich finde mein Feld nicht unter „Zusammenführungsfelder“.', 'In dieser Auswahl stehen zurzeit nur die vorhandenen Systemfelder. Kopiere den Platzhalter deshalb direkt aus der Liste der Kontofelder.'),
        ('Wozu ist der Typ „Rich-Text-Editor“ da?', 'Für längere, gestaltete Texte mit fetter Schrift oder Links. Für kurze Angaben nimmst du „Texteingabe“.'),
        ('Kann ich die Felder sortieren?', 'Ja. Mit <b>Neuer Ordner</b> fasst du zusammen, was zusammengehört.'),
    ],
    weiter=[('gespeicherte-antworten/', 'Passt dazu', 'Gespeicherte Antworten'), ('kontaktfelder-anlegen/', 'Auch hilfreich', 'Kontaktfelder anlegen')],
))

ARTIKEL.append(dict(K, ordner='schnellaktionen-kontakt', kurz='Schnellaktionen beim Kontakt',
    seitentitel='Schnellaktionen beim Kontakt einrichten – condooOS',
    titel='<span>Schnellaktionen</span> beim Kontakt',
    beschreibung='Eigene Knöpfe direkt im Kontaktprofil: So setzt du in condooOS mit einem Klick einen Tag, öffnest ein Formular oder startest eine Automatisierung.',
    lead='Manche Handgriffe machst du bei Kunden immer wieder. Bau dir dafür einen eigenen Knopf. Er sitzt direkt im Kontaktprofil, zum Beispiel ein Stern, der den Kunden als „Interessiert“ markiert.',
    pills=pills(5, 'Einstellungen'),
    inhalt=[
        ('schritt', 1, 'Schnellaktionen öffnen', f'Klicke links auf {ui("Kontakte")} und oben auf {ui("Schnellaktionen")}. Du findest die Seite auch in den Einstellungen unter {ui("Daten & Inhalte")}. Klicke auf {ui("Aktionsschaltfläche hinzufügen")}.'),
        ('bild', '01-start.jpg', 'Seite Schnellaktionen mit dem Knopf Aktionsschaltfläche hinzufügen', P((1007, 156, 242, 40), (836, 15, 133, 33))),
        ('schritt', 2, 'Name und Symbol wählen', 'Gib dem Knopf einen kurzen Namen. Im Profil siehst du später nur das Symbol, wähle also eines, das zur Aktion passt. Farbe von Symbol und Hintergrund kannst du ebenfalls ändern.'),
        ('bild', '02-name.jpg', 'Neue Schnellaktion mit Aktionsname und Symbol', P((764, 211, 481, 40), (764, 297, 232, 40))),
        ('schritt', 3, 'Festlegen, was passiert', f'Bei <b>Aktionstyp</b> wählst du {ui("Add Tag")}, das heißt „Tag hinzufügen“. Darunter suchst du den Tag aus, hier „Interessiert“. Klicke auf {ui("Aktion speichern")}.'),
        ('bild', '03-aktion.jpg', 'Aktionstyp Add Tag mit dem Tag Interessiert', P((1016, 640, 232, 48), (764, 425, 481, 40), (764, 511, 481, 40))),
        ('schritt', 4, 'In der Liste prüfen', 'Der Knopf steht jetzt in der Liste. Hast du mehrere, änderst du die Reihenfolge: Klicke auf die sechs Punkte links, halte kurz gedrückt und ziehe.'),
        ('bild', '04-liste.jpg', 'Fertige Schnellaktion Ist interessiert', P((288, 221, 960, 72), (309, 246, 18, 22))),
        ('schritt', 5, 'Beim Kunden anklicken', 'Öffne einen Kontakt. Links unter dem Namen siehst du deinen neuen Knopf. Ein Klick genügt.'),
        ('bild', '05-kontakt.jpg', 'Kontaktprofil mit dem neuen Stern-Knopf', P((278, 213, 44, 44),)),
        ('schritt', 6, 'Änderung speichern', f'Der Tag ist jetzt eingetragen, aber noch nicht gespeichert. Oben erscheint ein gelber Hinweis. Klicke dort auf {ui("Änderungen speichern")}. Erst dann starten auch Automatisierungen, die auf diesen Tag warten.'),
        ('bild', '06-speichern.jpg', 'Hinweis auf ungespeicherte Änderungen und neuer Tag', P((275, 126, 165, 29), (286, 603, 88, 21))),
        ('html', """  <h2>Das kann ein Knopf noch</h2>
  <p>Die Auswahl ist auf Englisch. Das steckt dahinter:</p>
  <ul>
    <li><b>Open Form</b> – öffnet eines deiner Formulare</li>
    <li><b>Trigger Automation</b> – startet eine Automatisierung</li>
    <li><b>Open Iframe Modal</b> – zeigt eine andere Webseite in einem Fenster</li>
    <li><b>Add Tag</b> – fügt einen Tag hinzu</li>
    <li><b>Remove Tag</b> – entfernt einen Tag</li>
    <li><b>Redirect to URL</b> – öffnet einen Link</li>
    <li><b>Add to Pipeline</b> – legt eine Karte in einer Pipeline an</li>
    <li><b>Create Support Ticket</b> – erstellt ein Ticket</li>
  </ul>"""),
        ('tipp', 'Kombiniere den Knopf mit einer <a href="../automatisierung-erstellen/">Automatisierung</a>: Der Stern setzt den Tag, und die Automatisierung verschickt danach von selbst dein Infomaterial.'),
    ],
    faq=[
        ('Kann jede Rolle eigene Knöpfe haben?', 'Ja. Bei <b>Konfigurieren für</b> wählst du statt „Kontostandard“ eine Rolle aus und legst Knöpfe nur für diese Rolle an.'),
        ('Mein Tag fehlt in der Auswahl.', 'Dann gibt es ihn noch nicht. Lege ihn zuerst unter <b>Kontakte › Tags</b> an. Wie das geht, zeigt <a href="../tags-vergeben/">Tags vergeben</a>.'),
        ('Gibt es solche Knöpfe auch in der Pipeline?', 'Ja, dort heißen sie genauso: <a href="../schnellaktionen-pipeline/">Schnellaktionen auf der Karte</a>.'),
    ],
    weiter=[('schnellaktionen-pipeline/', 'Passt dazu', 'Schnellaktionen auf der Karte'), ('tags-vergeben/', 'Auch hilfreich', 'Tags vergeben')],
))

ARTIKEL.append(dict(K, ordner='blueprints', kurz='Blueprints',
    seitentitel='Blueprints: Einstellungen auf andere Konten übertragen – condooOS',
    titel='Mit <span>Blueprints</span> Konten kopieren',
    beschreibung='Pipelines, Formulare, Vorlagen und Automatisierungen in ein anderes Konto übertragen: So erstellst und teilst du in condooOS ein Blueprint.',
    lead='Du hast alles einmal schön eingerichtet und brauchst es noch einmal, für einen zweiten Standort oder einen Kunden? Pack es in ein Blueprint. Das ist ein fertiges Paket, das sich in ein anderes Konto einspielen lässt.',
    pills=ADMIN(6),
    inhalt=[
        ('html', '  <p><b>Was ist drin, was nicht?</b> Ein Blueprint enthält den Aufbau deines Kontos: Pipelines, Formulare, Webseiten, Funnels, Kalender, Automatisierungen, E-Mail-Vorlagen und vieles mehr. Deine Kundendaten stehen nicht zur Auswahl, also keine Kontakte, Nachrichten oder Rechnungen.</p>'),
        ('schritt', 1, 'Blueprints öffnen', f'Gehe zu {ui("Einstellungen")} › {ui("Daten & Inhalte")} › {ui("Blueprints")}. Klicke auf {ui("Neues Blueprint")}.'),
        ('bild', '01-start.jpg', 'Seite Blueprints mit dem Knopf Neues Blueprint', P((1098, 100, 151, 40),)),
        ('schritt', 2, 'Name und Zugriff festlegen', f'Gib dem Paket einen Namen und beschreibe kurz, was drin ist. Darunter bestimmst du den Zugriff. Lass {ui("Privat")} stehen, wenn nur deine eigenen Konten das Paket bekommen sollen. Klicke auf {ui("Nächste")}.'),
        ('bild', '02-name.jpg', 'Name, Beschreibung und Zugriff des Blueprints', P((772, 640, 476, 48), (764, 255, 492, 48), (764, 514, 158, 66))),
        ('schritt', 3, 'Inhalte auswählen', 'Jetzt siehst du alles, was du einpacken kannst, sortiert nach Bereichen. Hake an, was mit soll. Achte auf das <b>gelbe Schloss</b>: Gesperrte Teile kann das andere Konto nur ansehen, aber nicht ändern. Soll dort jemand damit weiterarbeiten, klickst du auf das Schloss und öffnest es.'),
        ('bild', '03-auswahl.jpg', 'Ausgewählte Pipeline mit gelbem Schloss', P((1195, 462, 28, 36), (765, 449, 472, 62))),
        ('schritt', 4, 'Prüfen und erstellen', f'Zum Schluss siehst du, wie viel von jedem Bereich dabei ist und wie viel davon gesperrt ist. Stimmt alles? Dann klicke auf {ui("Bestätigen & Erstellen")}. Die Frage, ob du es sofort teilen willst, kannst du mit {ui("Abbrechen")} überspringen. Dein Blueprint ist trotzdem gespeichert.'),
        ('bild', '04-erstellen.jpg', 'Übersicht der enthaltenen Teile', P((1012, 640, 236, 48), (764, 411, 492, 148))),
        ('schritt', 5, 'Blueprint teilen', 'In der Liste hat jedes Blueprint vier Symbole. Mit dem ersten teilst du es, mit dem Stift änderst du es später.'),
        ('bild', '05-liste.jpg', 'Fertiges Blueprint in der Liste', P((1092, 369, 24, 24), (1172, 369, 24, 24))),
        ('schritt', 6, 'Konto auswählen oder Link schicken', f'Hast du mehrere Konten, wählst du hier das Ziel aus und klickst auf {ui("Vorlage teilen")}. Für fremde Konten gibt es oben einen Link. Dafür stellst du den Zugriff im Blueprint vorher auf {ui("Öffentlich")}.'),
        ('bild', '06-teilen.jpg', 'Fenster zum Teilen des Blueprints', P((1015, 640, 233, 48), (782, 194, 457, 44))),
        ('schritt', 7, 'Im anderen Konto einspielen', f'Das andere Konto öffnet ebenfalls die Blueprints und klickt auf {ui("Eingehend")}. Dort wartet das Paket. Vor dem Import lässt sich noch auswählen, welche Teile übernommen werden.'),
        ('bild', '07-eingehend.jpg', 'Reiter Eingehend im Zielkonto', P((513, 190, 220, 28),)),
        ('hinweis', '<b>Vorsicht beim Trennen.</b> Unter „Installiert“ lässt sich ein Blueprint wieder trennen. Dabei werden alle Teile gelöscht, die es mitgebracht hat. Was du selbst angelegt hast, bleibt.'),
        ('tipp', 'Pack lieber mehrere kleine Pakete als ein riesiges, zum Beispiel eines für den Verkauf und eines für Termine. So holt sich jedes Konto nur, was es braucht.'),
    ],
    faq=[
        ('Ich habe mein Original geändert. Ändert sich das andere Konto mit?', 'Verlass dich nicht darauf. Teile die neue Fassung des Blueprints noch einmal. Beim Import entscheidet das andere Konto, ob die alten Teile überschrieben oder zusätzlich neu angelegt werden. Beim Überschreiben gehen dort gemachte Änderungen verloren.'),
        ('Was bedeutet „Eingeschränkt“?', 'Das ist ein Zugriff mit Grenze: Du legst eine Höchstzahl an Nutzungen fest.'),
        ('Was muss ich im neuen Konto noch selbst einrichten?', 'Alles, was zur Person oder Firma gehört: Domain, E-Mail-Versand, Zahlungsanbieter, Telefonnummer und Firmendaten. Prüfe auch jede Automatisierung einmal, bevor du sie einschaltest.'),
        ('Einige Teile wurden nicht übernommen. Warum?', 'Enthält der Tarif des anderen Kontos einen Bereich nicht, wird er nicht kopiert. condooOS zeigt das vor dem Import an.'),
        ('Ist das ein Backup?', 'Nein. Kontakte, Nachrichten und Rechnungen sind nicht dabei.'),
    ],
    weiter=[('rollen-rechte/', 'Passt dazu', 'Rollen und Rechte'), ('einstellungen-ueberblick/', 'Überblick', 'Die Einstellungen im Überblick')],
))

ARTIKEL.append(dict(K, ordner='audit-protokolle', kurz='Audit-Protokolle',
    seitentitel='Audit-Protokolle: Wer hat was geändert? – condooOS',
    titel='Wer hat was geändert? <span>Audit-Protokolle</span>',
    beschreibung='Ein Tag ist weg, ein Formular sieht anders aus? In den Audit-Protokollen von condooOS siehst du, wann etwas erstellt, geändert oder gelöscht wurde.',
    lead='Gestern war es noch da, heute ist es anders. Bevor du rätst oder dein Team fragst, schau ins Protokoll. condooOS schreibt automatisch mit, wann etwas angelegt, geändert oder gelöscht wurde.',
    pills=ADMIN(3),
    inhalt=[
        ('schritt', 1, 'Protokoll öffnen', f'Gehe zu {ui("Einstellungen")} › {ui("Abrechnung & Sicherheit")} › {ui("Audit-Protokolle")}. Die neuesten Einträge stehen oben. „Page_view“ heißt nur, dass jemand eine Seite geöffnet hat. Davon gibt es sehr viele, deshalb filterst du als Nächstes.'),
        ('bild', '01-liste.jpg', 'Liste der Protokolleinträge', P((813, 136, 425, 40), (288, 193, 950, 40))),
        ('schritt', 2, 'Nach Art filtern', f'Öffne {ui("All Types")} und wähle, worum es geht. {ui("Contact")} steht für Kontakte, {ui("Form")} für Formulare, {ui("Pipeline Item")} für Karten in der Pipeline.'),
        ('bild', '02-art.jpg', 'Auswahl der Art im Protokoll', P((816, 222, 172, 32), (813, 136, 179, 40))),
        ('schritt', 3, 'Nach Aktion filtern', f'Öffne daneben {ui("All Actions")}. Suchst du eine Änderung, wähle {ui("Bearbeiten")}. Ist etwas verschwunden, wähle {ui("Löschen")}.'),
        ('bild', '03-aktion.jpg', 'Auswahl der Aktion im Protokoll', P((1004, 254, 142, 32), (1004, 286, 142, 32))),
        ('schritt', 4, 'Den passenden Eintrag öffnen', 'Jetzt ist die Liste kurz. Rechts steht in Stichworten, was geändert wurde: „tag_ids“ bedeutet zum Beispiel, dass sich die Tags geändert haben. Klicke auf das <b>Auge</b>.'),
        ('bild', '04-treffer.jpg', 'Gefilterte Liste mit geänderten Tags', P((1203, 290, 24, 22), (957, 291, 140, 20))),
        ('schritt', 5, 'Vorher und nachher vergleichen', 'Unter <b>Feldänderungen</b> steht links in Rot der alte und rechts in Grün der neue Wert. Leere Klammern bedeuten: Vorher war nichts eingetragen. Bei Tags zeigt condooOS eine interne Nummer statt des Namens.'),
        ('bild', '05-details.jpg', 'Details mit altem und neuem Wert', P((768, 481, 484, 82), (768, 153, 484, 142))),
        ('html', """  <h2>Kleine Übersetzungshilfe</h2>
  <ul>
    <li><b>Date</b> – Datum und Uhrzeit</li>
    <li><b>User</b> – wer es war</li>
    <li><b>Action</b> – was gemacht wurde</li>
    <li><b>Entity</b> – woran gearbeitet wurde</li>
    <li><b>Changes Summary</b> – die Änderung in Stichworten</li>
    <li><b>Restore Item</b> – etwas wurde wiederhergestellt</li>
  </ul>"""),
        ('hinweis', 'Das Protokoll ist zum <b>Nachschauen</b> da. Rückgängig machen kannst du hier nichts. Du siehst aber den alten Wert und kannst ihn von Hand wieder eintragen.'),
        ('tipp', 'Merke dir die ungefähre Uhrzeit, wenn dir etwas auffällt. Damit findest du den Eintrag am schnellsten.'),
    ],
    faq=[
        ('Bei „User“ steht „System / Unbekannt“. Was heißt das?', 'Zu diesem Eintrag wurde kein Name gespeichert. Das kann eine Automatisierung gewesen sein, aber auch eine Änderung von Hand. Schau auf die Uhrzeit und frage im Team, wer da gearbeitet hat.'),
        ('Muss ich das Protokoll einschalten?', 'Nein, es läuft von selbst mit.'),
        ('Darf ich damit mein Team kontrollieren?', 'Das Protokoll hilft dir, Fehler zu finden. Eine laufende Überwachung von Mitarbeitern ist rechtlich heikel. Sag deinem Team offen, dass es dieses Protokoll gibt, und lass dich im Zweifel beraten.'),
        ('Wie verhindere ich, dass etwas gelöscht wird?', 'Nimm den Rollen im Team das Recht „Löschen“ weg. Das zeigt <a href="../rollen-rechte/">Rollen und Rechte</a>.'),
    ],
    weiter=[('rollen-rechte/', 'Passt dazu', 'Rollen und Rechte'), ('zwei-faktor-pflicht/', 'Auch hilfreich', 'Zwei-Faktor-Pflicht fürs Team')],
))

ARTIKEL.append(dict(K, ordner='zwei-faktor-pflicht', kurz='Zwei-Faktor-Pflicht',
    seitentitel='Zwei-Faktor-Pflicht für das ganze Team – condooOS',
    titel='<span>Zwei-Faktor-Pflicht</span> fürs Team',
    beschreibung='Ein Passwort allein reicht nicht: So verlangst du in condooOS von allen Teammitgliedern einen zweiten Code beim Anmelden.',
    lead='Ein einziges erratenes Passwort genügt, und Fremde sehen alle deine Kundendaten. Mit der Zwei-Faktor-Pflicht braucht jeder im Team zusätzlich einen Code vom Handy. Du legst das einmal für alle fest.',
    pills=ADMIN(4),
    inhalt=[
        ('html', '  <p><b>So funktioniert es:</b> Nach dem Passwort fragt condooOS nach einem sechsstelligen Code. Den zeigt eine kostenlose App auf dem Handy, zum Beispiel Google Authenticator. Wer nur das Passwort kennt, kommt nicht hinein. In den Einstellungen heißt das <b>MFA-Pflicht</b>.</p>'),
        ('schritt', 1, 'Zuerst dein eigenes Konto absichern', f'Fang bei dir selbst an, dann kannst du deinem Team helfen. Klicke unten links auf deinen Namen, dann auf {ui("Sicherheit")} und auf {ui("Authenticator-App aktivieren")}. Alle Schritte zeigt <a href="../konto-absichern/">Dein Konto absichern</a>.'),
        ('bild', '01-eigene.jpg', 'Eigene Zwei-Faktor-Authentifizierung aktivieren', P((248, 644, 178, 34),)),
        ('schritt', 2, 'MFA-Pflicht einschalten', f'Gehe zu {ui("Einstellungen")} › {ui("Abrechnung & Sicherheit")} › {ui("Sicherheit")}. Schalte rechts den Schalter bei <b>MFA-Pflicht</b> ein.'),
        ('bild', '02-pflicht.jpg', 'Schalter für die MFA-Pflicht', P((1188, 181, 40, 26), (288, 161, 960, 120))),
        ('schritt', 3, 'Frist wählen und speichern', f'Nach dem Einschalten legst du die <b>Frist</b> fest. So lange haben Teammitglieder Zeit, den zweiten Faktor einzurichten. Sie zählt ab dem Tag, an dem das Benutzerkonto erstellt wurde. Klicke dann auf {ui("Änderungen speichern")}.'),
        ('bild', '03-speichern.jpg', 'Knopf Änderungen speichern', P((1042, 298, 182, 40),)),
        ('schritt', 4, 'Dem Team Bescheid geben', f'Jedes Teammitglied richtet den Code selbst ein: unten links auf den eigenen Namen klicken und dann auf {ui("Sicherheit")}. Schick am besten den Text unten herum, <b>bevor</b> du die Pflicht einschaltest.'),
        ('bild', '04-team.jpg', 'Menü beim eigenen Namen mit dem Eintrag Sicherheit', P((207, 652, 178, 25), (6, 676, 188, 38))),
        kasten('Hallo zusammen,\n\nab [Datum] brauchen wir beim Anmelden in condooOS zusätzlich einen Code vom Handy. Das schützt unsere Kundendaten.\n\nBitte richtet das bis dahin ein, es dauert etwa drei Minuten:\n1. Google Authenticator aufs Handy laden\n2. In condooOS unten links auf euren Namen klicken, dann auf „Sicherheit“\n3. „Authenticator-App aktivieren“ anklicken und den Code scannen\n\nWenn etwas nicht klappt, meldet euch bei mir.\n\nViele Grüße\n[Name]'),
        ('hinweis', '<b>Achtung bei langjährigen Teammitgliedern:</b> Weil die Frist ab dem Erstellen des Kontos zählt, kann sie bei ihnen schon vorbei sein. Sie müssen den Code dann sofort einrichten, um wieder vollen Zugriff zu bekommen. Schalte die Pflicht deshalb nicht mitten im größten Betrieb ein.'),
        ('tipp', 'Neues Handy geplant? Übertragt die Authenticator-App, bevor das alte Gerät gelöscht oder abgegeben wird. Sonst fehlt der Code beim Anmelden.'),
    ],
    faq=[
        ('Welche App brauchen wir?', 'Eine Authenticator-App wie Google Authenticator, Authy, Proton Auth oder 1Password. Jeder kann die nehmen, die er mag.'),
        ('Muss man den Code bezahlen?', 'Nein. Der Code entsteht direkt auf dem Handy, es wird keine SMS verschickt.'),
        ('Jemand hat sein Handy verloren. Was nun?', 'Meldet euch beim Support von condooOS. Den findest du über das Kopfhörer-Symbol oben rechts.'),
        ('Gilt die Pflicht auch für meine Kunden im Kundenportal?', 'Nein, sie gilt für die Benutzer deines condooOS-Kontos, also für dein Team.'),
    ],
    weiter=[('konto-absichern/', 'Passt dazu', 'Dein Konto absichern'), ('rollen-rechte/', 'Auch hilfreich', 'Rollen und Rechte')],
))

ARTIKEL.append(dict(K, ordner='api-schluessel', kurz='API-Schlüssel',
    seitentitel='API-Schlüssel sicher erstellen – condooOS',
    titel='<span>API-Schlüssel</span> sicher erstellen',
    beschreibung='Ein anderes Programm soll auf condooOS zugreifen? So erstellst du einen API-Schlüssel mit wenigen Rechten und hältst deine Daten geschützt.',
    lead='Dein Entwickler oder ein anderes Programm fragt nach einem „API-Schlüssel“? Das ist ein langes Passwort, mit dem sich ein Programm bei condooOS anmeldet. Hier erstellst du es so, dass es nur darf, was nötig ist.',
    pills=ADMIN(4),
    inhalt=[
        ('html', '  <p><b>Brauchst du das überhaupt?</b> Meistens nicht. Für viele Dienste gibt es fertige <a href="../integrationen/">Integrationen</a>, und Daten von außen empfängst du oft einfacher per Webhook. Einen API-Schlüssel erstellst du nur, wenn ein Programm oder ein Entwickler ausdrücklich danach fragt.</p>'),
        ('schritt', 1, 'API-Schlüssel öffnen', f'Gehe zu {ui("Einstellungen")} › {ui("Entwickler")} › {ui("API-Schlüssel")} und klicke auf {ui("Neuen Schlüssel erstellen")}. Daneben findest du die {ui("API-Dokumentation")}. Den Link dorthin kannst du deinem Entwickler geben.'),
        ('bild', '01-seite.jpg', 'Seite API-Schlüssel mit dem Knopf Neuen Schlüssel erstellen', P((1031, 86, 207, 40), (853, 86, 170, 40))),
        ('schritt', 2, 'Name und Rolle wählen', 'Nenne den Schlüssel nach seinem Zweck, zum Beispiel „Verbindung zu unserer Website“. Dann kommt das Wichtigste: die <b>Rolle</b>. Der Schlüssel darf alles, was diese Rolle darf. Nimm deshalb nie die Admin-Rolle, sondern eine mit wenigen Rechten.'),
        ('bild', '02-rolle.jpg', 'Name des Schlüssels und Auswahl der Rolle', P((456, 429, 367, 32), (452, 265, 375, 40))),
        ('schritt', 3, 'Schlüssel erzeugen und sicher ablegen', f'Kennt dein Entwickler die feste IP-Adresse seines Servers, trägst du sie bei <b>Zugelassene IP-Adressen</b> ein. Dann funktioniert der Schlüssel nur von dort. Klicke auf {ui("Schlüssel generieren")}. Kopiere den Schlüssel sofort in deinen Passwort-Manager, denn du kannst nicht damit rechnen, ihn später noch einmal zu sehen.'),
        ('bild', '03-erzeugen.jpg', 'Ausgefülltes Fenster mit dem Knopf Schlüssel generieren', P((674, 555, 153, 40), (452, 445, 375, 40))),
        ('schritt', 4, 'Überblick behalten', 'In der Liste siehst du alle Schlüssel. Unter <b>Last Used</b>, also „zuletzt benutzt“, steht, ob einer noch gebraucht wird. Schlüssel, die niemand mehr nutzt, löschst du: Schiebe die Tabelle nach rechts und klicke auf den Papierkorb.'),
        ('bild', '04-liste.jpg', 'Liste der Schlüssel mit der Spalte Last Used', P((1040, 219, 70, 76), (288, 254, 949, 56))),
        ('hinweis', '<b>Ein API-Schlüssel ist ein Passwort zu deinen Kundendaten.</b> Schicke ihn nicht per E-Mail oder Chat, stelle ihn nicht auf eine Webseite und zeige ihn nicht in einem Video. Ist er doch einmal nach außen gelangt, lösche ihn sofort und erstelle einen neuen.'),
        ('tipp', 'Erstelle für jedes Programm einen eigenen Schlüssel. Musst du einen löschen, laufen die anderen Verbindungen weiter.'),
        ('html', """  <h2>Das kannst du deinem Entwickler schicken</h2>
  <p>Diese drei Fragen klären fast alles:</p>
  <ol>
    <li>Welche Daten willst du lesen, und welche musst du ändern?</li>
    <li>Von welcher festen IP-Adresse greift dein Programm zu?</li>
    <li>Wo speicherst du den Schlüssel, und wer kann ihn dort sehen?</li>
  </ol>"""),
    ],
    faq=[
        ('Wie lege ich eine Rolle mit wenigen Rechten an?', 'Das zeigt dir Schritt für Schritt <a href="../rollen-rechte/">Rollen und Rechte</a>. Lege am besten eine eigene Rolle nur für diese Verbindung an.'),
        ('Was passiert, wenn ich einen Schlüssel lösche?', 'Das Programm, das ihn benutzt, kommt nicht mehr an deine Daten. Kläre vorher, ob ihn noch jemand braucht.'),
        ('Kann ich einem Schlüssel später eine andere Rolle geben?', 'Am einfachsten erstellst du einen neuen Schlüssel mit der richtigen Rolle, trägst ihn im Programm ein und löschst dann den alten.'),
        ('Was ist der Unterschied zum Webhook?', 'Beim <a href="../webhook-empfangen/">Webhook</a> schickt ein anderes Programm Daten an condooOS. Mit einem API-Schlüssel kann ein Programm selbst in condooOS nachsehen und Dinge ändern. Das ist mächtiger, aber auch heikler.'),
    ],
    weiter=[('ki-programme-verbinden/', 'Weiter', 'KI-Programme verbinden'), ('rollen-rechte/', 'Passt dazu', 'Rollen und Rechte')],
))

ARTIKEL.append(dict(K, ordner='ki-programme-verbinden', kurz='KI-Programme verbinden',
    seitentitel='KI-Programme per MCP mit condooOS verbinden',
    titel='<span>KI-Programme</span> mit condooOS verbinden',
    beschreibung='Claude oder ein anderes KI-Programm direkt mit condooOS arbeiten lassen: So verbindest du es über MCP, mit wenigen Rechten und jederzeit abschaltbar.',
    lead='„Welche Termine habe ich morgen?“ oder „Such mir alle Kontakte mit dem Tag Interessiert“: Ein KI-Programm kann solche Fragen beantworten, wenn du es mit condooOS verbindest. Du bestimmst vorher, was es sehen und ändern darf.',
    pills=ADMIN(6),
    inhalt=[
        ('html', '  <p><b>Was ist MCP?</b> Das ist eine Art Steckdose für KI-Programme. Viele Programme haben den passenden Stecker, zum Beispiel Claude. Steckst du ihn ein, kann die KI mit deinem condooOS-Konto arbeiten.</p>\n  <p><b>Nicht verwechseln:</b> Die <a href="../ki-agent-erstellen/">KI-Agenten</a> in condooOS sprechen mit deinen Kunden. Hier geht es um ein KI-Programm, mit dem <b>du</b> arbeitest.</p>'),
        ('schritt', 1, 'Zugriff prüfen', f'Gehe zu {ui("Einstellungen")} › {ui("Entwickler")} › {ui("API-Schlüssel")}. Rechts im Kasten <b>KI-Client-Zugriff</b> muss der Schalter an sein. „KI-Client“ ist nur ein anderes Wort für KI-Programm.'),
        ('bild', '01-zugriff.jpg', 'Kasten KI-Client-Zugriff mit eingeschaltetem Schalter', P((1201, 559, 40, 26), (772, 436, 466, 199))),
        ('schritt', 2, 'Eine Rolle für die KI anlegen', 'Die KI darf nur, was ihre Rolle erlaubt. Lege deshalb unter <b>Rollen</b> eine eigene Rolle an, zum Beispiel „KI-Assistent“. Gib ihr am Anfang nur das Recht <b>Lesen</b>. So kann sie nachsehen, aber nichts verändern.'),
        ('bild', '02-rolle.jpg', 'Liste der Rollen mit dem Knopf Neue Rolle', P((1130, 88, 119, 40), (288, 352, 960, 53))),
        ('schritt', 3, 'Schlüssel für die KI erstellen', f'Zurück bei den API-Schlüsseln klickst du auf {ui("Neuen Schlüssel erstellen")}. Wähle die Rolle, die du gerade angelegt hast, und klicke auf {ui("Schlüssel generieren")}. Kopiere ihn sofort in deinen Passwort-Manager. Kann sich dein KI-Programm selbst bei condooOS anmelden, „OAuth“ genannt, brauchst du keinen Schlüssel.'),
        ('bild', '03-schluessel.jpg', 'Fenster Schlüssel erstellen mit der Auswahl der Rolle', P((674, 555, 153, 40), (452, 344, 375, 40))),
        ('schritt', 4, 'Adresse ins KI-Programm eintragen', f'Scrolle nach unten zu <b>KI-Client verbinden</b>. Kopiere die Adresse bei <b>Endpunkt</b>. In deinem KI-Programm suchst du nach „Konnektoren“ oder „MCP-Server“, fügst einen neuen hinzu und setzt die Adresse ein. Verlangt es eine ganze Konfiguration, nimmst du den Text darunter und ersetzt <code>&lt;your API key&gt;</code> durch deinen Schlüssel.'),
        ('bild', '04-adresse.jpg', 'Endpunkt und Konfiguration zum Kopieren', P((713, 371, 40, 40), (288, 371, 418, 40), (288, 656, 99, 32))),
        ('schritt', 5, 'Verbindung kontrollieren und trennen', 'Programme, die sich selbst angemeldet haben, stehen unter <b>Verbundene Apps</b>. Willst du alle KI-Programme auf einmal aussperren, schaltest du rechts den <b>KI-Client-Zugriff</b> aus.'),
        ('bild', '05-verbunden.jpg', 'Kasten Verbundene Apps und der Schalter KI-Client-Zugriff', P((1201, 559, 40, 26), (288, 436, 466, 199))),
        ('html', """  <h2>Gute erste Fragen</h2>
  <p>Fang mit Fragen an, bei denen nichts verändert wird:</p>
  <ul>
    <li>„Welche Termine stehen diese Woche im Kalender?“</li>
    <li>„Welche Kontakte sind in den letzten sieben Tagen dazugekommen?“</li>
    <li>„Fasse mir die offenen Verkaufschancen zusammen.“</li>
  </ul>
  <p>Vergleiche die ersten Antworten mit dem, was du in condooOS siehst. KI-Programme können sich irren.</p>"""),
        ('hinweis', '<b>Denk an den Datenschutz.</b> Was die KI liest, geht an den Anbieter des KI-Programms. Verbinde nur ein Programm, mit dem du einen Vertrag zur Auftragsverarbeitung hast, und lass dich im Zweifel beraten. Bei Gesundheitsdaten gelten besonders strenge Regeln.'),
        ('tipp', 'Erlaube das Ändern erst, wenn du der Verbindung vertraust, und auch dann nur für einzelne Bereiche. Das Recht „Löschen“ braucht eine KI so gut wie nie.'),
    ],
    faq=[
        ('Welche KI-Programme gehen?', 'Alle, die MCP mit einer Internetadresse unterstützen. Wie du dort einen eigenen Konnektor hinzufügst, steht in der Hilfe des jeweiligen Programms. Bei manchen brauchst du dafür einen bezahlten Tarif.'),
        ('Die KI sagt, sie habe keinen Zugriff.', 'Prüfe drei Dinge: Ist der KI-Client-Zugriff eingeschaltet? Hat die Rolle das Recht „Lesen“ für diesen Bereich? Ist der Schlüssel vollständig kopiert, ohne Leerzeichen am Ende?'),
        ('Wirkt sich das Ausschalten auf andere Verbindungen aus?', 'Nein. Der Schalter sperrt nur KI-Programme. Andere Programme mit einem API-Schlüssel laufen weiter.'),
        ('Gibt es eine KI, für die ich nichts verbinden muss?', 'Ja, den <a href="../ki-assistent/">KI-Assistenten</a>, der schon in condooOS eingebaut ist.'),
    ],
    weiter=[('ki-assistent/', 'Passt dazu', 'KI-Assistent'), ('rollen-rechte/', 'Auch hilfreich', 'Rollen und Rechte')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
