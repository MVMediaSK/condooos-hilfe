"""Kategorie „Webseiten“ – Runde 2 (KI, Stile, Handy, Popup, Cookies, Formular, Bilder, Menü, Google, Vorlage).
Neu bauen: python3 werkzeug/webseiten3.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='webseiten', kat_name='Sites')
ui = lambda t: f'<span class="ui">{t}</span>'
ARTIKEL = []
OEFFNEN = f'Gehe zu {ui("Webseiten")} und öffne deine Website mit dem Stift-Symbol. '
SPEICHERN = (1060, 6, 35, 35)

ARTIKEL.append(dict(K,
    ordner='website-mit-ki', kurz='Website mit KI erstellen',
    seitentitel='Website mit KI erstellen lassen in condooOS',
    titel='Website <span>mit KI</span> erstellen lassen',
    beschreibung='So beschreibst du in condooOS deine Wunsch-Website in ein paar Sätzen und lässt die KI eine fertige Seite mit Texten, Bildern und Farben bauen.',
    lead='Du beschreibst, was du brauchst, die KI baut die Seite. In ein paar Minuten hast du einen Entwurf mit Texten, Bildern und Farben, den du danach selbst anpasst.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neue Webseite anlegen', f'Klicke links auf {ui("Webseiten")} und rechts oben auf {ui("Neue Webseite")}. Der Baukasten öffnet sich mit einer leeren Seite.'),
        ('bild', '01-neu.jpg', 'Knopf Neue Webseite rechts oben', P((1094, 77, 144, 40))),
        ('schritt', 2, 'Zuerst den Namen ändern', 'Klicke oben links auf den Stift neben dem Namen, trage deinen Firmennamen ein und bestätige mit dem Haken. Mach das <b>vor</b> dem Erstellen, denn die KI schreibt diesen Namen ins Menü und in die Fußzeile.'),
        ('bild', '02-name.jpg', 'Name der Website ändern', P((52, 8, 256, 31), (312, 8, 32, 31))),
        ('schritt', 3, 'KI öffnen', f'Klicke in der linken Leiste auf das Stern-Symbol und dann auf {ui("Etwas Neues erstellen")}. Hast du schon eine Website, kannst du sie mit {ui("Bestehende Website klonen")} als Ausgangspunkt übernehmen.'),
        ('bild', '03-ki.jpg', 'KI-Symbol und Auswahl zum Starten', P((78, 398, 214, 80), (4, 436, 36, 36), (78, 270, 214, 116))),
        ('schritt', 4, 'Website beschreiben', 'Schreibe in das Feld unten, für wen die Seite ist, welche Abschnitte du willst und welcher Stil passt. Klicke dann auf den blauen Pfeil. Eine Vorlage für den Text findest du weiter unten.'),
        ('bild', '04-beschreiben.jpg', 'Beschreibung eingeben und absenden', P((66, 565, 238, 134), (265, 659, 30, 30))),
        ('schritt', 5, 'Rückfragen beantworten', f'Fehlt der KI etwas, fragt sie nach, zum Beispiel nach deiner Adresse. Antworte im selben Feld. Mit {ui("Skip all and build")} überspringst du alle Fragen.'),
        ('bild', '05-fragen.jpg', 'Rückfrage der KI', P((74, 155, 190, 265), (91, 381, 112, 26))),
        ('schritt', 6, 'Kurz warten', 'Die KI baut jetzt deine Seite. Das dauert meist ein bis drei Minuten. Du darfst die Seite verlassen und weiterarbeiten, du bekommst eine Meldung, sobald alles fertig ist.'),
        ('bild', '06-baut.jpg', 'Die KI baut die Seite im Hintergrund', P((70, 464, 230, 93))),
        ('schritt', 7, 'Ergebnis prüfen', 'Fertig ist dein Entwurf. Lies jeden Abschnitt durch und ersetze alles, was nicht stimmt. Online ist die Seite erst, wenn du sie veröffentlichst.'),
        ('bild', '07-fertig.jpg', 'Fertiger Entwurf im Baukasten', P((358, 105, 877, 528))),
        ('hinweis', 'Die KI erfindet Angaben, die ihr fehlen: Telefonnummern, Preise, Kundenstimmen und Jahreszahlen. Prüfe das unbedingt, bevor du veröffentlichst. Erfundene Kundenstimmen gehören nicht auf deine Website.'),
        ('html', '''  <h2>Vorlage für deine Beschreibung</h2>
  <p>Kopiere den Text und setze deine Angaben ein:</p>
  <pre style="background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:18px 20px;white-space:pre-wrap;font-size:14px;line-height:1.6;margin:18px 0">Erstelle eine Startseite für [Firma], [was ihr macht] in [Ort].
Zielgruppe: [für wen].
Abschnitte: Begrüßung mit Bild, Angebot, Ablauf, Preise, Kontakt.
Stil: [z. B. ruhig und hell], Farben: [z. B. Salbeigrün und Creme].
Alle Texte und Knöpfe auf Deutsch, Anrede Du.
Kontakt: [Adresse, Telefon, E-Mail].
Erfinde keine Kundenstimmen und keine Zahlen.</pre>'''),
    ],
    faq=[
        ('Die KI meldet „fertig“, aber die Seite ist leer.', 'Schau in den Chat der KI. Steht dort „Site build failed“, schicke deine Beschreibung noch einmal ab und ergänze den Satz „Ohne Menü und ohne Fußzeile“.'),
        ('Kann ich einzelne Teile nachbessern lassen?', 'Ja. Schreibe deinen Wunsch in dasselbe Feld, zum Beispiel „Mach den Text im ersten Abschnitt kürzer“. Prüfe danach, ob sich die Seite wirklich geändert hat.'),
        ('Kann ich alles selbst ändern?', 'Ja. Klicke Texte doppelt an, um sie zu bearbeiten. Schriften und Farben änderst du am schnellsten für die <a href="../schriften-farben/">ganze Website auf einmal</a>.'),
    ],
    weiter=[('schriften-farben/', 'Nächster Schritt', 'Schriften und Farben anpassen'), ('bilder-austauschen/', 'Passt dazu', 'Bilder austauschen')],
))

ARTIKEL.append(dict(K,
    ordner='schriften-farben', kurz='Schriften und Farben',
    seitentitel='Schriften und Farben für die ganze Website festlegen – condooOS',
    titel='<span>Schriften und Farben</span> für die ganze Website',
    beschreibung='So legst du in condooOS Schriftart, Größe und Farbe einmal zentral fest, statt jeden Text einzeln zu ändern.',
    lead='Mit den globalen Stilen änderst du alle Überschriften, Texte und Knöpfe auf einmal. So sieht deine Website einheitlich aus und passt zu deiner Marke.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Globale Stile öffnen', OEFFNEN + 'Klicke in der linken Leiste auf die Farbpalette.'),
        ('bild', '01-stile.jpg', 'Farbpalette und Bereich Globale Stile', P((4, 360, 36, 36), (58, 61, 254, 646))),
        ('schritt', 2, 'Überschriften einstellen', 'H1 ist die große Überschrift, H2 und H3 sind die kleineren darunter. Wähle jeweils <b>Schriftart</b>, <b>Größe</b>, <b>Gewicht</b> (wie fett) und <b>Farbe</b>. Bei der Farbe kannst du den Farbcode deiner Marke eintragen.'),
        ('bild', '02-ueberschrift.jpg', 'Schriftart, Größe, Gewicht und Farbe für H1 und H2', P((83, 171, 193, 179), (83, 361, 193, 179))),
        ('schritt', 3, 'Texte und Knöpfe einstellen', f'Weiter unten folgen die normalen Texte (<b>Paragraph Defaults</b>) und die Knöpfe (<b>Button Defaults</b>). „Background“ ist die Knopffarbe, „Text Color“ die Schrift darauf. Klicke zum Schluss auf {ui("Save Global Styles")}.'),
        ('bild', '03-knoepfe.jpg', 'Knopffarben und der Knopf zum Speichern', P((70, 657, 219, 34), (70, 515, 219, 125))),
        ('schritt', 4, 'Ergebnis ansehen', 'Die Meldung „Globale Stile gespeichert“ erscheint, und alle Überschriften und Knöpfe wechseln sofort ihr Aussehen.'),
        ('bild', '04-gespeichert.jpg', 'Neue Schrift und Farbe auf der Seite', P((390, 285, 370, 170), (900, 25, 356, 52))),
        ('tipp', 'Nimm höchstens zwei Schriftarten: eine für Überschriften und eine gut lesbare für Texte.'),
    ],
    faq=[
        ('Ein Text ändert sich nicht mit.', 'Dann hat dieser Text eine eigene Einstellung. Klicke ihn an und ändere Schrift oder Farbe rechts im Bereich <b>Stil</b>.'),
        ('Gelten die Stile für alle Seiten?', 'Ja, sie gelten für alle Seiten dieser Website. Andere Websites in deinem Konto bleiben, wie sie sind.'),
        ('Welche Schriftgröße ist gut?', 'Lass die Größe der normalen Texte bei 1&nbsp;rem oder etwas mehr. Das entspricht etwa 16 Pixeln und ist auch am Handy gut lesbar.'),
    ],
    weiter=[('website-handy/', 'Nächster Schritt', 'Website auf dem Handy prüfen'), ('website-mit-ki/', 'Passt dazu', 'Website mit KI erstellen lassen')],
))

ARTIKEL.append(dict(K,
    ordner='website-handy', kurz='Website auf dem Handy prüfen',
    seitentitel='Website auf dem Handy prüfen und anpassen – condooOS',
    titel='Website auf dem <span>Handy</span> prüfen',
    beschreibung='So siehst du in condooOS, wie deine Website auf Handy und Tablet aussieht, und findest eine Schriftgröße, die überall passt.',
    lead='Viele Besucher kommen mit dem Handy. Im Baukasten siehst du mit einem Klick, wie deine Seite dort aussieht, und kannst zu große Texte gleich anpassen.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Handy-Ansicht einschalten', OEFFNEN + 'Klicke oben auf das Handy-Symbol. Daneben findest du auch Computer und Tablet.'),
        ('bild', '01-ansicht.jpg', 'Handy-Symbol in der oberen Leiste', P((524, 6, 36, 35), (448, 6, 74, 35))),
        ('schritt', 2, 'Element auswählen', 'Scrolle durch die Seite. Ist eine Überschrift zu groß oder bricht unschön um, klicke sie an. Rechts erscheinen ihre Einstellungen.'),
        ('bild', '02-element.jpg', 'Überschrift in der Handy-Ansicht ausgewählt', P((387, 310, 272, 244), (1021, 73, 238, 32))),
        ('schritt', 3, 'Schriftgröße ändern', 'Öffne rechts den Bereich <b>Fonts</b> und trage bei <b>Font size</b> eine kleinere Zahl ein, zum Beispiel 30.'),
        ('bild', '03-groesse.jpg', 'Feld für die Schriftgröße', P((1035, 470, 189, 31))),
        ('schritt', 4, 'Alle Größen vergleichen', 'Klicke oben auf das Spalten-Symbol. Jetzt siehst du Computer, Tablet und Handy nebeneinander. Passt alles, klicke auf Speichern.'),
        ('bild', '04-alle.jpg', 'Computer, Tablet und Handy nebeneinander', P((68, 266, 924, 236), (569, 6, 36, 35))),
        ('hinweis', 'Eine Änderung gilt immer für <b>alle</b> Geräte, auch wenn du sie in der Handy-Ansicht machst. Wähle deshalb eine Größe, die am Computer und am Handy gut aussieht.'),
    ],
    faq=[
        ('Kann ich die Schrift nur auf dem Handy verkleinern?', 'Mit den Reglern im Baukasten geht das zurzeit nicht, denn die Größe gilt für alle Geräte. Oft hilft schon eine kürzere Überschrift.'),
        ('Muss ich eine eigene Handy-Seite bauen?', 'Nein. Spalten rutschen auf dem Handy in der Regel von selbst untereinander.'),
        ('Worauf soll ich achten?', 'Prüfe drei Dinge: Ist die Überschrift ohne Scrollen ganz zu sehen? Lässt sich jeder Knopf gut antippen? Ist der Text ohne Zoomen lesbar?'),
    ],
    weiter=[('schriften-farben/', 'Passt dazu', 'Schriften und Farben für die ganze Website'), ('webseite-bearbeiten/', 'Danach', 'Website veröffentlichen')],
))

ARTIKEL.append(dict(K,
    ordner='popup-erstellen', kurz='Popup erstellen',
    seitentitel='Popup für die Website erstellen – condooOS',
    titel='Ein <span>Popup</span> erstellen',
    beschreibung='So baust du in condooOS ein Popup mit Formular, zum Beispiel für die Newsletter-Anmeldung, und legst fest, wann es erscheint.',
    lead='Ein Popup lenkt den Blick auf ein Angebot, zum Beispiel deinen Newsletter. Du bestimmst, wann es sich öffnet und was darin steht.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Popups öffnen', OEFFNEN + f'Klicke in der linken Leiste auf das Popup-Symbol und dann auf {ui("Popup hinzufügen")}.'),
        ('bild', '01-popups.jpg', 'Bereich Popups mit dem Knopf Popup hinzufügen', P((66, 112, 238, 35), (4, 322, 36, 36))),
        ('schritt', 2, 'Name und Auslöser wählen', 'Gib dem Popup einen Namen. Beim <b>Auslöser</b> legst du fest, wann es erscheint: sofort beim Laden, nach einem Teil der Seite oder beim Klick auf einen Knopf. Bei 50&nbsp;% erscheint es, wenn jemand die halbe Seite gelesen hat.'),
        ('bild', '02-ausloeser.jpg', 'Name, Auslöser und Scroll-Tiefe', P((461, 344, 360, 43), (461, 261, 360, 43), (461, 425, 360, 43), (645, 509, 174, 43))),
        ('schritt', 3, 'Inhalt einfügen', 'Das Popup ist noch leer. Klicke unten im weißen Feld auf das blaue Plus.'),
        ('bild', '03-plus.jpg', 'Blaues Plus im leeren Popup', P((774, 552, 36, 36))),
        ('schritt', 4, 'Baustein wählen', f'Klicke links auf den Baustein, den du brauchst. Für eine Anmeldung ist das {ui("Formular")}. Auch Text, Bild und Schaltfläche sind möglich.'),
        ('bild', '04-block.jpg', 'Baustein Formular in der Liste', P((71, 371, 106, 65))),
        ('schritt', 5, 'Formular auswählen', 'Wähle rechts das Formular, das im Popup erscheinen soll. Du brauchst also vorher ein fertiges <a href="../formular-erstellen/">Formular</a>.'),
        ('bild', '05-formular.jpg', 'Liste deiner Formulare', P((820, 497, 440, 48))),
        ('schritt', 6, 'Einstellen und speichern', 'So sieht dein Popup aus. Links in der Liste änderst du mit dem Zahnrad die Einstellungen, mit dem Auge blendest du es im Baukasten aus. Klicke zum Schluss oben auf das Speichern-Symbol.'),
        ('bild', '06-fertig.jpg', 'Fertiges Popup mit Formular', P((418, 158, 479, 422), (220, 160, 54, 25), SPEICHERN)),
        ('tipp', 'Halte das Formular im Popup kurz. Für einen Newsletter reicht meist die E-Mail-Adresse.'),
    ],
    faq=[
        ('Wann soll das Popup erscheinen?', 'Nach etwa der halben Seite stört es weniger als sofort beim Laden. Wer so weit liest, hat schon Interesse.'),
        ('Kann ich ein Popup per Knopf öffnen?', 'Ja. Wähle als Auslöser <b>Beim Klick auf Schaltfläche</b>.'),
        ('Wie ändere ich den Auslöser später?', 'Klicke in der Liste der Popups auf das Zahnrad. Dort stellst du auch Animation und Verzögerung ein.'),
    ],
    weiter=[('formular-erstellen/', 'Vorher', 'Ein Formular erstellen'), ('double-opt-in-einrichten/', 'Für Newsletter', 'Double-Opt-in einrichten')],
))

ARTIKEL.append(dict(K,
    ordner='cookie-hinweis', kurz='Cookie-Hinweis einrichten',
    seitentitel='Cookie-Banner für die Website einrichten – condooOS',
    titel='<span>Cookie-Hinweis</span> einrichten',
    beschreibung='So schaltest du in condooOS das Cookie-Banner für deine Website ein, übersetzt die Texte und passt Position und Farben an.',
    lead='condooOS bringt ein Cookie-Banner schon mit. Du schaltest es ein, schreibst deine Texte hinein und wählst passende Farben.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Cookie-Banner öffnen', OEFFNEN + 'Klicke unten in der linken Leiste auf das Keks-Symbol.'),
        ('bild', '01-symbol.jpg', 'Keks-Symbol in der linken Leiste', P((4, 600, 36, 36))),
        ('schritt', 2, 'Texte eintragen', f'Öffne den Reiter {ui("Inhalt")}. Die Texte sind anfangs auf Englisch. Trage Titel, Beschreibung und die drei Knöpfe auf Deutsch ein und füge die Adresse deiner Datenschutzerklärung hinzu.'),
        ('bild', '02-inhalt.jpg', 'Titel, Beschreibung, Knöpfe und Datenschutz-Adresse', P((317, 218, 646, 342))),
        ('schritt', 3, 'Position und Namen festlegen', f'Unter {ui("Allgemein")} wählst du, wo das Banner erscheint. Darunter benennst du die beiden Gruppen, zum Beispiel „Statistik“ und „Marketing“. Notwendige Cookies sind immer aktiv.'),
        ('bild', '03-allgemein.jpg', 'Position, Layout und Einwilligungsstufen', P((317, 264, 646, 76), (317, 440, 646, 74))),
        ('schritt', 4, 'Länder wählen', f'Unter {ui("Geo")} bestimmst du, in welchen Ländern das Banner erscheint. Schalte {ui("Geo-Targeting")} aus, wenn alle Besucher es sehen sollen.'),
        ('bild', '04-laender.jpg', 'Geo-Targeting und Länderliste', P((912, 211, 32, 18), (325, 367, 608, 227))),
        ('schritt', 5, 'Farben anpassen und speichern', f'Unter {ui("Darstellung")} wählst du die Farben und siehst gleich eine Vorschau. Schalte unten {ui("Aktiviert")} ein und klicke auf {ui("Änderungen speichern")}.'),
        ('bild', '05-farben.jpg', 'Farben, Vorschau und Speichern', P((317, 260, 570, 74), (325, 350, 630, 162), (790, 560, 165, 40), (384, 568, 110, 24))),
        ('hinweis', 'Diese Anleitung zeigt nur die Bedienung und ist keine Rechtsberatung. Lass Texte und Einstellungen im Zweifel von deinem Datenschutzbeauftragten oder einer Kanzlei prüfen.'),
    ],
    faq=[
        ('Ich sehe das Banner im Baukasten nicht.', 'Das ist normal. Es ist für Besucher deiner veröffentlichten Website gedacht. Im Fenster zeigt dir der Schalter <b>Vorschau anzeigen</b>, wie es aussieht.'),
        ('Welche Texte passen auf die Knöpfe?', 'Zum Beispiel „Alle akzeptieren“, „Alle ablehnen“ und „Anpassen“.'),
        ('Gilt das Banner für alle meine Websites?', 'Du stellst es im Baukasten der jeweiligen Website ein. Prüfe es deshalb bei jeder Website einzeln.'),
    ],
    weiter=[('besucher-tracking/', 'Passt dazu', 'Besucher und Klicks auswerten'), ('webseite-bearbeiten/', 'Danach', 'Website veröffentlichen')],
))

ARTIKEL.append(dict(K,
    ordner='formular-einbauen', kurz='Formular oder Kalender einbauen',
    seitentitel='Formular oder Kalender in die Website einbauen – condooOS',
    titel='<span>Formular oder Kalender</span> einbauen',
    beschreibung='So setzt du in condooOS ein Kontaktformular oder einen Buchungskalender direkt in deine Website, ganz ohne Code.',
    lead='Anfragen und Terminbuchungen direkt auf deiner Seite: Formular und Kalender sind fertige Bausteine, die du mit wenigen Klicks einsetzt.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Stelle auswählen', OEFFNEN + 'Fahre mit der Maus über den Text, unter dem das Formular stehen soll. Klicke auf das blaue Plus.'),
        ('bild', '01-plus.jpg', 'Blaues Plus unter dem Text', P((921, 231, 36, 36), (717, 194, 444, 55))),
        ('schritt', 2, 'Baustein Formular wählen', f'Links öffnen sich die Bausteine. Scrolle ein Stück nach unten und klicke auf {ui("Formular")}.'),
        ('bild', '02-block.jpg', 'Baustein Formular in der Liste', P((71, 371, 106, 65))),
        ('schritt', 3, 'Dein Formular aussuchen', 'Rechts erscheint die Liste deiner Formulare. Klicke auf das passende.'),
        ('bild', '03-auswahl.jpg', 'Liste der Formulare', P((820, 497, 440, 48))),
        ('schritt', 4, 'Formular ansehen', 'Das Formular steht jetzt auf der Seite. Anfragen landen automatisch bei den Einsendungen dieses Formulars.'),
        ('bild', '04-fertig.jpg', 'Eingebautes Formular auf der Seite', P((584, 297, 309, 336))),
        ('schritt', 5, 'Kalender einbauen', f'Mit einem Kalender geht es genauso: Klicke auf das blaue Plus, wähle {ui("Kalender")} und klicke rechts auf deinen Buchungskalender.'),
        ('bild', '05-kalender.jpg', 'Liste der Kalender', P((820, 233, 440, 48))),
        ('schritt', 6, 'Speichern', 'Deine Besucher können jetzt eine Anfrage senden oder gleich einen Termin buchen. Klicke oben auf das Speichern-Symbol.'),
        ('bild', '06-beides.jpg', 'Kalender und Formular nebeneinander', P((122, 305, 374, 328), (584, 297, 309, 336), SPEICHERN)),
    ],
    faq=[
        ('Mein Formular fehlt in der Liste.', 'Lege es zuerst unter <a href="../formular-erstellen/">Formulare</a> an. Danach erscheint es in der Auswahl.'),
        ('Wie tausche ich ein Formular aus?', 'Klicke das alte Formular an und dann auf den kleinen Papierkorb darüber. Setze danach das neue Formular an dieselbe Stelle.'),
        ('Muss ich das Formular neu einbauen, wenn ich es ändere?', 'Nein. Die Website zeigt das Formular aus deinem Konto. Ändere es einfach unter „Formulare“.'),
    ],
    weiter=[('formular-erstellen/', 'Vorher', 'Ein Formular erstellen'), ('buchungskalender-erstellen/', 'Passt dazu', 'Einen Buchungskalender erstellen')],
))

ARTIKEL.append(dict(K,
    ordner='bilder-austauschen', kurz='Bilder austauschen',
    seitentitel='Bilder auf der Website hochladen und austauschen – condooOS',
    titel='Bilder <span>hochladen und austauschen</span>',
    beschreibung='So ersetzt du in condooOS ein Bild auf deiner Website durch ein eigenes Foto und schreibst einen guten Bildtext für Google.',
    lead='Eigene Fotos machen deine Website persönlich. Du lädst sie einmal in die Mediathek und kannst sie danach überall verwenden.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Bild anklicken', OEFFNEN + f'Klicke auf das Bild, das du ersetzen willst. Wechsle rechts zu {ui("Eigenschaften")} und klicke auf {ui("Medien durchsuchen")}.'),
        ('bild', '01-bild.jpg', 'Ausgewähltes Bild und Knopf Medien durchsuchen', P((1031, 213, 218, 36), (567, 417, 358, 216), (1142, 73, 113, 32))),
        ('schritt', 2, 'Foto hochladen', f'Die Mediathek öffnet sich. Klicke auf {ui("Hochladen")} und wähle dein Foto auf dem Computer aus.'),
        ('bild', '02-mediathek.jpg', 'Knopf Hochladen in der Mediathek', P((942, 265, 119, 40))),
        ('schritt', 3, 'Foto auswählen', 'Dein Foto erscheint unten in der Liste, unterhalb der Ordner. Klicke auf den Namen, und das Bild wird sofort getauscht.'),
        ('bild', '03-auswahl.jpg', 'Hochgeladenes Foto in der Liste', P((154, 424, 957, 52))),
        ('schritt', 4, 'Bildtext schreiben', 'Trage rechts bei <b>Alt Text</b> in wenigen Worten ein, was zu sehen ist. Das hilft Google und Menschen, die sich die Seite vorlesen lassen. Speichere danach oben.'),
        ('bild', '04-alttext.jpg', 'Feld Alt Text und das neue Bild', P((1021, 166, 238, 36), (567, 451, 358, 182))),
        ('tipp', 'Verkleinere große Fotos vor dem Hochladen auf etwa 2000 Pixel Breite. Dann lädt deine Seite schneller.'),
    ],
    faq=[
        ('Welche Fotos darf ich verwenden?', 'Eigene Fotos oder Bilder, für die du eine Lizenz hast. Bilder aus der Google-Suche sind tabu.'),
        ('Ich habe kein passendes Foto.', 'In der Mediathek gibt es den Knopf <b>Create with AI</b>. Damit lässt du dir ein Bild von der KI erstellen.'),
        ('Wo finde ich alle meine Bilder?', f'Klicke im Hauptmenü auf {ui("Medien")}. Dort kannst du auch Ordner anlegen.'),
    ],
    weiter=[('website-handy/', 'Nächster Schritt', 'Website auf dem Handy prüfen'), ('seite-google/', 'Passt dazu', 'Seite für Google einrichten')],
))

ARTIKEL.append(dict(K,
    ordner='menue-unterseiten', kurz='Menü und Unterseiten',
    seitentitel='Unterseite anlegen und im Menü verlinken – condooOS',
    titel='<span>Menü</span> mit Unterseiten verlinken',
    beschreibung='So legst du in condooOS eine neue Unterseite an und nimmst sie als Punkt in das Menü deiner Website auf.',
    lead='Deine Website wächst: Kurse, Preise, Über uns. Hier siehst du, wie du eine neue Seite anlegst und im Menü verlinkst.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Unterseite anlegen', OEFFNEN + f'Klicke in der linken Leiste auf das Seiten-Symbol und dann auf {ui("Seite hinzufügen")}. Gib der Seite einen Namen, zum Beispiel „Kurse“, und klicke auf {ui("Seite erstellen")}.'),
        ('bild', '01-seite.jpg', 'Name der neuen Seite', P((473, 339, 334, 48), (473, 427, 334, 48))),
        ('schritt', 2, 'Menüpunkt auswählen', 'Wechsle zurück zur Startseite. Klicke einen vorhandenen Menüpunkt an, bis nur dieser Punkt umrandet ist. Meist brauchst du dafür zwei Klicks. Klicke dann auf das Kopieren-Symbol darunter.'),
        ('bild', '02-menue.jpg', 'Ausgewählter Menüpunkt mit Kopieren-Symbol', P((884, 161, 22, 24), (884, 121, 50, 38))),
        ('schritt', 3, 'Kopie ansehen', 'Der Menüpunkt steht jetzt zweimal da.'),
        ('bild', '03-verdoppelt.jpg', 'Verdoppelter Menüpunkt', P((810, 121, 124, 38))),
        ('schritt', 4, 'Text ändern', 'Klicke doppelt auf den rechten Punkt und schreibe den neuen Namen hinein, zum Beispiel „Kurse“.'),
        ('bild', '04-text.jpg', 'Neuer Text im Menüpunkt', P((884, 121, 50, 38))),
        ('schritt', 5, 'Ziel eintragen', f'Wähle den neuen Punkt aus und öffne rechts {ui("Eigenschaften")}. Trage bei <b>Href</b> die Adresse der Seite ein: einen Schrägstrich und den Seitennamen klein geschrieben, also <code>/kurse</code>.'),
        ('bild', '05-ziel.jpg', 'Feld Href mit der Adresse der Unterseite', P((1021, 166, 238, 36), (1142, 73, 113, 32))),
        ('schritt', 6, 'Speichern', 'Klicke oben auf das Speichern-Symbol. Dein Menü hat jetzt einen neuen Punkt.'),
        ('bild', '06-fertig.jpg', 'Menü mit dem neuen Punkt Kurse', P((1070, 121, 140, 38), SPEICHERN)),
        ('hinweis', 'Eine neue Seite ist zuerst leer und hat noch kein Menü. Am schnellsten geht es, wenn du deine Startseite als <a href="../seitenvorlage/">Seitenvorlage</a> speicherst und auf die neue Seite anwendest. Dann sind Menü und Fußzeile gleich dabei. Soll sich das Menü später auf allen Seiten gleichzeitig ändern, nimm den <a href="../globaler-header/">globalen Header</a>.'),
    ],
    faq=[
        ('Wie finde ich die Adresse einer Seite heraus?', 'Öffne die Seite und klicke ganz unten in der linken Leiste auf die <b>Seiteneinstellungen</b>. Die Adresse steht im Feld <b>Pfad</b>.'),
        ('Kann ich auch auf eine andere Website verlinken?', 'Ja. Trage bei Href die ganze Adresse mit https:// ein und wähle bei <b>Target</b> „New window“, damit deine Seite offen bleibt.'),
        ('Wie ändere ich die Reihenfolge?', 'Wähle den Menüpunkt aus und ziehe ihn am Kreuz mit den vier Pfeilen an die neue Stelle.'),
    ],
    weiter=[('seitenvorlage/', 'Nächster Schritt', 'Seite als Vorlage speichern'), ('seite-google/', 'Passt dazu', 'Seite für Google einrichten')],
))

ARTIKEL.append(dict(K,
    ordner='seite-google', kurz='Seite für Google einrichten',
    seitentitel='Titel und Beschreibung für Google festlegen – condooOS',
    titel='Eine Seite für <span>Google</span> einrichten',
    beschreibung='So legst du in condooOS für jede Seite fest, mit welchem Titel und welcher Beschreibung sie bei Google erscheint.',
    lead='Titel und Beschreibung sind das Erste, was Menschen bei Google von dir sehen. Du legst sie für jede Seite einzeln fest und siehst gleich eine Vorschau.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Seiteneinstellungen öffnen', OEFFNEN + 'Klicke ganz unten in der linken Leiste auf die Seiteneinstellungen. Oben stehen der Name und der <b>Pfad</b>, also das Ende der Internetadresse.'),
        ('bild', '01-einstellungen.jpg', 'Seitenname, Pfad und Vorschau', P((744, 195, 501, 137), (4, 676, 36, 36))),
        ('schritt', 2, 'Titel und Beschreibung schreiben', 'Trage beim <b>SEO-Titel</b> dein wichtigstes Suchwort, den Ort und deinen Namen ein. In die <b>SEO-Beschreibung</b> kommen ein bis zwei Sätze, die zum Klicken einladen. Der Zähler zeigt dir die passende Länge.'),
        ('bild', '02-titel.jpg', 'SEO-Titel, Beschreibung und Vorschau des Suchergebnisses', P((744, 352, 501, 48), (744, 462, 501, 86), (744, 178, 501, 136))),
        ('schritt', 3, 'Weitere Einstellungen und speichern', f'Weiter unten kannst du eine Seite bei Google ausblenden, zum Beispiel eine Danke-Seite. Unter <b>Bild teilen</b> wählst du das Bild für WhatsApp, Facebook und Co. Klicke dann auf {ui("Seiteneinstellungen speichern")}.'),
        ('bild', '03-extras.jpg', 'Suchmaschinen, Bild zum Teilen und Speichern', P((744, 180, 501, 47), (744, 414, 501, 48), (752, 640, 496, 48))),
        ('html', '''  <h2>So klingt ein guter Eintrag</h2>
  <ul>
    <li><b>Titel (bis 60 Zeichen):</b> Yoga in Nürnberg | Yogastudio Sonnenhof</li>
    <li><b>Beschreibung (bis 155 Zeichen):</b> Yogakurse in kleinen Gruppen mitten in Nürnberg. Hatha, Vinyasa und Rücken-Yoga für alle Level. Jetzt kostenlose Probestunde buchen.</li>
  </ul>'''),
    ],
    faq=[
        ('Wann erscheint die Änderung bei Google?', 'Erst muss die Seite veröffentlicht sein. Danach dauert es oft ein paar Tage, bis Google sie neu liest.'),
        ('Google zeigt einen anderen Text.', 'Das kommt vor. Google wählt manchmal selbst einen Ausschnitt, wenn er besser zur Suche passt.'),
        ('Was passiert, wenn ich die Felder leer lasse?', 'Dann nimmt condooOS den Seitennamen und den Namen der Website. Die Beschreibung entsteht aus dem Text der Seite.'),
    ],
    weiter=[('webseite-bearbeiten/', 'Nächster Schritt', 'Website veröffentlichen'), ('domain-verbinden/', 'Passt dazu', 'Eigene Domain verbinden')],
))

ARTIKEL.append(dict(K,
    ordner='seitenvorlage', kurz='Seite als Vorlage speichern',
    seitentitel='Seite als Vorlage speichern und wiederverwenden – condooOS',
    titel='Eine Seite als <span>Vorlage</span> speichern',
    beschreibung='So speicherst du in condooOS eine fertige Seite als Vorlage und verwendest sie mit einem Klick für neue Seiten.',
    lead='Einmal bauen, immer wieder nutzen: Mit einer Seitenvorlage startest du neue Seiten nicht bei null, sondern mit deinem fertigen Aufbau.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Vorlage speichern', OEFFNEN + f'Klicke oben auf das Vorlagen-Symbol mit dem kleinen Pfeil und dann auf {ui("Als Seitenvorlage speichern")}.'),
        ('bild', '01-menue.jpg', 'Menü zum Speichern als Vorlage', P((806, 53, 209, 34), (978, 6, 36, 35))),
        ('schritt', 2, 'Namen vergeben', f'Gib der Vorlage einen Namen, an dem du sie wiedererkennst. Klicke auf {ui("Vorlage speichern")} und warte einen Moment, bis sich das Fenster schließt.'),
        ('bild', '02-name.jpg', 'Name der Vorlage und Speichern', P((884, 175, 372, 48), (1075, 640, 173, 48))),
        ('schritt', 3, 'Vorlage auswählen', f'Lege eine <a href="../menue-unterseiten/">neue Seite</a> an und öffne links die Seitenvorlagen. Unter {ui("Meine Vorlagen")} findest du deine Vorlage. Klicke auf das <b>Plus</b> daneben.'),
        ('bild', '03-liste.jpg', 'Vorlage in der Liste mit Plus', P((238, 360, 26, 26), (66, 202, 238, 192), (4, 246, 36, 36))),
        ('schritt', 4, 'Seite anpassen', 'Die neue Seite hat jetzt denselben Aufbau, mit Menü und Bildern. Ändere Texte und Bilder und speichere sie oben.'),
        ('bild', '04-angewendet.jpg', 'Neue Seite mit dem Inhalt der Vorlage', P((358, 105, 877, 528), SPEICHERN)),
        ('hinweis', 'Wende eine Vorlage am besten nur auf eine neue, leere Seite an. So geht kein fertiger Inhalt verloren.'),
    ],
    faq=[
        ('Was ist der Unterschied zur Website-Vorlage?', 'Eine Seitenvorlage enthält eine einzelne Seite. Mit <b>Als Website-Vorlage speichern</b> sicherst du die komplette Website.'),
        ('Meine neue Vorlage fehlt in der Liste.', 'Schließe den Bereich Seitenvorlagen und öffne ihn neu. Dann wird die Liste aktualisiert.'),
        ('Muss ich nach dem Anwenden etwas ändern?', 'Ja, vor allem die Überschrift und die Angaben für <a href="../seite-google/">Google</a>. Jede Seite braucht ihren eigenen Titel.'),
    ],
    weiter=[('menue-unterseiten/', 'Passt dazu', 'Menü mit Unterseiten verlinken'), ('seite-google/', 'Danach', 'Seite für Google einrichten')],
))

ARTIKEL.append(dict(K,
    ordner='globaler-header', kurz='Globaler Header mit Navigation',
    seitentitel='Globalen Header mit Navigation erstellen – condooOS',
    titel='Globaler <span>Header</span> mit Navigation',
    beschreibung='So baust du in condooOS einen Header mit Menü, speicherst ihn als globale Sektion und nutzt ihn auf allen Seiten. Eine Änderung gilt überall.',
    lead='Ein Header für die ganze Website: Du baust ihn einmal und setzt ihn auf jede Seite. Änderst du später einen Menüpunkt, ändert er sich überall.',
    pills=['⏱ ca. 10 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('html', '''  <h2>Bevor du startest</h2>
  <p>Lege zuerst die Seiten an, die ins Menü sollen, zum Beispiel „Leistungen“ und „Kontakt“. Sie dürfen noch leer sein. Wie das geht, steht unter <a href="../menue-unterseiten/">Menü mit Unterseiten verlinken</a>.</p>'''),
        ('schritt', 1, 'Menüleiste einfügen', OEFFNEN + f'Klicke links auf das Symbol für die Bereiche. Wähle bei <b>Typ</b> „Navigation“. Such dir eine Leiste aus und klicke auf {ui("Bereich hinzufügen")}.'),
        ('bild', '01-bereich.jpg', 'Bereiche mit dem Filter Navigation und einer Menüleiste', P((77, 489, 205, 32), (68, 217, 70, 30), (4, 170, 36, 36))),
        ('schritt', 2, 'Texte ändern', 'Klicke doppelt auf den Firmennamen, die Menüpunkte und den Knopf und schreibe deine eigenen Texte hinein. Kurze Namen passen auch auf dem Handy gut in die Leiste.'),
        ('bild', '02-text.jpg', 'Menüpunkt beim Bearbeiten', P((622, 130, 60, 28))),
        ('schritt', 3, 'Menüpunkte verlinken', f'Klicke einen Menüpunkt an, bis nur dieser umrandet ist. Öffne rechts {ui("Eigenschaften")}. Wähle bei <b>Link</b> „Link zur Seite“ und darunter die passende Seite. Wiederhole das für jeden Punkt und für den Knopf.'),
        ('bild', '03-link.jpg', 'Link zur Seite Leistungen', P((1126, 123, 123, 82), (352, 129, 81, 28), (1142, 73, 113, 32))),
        ('schritt', 4, 'Handy-Menü öffnen', f'Auf dem Handy gibt es ein eigenes Menü mit eigenen Punkten. Wechsle oben zur Handy-Ansicht, klicke auf das Auge und auf {ui("In diesem Tab anzeigen")}. Klicke dann auf die drei Striche und auf {ui("Vorschau beenden")}. Das Menü bleibt offen.'),
        ('bild', '04-vorschau.jpg', 'Geöffnetes Handy-Menü in der Vorschau', P((736, 32, 40, 40), (1108, 668, 156, 36))),
        ('schritt', 5, 'Handy-Menü anpassen', 'Ändere jetzt auch hier alle Texte und Links, genau wie eben.'),
        ('bild', '05-handy.jpg', 'Offenes Handy-Menü im Baukasten', P((579, 173, 219, 233), (524, 6, 36, 35))),
        ('schritt', 6, 'Als globale Sektion speichern', f'Wechsle zurück zur Computer-Ansicht. Klicke mit der <b>rechten</b> Maustaste genau auf die untere Linie der Leiste. Am Rand muss <b>Header</b> stehen. Wähle dann {ui("Globale Sektion speichern")}.'),
        ('bild', '06-speichern.jpg', 'Kontextmenü mit Globale Sektion speichern', P((276, 217, 180, 28), (90, 184, 51, 24))),
        ('schritt', 7, 'Namen vergeben', f'Gib einen Namen ein, zum Beispiel „Header mit Menü“, und klicke auf {ui("Globale Sektion speichern")}. Speichere danach auch die Seite.'),
        ('bild', '07-name.jpg', 'Name der globalen Sektion', P((864, 195, 392, 48), (1064, 640, 184, 48))),
        ('schritt', 8, 'Auf den anderen Seiten einfügen', 'Öffne die nächste leere Seite und klicke links auf die Bausteine. Ganz unten, bei <b>Global Sections</b>, steht dein Header. Ein Klick, und er ist auf der Seite. Speichern, dann die nächste Seite.'),
        ('bild', '08-einfuegen.jpg', 'Header unter Global Sections und auf der Seite', P((67, 655, 225, 52), (358, 105, 877, 80), (4, 56, 36, 36))),
        ('schritt', 9, 'Einmal ändern', 'Ändere den Header später auf irgendeiner Seite, zum Beispiel „Referenzen“ in „Projekte“, und speichere.'),
        ('bild', '09-aendern.jpg', 'Geänderter Menüpunkt Projekte', P((452, 129, 70, 30), SPEICHERN)),
        ('schritt', 10, 'Überall aktuell', 'Öffne eine andere Seite: Dort steht der neue Menüpunkt schon.'),
        ('bild', '10-ueberall.jpg', 'Neuer Menüpunkt auf der Seite Leistungen', P((720, 129, 70, 30), (66, 196, 238, 42))),
        ('hinweis', 'Das Menü für den Computer und das Menü für das Handy sind getrennt. Änderst du einen Menüpunkt, ändere ihn in beiden.'),
        ('tipp', 'Mit der Fußzeile geht es genauso: <a href="../globale-fusszeile/">Globale Fußzeile erstellen</a>. Dann stehen Impressum und Datenschutz überall gleich.'),
    ],
    faq=[
        ('Beim Speichern steht „Div“ statt „Header“ im Namensfeld.', 'Dann hast du nur den inneren Teil erwischt. Klicke auf <b>Abbrechen</b> und mit der rechten Maustaste genau auf die untere Linie der Leiste.'),
        ('Nach dem Wechsel auf eine andere Seite sieht alles ungestaltet aus.', 'Ändere und speichere dann nichts. Lade das Browserfenster neu, danach ist die Gestaltung wieder da.'),
        ('Kommt der Header automatisch auf neue Seiten?', 'Nein. Du fügst ihn auf jeder neuen Seite einmal ein. Ab dann bleibt er von selbst aktuell.'),
        ('Muss ich nach einer Änderung neu veröffentlichen?', 'Ja. Ist deine Website schon online, veröffentliche sie nach der Änderung noch einmal, damit Besucher den neuen Stand sehen.'),
    ],
    weiter=[('menue-unterseiten/', 'Passt dazu', 'Menü mit Unterseiten verlinken'), ('website-handy/', 'Danach', 'Website für das Handy anpassen')],
))

ARTIKEL.append(dict(K,
    ordner='globale-fusszeile', kurz='Globale Fußzeile',
    seitentitel='Globale Fußzeile mit Impressum und Datenschutz – condooOS',
    titel='Globale <span>Fußzeile</span> erstellen',
    beschreibung='So baust du in condooOS eine Fußzeile mit Impressum, Datenschutz und Kontakt, speicherst sie als globale Sektion und hast sie auf allen Seiten.',
    lead='Impressum, Datenschutz, Telefonnummer: Das gehört unten auf jede Seite. Du baust die Fußzeile einmal, danach ist sie überall gleich.',
    pills=['⏱ ca. 8 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Seiten für Impressum und Datenschutz anlegen', OEFFNEN + f'Klicke links auf das Symbol für die Seiten und dann auf {ui("Seite hinzufügen")}. Lege „Impressum“ und „Datenschutz“ an. Die Texte dafür fügst du später ein.'),
        ('bild', '01-seiten.jpg', 'Seitenliste mit Impressum und Datenschutz', P((66, 372, 238, 86), (66, 464, 238, 35), (4, 94, 36, 36))),
        ('schritt', 2, 'Fußzeile einfügen', f'Öffne deine Startseite. Klicke links auf das Symbol für die Bereiche und wähle bei <b>Typ</b> „Footers“. Such dir eine Fußzeile aus und klicke auf {ui("Bereich hinzufügen")}.'),
        ('bild', '02-footer.jpg', 'Bereiche mit dem Filter Footers', P((77, 489, 205, 32), (68, 217, 70, 30), (4, 170, 36, 36))),
        ('schritt', 3, 'Texte ändern', 'Klicke doppelt auf jeden Text und schreibe deine eigenen Angaben hinein: Firmenname, Leistungen, Impressum, Datenschutz und deine Kontaktdaten.'),
        ('bild', '03-text.jpg', 'Text in der Fußzeile beim Bearbeiten', P((544, 250, 403, 27))),
        ('schritt', 4, 'Impressum und Datenschutz verlinken', f'Klicke auf „Impressum“ und öffne rechts {ui("Eigenschaften")}. Wähle bei <b>Link</b> „Link zur Seite“ und darunter die Seite Impressum. Mach das auch mit „Datenschutz“ und allen anderen Links.'),
        ('bild', '04-link.jpg', 'Link zur Seite Impressum', P((1126, 123, 123, 82), (110, 396, 402, 27), (1142, 73, 113, 32))),
        ('schritt', 5, 'E-Mail und Telefon anpassen', 'Hinter E-Mail und Telefon stecken noch die Beispieldaten der Vorlage, auch wenn du den Text schon geändert hast. Klicke die E-Mail an und trage rechts <b>mailto:</b> und deine Adresse ein, bei der Telefonnummer <b>tel:</b> und deine Nummer. Alles ohne Leerzeichen.'),
        ('bild', '05-mail.jpg', 'Link der E-Mail-Adresse', P((1126, 167, 123, 38), (544, 424, 403, 27))),
        ('schritt', 6, 'Als globale Sektion speichern', f'Klicke mit der <b>rechten</b> Maustaste auf den freien Rand der Fußzeile. Ganz unten in der Leiste muss <b>Footer</b> blau markiert sein. Wähle dann {ui("Globale Sektion speichern")}.'),
        ('bild', '06-speichern.jpg', 'Kontextmenü mit Globale Sektion speichern', P((334, 485, 183, 28), (102, 695, 47, 21))),
        ('schritt', 7, 'Namen vergeben', f'Gib einen Namen ein, zum Beispiel „Fußzeile“, und klicke auf {ui("Globale Sektion speichern")}. Speichere danach auch die Seite.'),
        ('bild', '07-name.jpg', 'Name der globalen Sektion', P((864, 195, 392, 48), (1064, 640, 184, 48))),
        ('schritt', 8, 'Schon auf den anderen Seiten', 'Hast du bereits einen <a href="../globaler-header/">globalen Header</a>? Dann öffne eine Seite, auf der er steht: condooOS hat deine Fußzeile dort schon von selbst eingefügt.'),
        ('bild', '08-seiten.jpg', 'Fußzeile auf der Seite Leistungen', P((358, 174, 877, 420), (66, 196, 238, 42))),
        ('html', '''  <h2>Fußzeile auf einer leeren Seite</h2>
  <p>Auf einer ganz leeren Seite fügst du die Fußzeile selbst ein: Klicke links auf die Bausteine. Ganz unten, bei <b>Global Sections</b>, steht deine Fußzeile. Ein Klick, dann speichern. Hast du auch einen globalen Header, kommt er beim Speichern gleich mit.</p>'''),
        ('schritt', 9, 'Einmal ändern', 'Ändere später etwas auf irgendeiner Seite, zum Beispiel deine Öffnungszeiten, und speichere.'),
        ('bild', '09-aendern.jpg', 'Geänderte Öffnungszeiten', P((544, 451, 403, 28), SPEICHERN)),
        ('schritt', 10, 'Überall aktuell', 'Öffne eine andere Seite: Dort stehen die neuen Öffnungszeiten schon.'),
        ('bild', '10-ueberall.jpg', 'Neue Öffnungszeiten auf der Seite Impressum', P((808, 451, 120, 28), (66, 372, 238, 42))),
        ('hinweis', 'condooOS liefert dir die Seiten, aber nicht die Rechtstexte. Dein Impressum und deine Datenschutzerklärung bekommst du zum Beispiel von einem Anwalt oder einem Generator im Internet.'),
    ],
    faq=[
        ('Mein neuer Bereich steht unter der Fußzeile.', 'Das ist nur vorübergehend. Speichere und öffne kurz eine andere Seite. Wenn du zurückkommst, steht die Fußzeile wieder ganz unten.'),
        ('Ich kann die drei Wörter unten rechts nicht einzeln verlinken.', 'In manchen Vorlagen ist diese Zeile ein einziger Text. Nimm für Impressum und Datenschutz lieber die Links in den Spalten und schreibe unten rechts etwas anderes hin.'),
        ('Wie sieht die Fußzeile auf dem Handy aus?', 'Die Spalten rutschen dort von selbst untereinander. Du musst nichts doppelt pflegen.'),
        ('Muss ich nach einer Änderung neu veröffentlichen?', 'Ja. Ist deine Website schon online, veröffentliche sie nach der Änderung noch einmal, damit Besucher den neuen Stand sehen.'),
    ],
    weiter=[('globaler-header/', 'Passt dazu', 'Globaler Header mit Navigation'), ('cookie-hinweis/', 'Danach', 'Cookie-Hinweis einrichten')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
