"""Kategorie „Formulare“ – Runde 1 (nur Text + Bilder).
Neu bauen: python3 werkzeug/formulare.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='formulare', kat_name='Formulare')
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='formular-erstellen', kurz='Formular erstellen',
    seitentitel='Ein Formular in condooOS erstellen – mit Vorlage oder leer',
    titel='Ein <span>Formular</span> erstellen',
    beschreibung='So erstellst du in condooOS ein Formular aus einer Vorlage, passt Felder an, fügst eine Datenschutz-Einwilligung hinzu und baust es auf deiner Website ein.',
    lead='Kontaktanfrage, Rückrufbitte oder Anmeldung: Mit einer Vorlage hast du in wenigen Minuten ein fertiges Formular. Jede Einsendung landet automatisch als Kontakt in deinem CRM.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Formulare', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neues Formular starten', 'Klicke links im Menü auf <span class="ui">Formulare</span> und dann rechts oben auf <span class="ui">Neues Formular</span>.'),
        ('bild', '01-formulare.jpg', 'Formular-Übersicht mit dem Knopf Neues Formular', [[88.9, 9.0, 9.2, 4.6]]),
        ('schritt', 2, 'Vorlage wählen', 'Du siehst über 30 Vorlagen, sortiert nach Zweck: <b>Kontakt &amp; Anfrage</b>, <b>Lead-Erfassung</b>, <b>Buchung &amp; Events</b>, <b>Bestellung</b>, <b>Feedback</b> und <b>Bewerbung</b>. Klicke auf eine Vorlage – oder auf <span class="ui">Leeres Formular</span>, wenn du bei null anfangen willst.'),
        ('bild', '02-vorlagen.jpg', 'Auswahl der Formularvorlagen mit Kategorien', [[2.3, 16.0, 47.4, 3.6], [1.6, 23.0, 23.2, 32.4]]),
        ('schritt', 3, 'Der Formular-Baukasten', 'Links findest du alle Feldtypen (E-Mail, Telefon, Adresse …), in der Mitte dein Formular. Oben wechselst du zwischen <b>Builder</b> (Felder), <b>Styling</b> (Farben und Schriften) und <b>Settings</b> (Verhalten). Die Vorlage ist zunächst ein <b>Entwurf</b>.'),
        ('bild', '03-builder.jpg', 'Formular-Baukasten mit Feldtypen links und Formular in der Mitte', [[0.6, 18.8, 18.8, 80.0], [24.8, 1.4, 22.8, 3.6]]),
        ('schritt', 4, 'Feld anpassen', 'Klicke im Formular auf ein Feld. Rechts öffnen sich seine Einstellungen. Ändere die <b>Feldbeschriftung</b> – z.&nbsp;B. aus „Best time to call“ wird „Wann dürfen wir anrufen?“. Mit dem Schalter <b>Pflichtfeld</b> legst du fest, dass es ausgefüllt werden muss. Über die kleinen Symbole am Feld verschiebst, kopierst oder löschst du es.'),
        ('bild', '04-feld-bearbeiten.jpg', 'Feld mit neuer Beschriftung und eingeschaltetem Pflichtfeld', [[22.6, 56.4, 54.4, 9.6], [81.6, 19.0, 16.4, 4.6], [81.6, 61.4, 16.4, 6.2]]),
        ('tipp', 'Englische Beschriftungen aus der Vorlage (z.&nbsp;B. „First name“) änderst du genauso – einfach anklicken und rechts neu benennen.'),
        ('schritt', 5, 'Datenschutz-Einwilligung hinzufügen', 'Tippe links oben in die Suche „Checkbox“ oder „Einwilligung“ und klicke auf <span class="ui">Einwilligung Datenschutz</span>. Das Feld wird unter dem gerade gewählten Feld eingefügt. Schalte rechts <b>Pflichtfeld</b> ein. Alternativ ziehst du ein Feld mit der Maus an die gewünschte Stelle.'),
        ('bild', '05-feld-hinzu.jpg', 'Neu eingefügtes Feld Einwilligung Datenschutz', [[0.9, 22.8, 18.0, 5.2], [22.6, 68.0, 54.4, 4.6]]),
        ('hinweis', 'Für die DSGVO gilt: Wer personenbezogene Daten erfasst, braucht eine Rechtsgrundlage und muss auf die Datenschutzerklärung hinweisen. Eine Einwilligungs-Checkbox als Pflichtfeld ist der sichere Weg.'),
        ('schritt', 6, 'Speichern', 'Klicke oben rechts auf das <b>Disketten-Symbol</b>. Es erscheint <b>„Als Entwurf gespeichert“</b>. Solange oben <b>„Nicht veröffentlichte Änderungen“</b> steht, sehen Besucher noch die alte Fassung.'),
        ('bild', '06-gespeichert.jpg', 'Meldung Als Entwurf gespeichert', [[76.2, 2.8, 22.4, 5.4]]),
        ('schritt', 7, 'Einstellungen und Einbau', 'Im Reiter <span class="ui">Settings</span> legst du die <b>Erfolgsmeldung</b> fest („Vielen Dank …“) und optional eine <b>Weiterleitungs-URL</b>, z.&nbsp;B. auf deine Danke-Seite. Rechts findest du den <b>Einbettungscode</b> für deine Website (Kopier-Symbol) und einen <b>QR-Code</b> zum Herunterladen – praktisch für Flyer.'),
        ('bild', '07-einstellungen.jpg', 'Formulareinstellungen mit Erfolgsmeldung, Weiterleitung, Einbettungscode und QR-Code', [[15.2, 31.6, 33.0, 17.0], [52.2, 32.6, 32.2, 13.4], [62.6, 54.2, 11.2, 20.0]]),
        ('schritt', 8, 'Veröffentlichen', 'Bist du zufrieden, klicke oben rechts auf <span class="ui">Veröffentlichen</span>. Erst dann ist das Formular unter seinem Link und im eingebetteten Code live. In der Übersicht steht beim Status dann ein <b>grüner</b> statt eines <b>orangen</b> Balkens.'),
    ],
    faq=[
        ('Kann die KI mir ein Formular bauen?', 'Ja. Oben im Baukasten gibt es einen KI-Knopf. Beschreibe, was du brauchst (z.&nbsp;B. „Anmeldung für einen Yoga-Kurs mit Kurswahl“), und die KI legt Felder und Seiten an.'),
        ('Kann ein Formular mehrere Seiten haben?', 'Ja. Mit dem <b>+</b> neben „Seite 1“ fügst du weitere Schritte hinzu. Im Reiter Settings kannst du außerdem den <b>Typeform-Modus</b> einschalten – dann erscheint jede Seite als eigene Vollbild-Folie.'),
        ('Wie verbinde ich ein Formular mit einem Kalender?', 'Im Buchungskalender wählst du das Formular unter <b>Booking rules › Buchungsformular</b> aus. Siehe <a href="../buchungskalender-erstellen/">Buchungskalender erstellen</a>.'),
    ],
    weiter=[('formular-eintraege/', 'Nächster Schritt', 'Formular-Einsendungen ansehen')],
))

ARTIKEL.append(dict(K,
    ordner='formular-eintraege', kurz='Einsendungen ansehen',
    seitentitel='Formular-Einsendungen in condooOS ansehen und herunterladen',
    titel='Formular-<span>Einsendungen</span> ansehen',
    beschreibung='So siehst du in condooOS, wer dein Formular ausgefüllt hat, öffnest jede Einsendung im Detail und lädst sie herunter.',
    lead='Jemand hat dein Formular ausgefüllt? Hier findest du alle Angaben – und der Kontakt ist automatisch in deinem CRM.',
    pills=['⏱ ca. 2 Minuten', 'Bereich: Formulare', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Einsendungen öffnen', 'Klicke links auf <span class="ui">Formulare</span>. In der Spalte <b>Submissions</b> siehst du, wie oft jedes Formular schon ausgefüllt wurde. Klicke in der Zeile auf das <b>Dokument-Symbol</b>.'),
        ('bild', '01-liste.jpg', 'Formular-Übersicht mit Anzahl der Einsendungen und dem Dokument-Symbol', [[51.6, 28.8, 10.0, 21.4], [88.6, 44.4, 2.8, 4.6]]),
        ('schritt', 2, 'Übersicht der Einsendungen', 'Jede Zeile ist eine Einsendung: <b>Kontakt</b>, <b>Status</b> (grün „Vollständig“ oder orange „Teilweise“), eine Vorschau der Angaben, die <b>IP-Adresse</b> und das <b>Datum</b>. Rechts stehen die Aktionen: <b>Auge</b> (ansehen), <b>Pfeil</b> (herunterladen), <b>Stift</b> (bearbeiten), <b>Papierkorb</b> (löschen).'),
        ('bild', '02-eintraege.jpg', 'Liste der Einsendungen mit Kontakt, Status und Aktionen', [[17.9, 28.6, 80.2, 13.6], [88.6, 33.0, 9.2, 4.4]]),
        ('schritt', 3, 'Einsendung im Detail', 'Ein Klick auf das <b>Auge</b> öffnet rechts alle Angaben. Ganz oben steht der Kontakt, darunter alle Felder mit den Antworten.'),
        ('bild', '03-details.jpg', 'Detailansicht einer Einsendung mit Kontakt und allen Angaben', [[77.6, 15.2, 20.2, 9.4], [77.6, 47.6, 20.2, 52.0]]),
        ('tipp', 'Mit <b>Summarise</b> fasst die KI eine lange Einsendung kurz zusammen und schlägt dir den nächsten Schritt vor.'),
        ('hinweis', 'Prüfe vor dem Löschen einer Einsendung gut, ob du sie noch brauchst – condooOS fragt zur Sicherheit noch einmal nach.'),
    ],
    faq=[
        ('Was bedeutet „Teilweise“?', 'Der Besucher hat das Formular angefangen, aber nicht abgeschickt. Das gibt es nur, wenn im Formular unter Settings <b>Fortschritt auf dem Server speichern</b> eingeschaltet ist.'),
        ('Bekomme ich eine Nachricht bei neuen Einsendungen?', 'Das richtest du mit einer Automatisierung ein, die beim Auslöser „Formular eingesendet“ startet.'),
    ],
    weiter=[('formular-erstellen/', 'Grundlagen', 'Ein Formular erstellen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
