"""Große Abläufe: Neue Anfrage komplett (von Hand) und kompletter Workflow von der KI.
Neu bauen: python3 werkzeug/praxis_komplett.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
kasten = lambda t: ('html', '  <p><b>Zum Kopieren:</b></p>\n  <pre style="background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:18px 20px;white-space:pre-wrap;font-size:14px;line-height:1.6;margin:18px 0">' + t + '</pre>')
ARTIKEL = []

ARTIKEL.append(dict(kat_id='praxis', kat_name='Automationen in der Praxis',
    ordner='anfrage-komplett', kurz='Neue Anfrage komplett automatisieren',
    seitentitel='Neue Anfrage komplett automatisieren – condooOS',
    titel='Neue Anfrage <span>komplett automatisieren</span>',
    beschreibung='Schritt für Schritt: Formular ausgefüllt, sofort Antwort mit Buchungslink, Deal in der Pipeline, Team informiert und nach zwei Tagen eine Erinnerung, falls noch kein Termin steht.',
    lead='Jemand füllt dein Formular aus. Sofort geht eine Antwort raus, der Deal liegt in der Pipeline und dein Team weiß Bescheid. Bucht die Person zwei Tage lang keinen Termin, wird sie freundlich erinnert. Das baust du einmal, danach läuft es allein.',
    pills=pills(20, 'Automatisierungen'),
    inhalt=[
        ('html', '  <p><b>Das brauchst du vorher:</b> ein <a href="../formular-erstellen/">Formular</a>, einen <a href="../buchungskalender-erstellen/">Buchungskalender</a> und eine <a href="../pipeline-anlegen/">Pipeline</a>. Wir bauen zwei Automatisierungen: den <b>Hauptablauf</b> und einen kleinen <b>Helfer</b>, der sich merkt, wer schon gebucht hat.</p>\n  <p>Lieber alles in einer Minute bauen lassen? Dann nimm <a href="../ki-workflow/">Kompletten Workflow von der KI bauen lassen</a>. Diese Anleitung hier zeigt dir, was in jedem Schritt passiert.</p>'),
        ('schritt', 1, 'Auslöser: Formular gesendet', f'Klicke links auf {ui("Automatisierungen")}, dann auf {ui("Neue Automatisierung")} und {ui("Trigger auswählen")}. Wähle {ui("Formular gesendet")}. Rechts stellst du dein Formular und eine <b>Opt-in-Liste</b> ein. Klicke auf {ui("Speichern")}. Der Auslöser ist der Startschuss: Ab hier läuft alles von allein.'),
        ('bild', '01-ausloeser.jpg', 'Auslöser Formular gesendet mit Formular und Opt-in-Liste', P((925, 254, 331, 40), (925, 346, 331, 100), (1095, 664, 170, 40))),
        ('schritt', 2, 'Sofort antworten: E-Mail senden', f'Klicke links auf den Reiter {ui("Aktionen")} und auf {ui("E-Mail senden")}. Wähle bei <b>Opt-in-Liste</b> dieselbe Liste wie im Auslöser. Das ist wichtig: Die E-Mail geht nur an Kontakte, die auf dieser Liste stehen.'),
        ('bild', '02-email.jpg', 'Schritt E-Mail senden mit Opt-in-Liste', P((16, 276, 287, 42), (925, 506, 320, 40))),
        ('schritt', 3, 'Buchungslink einsetzen', f'Schreib deinen Text. An der Stelle, an der der Link stehen soll, klickst du auf {ui("Merge-Felder")}, dann auf {ui("Kalender")} und auf den Buchungslink deines Kalenders. So findet jeder direkt einen Termin.'),
        ('bild', '03-link.jpg', 'Buchungslink des Kalenders als Platzhalter auswählen', P((970, 583, 250, 32), (944, 241, 301, 38))),
        ('schritt', 4, 'Text und Betreff prüfen', 'Der Link steht jetzt als Platzhalter in geschweiften Klammern im Text. Lass ihn genau so stehen, condooOS macht beim Versand die richtige Adresse daraus. Mit <code>{{contact.first_name}}</code> sprichst du die Person mit Vornamen an. Trage noch einen Betreff ein und speichere.'),
        ('bild', '04-text.jpg', 'E-Mail-Text mit Platzhalter für Namen und Buchungslink', P((925, 385, 320, 218), (925, 205, 320, 40))),
        kasten('Hallo {{contact.first_name}},\n\nvielen Dank für deine Anfrage!\n\nAm schnellsten geht es weiter, wenn du dir gleich einen Termin aussuchst:\n[Buchungslink über Merge-Felder einsetzen]\n\nBis bald\n[Dein Name]'),
        ('schritt', 5, 'Deal in die Pipeline legen', f'Füge {ui("Pipeline-Element erstellen")} hinzu. Wähle deine Pipeline und die erste Phase. Als Titel nimmst du zum Beispiel <code>Probestunde: {{{{contact.full_name}}}}</code>. Dann steht der Name gleich auf der Karte.'),
        ('bild', '05-deal.jpg', 'Deal anlegen mit Pipeline, Phase und Titel', P((925, 254, 320, 40), (925, 338, 320, 40), (925, 538, 320, 40))),
        ('schritt', 6, 'Team informieren', f'Füge {ui("Benachrichtigung senden")} hinzu. Bei <b>Senden an</b> wählst du „Alle mit Zugang“ oder eine bestimmte Person. Schreib Titel und Nachricht dazu.'),
        ('bild', '06-team.jpg', 'Benachrichtigung an alle im Team', P((925, 310, 320, 40), (925, 426, 320, 40), (925, 558, 320, 64))),
        ('hinweis', 'Diese Nachricht erscheint nur <b>in condooOS</b> bei der Glocke. Willst du auch eine E-Mail bekommen, füge einen zweiten Schritt „E-Mail senden“ hinzu, der an den Kontaktinhaber geht. Mehr dazu: <a href="../anfrage-melden/">Team bei neuen Anfragen informieren</a>.'),
        ('schritt', 7, 'Zwei Tage warten', f'Wechsle zum Reiter {ui("Logik")} und füge {ui("Warten")} hinzu. Trage <b>2</b> ein und wähle <b>Tage</b>. Der Ablauf macht jetzt für diesen einen Kontakt Pause. Andere Anfragen laufen ganz normal weiter.'),
        ('bild', '07-warten.jpg', 'Warten-Schritt mit zwei Tagen', P((925, 346, 331, 40), (925, 430, 331, 40))),
        ('schritt', 8, 'Prüfen: Schon ein Termin gebucht?', f'Füge aus {ui("Logik")} eine {ui("Bedingung")} hinzu. Eine Bedingung ist eine Frage mit zwei Wegen: ja oder nein. Stelle ein: Eigenschaft <b>Tags</b>, Operator <b>Enthält</b>, Wert <b>Erstgespräch gebucht</b>.'),
        ('bild', '08-bedingung.jpg', 'Bedingung prüft den Tag Erstgespräch gebucht', P((942, 527, 286, 36), (942, 391, 286, 36), (942, 459, 286, 36))),
        ('html', '  <p><b>Warum ein Tag?</b> Die Bedingung kann nicht direkt nachsehen, ob ein Termin im Kalender steht. Tags kann sie aber lesen. Ein <b>Tag</b> ist wie ein Klebezettel am Kontakt. Deshalb klebt gleich unser kleiner Helfer bei jeder Buchung den Zettel „Erstgespräch gebucht“ an den Kontakt. Der Hauptablauf schaut nach zwei Tagen nur noch: Ist der Zettel da? Gibt es den Tag bei dir noch nicht, legst du ihn vorher unter <a href="../tags-vergeben/">Tags</a> an.</p>'),
        ('schritt', 9, 'Erinnerung schreiben', f'Füge noch einmal {ui("E-Mail senden")} hinzu: eine kurze, freundliche Erinnerung, wieder mit Buchungslink und derselben Opt-in-Liste. Dazu kommt aus {ui("Logik")} der Schritt {ui("Flow verlassen")} für alle, die schon gebucht haben.'),
        ('bild', '09-erinnerung.jpg', 'Erinnerungs-E-Mail mit Betreff und Text', P((925, 405, 320, 178), (925, 225, 320, 40))),
        ('schritt', 10, 'Alles verbinden', 'Ziehe vom Punkt unten an jedem Kasten eine Linie zum nächsten. Bei der Bedingung gibt es zwei Punkte: <b>Wahr</b> (Tag ist da) führt zu „Flow verlassen“, <b>Falsch</b> (Tag fehlt) führt zur Erinnerung. Sind alle Linien da, wird das Prüfzeichen oben grün.'),
        ('bild', '10-verbinden.jpg', 'Fertig verbundener Ablauf mit grünem Häkchen', P((645, 86, 312, 606), (835, 10, 36, 36))),
        ('schritt', 11, 'Als Entwurf speichern', f'Klicke oben auf den Pfeil neben dem Speichern-Symbol und auf {ui("Als Entwurf speichern")}. Der Ablauf ist gesichert, tut aber noch nichts. Gib ihm über den Stift neben dem Namen einen klaren Namen, z.&nbsp;B. „Neue Anfrage Probestunde“.'),
        ('bild', '11-speichern.jpg', 'Speichern-Menü mit Als Entwurf speichern', P((1020, 62, 240, 38), (1202, 8, 66, 40))),
        ('schritt', 12, 'Der Helfer: Auslöser Termin gebucht', f'Lege eine zweite, neue Automatisierung an. Auslöser ist {ui("Termin gebucht")}. Wähle deinen Kalender aus. Bei den Status brauchst du nichts anzuhaken, dann zählt jede Buchung.'),
        ('bild', '12-buchung.jpg', 'Auslöser Termin gebucht mit Kalender', P((925, 441, 320, 40))),
        ('schritt', 13, 'Der Helfer: Tag setzen', f'Füge {ui("Tag hinzufügen")} hinzu und wähle genau den Tag, den deine Bedingung abfragt, hier „Erstgespräch gebucht“. Verbinde beide Kästen und speichere. Mehr braucht der Helfer nicht.'),
        ('bild', '13-tag.jpg', 'Tag Erstgespräch gebucht auswählen', P((919, 491, 219, 32), (16, 276, 287, 42))),
        ('schritt', 14, 'Testen, ohne etwas zu verschicken', f'Öffne wieder den Hauptablauf und klicke oben auf den <b>Glaskolben</b>. Wähle einen Kontakt und klicke auf {ui("Run test")}. Der Testlauf überspringt die Wartezeit, und <b>es wird nichts verschickt</b>.'),
        ('bild', '14-test.jpg', 'Testmodus mit ausgewähltem Kontakt', P((781, 313, 479, 40))),
        ('schritt', 15, 'Ergebnis lesen und live schalten', f'Du siehst jeden Schritt und jede E-Mail so, wie sie ankommen würde. <b>Would send</b> heißt: würde verschickt. <b>Skipped</b> heißt: im Test ausgelassen. Stimmt alles, schaltest du <b>beide</b> Automatisierungen über {ui("Save &amp; Publish Live")} ein.'),
        ('bild', '15-ergebnis.jpg', 'Testergebnis mit fertiger Erinnerungs-E-Mail', P((781, 504, 468, 196))),
        ('tipp', 'Fülle danach dein eigenes Formular einmal selbst aus, mit deiner privaten E-Mail-Adresse. So erlebst du genau das, was deine Interessenten erleben.'),
    ],
    faq=[
        ('Was passiert, wenn ich den Helfer vergesse?', 'Dann bekommt niemand den Tag, und auch Leute mit Termin werden erinnert. Deshalb müssen immer beide Automatisierungen live sein.'),
        ('Jemand hatte schon früher einen Termin. Wird er noch erinnert?', 'Nein, denn der Tag von damals klebt noch am Kontakt. Willst du das ändern, füge im Hauptablauf ganz am Anfang den Schritt <b>Tag entfernen</b> ein.'),
        ('Kann ich mehr als eine Erinnerung verschicken?', 'Ja. Hänge an die Erinnerung einfach wieder Warten, Bedingung und E-Mail an. Zwei bis drei Erinnerungen reichen völlig.'),
        ('Jemand antwortet mir, bekommt aber trotzdem die Erinnerung.', 'Baue dazu einen Stopp ein: <a href="../nachfassen-stoppen/">Nachfassen stoppen, wenn jemand antwortet</a>.'),
        ('Die E-Mail kommt nicht an.', 'Prüfe zuerst die Opt-in-Liste. In jeder E-Mail muss dieselbe Liste stehen wie im Auslöser.'),
    ],
    weiter=[('ki-workflow/', 'Noch schneller', 'Kompletten Workflow von der KI bauen lassen'), ('automatisierung-testen/', 'Passt dazu', 'Automatisierung testen')],
))

AUFTRAG = '''Baue einen kompletten Ablauf für neue Interessenten. Unsere Firma heißt [Firma]. Alle Texte auf Deutsch, Anrede Du, freundlich und kurz.

Start: Das Formular "[Formular]" wird gesendet, Opt-in-Liste "[Liste]".
1. Tag "Neue Anfrage" setzen, Deal in der Pipeline "[Pipeline]", Phase "[erste Phase]" anlegen und alle im Team benachrichtigen.
2. Sofort eine Danke-E-Mail mit dem Buchungslink vom Kalender "[Kalender]" senden.
3. 1 Tag warten. Hat der Kontakt den Tag "Erstgespräch gebucht"?
   Ja: E-Mail mit 3 Tipps zur Vorbereitung senden, Deal in die Phase "[nächste Phase]" verschieben, fertig.
   Nein: Erinnerungs-E-Mail mit Buchungslink senden.
4. 2 Tage warten und noch einmal prüfen.
   Ja: Deal in die Phase "[nächste Phase]" verschieben, fertig.
   Nein: kurze SMS mit Buchungslink senden.
5. 3 Tage warten und ein letztes Mal prüfen.
   Ja: Deal in die Phase "[nächste Phase]" verschieben, fertig.
   Nein: letzte freundliche E-Mail senden, Tag "Interessiert" setzen und eine Aufgabe "Persönlich anrufen" für das Team anlegen.'''

ARTIKEL.append(dict(kat_id='automation', kat_name='Automatisierungen',
    ordner='ki-workflow', kurz='Kompletten Workflow von der KI bauen lassen',
    seitentitel='Kompletten Workflow von der KI bauen lassen – condooOS',
    titel='Kompletten Workflow <span>von der KI bauen lassen</span>',
    beschreibung='Ein großer Ablauf mit 24 Schritten, drei Prüfungen, E-Mails, SMS und Aufgabe fürs Team: Die KI in condooOS baut ihn in gut einer Minute. Du passt nur noch an.',
    lead='24 Schritte, drei Prüfungen, vier E-Mails, eine SMS und eine Aufgabe fürs Team. Von Hand sitzt du daran leicht einen Nachmittag. Die KI baut es in gut einer Minute, samt allen Texten. Du passt nur noch an.',
    pills=pills(12, 'Automatisierungen'),
    inhalt=[
        ('html', '  <p><b>Was unser Beispiel macht:</b> Jemand fragt über ein Formular an. Er bekommt sofort eine Antwort, liegt als Deal in der Pipeline, und das Team weiß Bescheid. Danach wird dreimal geprüft, ob ein Termin gebucht ist: nach einem Tag, nach zwei weiteren und nach noch einmal drei. Wer nicht bucht, bekommt eine E-Mail, eine SMS und eine letzte E-Mail. Dann soll das Team anrufen.</p>\n  <p><b>Vorher anlegen:</b> Formular, Kalender, Pipeline und die Tags. Die KI kann nur verwenden, was es in deinem Konto schon gibt. Kleine Abläufe zum Üben findest du unter <a href="../automatisierung-ki/">Automatisierung mit KI erstellen</a>.</p>'),
        ('schritt', 1, 'KI öffnen', f'Klicke links auf {ui("Automatisierungen")} und auf {ui("Neue Automatisierung")}. In der Mitte klickst du auf {ui("Mit KI erstellen")}.'),
        ('bild', '01-start.jpg', 'Neue Automatisierung mit dem Knopf Mit KI erstellen', P((644, 460, 219, 40))),
        ('schritt', 2, 'Den Ablauf beschreiben', 'Lass den Haken bei <b>Änderungen vor dem Übernehmen prüfen</b> gesetzt. Schreib dann in das Feld, was passieren soll. Der Trick: <b>nummerierte Schritte</b> und bei jeder Prüfung <b>Ja</b> und <b>Nein</b>. Nenne Formular, Kalender, Pipeline, Phasen und Tags genau so, wie sie bei dir heißen. Und schreib deinen Firmennamen dazu, sonst rät die KI. Mit dem Pfeil schickst du den Auftrag ab.'),
        ('bild', '02-auftrag.jpg', 'Auftrag im Feld des KI-Assistenten', P((873, 532, 395, 154), (885, 473, 255, 18), (1229, 648, 30, 30))),
        kasten(AUFTRAG),
        ('schritt', 3, 'Kurz zurücklehnen', f'Oben läuft die Uhr mit. Bei unserem Beispiel hat es etwas über eine Minute gedauert. Klicke in dieser Zeit nichts an und schließe das Fenster nicht. Mit {ui("Stoppen")} brichst du ab.'),
        ('bild', '03-bauen.jpg', 'Anzeige Flow wird erstellt mit laufender Uhr', P((873, 124, 395, 47))),
        ('schritt', 4, 'Vorschläge übernehmen', f'Die KI meldet hier 48 Änderungen. Die Liste ist technisch, du musst sie nicht verstehen. Klicke auf {ui("Übernehmen")}. Keine Sorge: Gespeichert oder live ist damit noch nichts.'),
        ('bild', '04-uebernehmen.jpg', '48 vorgeschlagene Änderungen mit dem Knopf Übernehmen', P((1177, 344, 78, 23), (873, 331, 395, 169))),
        ('schritt', 5, 'Staunen', 'Da ist er: der komplette Ablauf mit allen Wegen, Wartezeiten und fertig geschriebenen Texten. Rechts sagt dir die KI, wo sie noch deine Hilfe braucht.'),
        ('bild', '05-fertig.jpg', 'Fertiger Ablauf mit Bedingungen, E-Mails und SMS', P((510, 200, 260, 500), (877, 238, 339, 210))),
        ('schritt', 6, 'Übersichtlicher anordnen', 'Bei großen Abläufen liegen die Kästen eng beieinander. Klicke oben auf den <b>Pfeil</b> (Layoutrichtung wechseln). Dann läuft alles von links nach rechts. Unten rechts in der kleinen Karte siehst du, wo du gerade bist.'),
        ('bild', '06-quer.jpg', 'Ablauf im Querformat angeordnet', P((586, 8, 40, 40), (1063, 554, 202, 150))),
        ('schritt', 7, 'Prüfliste öffnen', 'Oben leuchtet ein <b>rotes Ausrufezeichen</b>. Klicke darauf. Die Liste zeigt dir jeden Schritt, an dem noch etwas fehlt. Ein Klick auf einen Eintrag bringt dich direkt dorthin.'),
        ('bild', '07-pruefung.jpg', 'Flow-Prüfung mit zwei offenen Punkten', P((832, 10, 36, 36), (401, 129, 478, 132))),
        ('schritt', 8, 'Tags neu auswählen', f'Bei uns fehlen nur noch die zwei Tags. Der Name steht zwar schon da, zählt aber noch nicht. Klicke den Tag in der Liste einmal an, dann wird er abgewählt, und <b>noch einmal</b>, dann ist er richtig ausgewählt. Klicke auf {ui("Speichern")}. Der Eintrag verschwindet aus der Prüfliste.'),
        ('bild', '08-tag.jpg', 'Tag Neue Anfrage neu auswählen', P((930, 112, 148, 50), (925, 358, 170, 40), (1095, 664, 170, 40))),
        ('schritt', 9, 'Opt-in-Liste in jeder E-Mail wählen', f'<b>Der wichtigste Handgriff.</b> Die Prüfliste ist jetzt grün, trotzdem fehlt noch etwas: In den vier E-Mails ist keine Opt-in-Liste gewählt. Klicke jede E-Mail an, wähle bei <b>Opt-in-Liste</b> dieselbe Liste wie im Auslöser und klicke auf {ui("Speichern")}.'),
        ('bild', '09-liste.jpg', 'Opt-in-Liste General in der E-Mail auswählen', P((925, 526, 320, 40), (1095, 664, 170, 40))),
        ('schritt', 10, 'Texte zu deinen machen', 'Lies dabei gleich die Texte. Klingt das nach dir? Ändere sie direkt im Feld. Die Platzhalter in geschweiften Klammern lässt du stehen: Daraus werden später der Vorname und dein Buchungslink. Achte auf Versprechen, die nicht stimmen.'),
        ('bild', '10-text.jpg', 'Von der KI geschriebene Danke-E-Mail', P((925, 266, 320, 317))),
        ('schritt', 11, 'Vieles auf einmal ändern lassen', f'Willst du überall dasselbe ändern, klickst du oben auf das <b>Sternchen</b> und schreibst es der KI in einem Satz. Zum Beispiel: „Schreibe in allen Texten Atemraum statt Sonnenhof.“ Danach wieder {ui("Übernehmen")}. So kannst du auch Schritte ergänzen oder Wartezeiten ändern.'),
        ('bild', '11-nachbessern.jpg', 'Änderungswunsch an die KI in einem Satz', P((873, 532, 395, 154), (1072, 10, 36, 36))),
        ('schritt', 12, 'Als Entwurf speichern', f'Klicke auf den Pfeil neben dem Speichern-Symbol und auf {ui("Als Entwurf speichern")}. Mach das bald: Schließt du die Seite vorher, ist der Ablauf weg. Danach fährst du mit der Maus über den Namen oben links und gibst ihm über den Stift einen klaren Namen.'),
        ('bild', '12-speichern.jpg', 'Als Entwurf speichern', P((1014, 60, 252, 40), (1234, 8, 34, 40))),
        ('schritt', 13, 'Testlauf starten', f'Klicke oben auf den <b>Glaskolben</b>, wähle einen Kontakt und klicke auf {ui("Run test")}. Es wird nichts verschickt, und die Wartezeiten werden übersprungen.'),
        ('bild', '13-test.jpg', 'Testlauf mit Ergebnisliste', P((781, 313, 468, 40), (781, 401, 468, 319))),
        ('schritt', 14, 'Ergebnis lesen', f'Scrolle ganz nach unten. Unser Testkontakt hat keinen Termin gebucht und geht deshalb den ganzen Weg bis zur Aufgabe „Persönlich anrufen“. Du siehst jede E-Mail mit echtem Namen und echtem Link. Passt alles, schaltest du ihn über {ui("Save &amp; Publish Live")} ein.'),
        ('bild', '14-ergebnis.jpg', 'Testergebnis bis zum letzten Schritt', P((781, 238, 468, 286), (781, 590, 468, 52))),
        ('hinweis', '<b>Damit die Prüfungen funktionieren,</b> muss jemand den Tag „Erstgespräch gebucht“ setzen, sobald ein Termin gebucht wird. Das macht eine zweite, winzige Automatisierung mit nur zwei Schritten. Wie sie geht, steht unter <a href="../anfrage-komplett/">Neue Anfrage komplett automatisieren, Schritt 12 und 13</a>. Du kannst auch sie von der KI bauen lassen.'),
        kasten('Wenn ein Termin im Kalender "[Kalender]" gebucht wird: Tag "Erstgespräch gebucht" beim Kontakt hinzufügen.'),
    ],
    faq=[
        ('Kommt bei mir genau dasselbe heraus?', 'Nicht ganz. Die KI baut jedes Mal ein wenig anders, mal mit einem Schritt mehr, mal mit anderen Texten. Der Aufbau bleibt gleich, wenn du nummerierte Schritte vorgibst.'),
        ('Wo landet die Aufgabe „Persönlich anrufen“?', 'Als Ticket auf deinem Ticket-Board. Welches Board es ist, siehst du, wenn du den Schritt anklickst. Mehr dazu: <a href="../ticket-ueberblick/">Ticketing im Überblick</a>.'),
        ('Ich habe keine SMS eingerichtet.', 'Schreib im Auftrag statt „SMS“ einfach „E-Mail“. SMS brauchen eine eigene Nummer und kosten Guthaben.'),
        ('Kostet das Bauen mit KI etwas?', 'Unter der Antwort siehst du, wie viele Tokens verbraucht wurden. Wie sie abgerechnet werden, hängt von deinem Tarif ab.'),
        ('Reicht das grüne Häkchen als Prüfung?', 'Nein. Es zeigt, dass alles verbunden ist. Eine fehlende Opt-in-Liste in einer E-Mail meldet es nicht. Deshalb jeden Schritt einmal anklicken und immer testen.'),
    ],
    weiter=[('anfrage-komplett/', 'Gehört dazu', 'Neue Anfrage komplett automatisieren'), ('automatisierung-testen/', 'Passt dazu', 'Automatisierung testen')],
))

if __name__ == '__main__':
    for a in ARTIKEL: bauen(a, WURZEL)
