"""Kategorie „Pipelines & Deals“ – Runde 1 (nur Text + Bilder).
Neu bauen: python3 werkzeug/pipelines.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='pipelines', kat_name='Pipelines &amp; Deals')
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='pipeline-anlegen', kurz='Pipeline anlegen',
    seitentitel='Eine Pipeline in condooOS anlegen und die Phasen benennen',
    titel='Deine erste <span>Pipeline</span> anlegen',
    beschreibung='So legst du in condooOS eine Vertriebs-Pipeline an, benennst die Phasen und stellst die Währung auf Euro.',
    lead='Eine Pipeline zeigt dir auf einen Blick, wo jede Anfrage gerade steht – von „neu“ bis „gewonnen“. So legst du sie in wenigen Minuten an.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Pipelines', 'Für Administratoren'],
    inhalt=[
        ('schritt', 1, 'Pipelines öffnen', 'Klicke links im Menü auf <span class="ui">Pipelines</span>. Gibt es noch keine Pipeline, siehst du die Meldung <b>„Keine Pipelines gefunden“</b>. Klicke auf <span class="ui">Pipeline erstellen</span>.'),
        ('bild', '01-leer.jpg', 'Leere Pipelines-Seite mit dem Knopf Pipeline erstellen', [[53.1, 36.4, 9.8, 4.4]]),
        ('schritt', 2, 'Name und Art festlegen', 'Rechts öffnet sich ein Fenster. Gib einen <b>Pipeline-Namen</b> ein, z.&nbsp;B. „Vertrieb“, und optional eine kurze <b>Beschreibung</b>.<br>'
            '<b>Pipeline-Typ</b> – <i>Deals</i> für Verkaufschancen, <i>Tasks</i> für Aufgaben oder <i>Jobs</i> für Aufträge.<br>'
            '<b>Standardansicht</b> – wie die Pipeline beim Öffnen aussieht: <i>Kanban</i> (Spalten), <i>Tabelle</i> oder <i>Zeitleiste</i>.'),
        ('schritt', 3, 'Währung auf Euro stellen', 'Bei <b>Währung</b> ist anfangs oft <i>USD</i> vorgewählt. Stell sie auf <b>EUR (€) - Euro</b>, damit die Deal-Werte richtig angezeigt werden.'),
        ('bild', '02-formular.jpg', 'Formular New Pipeline mit Name, Beschreibung, Typ, Ansicht und Währung Euro', [[51.5, 16.8, 46.5, 9.2], [51.5, 63.2, 46.5, 5.4]]),
        ('schritt', 4, 'Feinheiten (optional)', 'Weiter unten kannst du noch einstellen:<br>'
            '<b>Card Colour</b> – eine Farbe für alle Karten.<br>'
            '<b>Status Labels</b> – eigene Namen für „Offen“, „Gewonnen“ und „Verloren“.<br>'
            '<b>Pipeline-Zugriffskontrolle</b> – welche Rollen oder Teammitglieder die Pipeline sehen dürfen. Standard: alle.<br>'
            'Klicke dann auf <span class="ui">Pipeline erstellen</span>.'),
        ('bild', '03-formular-unten.jpg', 'Status Labels, Zeitachsenansicht und Zugriffskontrolle', [[51.5, 28.5, 46.5, 16.2], [51.5, 69.5, 46.5, 14.0], [75.4, 91.1, 22.6, 5.4]]),
        ('schritt', 5, 'Phasen umbenennen', 'Deine Pipeline startet mit sechs Phasen: <i>Lead, Contacted, Proposal, Negotiation, Closed Won</i> und <i>Closed Lost</i>. <b>Klicke einfach auf den Namen einer Phase</b>, tippe den neuen Namen ein (z.&nbsp;B. „Neue Anfrage“) und drücke <b>Enter</b>. Oben rechts erscheint kurz <b>„Stufe aktualisiert“</b>.'),
        ('bild', '04-board.jpg', 'Neue Pipeline Vertrieb mit Phasen als Spalten', [[17.9, 13.6, 79.6, 5.6], [25.2, 7.6, 12.5, 4.4]]),
        ('tipp', 'Bewährte Phasen für den Vertrieb: <b>Neue Anfrage › Kontaktiert › Angebot › Verhandlung › Gewonnen › Verloren</b>.'),
        ('schritt', 6, 'Phase hinzufügen oder verschieben', 'Ganz rechts am Ende des Boards findest du <span class="ui">Neue Spalte hinzufügen</span>. Die Reihenfolge änderst du über den <b>Griff mit den sechs Punkten</b> (⠿) links neben dem Phasennamen: kurz anklicken, <b>etwa eine Sekunde halten</b> und dann an die neue Stelle ziehen.'),
        ('bild', '06-neue-spalte.jpg', 'Bereich Neue Spalte hinzufügen am Ende des Boards', [[73.1, 13.8, 25.0, 80.6]]),
    ],
    faq=[
        ('Kann ich mehrere Pipelines haben?', 'Ja, z.&nbsp;B. eine für den Vertrieb und eine für laufende Projekte. Oben links neben „Pipelines“ wechselst du zwischen ihnen. Mit dem <b>Stern</b> machst du eine Pipeline zu deiner Standard-Pipeline – sie öffnet sich dann immer zuerst.'),
        ('Wo ändere ich später die Einstellungen?', 'Über das <b>Zahnrad</b> neben dem Pipeline-Namen oben links.'),
        ('Ich habe die Währung vergessen umzustellen.', 'Kein Problem: Öffne die Einstellungen über das Zahnrad und stelle die Währung dort auf Euro.'),
    ],
    weiter=[('deal-anlegen/', 'Nächster Schritt', 'Einen Deal anlegen')],
))

ARTIKEL.append(dict(K,
    ordner='deal-anlegen', kurz='Deal anlegen',
    seitentitel='Einen Deal in condooOS anlegen und mit einem Kontakt verknüpfen',
    titel='Einen <span>Deal</span> anlegen',
    beschreibung='So legst du in condooOS eine Verkaufschance (Deal) mit Wert an und verknüpfst sie mit einem Kontakt.',
    lead='Ein Deal ist eine Verkaufschance: Wer will was, und wie viel ist es wert? So trägst du ihn in deine Pipeline ein.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Pipelines', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neuen Deal starten', 'Öffne deine Pipeline und klicke rechts oben auf <span class="ui">Hinzufügen Deal</span>. Alternativ klickst du direkt in einer Spalte auf <span class="ui">+ Hinzufügen Deal</span> – dann landet der Deal gleich in dieser Phase.'),
        ('bild', '../../deals-bearbeiten/bilder/01-board.jpg', 'Board mit dem Knopf Hinzufügen Deal oben rechts und in jeder Spalte', [[88.9, 7.6, 9.2, 4.6], [18.8, 21.6, 23.4, 4.4]]),
        ('schritt', 2, 'Titel, Wert und Phase', 'Gib einen <b>Titel</b> ein, z.&nbsp;B. „Website-Relaunch Simon Klein“, und optional eine <b>Beschreibung</b>. Bei <b>Wert</b> trägst du den erwarteten Umsatz ein. Oben siehst du, in welcher <b>Phase</b> der Deal startet – ein Klick darauf ändert sie.'),
        ('bild', '01-formular.jpg', 'Formular Add Deal mit Titel, Beschreibung, Wert und Phase', [[52.4, 30.8, 21.3, 5.0], [75.6, 78.4, 21.3, 5.0], [63.3, 9.0, 10.2, 4.4]]),
        ('tipp', 'Mit <b>Startdatum</b> und <b>Fälligkeitsdatum</b> behältst du Fristen im Blick, etwa „Angebot bis Freitag“. Über <span class="ui">Teammitglied zuweisen</span> oben rechts legst du fest, wer sich kümmert.'),
        ('schritt', 3, 'Kontakt verknüpfen', 'Scrolle nach unten und klappe <b>Kontakte</b> auf. Klicke auf <span class="ui">Kontakte hinzufügen</span> und tippe den Namen ein. Wähle den Kontakt aus der Liste. Ist die Person noch nicht in condooOS, nimm <span class="ui">Neuen Kontakt hinzufügen</span>.'),
        ('bild', '02-kontakt-waehlen.jpg', 'Kontaktsuche mit Ergebnis Simon Klein', [[52.5, 64.0, 21.2, 25.2]]),
        ('bild', '03-kontakt-verknuepft.jpg', 'Verknüpfter Kontakt im Bereich Kontakte', [[52.4, 58.6, 44.5, 7.4]]),
        ('schritt', 4, 'Deal speichern', 'Klicke unten auf <span class="ui">Add Deal</span>. Die Karte erscheint in der gewählten Phase – mit Titel, Beschreibung und Wert. Oben in der Spalte siehst du die Summe aller Deals dieser Phase.'),
        ('bild', '04-deal-auf-board.jpg', 'Neue Deal-Karte in der Phase Neue Anfrage', [[18.8, 20.8, 23.4, 11.8], [37.0, 16.6, 5.6, 2.4]]),
    ],
    faq=[
        ('Warum kann ich nicht speichern?', 'Ein Deal braucht mindestens einen <b>Titel</b> und eine <b>Phase</b>. Fehlt eins davon, bleibt der Knopf gesperrt.'),
        ('Wo sehe ich den Deal beim Kontakt?', 'Auf der Kontaktseite im Reiter <b>Deals</b>.'),
        ('Was sind Verlauf, Zeitplan, Rechnungen und Notizen?', 'Weitere Bereiche im Deal: Im <b>Verlauf</b> steht jede Änderung, unter <b>Notizen</b> hältst du Absprachen fest und unter <b>Rechnungen</b> verknüpfst du Rechnungen.'),
    ],
    weiter=[('deals-bearbeiten/', 'Nächster Schritt', 'Deals verschieben und abschließen')],
))

ARTIKEL.append(dict(K,
    ordner='deals-bearbeiten', kurz='Deals verschieben & abschließen',
    seitentitel='Deals in condooOS verschieben, als gewonnen markieren und filtern',
    titel='Deals <span>verschieben und abschließen</span>',
    beschreibung='So bewegst du Deals durch die Phasen deiner Pipeline, markierst sie als gewonnen oder verloren und wechselst die Ansicht.',
    lead='Hat sich etwas getan? Dann schiebst du den Deal in die nächste Phase – und am Ende auf „Gewonnen“ oder „Verloren“.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Pipelines', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Karte ziehen', 'Klicke auf eine Deal-Karte, <b>halte die Maustaste etwa eine Sekunde gedrückt</b> und ziehe die Karte dann in die nächste Spalte. Das kurze Halten verhindert, dass du aus Versehen etwas verschiebst. Die Änderung wird automatisch gespeichert.'),
        ('bild', '01-board.jpg', 'Deal-Karten in den Phasen Kontaktiert und Angebot', [[44.3, 20.8, 24.2, 11.8], [70.7, 20.8, 24.2, 9.6]]),
        ('tipp', 'Verschoben in die falsche Spalte? Die <b>Pfeile</b> oben (Rückgängig / Wiederholen) oder <b>Strg/Cmd + Z</b> machen das Verschieben rückgängig.'),
        ('schritt', 2, 'Oder: Phase im Deal ändern', 'Klicke auf die Karte, um den Deal zu öffnen. Oben neben dem Status siehst du die aktuelle Phase. Ein Klick darauf öffnet die Liste aller Phasen – wähle die neue aus und klicke auf <span class="ui">Update Deal</span>.'),
        ('bild', '02-phase-waehlen.jpg', 'Geöffneter Deal mit Auswahlliste der Phasen', [[63.3, 13.8, 13.2, 23.4]]),
        ('schritt', 3, 'Gewonnen oder verloren', 'Links daneben steht der <b>Status</b>. Klicke darauf und wähle <b>Gewonnener Status</b> oder <b>Verlorener Status</b>. Speichere mit <span class="ui">Update Deal</span>. So siehst du später genau, welche Deals abgeschlossen wurden.'),
        ('bild', '03-status.jpg', 'Auswahl Offener, Gewonnener und Verlorener Status', [[52.2, 13.8, 13.2, 12.6]]),
        ('schritt', 4, 'Als Tabelle ansehen', 'Rechts oben wechselst du zwischen <b>Kanban</b> (Spalten), <b>Tabelle</b> und <b>Zeitleiste</b>. In der Tabelle siehst du alle Deals untereinander – mit Phase, Wert, Status, Kontakt und Datum. Über <span class="ui">Benutzerdefinierte Spalten</span> blendest du Spalten ein oder aus.'),
        ('bild', '04-tabelle.jpg', 'Tabellenansicht der Pipeline mit zwei Deals', [[83.7, 8.0, 5.1, 3.8], [17.9, 20.6, 80.2, 20.2]]),
        ('hinweis', 'Das <b>Papierkorb</b>-Symbol unten im geöffneten Deal löscht ihn endgültig. Für abgeschlossene Deals nutze besser den Status „Gewonnen“ oder „Verloren“ – dann bleiben sie für deine Auswertung erhalten.'),
    ],
    faq=[
        ('Kann ich nach Deals suchen?', 'Ja, über das Feld <b>Elemente suchen…</b> oben. Mit dem <b>Filter</b>-Knopf grenzt du nach Status, zuständigem Teammitglied oder Wert ein.'),
        ('Merkt sich condooOS meine Ansicht?', 'Ja. Die zuletzt genutzte Ansicht (Kanban, Tabelle oder Zeitleiste) wird je Pipeline gespeichert.'),
        ('Wie sortiere ich die Karten in einer Spalte?', 'Über das Sortier-Symbol im Spaltenkopf – nach Name, Wert, Datum oder Status. Mit „Manuell“ gilt wieder deine eigene Reihenfolge.'),
    ],
    weiter=[('pipeline-anlegen/', 'Zurück zum Anfang', 'Deine erste Pipeline anlegen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
