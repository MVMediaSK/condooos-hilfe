"""Kategorie „Dashboard“ (Überblick, KI, Vorlagen, Kacheln, Bericht per E-Mail).
Neu bauen: python3 werkzeug/dashboard.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='dashboard', kat_name='Dashboard')
ui = lambda t: f'<span class="ui">{t}</span>'
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='dashboard-ueberblick', kurz='Das Dashboard verstehen',
    seitentitel='Das condooOS-Dashboard: Aufbau, Standard, Zeitraum und Filter',
    titel='Das <span>Dashboard</span> verstehen',
    beschreibung='So findest du dich im condooOS-Dashboard zurecht: Dashboards wechseln, eines als Standard festlegen, Zeitraum und Filter setzen und Zahlen nachschlagen.',
    lead='Das Dashboard zeigt dir auf einen Blick, wie es läuft: neue Kontakte, Termine, offene Deals und Umsatz. Du kannst mehrere Dashboards haben, zum Beispiel eins für den Vertrieb und eins für den Kundenservice.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Dashboard', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Zwischen Dashboards wechseln', f'Klicke links auf {ui("Dashboard")}. Oben steht der Name des Dashboards, das du gerade siehst. Klicke darauf, dann öffnet sich die Liste mit allen Dashboards. Ein Klick auf einen Namen wechselt dorthin.'),
        ('bild', '01-auswahl.jpg', 'Liste aller Dashboards unter dem Namen', P((97, 71, 130, 34), (102, 150, 246, 160))),
        ('schritt', 2, 'Ein Dashboard als Standard festlegen', 'Fahre in der Liste mit der Maus über das Dashboard, das du am häufigsten brauchst. Rechts neben dem Namen erscheint ein <b>Stern</b>. Klicke darauf. Der Stern wird gelb und condooOS bestätigt: „als Standard festgelegt“. Das ist dann dein Start-Dashboard. Es kann immer nur eins geben.'),
        ('bild', '02-standard.jpg', 'Gelber Stern neben dem Standard-Dashboard', P((286, 159, 22, 22), (900, 25, 356, 52))),
        ('schritt', 3, 'Zeitraum wählen', f'Klicke rechts oben auf das Feld mit dem Kalender. Wähle {ui("Dieser Monat")}, {ui("Letzter Monat")} oder markiere im Kalender einen eigenen Zeitraum. Alle Zahlen passen sich an.'),
        ('bild', '03-zeitraum.jpg', 'Kalender mit Zeitraum-Auswahl', P((1177, 68, 72, 40), (1000, 412, 248, 44))),
        ('schritt', 4, 'Filter setzen', f'Mit dem Trichter-Symbol zeigst du nur einen Teil deiner Daten, zum Beispiel nur Kontakte mit einem bestimmten Tag oder nur eine Pipeline. Klicke danach auf {ui("Filter anwenden")}. Mit {ui("Zurücksetzen")} siehst du wieder alles.'),
        ('bild', '04-filter.jpg', 'Filter des Dashboards', P((1025, 68, 40, 40), (930, 649, 118, 31))),
        ('schritt', 5, 'Wissen, was hinter einer Zahl steckt', f'Fahre mit der Maus über eine Kachel und klicke auf {ui("Datensätze")}.'),
        ('bild', '05-datensaetze.jpg', 'Knopf Datensätze auf der Kachel Offene Deals', P((850, 139, 99, 28))),
        ('schritt', 6, 'Datensätze ansehen', f'Rechts siehst du jeden einzelnen Eintrag, hier die zwei offenen Deals. Mit {ui("Vollständige Seite öffnen")} springst du in den passenden Bereich.'),
        ('bild', '06-liste.jpg', 'Liste der offenen Deals hinter der Zahl', P((664, 153, 592, 127), (1110, 296, 146, 17))),
        ('schritt', 7, 'Zahlen herunterladen', 'Das Symbol mit dem Pfeil nach unten lädt die Zahlen als CSV-Datei herunter. Die öffnest du zum Beispiel in Excel.'),
        ('bild', '07-export.jpg', 'Symbol zum Herunterladen als CSV', P((1121, 68, 40, 40))),
    ],
    faq=[
        ('Trotz Stern öffnet sich ein anderes Dashboard.', 'Prüfe in der Liste, ob der Stern noch am richtigen Dashboard steht. Falls ja, wähle dein Dashboard dort von Hand aus und gib unserem Support kurz Bescheid.'),
        ('Eine Kachel zeigt „No data“. Ist etwas kaputt?', 'Nein. Für diesen Zeitraum gibt es dort noch keine Daten, zum Beispiel noch keine Zahlungen. Stelle den Zeitraum größer ein.'),
        ('Warum steht da ein Dollar-Zeichen?', 'Die Währung kommt aus deinen Kontoeinstellungen. Wie du sie änderst, steht unter <a href="../firmendaten-hinterlegen/">Firmendaten hinterlegen</a>.'),
        ('Wie benenne ich ein Dashboard um oder lösche es?', 'Klicke in der Liste auf die drei Punkte neben dem Namen. Dort findest du <b>Umbenennen</b> und <b>Löschen</b>.'),
    ],
    weiter=[('dashboard-mit-ki/', 'Danach', 'Dashboard mit KI erstellen'), ('dashboard-vorlagen/', 'Passt dazu', 'Dashboard-Vorlagen nutzen')],
))

ARTIKEL.append(dict(K,
    ordner='dashboard-mit-ki', kurz='Dashboard mit KI erstellen',
    seitentitel='Dashboard mit KI erstellen in condooOS',
    titel='Dashboard <span>mit KI</span> erstellen',
    beschreibung='So beschreibst du in condooOS in einem Satz, welche Zahlen du sehen willst, und lässt die KI ein fertiges Dashboard bauen.',
    lead='Du sagst, welche Zahlen du sehen willst, und die KI baut das Dashboard. Das dauert weniger als eine Minute und geht auf Deutsch.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Dashboard', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Bearbeiten öffnen', f'Klicke links auf {ui("Dashboard")} und rechts oben auf {ui("Bearbeiten")}. Welches Dashboard gerade offen ist, spielt keine Rolle.'),
        ('bild', '01-bearbeiten.jpg', 'Knopf Bearbeiten im Dashboard', P((895, 68, 122, 40))),
        ('schritt', 2, 'KI generieren', f'Oben erscheinen neue Knöpfe. Klicke auf {ui("KI generieren")}.'),
        ('bild', '02-ki.jpg', 'Knopf KI generieren in der Leiste', P((521, 68, 134, 40))),
        ('schritt', 3, 'Wunsch beschreiben', 'Schreibe unten ins Feld, welche Zahlen du brauchst, zum Beispiel: <b>„Neue Kontakte, Termine, offene Deals und Deals nach Phase, alles auf Deutsch“</b>. Oder klicke auf einen der Vorschläge wie „Vertriebsübersicht“. Schicke es mit dem Pfeil ab.'),
        ('bild', '03-beschreiben.jpg', 'Eingabefeld des KI-Dashboard-Builders', P((750, 616, 507, 56), (1209, 624, 40, 40), (750, 398, 507, 185))),
        ('schritt', 4, 'Vorschau prüfen und erstellen', f'Nach kurzer Zeit siehst du die Vorschau. Fehlt etwas, schreibe es einfach dazu und die KI bessert nach. Passt alles, klicke auf {ui("Dashboard erstellen")}. So entsteht ein <b>neues</b> Dashboard und dein bisheriges bleibt, wie es ist.'),
        ('bild', '04-vorschau.jpg', 'Vorschau der KI mit dem Knopf Dashboard erstellen', P((1008, 632, 250, 40), (750, 275, 507, 259))),
        ('schritt', 5, 'Umbenennen öffnen', f'Das neue Dashboard heißt zuerst „AI Dashboard“. Klicke oben auf den Namen, dann auf die drei Punkte und auf {ui("Umbenennen")}.'),
        ('bild', '05-umbenennen.jpg', 'Menü mit Umbenennen', P((349, 138, 138, 32), (312, 154, 32, 32))),
        ('schritt', 6, 'Namen eintragen', f'Trage einen kurzen Namen ein und klicke auf {ui("Änderungen speichern")}.'),
        ('bild', '06-name.jpg', 'Neuer Name für das Dashboard', P((764, 193, 492, 48), (950, 648, 298, 40))),
        ('schritt', 7, 'Fertig', 'Dein Dashboard steht. Die Zahlen kommen direkt aus deinem Konto und aktualisieren sich von selbst.'),
        ('bild', '07-fertig.jpg', 'Fertiges Dashboard mit deutschen Titeln', P((83, 130, 1169, 210))),
        ('hinweis', f'Der Knopf {ui("Auf aktuelles anwenden")} ändert das Dashboard, das gerade offen ist. Nimm ihn nur, wenn du das wirklich willst.'),
    ],
    faq=[
        ('Welche Zahlen kann die KI einbauen?', 'Alles, was condooOS in Kacheln anzeigen kann, zum Beispiel Kontakte, Termine, Deals, Zahlungen, Nachrichten, Tickets und Formulare.'),
        ('In der Vorschau stehen nur Striche statt Zahlen.', 'Das ist normal. Die echten Zahlen erscheinen, sobald du das Dashboard erstellt hast.'),
        ('Die Titel sind auf Englisch.', 'Schreibe „alles auf Deutsch“ mit in deinen Wunsch. Einzelne Titel änderst du über das Stift-Symbol auf der Kachel.'),
        ('Ich sehe den Knopf „KI generieren“ nicht.', 'Klicke zuerst auf <b>Bearbeiten</b>. Bei schmalem Fenster und langem Dashboard-Namen kann der Knopf nach oben verrutschen. Mach das Fenster breiter oder klappe das Menü links ein.'),
    ],
    weiter=[('dashboard-bearbeiten/', 'Danach', 'Kacheln anpassen'), ('dashboard-vorlagen/', 'Passt dazu', 'Dashboard-Vorlagen nutzen')],
))

ARTIKEL.append(dict(K,
    ordner='dashboard-vorlagen', kurz='Dashboard-Vorlagen nutzen',
    seitentitel='Dashboard aus Vorlage erstellen in condooOS',
    titel='Dashboard <span>aus einer Vorlage</span> erstellen',
    beschreibung='So legst du in condooOS mit fertigen Vorlagen ein Dashboard für Vertrieb, Termine oder Kundenservice an und speicherst eigene Dashboards als Vorlage.',
    lead='Mit einer Vorlage hast du mit wenigen Klicks ein fertiges Dashboard. Und dein eigenes Lieblings-Dashboard speicherst du genauso als Vorlage.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Dashboard', 'Für alle Nutzer'],
    inhalt=[
        ('html', '  <h2>Fertige Vorlage nutzen</h2>'),
        ('schritt', 1, 'Vorlagen öffnen', f'Klicke links auf {ui("Dashboard")} und oben auf den Namen des Dashboards. Wähle {ui("Vorlagen durchsuchen")}.'),
        ('bild', '01-auswahl.jpg', 'Menüpunkt Vorlagen durchsuchen', P((292, 275, 246, 32), (287, 71, 205, 34))),
        ('schritt', 2, 'Vorlage auswählen', f'Suche dir eine Vorlage aus und klicke auf {ui("Neu erstellen")}. So entsteht ein zusätzliches Dashboard. {ui("Anwenden")} setzt die Vorlage dagegen auf das Dashboard, das gerade offen ist.'),
        ('bild', '02-vorlagen.jpg', 'Vorlagen mit den Knöpfen Anwenden und Neu erstellen', P((749, 405, 141, 41), (601, 405, 141, 41))),
        ('html', '''  <ul>
    <li><b>Sales Dashboard:</b> Vertrieb mit Kontakten, Deals und Umsatz</li>
    <li><b>Appointments Dashboard:</b> Termine und Buchungen</li>
    <li><b>Support Dashboard:</b> Kundenservice und Tickets</li>
    <li><b>Forms Dashboard:</b> Formulare und Eintragungen</li>
    <li><b>Email Tracking Dashboard:</b> Ergebnisse deiner E-Mails</li>
    <li><b>Affiliate Performance:</b> dein Partnerprogramm</li>
  </ul>'''),
        ('schritt', 3, 'Dashboard ansehen', 'Das neue Dashboard öffnet sich sofort und zeigt schon deine eigenen Zahlen. Es heißt zuerst „Copy of …“.'),
        ('bild', '03-fertig.jpg', 'Neues Dashboard aus der Vertriebs-Vorlage', P((287, 71, 303, 34), (273, 130, 979, 210))),
        ('schritt', 4, 'Umbenennen öffnen', f'Klicke oben auf den Namen, dann auf die drei Punkte und auf {ui("Umbenennen")}.'),
        ('bild', '04-umbenennen.jpg', 'Umbenennen im Menü mit den drei Punkten', P((349, 148, 138, 32), (312, 164, 32, 32))),
        ('schritt', 5, 'Namen eintragen', f'Trage zum Beispiel „Vertrieb“ ein und klicke auf {ui("Änderungen speichern")}.'),
        ('bild', '05-name.jpg', 'Neuer Name Vertrieb', P((764, 193, 492, 48), (950, 648, 298, 40))),
        ('html', '  <h2>Eigene Vorlage speichern</h2>\n  <p>Du hast ein Dashboard gebaut, das du öfter brauchst? Dann mach eine Vorlage daraus.</p>'),
        ('schritt', 6, 'Als Vorlage speichern', f'Öffne das Dashboard, klicke auf seinen Namen und wähle {ui("Als Vorlage speichern")}.'),
        ('bild', '06-speichern.jpg', 'Menüpunkt Als Vorlage speichern', P((102, 387, 246, 32))),
        ('schritt', 7, 'Vorlage benennen', f'Gib der Vorlage einen Namen und klicke auf {ui("Vorlage erstellen")}.'),
        ('bild', '07-vorlage.jpg', 'Name der neuen Vorlage', P((697, 442, 130, 40), (453, 362, 374, 47))),
        ('schritt', 8, 'Eigene Vorlage verwenden', f'Ab jetzt findest du sie unter {ui("Vorlagen durchsuchen")} ganz oben, direkt neben den fertigen Vorlagen.'),
        ('bild', '08-eigene.jpg', 'Eigene Vorlage Überblick in der Liste', P((585, 153, 321, 309))),
    ],
    faq=[
        ('Was ist der Unterschied zwischen „Anwenden“ und „Neu erstellen“?', '<b>Neu erstellen</b> legt ein zusätzliches Dashboard an. <b>Anwenden</b> überträgt die Vorlage auf das Dashboard, das du gerade offen hast. Im Zweifel nimm Neu erstellen.'),
        ('Die Kacheln haben englische Titel.', 'Die fertigen Vorlagen sind auf Englisch. Titel änderst du unter <b>Bearbeiten</b> mit dem Stift-Symbol auf der Kachel. Schneller geht es mit der <a href="../dashboard-mit-ki/">KI</a>, die baut dir auf Wunsch alles auf Deutsch.'),
        ('Meine Vorlage steht auch bei „Meine Dashboards“.', 'Das kann passieren. Du kannst sie dort wie ein normales Dashboard öffnen.'),
    ],
    weiter=[('dashboard-mit-ki/', 'Noch schneller', 'Dashboard mit KI erstellen'), ('dashboard-bearbeiten/', 'Danach', 'Kacheln anpassen')],
))

ARTIKEL.append(dict(K,
    ordner='dashboard-bearbeiten', kurz='Kacheln hinzufügen und anpassen',
    seitentitel='Dashboard bearbeiten: Kacheln hinzufügen, verschieben, gestalten',
    titel='Kacheln <span>hinzufügen und anpassen</span>',
    beschreibung='So fügst du deinem condooOS-Dashboard eigene Kacheln hinzu, wählst die passende Kennzahl und verschiebst, kopierst oder löschst Kacheln.',
    lead='Ein Dashboard besteht aus Kacheln, in condooOS heißen sie Widgets. Jede zeigt eine Zahl oder ein Diagramm. Du entscheidest, welche du siehst und wo sie stehen.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Dashboard', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Bearbeiten öffnen', f'Öffne dein Dashboard und klicke rechts oben auf {ui("Bearbeiten")}.'),
        ('bild', '01-bearbeiten.jpg', 'Knopf Bearbeiten', P((895, 68, 122, 40))),
        ('schritt', 2, 'Element hinzufügen', f'Klicke auf {ui("Element hinzufügen")}.'),
        ('bild', '02-element.jpg', 'Knopf Element hinzufügen', P((987, 68, 174, 40))),
        ('schritt', 3, 'Aussehen wählen', f'Trage einen Titel ein und wähle, wie die Kachel aussehen soll: als Zahl oder als Diagramm. Weiter unten findest du auch Überschriften, Textfelder und Bilder. Klicke auf {ui("Nächster Schritt")}.'),
        ('bild', '03-titel.jpg', 'Titel und Art der Kachel', P((352, 648, 896, 40), (344, 286, 901, 56), (344, 402, 901, 197))),
        ('schritt', 4, 'Kennzahl auswählen', f'Hier wählst du, <b>was</b> gezählt wird. Klicke oben auf ein Thema, zum Beispiel {ui("Kontakte")}, und dann auf die Kennzahl. „Contacts by tags“ zeigt zum Beispiel, wie sich deine Kontakte auf die Tags verteilen.'),
        ('bild', '04-kennzahl.jpg', 'Kennzahl Contacts by tags in der Bibliothek', P((345, 338, 899, 52))),
        ('schritt', 5, 'Titel noch einmal prüfen', f'Eine fertige Kennzahl bringt ihren englischen Titel und das passende Diagramm mit. Möchtest du einen deutschen Titel, klicke auf {ui("Zurück")}, ändere ihn und gehe dann wieder weiter.'),
        ('bild', '05-name.jpg', 'Deutscher Titel in Schritt 1', P((344, 286, 901, 56))),
        ('schritt', 6, 'Gestalten und speichern', f'Im letzten Schritt wählst du Farben und Stil. Rechts siehst du die Vorschau mit Beispielzahlen. Klicke auf {ui("Widget speichern")}.'),
        ('bild', '06-stil.jpg', 'Stil wählen und Widget speichern', P((960, 648, 288, 40), (359, 488, 511, 111), (905, 251, 340, 348))),
        ('schritt', 7, 'Kacheln ordnen', f'Die neue Kachel steht ganz unten. Zum Verschieben hältst du sie kurz gedrückt und ziehst sie an die gewünschte Stelle. An der Ecke rechts unten änderst du die Größe. Mit den Symbolen oben auf der Kachel kannst du sie kopieren, ändern oder entfernen. Klicke zum Schluss oben auf {ui("Fertig")}.'),
        ('bild', '07-kachel.jpg', 'Symbole zum Kopieren, Bearbeiten und Entfernen der Kachel', P((562, 384, 92, 29), (277, 68, 92, 40), (664, 68, 122, 40))),
        ('tipp', f'Lücken zwischen den Kacheln? Der Knopf {ui("Aufräumen")} schiebt alles ordentlich zusammen.'),
    ],
    faq=[
        ('Wie zeige ich nur einen Teil der Daten?', 'In Schritt 2 des Widget-Erstellers gibt es weiter unten Filter. Damit zählt eine Kachel zum Beispiel nur Kontakte mit einem bestimmten Tag.'),
        ('Kann ich eine Kachel später ändern?', 'Ja. Klicke auf <b>Bearbeiten</b>, fahre über die Kachel und klicke auf das Stift-Symbol.'),
        ('Was bedeutet „Als Kennzahl speichern“?', 'Damit legst du deine Einstellung in der Kennzahlbibliothek ab und kannst sie in anderen Kacheln wieder nutzen.'),
        ('Löscht das Kreuz auf der Kachel meine Daten?', 'Nein. Es entfernt nur die Anzeige. Deine Kontakte, Deals und Zahlungen bleiben unverändert.'),
    ],
    weiter=[('dashboard-bericht/', 'Danach', 'Dashboard per E-Mail schicken'), ('dashboard-ueberblick/', 'Passt dazu', 'Das Dashboard verstehen')],
))

ARTIKEL.append(dict(K,
    ordner='dashboard-bericht', kurz='Dashboard per E-Mail schicken',
    seitentitel='Dashboard automatisch per E-Mail schicken in condooOS',
    titel='Dashboard <span>automatisch per E-Mail</span> schicken',
    beschreibung='So lässt du dir und deinem Team ein condooOS-Dashboard täglich, wöchentlich oder monatlich automatisch per E-Mail schicken.',
    lead='Jeden Montagmorgen die wichtigsten Zahlen im Postfach, ohne dass du dich einloggen musst. Das richtest du einmal ein, danach läuft es von selbst.',
    pills=['⏱ ca. 2 Minuten', 'Bereich: Dashboard', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Zeitplan öffnen', 'Öffne das Dashboard, das du verschicken willst, und klicke rechts oben auf das <b>Uhr-Symbol</b>.'),
        ('bild', '01-zeitplan.jpg', 'Uhr-Symbol für den Zeitplan', P((1073, 68, 40, 40))),
        ('schritt', 2, 'Empfänger und Häufigkeit eintragen', 'Trage bei <b>Empfänger</b> die E-Mail-Adressen ein, mehrere trennst du mit einem Komma. Wähle dann, wie oft der Bericht kommt, für welchen Zeitraum, an welchem Tag und um wie viel Uhr. Prüfe auch die Zeitzone.'),
        ('bild', '02-empfaenger.jpg', 'Empfänger, Häufigkeit und Uhrzeit', P((764, 292, 481, 40), (764, 390, 481, 40), (764, 467, 481, 117))),
        ('schritt', 3, 'Testen und speichern', f'Mit {ui("Test senden")} bekommst du den Bericht zur Probe. Passt alles, klicke auf {ui("Zeitplan speichern")}. Ist <b>CSV anhängen</b> eingeschaltet, liegen die Zahlen zusätzlich als Tabelle bei.'),
        ('bild', '03-speichern.jpg', 'Test senden und Zeitplan speichern', P((1112, 664, 133, 32), (1008, 664, 96, 32), (764, 501, 481, 57))),
        ('hinweis', 'Trage nur Personen ein, die diese Zahlen sehen dürfen. Wer den Bericht bekommt, braucht dafür keinen Zugang zu condooOS.'),
    ],
    faq=[
        ('Über welche Adresse kommt der Bericht?', 'Bei <b>Senden über</b> steht zuerst „System-E-Mail“. Hast du einen eigenen E-Mail-Kanal verbunden, kannst du ihn dort auswählen.'),
        ('Kann ich den Bericht pausieren?', 'Ja. Öffne den Zeitplan und schalte <b>Aktiv</b> aus. Deine Einstellungen bleiben erhalten.'),
        ('Kann ich mehrere Dashboards verschicken?', 'Ja. Der Zeitplan gilt immer für das Dashboard, das gerade offen ist. Richte ihn für jedes einzeln ein.'),
    ],
    weiter=[('dashboard-ueberblick/', 'Passt dazu', 'Das Dashboard verstehen'), ('kanaele-verbinden/', 'Danach', 'E-Mail-Kanal verbinden')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
