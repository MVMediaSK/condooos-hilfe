"""Kurs: Quiz, zeitversetzte Freigabe, Zertifikat."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(kat_id='webseiten', kat_name='Sites', ordner='kurs-quiz', kurz='Quiz im Kurs',
    seitentitel='Quiz im Online-Kurs erstellen und Module damit freischalten – condooOS',
    titel='Ein <span>Quiz</span> in deinen Online-Kurs einbauen',
    beschreibung='Fragen mit einer oder mehreren richtigen Antworten, Bestehensgrenze, Erklärungen und Module, die sich erst nach bestandenem Quiz öffnen.',
    lead='Mit einem kurzen Quiz merken deine Teilnehmer, was sie schon können. Und du entscheidest, ob es erst nach dem Bestehen weitergeht. Hier baust du beides Schritt für Schritt.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Sites', 'Für alle Nutzer'],
    inhalt=[
        ('html', """  <p>Du brauchst dafür einen Kurs mit mindestens einer Lektion. Hast du noch keinen? Dann lies zuerst <a href="../kurs-erstellen/">Einen Online-Kurs erstellen</a>.</p>"""),
        ('schritt', 1, 'Die Quiz-Liste öffnen', f'Klicke links auf {ui("Webseiten")} und oben auf {ui("Kurse")}. Öffne deinen Kurs mit dem Stift. Links über den Modulen klickst du auf {ui("Quiz")}.'),
        ('bild', '01-builder.jpg', 'Kurs-Builder mit dem Knopf Quiz über den Modulen', P((12, 147, 295, 32),)),
        ('schritt', 2, 'Neues Quiz oder vorhandenes ändern', f'Hier stehen alle Quizze des Kurses. Mit {ui("Neues Quiz")} legst du eins an. Mit dem Stift änderst du ein vorhandenes.'),
        ('bild', '02-quizze.jpg', 'Liste der Quizze mit dem Knopf Neues Quiz und dem Stift', P((1151, 153, 105, 32), (1181, 225, 32, 32))),
        ('schritt', 3, 'Lektion, Titel und Bestehensgrenze', 'Wähle zuerst die Lektion, unter der das Quiz erscheinen soll. Dann gibst du einen Titel ein. Die <b>Bestehensgrenze</b> sagt, wie viel Prozent richtig sein müssen. 70 ist ein guter Anfang.'),
        ('bild', '03-neu.jpg', 'Neues Quiz mit Lektion, Titel und Bestehensgrenze', P((624, 342, 621, 40), (624, 244, 621, 36), (624, 500, 305, 36))),
        ('hinweis', '<b>Wähle die Lektion mit Bedacht.</b> Ein gespeichertes Quiz lässt sich nicht mehr in eine andere Lektion verschieben. Du müsstest es dort neu anlegen.'),
        ('schritt', 4, 'Frage mit einer richtigen Antwort', f'Schreibe deine Frage und darunter die Antworten. Klicke auf den Kreis neben der richtigen Antwort, dann wird er grün. In das letzte Feld kommt eine kurze Erklärung. Die sehen deine Teilnehmer, wenn sie bestanden haben.'),
        ('bild', '04-fragen.jpg', 'Quizfrage mit grün markierter richtiger Antwort und Erklärung', P((649, 149, 543, 36), (660, 232, 26, 26), (661, 341, 571, 32))),
        ('schritt', 5, 'Frage mit mehreren richtigen Antworten', f'Unten klickst du auf {ui("Frage hinzufügen")}. Stelle bei der neuen Frage auf {ui("Mehrere Antworten")} um. Jetzt kannst du mehrere Kreise grün machen. Weitere Antworten bekommst du mit {ui("Antwort hinzufügen")}.'),
        ('bild', '05-mehrere.jpg', 'Quizfrage mit zwei richtigen Antworten', P((661, 288, 145, 28), (660, 327, 26, 26), (660, 403, 26, 26), (624, 531, 621, 40))),
        ('schritt', 6, 'Speichern', f'Klicke auf {ui("Änderungen speichern")}. In der Liste siehst du jetzt, wie viele Fragen dein Quiz hat und welche Bestehensgrenze gilt.'),
        ('bild', '06-gespeichert.jpg', 'Gespeichertes Quiz mit zwei Fragen in der Liste', P((624, 218, 632, 51),)),
        ('html', """  <h2>Erst bestehen, dann weiter</h2>
  <p>Ein Quiz kann auch ein Türöffner sein. Dafür gibt es zwei Wege. Du brauchst nur einen davon.</p>"""),
        ('schritt', 7, 'Weg 1: Ein einzelnes Modul sperren', f'Lege ein neues Modul an oder klicke bei einem vorhandenen auf den Stift. Bei {ui("Nach Quiz freischalten")} wählst du die Lektion mit dem Quiz. Das Modul bleibt zu, bis das Quiz bestanden ist. Zur Auswahl stehen nur Lektionen aus früheren Modulen.'),
        ('bild', '07-modul.jpg', 'Modul Woche 2 öffnet sich erst nach dem Quiz aus Woche 1', P((409, 388, 462, 40), (695, 575, 176, 40))),
        ('schritt', 8, 'Weg 2: Den ganzen Kurs so führen', f'In der Kursliste klickst du beim Kurs auf das Zahnrad. Unter <b>Freigabe</b> schaltest du {ui("Quizze zum Fortfahren erforderlich")} ein. Dann öffnet sich jede nächste Lektion erst, wenn das Quiz davor bestanden ist. Lektionen ohne Quiz sperren nichts.'),
        ('bild', '08-schalter.jpg', 'Kurseinstellungen mit eingeschaltetem Schalter Quizze zum Fortfahren erforderlich', P((1194, 200, 36, 22), (1015, 648, 233, 40))),
        ('hinweis', '<b>In der Vorschau fehlen Quiz und Sperren.</b> Dort siehst du alle Lektionen offen. Wundere dich also nicht. Willst du alles echt erleben, gib dir selbst mit einer zweiten E-Mail-Adresse Zugang zum Kurs.'),
        ('html', """  <h2>Gute Quizfragen schreiben</h2>
  <ul>
    <li><b>Drei bis fünf Fragen genügen.</b> Es soll ein kurzer Check sein und keine Prüfung.</li>
    <li><b>Frage nach dem Wichtigsten,</b> nicht nach Kleinigkeiten.</li>
    <li><b>Erkläre die Antwort.</b> Ein Satz genügt. Aus der Erklärung lernen viele mehr als aus der Frage.</li>
    <li><b>Rechne die Grenze nach.</b> Bei zwei Fragen und 70 Prozent müssen beide stimmen. Bei vier Fragen darf eine falsch sein, denn drei richtige sind 75 Prozent.</li>
  </ul>"""),
        ('tipp', 'Setze die Sperre sparsam ein. Wer nicht weiterkommt, gibt schnell auf. Ein Quiz am Ende jeder Woche ist meistens genug.'),
    ],
    faq=[
        ('Was passiert, wenn jemand nicht besteht?', 'Er sieht seine Punktzahl und klickt auf „Erneut versuchen“. Er kann also gleich noch einmal antworten.'),
        ('Können Teilnehmer die Lösungen vorher sehen?', 'Nein. Ausgewertet wird erst nach dem Absenden. Die richtigen Antworten erscheinen nach dem Bestehen, wenn „Ergebnisse anzeigen“ eingeschaltet ist.'),
        ('Kann eine Lektion mehrere Quizze haben?', 'Ja. Lege einfach ein zweites Quiz an und wähle dieselbe Lektion.'),
        ('„Quiz konnte nicht gespeichert werden“ oder eine Meldung zu einer Frage erscheint.', 'Meistens fehlt etwas: Jede Frage braucht einen Text, mindestens zwei Antworten und mindestens eine richtige. Es dürfen auch nicht alle Antworten richtig sein.'),
        ('Geht auch eine freie Textantwort?', 'Im Quiz nicht, dort gibt es nur Antworten zum Ankreuzen. Für offene Fragen nimmst du eine <a href="../kundenumfrage/">Umfrage</a>.'),
    ],
    weiter=[('kurs-freigabe/', 'Passt dazu', 'Lektionen nach und nach freischalten'), ('kurs-zertifikat/', 'Zum Schluss', 'Ein Zertifikat vergeben')],
))

ARTIKEL.append(dict(kat_id='webseiten', kat_name='Sites', ordner='kurs-freigabe', kurz='Lektionen nach und nach freischalten',
    seitentitel='Kurs-Lektionen nach und nach freischalten (Drip) – condooOS',
    titel='Kurs-Inhalte <span>nach und nach</span> freischalten',
    beschreibung='Jede Woche ein neues Modul: So gibst du Module und Lektionen in condooOS zeitversetzt frei, gerechnet ab dem Beitritt.',
    lead='Bekommen Teilnehmer alles auf einmal, fühlen sich viele erschlagen und fangen gar nicht erst an. Besser ist jede Woche ein Stück. In condooOS heißt diese Funktion „Drip“ und läuft von allein.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Sites', 'Für alle Nutzer'],
    inhalt=[
        ('html', """  <h2>So wird gerechnet</h2>
  <p>Die Zeit läuft für jeden Teilnehmer einzeln, und zwar ab dem Tag, an dem er Zugang bekommt. Startet Anna am 1. März und Tom am 10. März, dann öffnet sich ein Modul mit 14 Tagen bei Anna am 15. und bei Tom am 24. März. Du musst dafür nichts tun.</p>"""),
        ('schritt', 1, 'Neues Modul beginnen', f'Klicke links auf {ui("Webseiten")}, oben auf {ui("Kurse")} und öffne deinen Kurs mit dem Stift. Neben {ui("Lehrplan")} klickst du auf das Plus.'),
        ('bild', '01-builder.jpg', 'Kurs-Builder mit dem Plus neben Lehrplan', P((271, 86, 32, 32),)),
        ('schritt', 2, 'Wartezeit einstellen', f'Gib dem Modul einen Titel. Setze unten das Häkchen bei {ui("Drip")}. Dann erscheinen zwei Felder: Bei „After“ trägst du die Zahl ein, bei „Unit“ wählst du Tage, Wochen oder Monate. Hier öffnet sich das Modul nach 14 Tagen. Klicke auf {ui("Neues Modul hinzufügen")}.'),
        ('bild', '02-modul.jpg', 'Neues Modul mit Drip nach 14 Tagen', P((840, 460, 20, 20), (422, 528, 436, 36), (695, 609, 176, 40))),
        ('schritt', 3, 'Die kleine Uhr', 'Am Modul steht jetzt eine Uhr mit „14D“. Das heißt 14 Tage (D steht für „Days“). So siehst du auf einen Blick, was wann aufgeht.'),
        ('bild', '03-marke.jpg', 'Modul mit der Marke 14D', P((137, 358, 46, 20),)),
        ('schritt', 4, 'Eine einzelne Lektion verzögern', f'Das geht auch für eine Lektion allein. Fahre mit der Maus über das Modul und klicke auf das Plus. Trage den Titel ein und setze wieder das Häkchen bei {ui("Drip")}. Auch hier zählst du immer ab dem Beitritt, nicht ab der Lektion davor.'),
        ('bild', '04-lektion.jpg', 'Neue Lektion mit Drip nach 16 Tagen', P((840, 391, 20, 20), (422, 459, 436, 36), (694, 540, 177, 40))),
        ('schritt', 5, 'Den Plan prüfen', 'Klappe das Modul auf. Jede Lektion mit eigener Wartezeit hat ihre eigene Uhr. In unserem Beispiel öffnet sich das Modul nach 14 Tagen und diese Lektion zwei Tage später.'),
        ('bild', '05-uebersicht.jpg', 'Aufgeklapptes Modul mit eigener Uhr an der Lektion', P((137, 358, 46, 20), (155, 410, 46, 20))),
        ('schritt', 6, 'Später ändern', f'Klicke am Modul auf den Stift. Das Fenster heißt „Modul umbenennen“, aber du kannst dort auch die Wartezeit ändern oder das Häkchen wieder entfernen. Danach klickst du auf {ui("Speichern")}.'),
        ('bild', '06-aendern.jpg', 'Wartezeit eines Moduls nachträglich ändern', P((422, 528, 436, 36), (840, 460, 20, 20), (779, 609, 92, 40))),
        ('schritt', 7, 'Die Vorschau richtig verstehen', 'In der Vorschau ist alles offen. Dort gibt es keinen Beitrittstag, deshalb siehst du auch die späteren Lektionen. Deine Teilnehmer sehen bei gesperrten Lektionen „Verfügbar am …“ mit dem Datum.'),
        ('bild', '07-vorschau.jpg', 'Kurs-Vorschau, in der alle Lektionen offen sind', P((16, 370, 287, 70),)),
        ('html', """  <h2>Ein Plan, der sich bewährt</h2>
  <ul>
    <li><b>Woche 1:</b> ohne Wartezeit. Wer gerade gekauft hat, will sofort loslegen.</li>
    <li><b>Woche 2:</b> nach 7 Tagen</li>
    <li><b>Woche 3:</b> nach 14 Tagen</li>
    <li><b>Bonus:</b> nach 21 Tagen, als Belohnung fürs Dranbleiben</li>
  </ul>
  <h2>Zeit oder Quiz?</h2>
  <p>Mit <b>Drip</b> geht es nach einer festen Zeit weiter. Mit einem <a href="../kurs-quiz/">Quiz</a> geht es weiter, sobald jemand den Stoff verstanden hat. Für die meisten Kurse ist die Zeit angenehmer, weil niemand hängen bleibt.</p>"""),
        ('tipp', 'Erinnere deine Teilnehmer, wenn etwas Neues aufgeht. Lege dafür eine <a href="../email-sequenz-14-tage/">E-Mail-Serie</a> an, die am selben Tag startet wie der Kurs: Tag 7 „Woche 2 ist da“, Tag 14 „Woche 3 ist da“.'),
    ],
    faq=[
        ('Sollte ich das vorher ankündigen?', 'Unbedingt. Schreib schon auf die Verkaufsseite, dass jede Woche ein neues Modul kommt. Sonst glauben Käufer, es fehlt etwas.'),
        ('Kann ich ein festes Datum einstellen?', 'Nein, gerechnet wird immer ab dem Beitritt. Sollen alle gleichzeitig starten, lässt du die Lektion auf „Entwurf“ und veröffentlichst sie am gewünschten Tag selbst.'),
        ('Ein Teilnehmer sieht eine Lektion gar nicht.', 'Prüfe zuerst den Status. Eine Lektion muss auf „Veröffentlicht“ stehen. Ein Entwurf bleibt unsichtbar, auch wenn die Zeit um ist.'),
        ('Wo ist „Inhalte schrittweise freigeben“ in den Kurseinstellungen?', 'Diese Einstellung ist umgezogen. Du findest sie jetzt direkt am Modul und an der Lektion unter „Drip“.'),
    ],
    weiter=[('kurs-quiz/', 'Die andere Art', 'Module erst nach einem Quiz öffnen'), ('kurs-fortschritt/', 'Danach', 'Teilnehmer und Fortschritt im Blick')],
))

ARTIKEL.append(dict(kat_id='webseiten', kat_name='Sites', ordner='kurs-zertifikat', kurz='Zertifikat für den Kurs',
    seitentitel='Zertifikat für deinen Online-Kurs gestalten – condooOS',
    titel='Ein <span>Zertifikat</span> für deinen Kurs gestalten',
    beschreibung='Teilnehmer bekommen nach der letzten Lektion automatisch ein Zertifikat mit ihrem Namen. So gestaltest du es mit Logo, Farben und Unterschrift.',
    lead='Wer deinen Kurs geschafft hat, soll das auch zeigen können. condooOS stellt nach der letzten Lektion automatisch ein Zertifikat mit dem Namen des Teilnehmers aus. Du bestimmst, wie es aussieht.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Sites', 'Für alle Nutzer'],
    inhalt=[
        ('hinweis', '<b>Das Zertifikat ist von Anfang an eingeschaltet, aber auf Englisch.</b> Tust du nichts, bekommen deine Teilnehmer ein „Certificate of Completion“. Nimm dir also kurz Zeit dafür, bevor der Kurs startet.'),
        ('schritt', 1, 'Kurseinstellungen öffnen', f'Klicke links auf {ui("Webseiten")} und oben auf {ui("Kurse")}. Bei deinem Kurs klickst du rechts auf das Zahnrad.'),
        ('bild', '01-liste.jpg', 'Kursliste mit dem Zahnrad für die Kurseinstellungen', P((1100, 290, 32, 32), (746, 14, 65, 34))),
        ('schritt', 2, 'Deutsche Texte eintragen', f'Scrolle nach unten bis {ui("Certificate")}. Trage bei „Certificate heading“ die Überschrift ein und darunter deinen Text. Die Wörter in den geschweiften Klammern lässt du stehen. Dort setzt condooOS später den Namen und den Kurs ein. Klicke dann auf {ui("Einstellungen speichern")}.'),
        ('bild', '02-texte.jpg', 'Zertifikat mit deutscher Überschrift und deutschem Text', P((764, 385, 481, 89), (764, 305, 481, 40), (1015, 648, 233, 40))),
        ('html', """  <p>Diesen Text kannst du kopieren:</p>
  <p><i>Hiermit bestätigen wir, dass {{member_name}} den Kurs {{course_title}} erfolgreich abgeschlossen hat.</i></p>"""),
        ('schritt', 3, 'Den Gestalter öffnen', f'Öffne die Kurseinstellungen noch einmal und scrolle ganz nach unten. Dort klickst du auf {ui("Open designer")}. Speichere vorher, sonst fehlen deine Texte.'),
        ('bild', '03-oeffnen.jpg', 'Knopf Open designer in den Kurseinstellungen', P((781, 486, 109, 32),)),
        ('schritt', 4, 'Einen Hintergrund wählen', f'Rechts stehen 20 fertige Hintergründe. Ein Klick, und du siehst ihn sofort. Hast du ein eigenes Design, lädst du es mit {ui("Upload background")} hoch. Es sollte quer sein, im Format A4.'),
        ('bild', '04-hintergrund.jpg', 'Auswahl der Hintergründe im Zertifikat-Gestalter', P((1101, 160, 83, 45), (937, 116, 327, 225), (937, 353, 156, 29))),
        ('schritt', 5, 'Kleine Texte übersetzen', 'Klicke links auf einen Text, zum Beispiel auf „Awarded to“. Rechts erscheint er in einem Feld, und du änderst ihn in „Verliehen an“. Genauso machst du es mit den anderen: oben dein Firmenname, unten „Ausgestellt am“ und „Nummer“.'),
        ('bild', '05-text.jpg', 'Text im Zertifikat auswählen und rechts ändern', P((937, 587, 316, 70), (113, 309, 684, 38), (937, 689, 270, 26))),
        ('schritt', 6, 'Deine Unterschrift einfügen', f'Mit {ui("Add image / signature")} kommt ein Bildfeld dazu. Klicke auf {ui("Upload image")} und wähle deine Unterschrift oder dein Logo. Dann ziehst du das Bild an die richtige Stelle. Am blauen Punkt unten rechts änderst du die Größe.'),
        ('bild', '06-unterschrift.jpg', 'Zertifikat mit eingefügter Unterschrift', P((1041, 452, 174, 33), (937, 635, 121, 29), (349, 518, 214, 76))),
        ('schritt', 7, 'Zertifikat speichern', f'Klicke oben rechts auf {ui("Save certificate")}. Der Name „Alex Morgan“ ist nur ein Beispiel. Deine Teilnehmer sehen natürlich ihren eigenen Namen.'),
        ('bild', '06-unterschrift.jpg', 'Knopf Save certificate oben rechts', P((1125, 23, 139, 32), (362, 366, 184, 38))),
        ('html', """  <h2>So bekommen deine Teilnehmer das Zertifikat</h2>
  <p>Sobald jemand die letzte Lektion abschließt, erscheint im Kurs der Hinweis, dass er fertig ist, mit einem Knopf zum Zertifikat. Dort kann er es ausdrucken oder als PDF speichern. Du musst nichts verschicken.</p>
  <h2>Die Platzhalter</h2>
  <ul>
    <li><b>{{member_name}}</b> – Name des Teilnehmers</li>
    <li><b>{{course_title}}</b> – Titel deines Kurses</li>
    <li><b>{{date}}</b> – Datum, an dem der Kurs geschafft wurde</li>
    <li><b>{{certificate_number}}</b> – eine eigene Nummer für jedes Zertifikat</li>
  </ul>"""),
        ('tipp', 'So kommt deine Unterschrift in den Computer: Schreibe sie mit einem dunklen Stift auf weißes Papier und fotografiere sie bei Tageslicht. Entferne den Hintergrund mit einem Freistell-Programm und speichere das Bild als PNG. Dann sieht man kein weißes Kästchen.'),
    ],
    faq=[
        ('Kann ich das Zertifikat abschalten?', 'Ja. Nimm in den Kurseinstellungen das Häkchen bei „Issue certificates“ heraus und speichere.'),
        ('Ich habe mich vertan. Wie fange ich neu an?', 'Klicke im Gestalter auf „Reset to default“. Dann steht wieder die einfache Vorlage da.'),
        ('Mein Bild erscheint nicht.', 'Warte ein paar Sekunden nach dem Hochladen. Klappt es dann noch nicht, benenne die Datei um und lade sie noch einmal hoch.'),
        ('Darf ich es „Zertifikat“ nennen?', 'Eine Bestätigung über die Teilnahme an deinem Kurs ist üblich. Es darf nur nicht so aussehen wie ein staatlicher Abschluss oder eine amtliche Prüfung. „Teilnahme-Zertifikat“ ist ein ehrlicher Name. Bei Heil- und Gesundheitsberufen frage im Zweifel nach.'),
        ('Muss jede Lektion abgeschlossen sein?', 'Ja. Das Zertifikat entsteht, wenn zum ersten Mal alle Lektionen fertig sind.'),
    ],
    weiter=[('kurs-quiz/', 'Davor', 'Ein Quiz einbauen'), ('kurs-fortschritt/', 'Wer ist fertig?', 'Teilnehmer und Fortschritt im Blick')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
