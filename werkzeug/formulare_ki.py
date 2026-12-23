"""Formular mit KI, Kundenumfrage, Mediathek.
Neu bauen: python3 werkzeug/formulare_ki.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(kat_id='formulare', kat_name='Formulare',
    ordner='formular-mit-ki', kurz='Formular mit KI erstellen',
    seitentitel='Formular mit KI erstellen und übersetzen – condooOS',
    titel='Formular mit <span>KI</span> erstellen',
    beschreibung='Vorlage auswählen, von der KI übersetzen lassen und per Satz ergänzen: So hast du in wenigen Minuten ein fertiges deutsches Formular.',
    lead='Es gibt 36 fertige Formular-Vorlagen, aber sie sind auf Englisch. Von Hand müsstest du jedes Feld einzeln übersetzen. Die KI erledigt das mit einem einzigen Satz. Danach musst du nur noch prüfen und anpassen.',
    pills=pills(6, 'Formulare'),
    inhalt=[
        ('html', '  <p><b>Normaler Weg oder KI?</b> Wie du ein Formular Feld für Feld selbst baust, steht hier: <a href="../formular-erstellen/">Ein Formular erstellen</a>. Beides lässt sich mischen: Die KI baut vor, du änderst danach alles von Hand, was dir nicht gefällt.</p>'),
        ('schritt', 1, 'Vorlage aussuchen', f'Klicke auf {ui("Formulare")} und lege ein neues Formular an. Du siehst die Vorlagen. Tippe oben ein Suchwort auf Englisch ein. Für unser Beispiel, die Angebotsanfrage eines Gartenbau-Betriebs, suchen wir „Quote“ und nehmen „Quote request“.'),
        ('bild', '01-vorlagen.jpg', 'Übersicht der Formular-Vorlagen mit Suchfeld', P((24, 92, 1220, 42), (24, 143, 1000, 28))),
        ('html', '  <p><b>Kleine Übersetzungshilfe:</b></p>\n  <ul>\n    <li><b>Contact &amp; intake:</b> Kontakt und Anfragen</li>\n    <li><b>Lead capture:</b> Adressen von Interessenten sammeln</li>\n    <li><b>Booking &amp; events:</b> Termine und Veranstaltungen</li>\n    <li><b>Commerce:</b> Verkauf</li>\n    <li><b>Feedback:</b> Umfragen und Rückmeldungen</li>\n    <li><b>Hiring:</b> Bewerbungen</li>\n  </ul>'),
        ('schritt', 2, 'Der KI den Auftrag geben', 'Klicke oben auf das <b>Funken-Symbol</b>. Rechts öffnet sich der KI-Formular-Builder. Schreib unten in das Feld, was du möchtest, und klicke auf den Pfeil.'),
        ('bild', '02-auftrag.jpg', 'KI-Formular-Builder mit dem Auftrag zum Übersetzen', P((950, 565, 322, 128), (884, 6, 34, 34))),
        kasten('Übersetze das ganze Formular ins Deutsche, in der Du-Form: Überschrift, alle Felder, Beispieltexte, Auswahlmöglichkeiten und den Knopf. Es ist eine Angebotsanfrage für einen Gartenbau-Betrieb. Nichts löschen, alle Felder behalten.'),
        ('tipp', 'Sag der KI immer dazu, <b>wofür</b> das Formular ist. Dann schreibt sie passende Beispiele in die Felder statt allgemeiner Sätze.'),
        ('schritt', 3, 'Ergebnis ansehen', f'Nach kurzer Zeit steht das Formular auf Deutsch da. Rechts siehst du mit grünen Häkchen, was geändert wurde. Gefällt es dir nicht? Mit {ui("Undo this turn")} machst du den letzten Auftrag rückgängig.'),
        ('bild', '03-ergebnis.jpg', 'Das übersetzte Formular Angebotsanfrage mit der Liste der Änderungen', P((934, 262, 230, 240), (280, 170, 640, 545))),
        ('schritt', 4, 'Etwas ergänzen lassen', 'Jetzt fehlt noch die Einwilligung zum Datenschutz. Setze zuerst den Haken bei <b>Änderungen vor dem Übernehmen prüfen</b>. So ändert die KI nichts, bevor du zugestimmt hast. Dann schreibst du den nächsten Auftrag.'),
        ('bild', '04-pruefen.jpg', 'Haken bei Änderungen vor dem Übernehmen prüfen und neuer Auftrag', P((945, 541, 230, 24), (938, 590, 335, 105))),
        kasten('Füge vor dem Knopf ein Pflicht-Kästchen für die Einwilligung zum Datenschutz ein.'),
        ('schritt', 5, 'Vorschlag übernehmen', f'Die KI zeigt dir erst, was sie ändern möchte. Passt es, klickst du auf {ui("Übernehmen")}. Mit {ui("Verwerfen")} bleibt alles, wie es war.'),
        ('bild', '05-uebernehmen.jpg', 'Vorgeschlagene Änderung mit Verwerfen und Übernehmen', P((1190, 484, 74, 27), (938, 474, 335, 66))),
        ('hinweis', '<b>Nicht zu früh klicken:</b> Bei größeren Aufträgen erscheinen die Vorschläge nach und nach. Warte, bis oben nicht mehr „Formular wird erstellt“ steht. Erscheint danach noch ein gelbes Kästchen, klickst du dort einfach noch einmal auf „Übernehmen“.'),
        ('schritt', 6, 'Von Hand nachbessern', 'Die KI ist schnell, aber nicht perfekt. Bei uns stand der Datenschutz-Satz da, das Kästchen zum Anklicken fehlte aber. Klicke in so einem Fall auf das Feld: Es erscheint „Option 1“. Rechts bei <b>Beschriftung</b> schreibst du stattdessen „Ja, ich stimme zu“.'),
        ('bild', '06-haekchen.jpg', 'Feld für die Einwilligung mit der Beschriftung Ja, ich stimme zu', P((1034, 391, 212, 42), (297, 524, 678, 65))),
        ('tipp', 'Noch besser: Sag der KI gleich dazu, was neben dem Kästchen stehen soll, zum Beispiel <b>mit der Auswahl „Ja, ich stimme zu“</b>. Dann legt sie das Kästchen meistens richtig an.'),
        ('html', '  <p><b>Darauf solltest du immer achten:</b></p>\n  <ul>\n    <li>Sind alle Texte wirklich auf Deutsch, auch die in den Auswahllisten?</li>\n    <li>Sind die richtigen Felder Pflicht? Der kleine Punkt neben dem Namen zeigt es.</li>\n    <li>Gibt es bei der Einwilligung ein Kästchen, und ist es am Anfang leer?</li>\n    <li>Führt ein Link zu deiner Datenschutzerklärung? Markiere dafür Wörter in der Beschriftung und klicke sie mit der rechten Maustaste an.</li>\n  </ul>'),
        ('schritt', 7, 'In der Vorschau ausprobieren', f'Klicke oben auf {ui("Vorschau")} und fülle das Formular einmal selbst aus. Oben steht „Nothing will be submitted“, das heißt: Es wird nichts abgeschickt. Du kannst also alles gefahrlos testen. Danach klickst du auf {ui("Veröffentlichen")}.'),
        ('bild', '07-vorschau.jpg', 'Vorschau des fertigen Formulars mit Einwilligung', P((234, 521, 806, 84), (166, 8, 330, 30))),
        ('hinweis', '<b>Wichtig:</b> Die Texte zum Datenschutz sind ein Vorschlag der KI und keine Rechtsberatung. Lass sie prüfen, bevor du das Formular benutzt.'),
    ],
    faq=[
        ('Kann die KI auch ein Formular ganz ohne Vorlage bauen?', 'Ja. Nimm „Leeres Formular“ und beschreibe, was du brauchst. Mit einer Vorlage geht es meistens schneller, weil Aufbau und Farben schon stimmen.'),
        ('Wie bekomme ich mein eigenes Aussehen hinein?', f'Farben, Schrift und Knöpfe änderst du im Reiter {ui("Styling")}. Mehr dazu: <a href="../formular-gestalten/">Formular gestalten und mit Logik versehen</a>.'),
        ('Was macht der Knopf „Review“?', 'Damit lässt du dein Formular von der KI auf Probleme prüfen. Ein guter letzter Schritt vor dem Veröffentlichen.'),
        ('Wo landen die Antworten?', 'Bei den Einsendungen des Formulars: <a href="../formular-eintraege/">Formular-Einsendungen ansehen</a>.'),
    ],
    weiter=[('formular-einbauen/', 'Nächster Schritt', 'Formular in die Website einbauen'), ('kundenumfrage/', 'Passt dazu', 'Eine Kundenumfrage erstellen')],
))

ARTIKEL.append(dict(kat_id='formulare', kat_name='Formulare',
    ordner='kundenumfrage', kurz='Eine Kundenumfrage erstellen',
    seitentitel='Kundenumfrage mit Sternen erstellen – condooOS',
    titel='Eine <span>Kundenumfrage</span> erstellen',
    beschreibung='Frag deine Kunden, wie zufrieden sie sind: Umfrage mit Sternen, eigene Fragen und eine Zusatzfrage, die nur bei schlechter Bewertung erscheint.',
    lead='Wie zufrieden sind deine Kunden wirklich? Eine kurze Umfrage mit Sternen verrät es dir. Besonders praktisch: Wer unzufrieden ist, bekommt eine Frage mehr. So erfährst du, was schiefgelaufen ist, und alle anderen sind schnell fertig.',
    pills=pills(6, 'Formulare'),
    inhalt=[
        ('schritt', 1, 'Vorlage „Customer survey“ wählen', f'Eine Umfrage ist in condooOS ein ganz normales Formular. Lege unter {ui("Formulare")} ein neues an und klicke oben auf {ui("Feedback")}. Nimm die Vorlage <b>Customer survey</b>, das heißt Kundenumfrage.'),
        ('bild', '01-vorlage.jpg', 'Feedback-Vorlagen mit Customer survey', P((14, 166, 312, 256), (502, 116, 88, 30))),
        ('schritt', 2, 'Eine Frage von Hand ändern', 'Klicke auf die Sterne-Frage. Rechts bei <b>Feldbeschriftung</b> schreibst du deine eigene Frage, zum Beispiel „Wie zufrieden bist du mit uns?“. Weiter unten bestimmst du, ob es 3, 5 oder 10 Sterne sind. So kannst du jede Frage ändern.'),
        ('bild', '02-frage.jpg', 'Sterne-Frage ausgewählt, rechts die Feldbeschriftung', P((1028, 138, 230, 47), (297, 246, 678, 83), (1028, 640, 236, 60))),
        ('schritt', 3, 'Den Rest macht die KI', 'Klicke oben auf das <b>Funken-Symbol</b> und setze den Haken bei <b>Änderungen vor dem Übernehmen prüfen</b>. Schreib dann deinen Auftrag: übersetzen und die Zusatzfrage einbauen.'),
        ('bild', '03-auftrag.jpg', 'Auftrag an die KI: übersetzen und eine Zusatzfrage einbauen', P((938, 556, 335, 139), (945, 508, 235, 25))),
        kasten('Übersetze die ganze Umfrage ins Deutsche, in der Du-Form. Füge direkt nach den Sternen eine Frage ein: „Was hat dir nicht gefallen?“ Sie soll nur erscheinen, wenn jemand 1 bis 3 Sterne gibt.'),
        ('schritt', 4, 'Änderungen übernehmen', f'Die KI listet auf, was sie ändern möchte. Klicke auf {ui("Übernehmen")}. Jetzt ist alles auf Deutsch, und die neue Frage steht unter den Sternen.'),
        ('bild', '04-uebernehmen.jpg', 'Sieben vorgeschlagene Änderungen mit dem Knopf Übernehmen', P((1190, 403, 74, 27), (938, 393, 335, 146))),
        ('schritt', 5, 'Die Regel kontrollieren', f'Schließe das KI-Fenster und klicke auf die Frage „Was hat dir nicht gefallen?“. Rechts gehst du auf {ui("Logik")}. Lies die Regel wie einen Satz: <b>Dieses Feld anzeigen, wenn</b> „Wie zufrieden bist du mit uns?“ <b>höchstens 3</b> ist. Genau hier änderst du die Grenze später auch von Hand.'),
        ('bild', '05-regel.jpg', 'Reiter Logik mit der Regel: anzeigen, wenn höchstens 3', P((1034, 252, 227, 317), (1146, 63, 118, 26), (300, 342, 672, 126))),
        ('html', f'  <p><b>Ohne KI geht das auch:</b> Zieh links ein mehrzeiliges Textfeld unter die Sterne, schreib deine Frage hinein und lege im Reiter {ui("Logik")} mit {ui("Weitere Regel hinzufügen")} dieselbe Regel selbst an.</p>'),
        ('schritt', 6, 'Beide Wege testen', f'Öffne oben die {ui("Vorschau")}. Klicke auf 2 Sterne: Die Zusatzfrage erscheint. Klicke auf 5 Sterne: Sie verschwindet wieder. In der Vorschau wird nichts abgeschickt. Passt alles, klickst du im Builder auf {ui("Veröffentlichen")}.'),
        ('bild', '06-testen.jpg', 'Vorschau mit zwei Sternen und der eingeblendeten Zusatzfrage', P((234, 204, 240, 36), (230, 260, 808, 114))),
        ('html', '  <p><b>Damit viele mitmachen:</b></p>\n  <ul>\n    <li>Stell höchstens fünf Fragen. Jede weitere kostet dich Antworten.</li>\n    <li>Mach nur die Sterne zur Pflicht. Texte schreibt nicht jeder gern.</li>\n    <li>Frag nach, solange die Erinnerung frisch ist, also ein bis drei Tage nach dem Termin oder Kauf.</li>\n    <li>Soll es anonym sein? Dann frag nicht nach Name oder E-Mail und sag es dazu.</li>\n  </ul>'),
        ('tipp', 'Bitte alle Kunden gleich um eine öffentliche Bewertung, nicht nur die zufriedenen. Nur die guten auszusuchen, verstößt gegen die Regeln von Google.'),
    ],
    faq=[
        ('Wie kommt die Umfrage zu meinen Kunden?', 'Nach dem Veröffentlichen bekommst du einen Link. Den verschickst du per E-Mail oder WhatsApp, oder du machst einen <a href="../qr-code-erstellen/">QR-Code</a> daraus und legst ihn im Laden aus.'),
        ('Wo sehe ich die Antworten?', 'Bei den Einsendungen des Formulars. Dort liest du jede Antwort einzeln: <a href="../formular-eintraege/">Formular-Einsendungen ansehen</a>.'),
        ('Kann ich bei schlechten Bewertungen sofort Bescheid bekommen?', 'Ja, mit einer Automatisierung, die beim Absenden des Formulars startet und dir eine Nachricht schickt. Das Vorgehen ist wie hier: <a href="../anfrage-melden/">Neue Anfrage melden lassen</a>.'),
        ('Ist das dasselbe wie Google-Bewertungen?', 'Nein. Die Umfrage lesen nur du und dein Team. Öffentliche Bewertungen findest du bei den Anleitungen unter Marketing.'),
    ],
    weiter=[('formular-eintraege/', 'Nächster Schritt', 'Formular-Einsendungen ansehen'), ('formular-mit-ki/', 'Passt dazu', 'Formular mit KI erstellen')],
))

ARTIKEL.append(dict(kat_id='marketing', kat_name='Marketing',
    ordner='mediathek', kurz='Mediathek ordnen und Dateien teilen',
    seitentitel='Mediathek: Bilder und Dateien ordnen und teilen – condooOS',
    titel='Mediathek ordnen und <span>Dateien teilen</span>',
    beschreibung='Alle Bilder und Dateien an einem Ort: Ordner anlegen, mehrere Dateien verschieben, umbenennen, filtern und einen Ordner mit Kunden teilen.',
    lead='In der Mediathek liegen alle Bilder, Videos und Dokumente, die du in condooOS benutzt. Schon nach ein paar Wochen sind das viele, und die meisten heißen „stock-photo“. Mit Ordnern und guten Namen findest du alles schnell wieder.',
    pills=pills(5, 'Medien'),
    inhalt=[
        ('schritt', 1, 'Mediathek kennenlernen', f'Klicke links im Menü auf {ui("Medien")}. Mit {ui("Hochladen")} holst du Dateien von deinem Computer. Über den kleinen Pfeil daneben lädst du sogar einen ganzen Ordner hoch. Für deine Websites und Funnels legt condooOS selbst Ordner an.'),
        ('bild', '01-uebersicht.jpg', 'Mediathek mit Ordnern, Suche und dem Knopf Hochladen', P((1062, 208, 164, 42), (290, 139, 206, 42), (920, 208, 136, 42))),
        ('html', '  <p><b>Die drei Ansichten</b> (die Symbole links neben „Neuer Ordner“):</p>\n  <ul>\n    <li><b>Ordneransicht:</b> erst die Ordner, dann ihr Inhalt</li>\n    <li><b>Rasteransicht:</b> große Vorschaubilder, gut zum Aussuchen</li>\n    <li><b>Tabellenansicht:</b> eine Liste mit Häkchen, gut zum Aufräumen</li>\n  </ul>'),
        ('schritt', 2, 'Neuen Ordner anlegen', f'Klicke auf {ui("Neuer Ordner")} und gib ihm einen Namen, zum Beispiel „Yoga-Fotos“. Die Kästchen darunter legen fest, welche Rolle in deinem Team den Ordner sehen darf. Lässt du alle leer, dürfen alle ihn benutzen. Klicke auf {ui("Ordner erstellen")}.'),
        ('bild', '02-ordner.jpg', 'Fenster Neuen Ordner erstellen mit Name und Berechtigungen', P((848, 517, 128, 42), (302, 258, 676, 68), (302, 337, 676, 130))),
        ('schritt', 3, 'Mehrere Dateien anhaken', f'Wechsle in die <b>Tabellenansicht</b>. Setze links den Haken bei allen Bildern, die in den Ordner sollen. Oben steht, wie viele es sind. Klicke auf {ui("Verschieben")}. Achtung: Der rote Knopf daneben löscht.'),
        ('bild', '03-anhaken.jpg', 'Zwei Dateien ausgewählt, oben der Knopf Verschieben', P((976, 282, 122, 34), (861, 213, 48, 32), (296, 288, 106, 24))),
        ('schritt', 4, 'Ordner als Ziel wählen', 'Es öffnet sich eine Liste mit allen Ordnern. Klicke auf den richtigen. Die Bilder werden sofort verschoben, du musst nichts mehr bestätigen.'),
        ('bild', '04-ziel.jpg', 'Liste der Ordner, ganz unten Yoga-Fotos', P((462, 499, 350, 36))),
        ('schritt', 5, 'Ordner öffnen', f'Klicke auf den Ordner, um deine Bilder zu sehen. Oben steht, wo du gerade bist. Mit {ui("Stammverzeichnis")} kommst du zurück zum Anfang. Lädst du hier etwas hoch, liegt es gleich im richtigen Ordner.'),
        ('bild', '05-im-ordner.jpg', 'Der Ordner Yoga-Fotos mit zwei Bildern', P((302, 214, 344, 30), (286, 272, 310, 196))),
        ('schritt', 6, 'Umbenennen und Link kopieren', f'Klicke auf ein Bild. In der großen Ansicht kannst du den Namen direkt überschreiben und eine Beschreibung ergänzen. Danach klickst du auf {ui("Änderungen speichern")}. Mit {ui("Link kopieren")} bekommst du die Internetadresse der Datei.'),
        ('bild', '06-details.jpg', 'Große Ansicht eines Bildes mit Name, Beschreibung und drei Knöpfen', P((384, 455, 512, 40), (384, 539, 512, 67), (399, 635, 482, 46))),
        ('hinweis', '<b>Gut zu wissen:</b> Wer den Link hat, kann die Datei öffnen, auch ohne Anmeldung. Lade deshalb nichts Vertrauliches hoch, um es per Link zu verschicken.'),
        ('schritt', 7, 'Nach Dateityp filtern', f'Klicke oben auf {ui("Dateityp")}. Du siehst alle Arten von Dateien und wie viele es davon gibt. Wähle zum Beispiel „.svg“, um nur Logos zu sehen, und klicke auf {ui("Anwenden")}. Mit {ui("Zurücksetzen")} siehst du wieder alles.'),
        ('bild', '07-filter.jpg', 'Medien filtern nach Dateityp', P((782, 205, 184, 43), (1152, 647, 98, 42))),
        ('schritt', 8, 'Ordner mit Kunden teilen', f'Fahre mit der Maus über den Ordner, klicke auf die drei Punkte und dann auf {ui("Bearbeiten &amp; teilen")}. Im Reiter {ui("Öffentlicher Link")} erstellst du eine Seite, auf der andere die Dateien ansehen, aber nichts ändern können. Vergib ein Passwort und ein Ablaufdatum, wenn die Bilder nicht für alle bestimmt sind.'),
        ('bild', '08-teilen.jpg', 'Ordner-Einstellungen mit dem Reiter Öffentlicher Link', P((304, 473, 211, 42), (634, 256, 326, 31), (302, 360, 664, 66), (302, 436, 368, 26))),
        ('html', f'  <p><b>Kundenportal oder öffentlicher Link?</b></p>\n  <ul>\n    <li><b>Öffentlicher Link:</b> Für alle, denen du die Adresse schickst. Gut für Fotos nach einem Auftrag. Schaltest du {ui("Downloads erlauben")} aus, können die Leute nur anschauen.</li>\n    <li><b>Kundenportal:</b> Nur für einen bestimmten Kontakt, der sich in seinem Portal anmeldet. Gut für persönliche Unterlagen.</li>\n  </ul>\n  <p>Bei beiden gilt: Der andere sieht auch die Dateien in den Unterordnern. Beim Link kannst du das ausschalten.</p>'),
        ('tipp', 'Kein passendes Foto da? Mit <b>Create with AI</b> beschreibst du dein Wunschbild, und die KI erstellt es: <a href="../bilder-mit-ki/">Bilder mit KI erstellen</a>.'),
    ],
    faq=[
        ('Was passiert, wenn ich einen Ordner lösche?', 'Die Dateien darin gehen nicht verloren. condooOS verschiebt sie zurück ins Stammverzeichnis, also an den Anfang der Mediathek.'),
        ('Ändert sich der Link, wenn ich ein Bild verschiebe?', 'Nein. Die Internetadresse der Datei bleibt gleich. Du kannst also in Ruhe aufräumen, ohne dass Bilder auf deiner Website verschwinden.'),
        ('Darf ich alte Bilder einfach löschen?', 'Nur, wenn sie nirgends mehr benutzt werden. Steckt ein Bild noch in einer Website oder E-Mail, kann es dort danach fehlen. Im Zweifel lieber in einen Ordner „Alt“ verschieben.'),
        ('Welche Dateien kann ich hochladen?', 'Bilder, Videos, PDF- und Word-Dateien.'),
        ('Wie groß sollten Fotos sein?', 'Für eine Website reichen Bilder unter etwa 500 KB. Größere machen die Seite langsam, gerade auf dem Handy.'),
    ],
    weiter=[('bilder-austauschen/', 'Nächster Schritt', 'Bilder in der Website austauschen'), ('bilder-mit-ki/', 'Passt dazu', 'Bilder mit KI erstellen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
