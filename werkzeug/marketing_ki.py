"""Marketing mit KI: Newsletter-Text, gestaltete E-Mail und Bilder.
Neu bauen: python3 werkzeug/marketing_ki.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='marketing', kat_name='Marketing')
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='newsletter-mit-ki', kurz='Newsletter mit KI schreiben',
    seitentitel='Newsletter mit KI schreiben – condooOS',
    titel='Newsletter <span>mit KI</span> schreiben',
    beschreibung='So lässt du dir in condooOS Betreff und Text deines Newsletters von der KI schreiben: Auftrag formulieren, Ton und Länge wählen, prüfen und anpassen.',
    lead='Der leere Bildschirm ist oft das Schwerste am Newsletter. Mit „Write with AI“ sagst du in zwei Sätzen, worum es geht. Betreff und Text stehen nach wenigen Sekunden da, und du feilst nur noch daran.',
    pills=pills(4, 'Marketing › Broadcasts'),
    inhalt=[
        ('html', '  <p>Wie du einen Newsletter ganz normal von Hand schreibst, Empfänger wählst und absendest, steht unter <a href="../newsletter-versenden/">Einen Newsletter versenden</a>. Hier geht es nur um das Schreiben mit KI.</p>'),
        ('schritt', 1, 'Neuen Broadcast anlegen', f'Klicke links auf {ui("Marketing")} und oben auf {ui("Broadcasts")}. Siehst du den Punkt nicht, schiebe die obere Leiste nach links. Klicke dann auf {ui("Neuer Broadcast")}.'),
        ('bild', '01-neu.jpg', 'Seite Broadcasts mit dem Knopf Neuer Broadcast', P((1102, 86, 147, 40))),
        ('schritt', 2, 'Haken entfernen, KI öffnen', f'Nimm zuerst unten den Haken bei <b>Senden starten, sobald gespeichert</b> heraus. So kannst du nichts aus Versehen abschicken. Klicke dann neben „Betreff“ auf {ui("Write with AI")}.'),
        ('bild', '02-haken.jpg', 'Knopf Write with AI neben dem Betreff und Haken bei Senden starten', P((1131, 421, 114, 28), (770, 618, 234, 20))),
        ('schritt', 3, 'Auftrag schreiben', 'Beschreibe bei <b>What should it say?</b>, was in der Mail stehen soll. Je genauer, desto besser. Gut funktioniert dieser Aufbau: <b>Worum geht es? Welche Fakten müssen rein? Sprache und Anrede?</b> Der Satz „Erfinde nichts dazu“ hilft, damit die KI keine Versprechen erfindet.'),
        ('bild', '03-auftrag.jpg', 'Auftrag an die KI mit Thema, Datum, Sprache und Anrede', P((409, 256, 462, 98))),
        ('html', '  <p><b>Zum Kopieren:</b></p>\n  <pre style="background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:18px 20px;white-space:pre-wrap;font-size:14px;line-height:1.6;margin:18px 0">Lade zu unserem kostenlosen Webinar „[Titel]“ ein: [Datum] um [Uhrzeit], online, [Dauer]. Schreibe auf Deutsch, Anrede Du. Erfinde nichts dazu.</pre>'),
        ('schritt', 4, 'Ton, Länge und Aufforderung', f'<b>Tone</b> ist der Tonfall: Professional (sachlich), Friendly (freundlich), Concise (knapp) oder Urgent (dringend). <b>Length</b> ist die Länge: Short, Medium oder Detailed. Bei <b>Call to action</b> steht, was der Leser tun soll, z.&nbsp;B. „Jetzt Platz sichern“. Klicke auf {ui("Generate copy")}.'),
        ('bild', '04-ton.jpg', 'Tonfall, Länge und Handlungsaufforderung wählen', P((409, 528, 462, 40), (409, 398, 225, 36), (646, 398, 225, 36), (409, 472, 462, 40))),
        ('schritt', 5, 'Betreff prüfen', f'Der Betreff ist jetzt ausgefüllt. Verschickt wird dabei nichts. Frag dich: Würdest du diese Mail öffnen? Gefällt er dir nicht, änderst du ihn einfach oder klickst noch einmal auf {ui("Write with AI")}.'),
        ('bild', '05-betreff.jpg', 'Von der KI geschriebener Betreff', P((764, 457, 481, 40), (1131, 421, 114, 28))),
        ('schritt', 6, 'Text prüfen und persönlich machen', 'Scrolle nach unten und lies den Text. Stimmen Datum, Uhrzeit und Preise? Ersetze die Anrede am besten durch <code>Hallo {{contact.first_name}},</code>. Dann wird jeder mit seinem Vornamen begrüßt. Und denk an den <b>Link</b>: Die KI kennt deine Anmeldeseite nicht, du fügst die Adresse selbst ein.'),
        ('bild', '06-text.jpg', 'Von der KI geschriebener Text im Nachrichtenfeld', P((764, 256, 481, 176))),
        ('tipp', 'Schreib danach einen eigenen Satz dazu, zum Beispiel eine kleine Geschichte aus deiner Woche. Das merkt man, und deine Leser antworten eher.'),
        ('html', '  <p>Der Text steht. Jetzt fehlen nur noch Empfänger, Test und Versand. Das geht genau wie sonst: <a href="../newsletter-versenden/">Einen Newsletter versenden, ab Schritt 4</a>.</p>'),
    ],
    faq=[
        ('Wird die Mail nach dem Erzeugen sofort verschickt?', 'Nein. Die KI füllt nur Betreff und Text aus. Verschickt wird erst, wenn du den Broadcast startest.'),
        ('Die KI schreibt auf Englisch. Was tun?', 'Schreib in deinen Auftrag „auf Deutsch, Anrede Du“ oder „Anrede Sie“ dazu.'),
        ('Kann die KI auch eine schön gestaltete E-Mail bauen?', 'Ja, mit Farben, Überschrift und Knopf. Wie das geht, steht unter <a href="../email-design-mit-ki/">E-Mail mit KI gestalten</a>.'),
    ],
    weiter=[('newsletter-versenden/', 'Nächster Schritt', 'Newsletter testen und versenden'), ('email-design-mit-ki/', 'Noch schöner', 'E-Mail mit KI gestalten')],
))

ARTIKEL.append(dict(K,
    ordner='email-design-mit-ki', kurz='E-Mail mit KI gestalten',
    seitentitel='Gestaltete E-Mail mit KI erstellen – condooOS',
    titel='E-Mail <span>mit KI gestalten</span>',
    beschreibung='So baut dir die KI in condooOS eine fertig gestaltete E-Mail mit Farben, Überschrift und Knopf. Prüfen, ändern, als Vorlage speichern und verschicken.',
    lead='Du willst mehr als reinen Text: deine Farben, eine große Überschrift, einen Knopf? Dafür brauchst du weder Programmierung noch ein Grafikprogramm. Du beschreibst die E-Mail, die KI baut sie, und du speicherst sie als Vorlage.',
    pills=pills(7, 'Marketing › Broadcasts'),
    inhalt=[
        ('html', '  <p><b>So läuft es ab:</b> Erst entsteht die E-Mail, dann speicherst du sie als Vorlage, und zum Schluss wählst du die Vorlage in deinem Broadcast aus. Halte dich an diese Reihenfolge, sonst geht die E-Mail verloren.</p>'),
        ('schritt', 1, 'Vorlagen öffnen', f'Klicke links auf {ui("Marketing")} und oben auf {ui("Broadcasts")}. Klicke dann auf {ui("Vorlagen")}, <b>nicht</b> auf „Neuer Broadcast“.'),
        ('bild', '01-vorlagen.jpg', 'Seite Broadcasts mit dem Knopf Vorlagen', P((951, 86, 99, 40))),
        ('schritt', 2, 'KI starten', f'Klicke auf {ui("Generate an email with AI")}.'),
        ('bild', '02-ki.jpg', 'Fenster mit dem Knopf Generate an email with AI', P((409, 330, 462, 34))),
        ('schritt', 3, 'Vorderes Fenster schließen', 'Der KI-Editor öffnet sich im Hintergrund, du siehst ihn verschwommen. Schließe das kleine Fenster mit dem <b>X</b>. Dann liegt der Editor frei.'),
        ('bild', '03-schliessen.jpg', 'Vorlagen-Fenster mit dem X schließen', P((857, 204, 28, 28))),
        ('schritt', 4, 'E-Mail beschreiben', f'Schreib rechts unten auf, was du brauchst: <b>Anlass und Fakten, Absender, Farben, Text auf dem Knopf, Sprache und Anrede</b>. Klicke auf {ui("Generate Email")}. Das dauert etwa eine halbe Minute.'),
        ('bild', '04-auftrag.jpg', 'Beschreibung der E-Mail im KI-Editor', P((977, 664, 287, 40), (977, 556, 287, 96))),
        ('html', '  <p><b>Zum Kopieren:</b></p>\n  <pre style="background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:18px 20px;white-space:pre-wrap;font-size:14px;line-height:1.6;margin:18px 0">Einladung zu [Anlass] am [Datum] um [Uhrzeit]. Absender [Firma]. Farben [Farbe 1] und [Farbe 2], große Überschrift, ein Knopf „[Text]“, der auf [Link] führt. Deutsch, Anrede Du. Keine Bilder, nichts erfinden.</pre>'),
        ('schritt', 5, 'Auf dem Handy ansehen', 'Klicke oben auf das <b>Handy</b>. Die meisten lesen Mails unterwegs. Scrolle einmal ganz durch und prüfe jede Angabe. Die Anrede mit dem Vornamen baut die KI oft schon ein. Du erkennst sie an <code>{{contact.first_name}}</code>.'),
        ('bild', '05-handy.jpg', 'Handy-Vorschau der gestalteten E-Mail', P((307, 12, 32, 32), (287, 88, 374, 632))),
        ('schritt', 6, 'Änderungen einfach dazuschreiben', f'Etwas passt nicht? Schreib es in dasselbe Feld, wie einem Kollegen: „Mach den Knopf größer.“ Klicke auf {ui("Update Design")}. Das kannst du beliebig oft machen.'),
        ('bild', '06-aendern.jpg', 'Änderungswunsch zum Link und zur Größe des Knopfs', P((977, 664, 287, 40), (977, 556, 287, 96))),
        ('hinweis', '<b>Gib den Link für den Knopf immer mit an.</b> Ohne Angabe setzt die KI irgendein Ziel ein, zum Beispiel dein Kundenportal. Im Test klickst du den Knopf deshalb unbedingt einmal an.'),
        ('schritt', 7, 'E-Mail übernehmen', f'Bist du zufrieden, klickst du oben rechts auf {ui("Use this email")}. Der Editor schließt sich. <b>Die E-Mail ist jetzt gemerkt, aber noch nicht gespeichert.</b> Mach gleich mit dem nächsten Schritt weiter.'),
        ('bild', '07-uebernehmen.jpg', 'Fertige E-Mail mit dem Knopf Use this email', P((1138, 12, 126, 32), (335, 445, 264, 88))),
        ('schritt', 8, 'Als Vorlage speichern', f'Klicke sofort wieder auf {ui("Vorlagen")} und dort auf den Reiter {ui("Speichern")}. Gib einen Namen ein, lass den Kanal auf „E-Mail“ und klicke auf {ui("Vorlage speichern")}.'),
        ('bild', '08-speichern.jpg', 'Reiter Speichern mit Vorlagenname', P((409, 551, 462, 40), (716, 214, 152, 28), (409, 333, 462, 40))),
        ('schritt', 9, 'Im Broadcast auswählen', f'Klicke auf {ui("Neuer Broadcast")} und nimm unten den Haken bei <b>Senden starten, sobald gespeichert</b> heraus. Wähle rechts bei <b>E-Mail-Vorlage</b> deine neue Vorlage. Den <b>Betreff</b> schreibst du selbst, der ist noch leer.'),
        ('bild', '09-broadcast.jpg', 'Gespeicherte Vorlage im neuen Broadcast auswählen', P((1011, 321, 235, 40), (770, 618, 234, 20), (764, 457, 481, 40))),
        ('schritt', 10, 'Vorschau ansehen', f'Scrolle nach unten. Im Nachrichtenfeld steht jetzt Code, das ist richtig so. Mit {ui("Vorschau")} daneben siehst du wieder deine gestaltete E-Mail. Danach geht es weiter wie bei jedem <a href="../newsletter-versenden/">Newsletter</a>: Empfänger wählen, Test senden, starten.'),
        ('bild', '10-vorschau.jpg', 'Vorschau der gestalteten E-Mail im Broadcast', P((764, 273, 481, 225), (1192, 230, 78, 22))),
        ('hinweis', '<b>Jeder Newsletter braucht eine Möglichkeit, sich abzumelden.</b> Schau im Test nach, ob unten ein Abmelde-Link steht. Fehlt er, legst du dir unter <a href="../tracking-links/">Tracking-Links</a> einen Abmelde-Link an und bittest die KI, ihn unten einzubauen.'),
    ],
    faq=[
        ('Ich kann im KI-Editor nichts eintippen.', 'Dann ist im Hintergrund noch ein Broadcast offen. Schließe den Editor und den Broadcast und starte über den Knopf <b>Vorlagen</b> oben auf der Seite, wie in Schritt 1.'),
        ('Meine E-Mail ist weg. Was ist passiert?', 'Nach „Use this email“ wurde sie nicht als Vorlage gespeichert. Speichere sie immer sofort, bevor du etwas anderes anklickst oder die Seite neu lädst.'),
        ('Kann ich die Vorlage öfter verwenden?', 'Ja. Sie steht bei jedem neuen Broadcast zur Auswahl. Ändere dann nur die Texte.'),
        ('Muss ich den Code verstehen?', 'Nein. Du arbeitest nur mit der Vorschau und deinen Änderungswünschen.'),
    ],
    weiter=[('newsletter-versenden/', 'Nächster Schritt', 'Newsletter testen und versenden'), ('nachrichten-vorlagen/', 'Passt dazu', 'Nachrichten als Vorlage speichern')],
))

ARTIKEL.append(dict(K,
    ordner='bilder-mit-ki', kurz='Bilder mit KI erstellen',
    seitentitel='Bilder mit KI erstellen – condooOS',
    titel='Bilder <span>mit KI</span> erstellen',
    beschreibung='So erstellst du in condooOS eigene Bilder mit KI: beschreiben, Format wählen, prüfen und in Webseiten, Kursen oder Beiträgen verwenden.',
    lead='Kein passendes Foto zur Hand? Beschreibe es einfach. Die KI erstellt das Bild und legt es gleich in deine Mediathek. Von dort nutzt du es auf Webseiten, in Kursen und in Beiträgen.',
    pills=pills(4, 'Medien'),
    inhalt=[
        ('html', '  <p>Hast du eigene Fotos, nimm die. Echte Bilder von dir und deinem Team schaffen mehr Vertrauen. Wie du sie hochlädst, steht unter <a href="../bilder-austauschen/">Bilder hochladen und austauschen</a>. Die KI hilft bei allem, wofür dir ein Foto fehlt.</p>'),
        ('schritt', 1, 'Mediathek öffnen', f'Klicke links im Menü auf {ui("Medien")}, dafür scrollst du es etwas nach unten. Oben findest du den Knopf {ui("Create with AI")}.'),
        ('bild', '01-medien.jpg', 'Mediathek mit dem Knopf Create with AI', P((503, 140, 128, 40))),
        ('schritt', 2, 'Bild beschreiben', 'Schreib bei <b>Prompt</b> auf, was zu sehen sein soll. Denk an fünf Dinge: <b>Motiv, Ort, Licht, Farben und Stil</b>. Was du nicht willst, schreibst du auch dazu, zum Beispiel „keine Menschen, kein Text“.'),
        ('bild', '02-auftrag.jpg', 'Beschreibung eines ruhigen Schlafzimmers', P((409, 305, 462, 78))),
        ('html', '  <p><b>Der Unterschied macht es:</b></p>\n  <ul>\n    <li>Zu ungenau: „Schlafzimmer“</li>\n    <li>Besser: „Ruhiges Schlafzimmer am frühen Morgen, weiße Bettwäsche, sanftes Licht durch helle Vorhänge, Pflanze am Fenster, Farben Creme und Dunkelgrün, natürliches Foto, keine Menschen, kein Text“</li>\n  </ul>'),
        ('schritt', 3, 'Qualität und Format wählen', f'Bei <b>Quality</b> stellst du ein, wie aufwendig gerechnet wird: Quick, Quality oder Pro. Bei <b>Shape</b> wählst du das Format: <b>Landscape 16:9</b> für Webseiten, <b>Square 1:1</b> für Beiträge, <b>Portrait 3:4</b> für Hochformat. Klicke auf {ui("Generate image")}.'),
        ('bild', '03-format.jpg', 'Qualität und Format auswählen', P((409, 479, 462, 40), (409, 427, 225, 36), (646, 427, 225, 36))),
        ('schritt', 4, 'Ergebnis prüfen', f'Nach wenigen Sekunden siehst du dein Bild. Es liegt schon in deiner Mediathek. Schau genau hin: Stimmen Hände, Schatten und Schriften? Passt etwas nicht, änderst du die Beschreibung und klickst noch einmal auf {ui("Generate image")}.'),
        ('bild', '04-ergebnis.jpg', 'Fertiges KI-Bild eines Schlafzimmers', P((409, 344, 462, 256))),
        ('schritt', 5, 'Bild verwenden', f'Überall, wo du ein Bild auswählst, öffnet sich deine Mediathek. Klicke auf den Filter {ui("Bilder")} und auf die Rasteransicht, dann erkennst du es sofort. Die Datei heißt „AI image“ mit Datum. Ein Klick genügt.'),
        ('bild', '05-verwenden.jpg', 'KI-Bild in der Mediathek auswählen', P((316, 290, 146, 192))),
        ('schritt', 6, 'Noch schneller: direkt beim Auswählen', f'Du musst gar nicht erst in die Mediathek wechseln. Den Knopf {ui("Create with AI")} gibt es auch im Auswahlfenster, zum Beispiel wenn du im Social-Planer ein Foto hinzufügst.'),
        ('bild', '06-direkt.jpg', 'Create with AI im Auswahlfenster der Mediathek', P((333, 196, 153, 40))),
        ('hinweis', 'Jedes erzeugte Bild kostet einen kleinen Betrag aus deinem Wallet, auch wenn es dir nicht gefällt. Die aktuellen Preise stehen unter <a href="../kosten-erklaert/">Kosten erklärt</a>.'),
        ('tipp', 'Nimm immer dieselben Farben und denselben Stil in deine Beschreibung auf. Dann sehen alle Bilder aus wie aus einem Guss.'),
    ],
    faq=[
        ('Kann ich ein Foto von mir oder meinem Produkt erzeugen lassen?', 'Nein, die KI kennt weder dich noch dein Produkt. Dafür brauchst du echte Fotos. Zeige auch keine erfundenen Personen als deine Kunden.'),
        ('Kann ich auf Deutsch schreiben?', 'Ja, das klappt sehr gut.'),
        ('Warum steht im Bild komischer Text?', 'Mit Schrift tut sich die KI manchmal schwer. Schreib „kein Text“ in die Beschreibung und setze deinen Text lieber später auf der Webseite darüber.'),
    ],
    weiter=[('bilder-austauschen/', 'Passt dazu', 'Bilder auf der Website austauschen'), ('social-planer/', 'Weiter', 'Beiträge planen mit dem Social-Planer')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
