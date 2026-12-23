"""Kategorie „Automatisierungen“ – Runde 1 (nur Text + Bilder).
Neu bauen: python3 werkzeug/automatisierungen.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='automation', kat_name='Automatisierungen')
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='automatisierung-erstellen', kurz='Automatisierung erstellen',
    seitentitel='Eine Automatisierung in condooOS erstellen – Beispiel: neue Anfrage',
    titel='Deine erste <span>Automatisierung</span>',
    beschreibung='So baust du in condooOS eine Automatisierung: Wenn jemand dein Kontaktformular ausfüllt, bekommt der Kontakt einen Tag und dein Team eine Benachrichtigung.',
    lead='Automatisierungen nehmen dir wiederkehrende Handgriffe ab. In diesem Beispiel passiert bei jeder neuen Anfrage zweierlei von selbst: Der Kontakt bekommt den Tag „Neue Anfrage“ – und dein Team wird sofort benachrichtigt.',
    pills=['⏱ ca. 7 Minuten', 'Bereich: Automatisierungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neue Automatisierung anlegen', 'Klicke links im Menü auf <span class="ui">Automatisierungen</span> und rechts oben auf <span class="ui">Neue Automatisierung</span>.'),
        ('bild', '01-liste-leer.jpg', 'Automatisierungen-Übersicht mit dem Knopf Neue Automatisierung', [[86.4, 8.8, 11.8, 4.8]]),
        ('schritt', 2, 'Auslöser wählen', 'Jede Automatisierung beginnt mit einem <b>Auslöser</b> – dem Ereignis, das sie startet. Klicke auf <span class="ui">Trigger auswählen</span>. Alternativ beschreibst du mit <span class="ui">Mit KI erstellen</span> in eigenen Worten, was passieren soll.'),
        ('bild', '02-leer.jpg', 'Leere Arbeitsfläche mit Trigger auswählen und Mit KI erstellen', [[36.0, 61.0, 13.8, 4.6], [50.2, 61.0, 13.8, 4.6]]),
        ('schritt', 3, 'Auslöser „Formular gesendet“', 'Links siehst du alle Auslöser, sortiert nach Bereich: Termine, Kontakte, Formulare, Pipeline, Rechnungen und viele mehr. Tippe oben in die Suche „Formular“ und klicke auf <span class="ui">Formular gesendet</span>.'),
        ('bild', '03-ausloeser.jpg', 'Liste der Auslöser, nach Bereichen gruppiert', [[0.6, 7.0, 19.0, 3.8], [0.8, 13.6, 18.6, 4.2], [0.8, 28.0, 18.6, 72.0]]),
        ('schritt', 4, 'Formular auswählen', 'Rechts öffnen sich die Einstellungen. Wähle unter <b>Formular auswählen</b> dein Kontaktformular (oder „Beliebiges Formular“). Unter <b>Opt-in-Liste</b> wählst du mindestens eine Liste aus. Klicke dann unten auf <span class="ui">Speichern</span>.'),
        ('bild', '04-ausloeser-einstellen.jpg', 'Auslöser Formular gesendet mit ausgewähltem Formular und Liste', [[77.8, 28.4, 20.8, 4.8], [77.8, 38.6, 20.8, 10.8], [88.4, 93.6, 10.6, 4.6]]),
        ('schritt', 5, 'Aktion 1: Tag hinzufügen', 'Wechsle links auf den Reiter <span class="ui">Aktionen</span>, suche „Tag“ und klicke auf <span class="ui">Tag hinzufügen</span>. Rechts wählst du unter <b>Tag auswählen</b> einen vorhandenen Tag – oder du tippst einen neuen Namen wie „Neue Anfrage“ und klickst auf <b>Create</b>. Dann <span class="ui">Speichern</span>.'),
        ('bild', '05-tag.jpg', 'Aktion Tag hinzufügen mit dem neuen Tag Neue Anfrage', [[16.2, 3.8, 3.4, 4.2], [77.8, 37.4, 12.0, 4.6], [53.0, 64.0, 14.0, 12.4]]),
        ('schritt', 6, 'Schritte verbinden', 'Ziehe mit der Maus vom Punkt unten am Auslöser zum Punkt oben an der neuen Aktion. Eine graue Linie verbindet nun beide Schritte. Solange ein Schritt nicht verbunden oder nicht fertig eingestellt ist, zeigt er ein rotes Ausrufezeichen.'),
        ('bild', '06-verbunden.jpg', 'Auslöser und Aktion sind verbunden', [[52.4, 58.0, 15.2, 7.0]]),
        ('schritt', 7, 'Aktion 2: Team benachrichtigen', 'Suche unter Aktionen „Benachrichtigung“ und klicke auf <span class="ui">Benachrichtigung senden</span>. Wähle unter <b>Senden an</b>, wer Bescheid bekommt: bestimmte Teammitglieder, den Kontaktinhaber, den Hauptadministrator oder <b>Alle mit Zugang</b>. Als <b>Titel</b> schreibst du z.&nbsp;B. „Neue Anfrage eingegangen“, als <b>Nachricht</b> etwa <code>{{contact.first_name}} {{contact.last_name}} hat das Kontaktformular ausgefüllt.</code> Der <b>Link</b> <code>/contacts/{{contact.id}}</code> öffnet beim Klick direkt den Kontakt. Speichern und mit der Tag-Aktion verbinden.'),
        ('bild', '07-benachrichtigung.jpg', 'Benachrichtigung senden mit Titel Neue Anfrage eingegangen', [[77.8, 34.4, 20.8, 4.8], [77.8, 47.2, 20.8, 5.0], [77.8, 61.8, 20.8, 8.8], [77.8, 76.4, 20.8, 4.8]]),
        ('tipp', 'Die Benachrichtigung erscheint in condooOS bei der <b>Glocke</b> oben rechts – es wird dabei keine E-Mail und keine SMS verschickt. Die Platzhalter in geschweiften Klammern ersetzt condooOS automatisch durch die Daten des Kontakts.'),
        ('bild', '08-ablauf.jpg', 'Fertiger Ablauf: Formular gesendet, Tag hinzufügen, Team benachrichtigen', [[36.8, 10.2, 26.2, 85.6], [72.0, 1.6, 2.4, 3.8]]),
        ('schritt', 8, 'Speichern – als Entwurf oder live', 'Oben siehst du einen <b>grünen Haken</b>, wenn alles richtig eingestellt ist. Klicke dann rechts oben auf den Pfeil am <b>Speichern</b>-Knopf: <b>Als Entwurf speichern</b> hält die Automatisierung offline – nichts wird ausgelöst. <b>Save &amp; Publish Live</b> schaltet sie scharf: Ab sofort läuft sie bei jeder neuen Anfrage.'),
        ('bild', '09-speichern.jpg', 'Speichern-Menü mit Als Entwurf speichern und Save und Publish Live', [[83.4, 6.2, 15.8, 10.8]]),
        ('hinweis', 'Teste neue Automatisierungen zuerst als Entwurf. Erst wenn alles stimmt, schaltest du sie live – sonst landen z.&nbsp;B. falsche Tags bei echten Kontakten.'),
    ],
    faq=[
        ('Kann ich einen Schritt zwischen zwei andere einfügen?', 'Ja. Ziehe den Schritt auf die Verbindungslinie und halte ihn dort kurz – die Linie teilt sich und der Schritt wird dazwischen eingefügt.'),
        ('Was ist der Reiter „Logik“?', 'Dort findest du Schritte wie <b>Bedingung</b> (z.&nbsp;B. „nur wenn der Kontakt den Tag X hat“) oder <b>Warten</b>. Eine Bedingung hat zwei Ausgänge – Wahr und Falsch –, die beide verbunden werden müssen.'),
        ('Ich habe aus Versehen einen Schritt gelöscht.', 'Drücke sofort <b>Strg+Z</b> (Mac: Cmd+Z) oder klicke oben auf den Rückgängig-Pfeil.'),
    ],
    weiter=[('automatisierung-verlauf/', 'Nächster Schritt', 'Automatisierung einschalten &amp; Verlauf prüfen')],
))

ARTIKEL.append(dict(K,
    ordner='automatisierung-verlauf', kurz='Einschalten & Verlauf',
    seitentitel='Automatisierung in condooOS einschalten und den Verlauf prüfen',
    titel='Einschalten &amp; <span>Verlauf</span> prüfen',
    beschreibung='So schaltest du eine Automatisierung in condooOS live und siehst im Ausführungsverlauf, bei welchem Kontakt welcher Schritt gelaufen ist.',
    lead='Eine Automatisierung im Entwurf macht noch nichts. Hier erfährst du, wie du sie einschaltest – und wie du später nachsiehst, ob alles geklappt hat.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Automatisierungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Status in der Übersicht', 'Unter <span class="ui">Automatisierungen</span> siehst du alle deine Abläufe. In der Spalte <b>Status</b> steht ein Schalter: grau mit „Entwurf“ heißt ausgeschaltet. Ein Klick auf den Schalter macht ihn grün – die Automatisierung ist dann <b>Live</b> und reagiert auf ihren Auslöser. Ein weiterer Klick schaltet sie wieder aus. Die Spalte <b>Total Runs</b> zeigt, wie oft sie schon gelaufen ist.'),
        ('bild', '01-liste.jpg', 'Automatisierung mit Status-Schalter Entwurf und den Aktions-Symbolen', [[37.4, 33.4, 8.0, 4.6], [52.6, 33.4, 6.0, 4.6], [88.6, 33.4, 9.6, 4.6]]),
        ('tipp', 'Rechts in der Zeile: <b>Schriftrolle</b> = Verlauf, <b>zwei Blätter</b> = kopieren, <b>Stift</b> = bearbeiten, <b>Papierkorb</b> = löschen. Gelöschte Automatisierungen lassen sich nicht wiederherstellen.'),
        ('schritt', 2, 'Ausführungsverlauf öffnen', 'Klicke in der Zeile auf das <b>Schriftrollen-Symbol</b>. Links siehst du alle Ausführungen – jede Zeile ist ein Kontakt, für den die Automatisierung gelaufen ist, mit Status, Startzeit und Anzahl der Schritte. Mit <b>Failed</b> filterst du nur die fehlgeschlagenen.'),
        ('bild', '02-verlauf.jpg', 'Ausführungsverlauf, noch ohne Ausführungen', [[0.0, 7.0, 21.2, 9.0], [91.4, 1.4, 7.8, 3.8]]),
        ('schritt', 3, 'Eine Ausführung im Detail', 'Klicke links auf eine Ausführung. Rechts siehst du oben die Zahlen (Schritte, Erfolge, Fehler) und darunter jeden Schritt der Reihe nach mit Ergebnis und Uhrzeit. Ist etwas schiefgelaufen, klappst du den Schritt auf und liest die Fehlermeldung. Mit <span class="ui">Aktualisieren</span> lädst du neue Ausführungen nach.'),
        ('hinweis', 'Eine Automatisierung im Status <b>Entwurf</b> läuft nie – der Verlauf bleibt dann leer. Prüfe zuerst den Schalter, wenn „nichts passiert“.'),
    ],
    faq=[
        ('Meine Automatisierung ist live, aber es passiert nichts.', 'Prüfe, ob der Auslöser wirklich eingetreten ist (z.&nbsp;B. das richtige Formular ausgefüllt wurde) und ob im Baukasten oben der grüne Haken steht. Ein rotes Abzeichen zeigt dort, welcher Schritt noch fehlerhaft ist.'),
        ('Wie behalte ich bei vielen Automatisierungen den Überblick?', 'Lege mit <span class="ui">Neuer Ordner</span> Ordner an und verschiebe Automatisierungen hinein: Häkchen setzen und <b>Verschieben</b> wählen.'),
    ],
    weiter=[('automatisierung-laeuft-nicht/', 'Falls es hakt', 'Automatisierung läuft nicht: Fehler finden'), ('automatisierung-erstellen/', 'Grundlagen', 'Deine erste Automatisierung')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
