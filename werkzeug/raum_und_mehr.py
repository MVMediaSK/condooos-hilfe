"""Videocall führen, Webinar-Teilnehmer, Kontakttypen, Whiteboard."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(kat_id='kalender', kat_name='Kalender', ordner='besprechung-durchfuehren', kurz='Einen Videocall führen',
    seitentitel='Videocall mit Kunden führen: Beitritt, Warteraum, Bildschirm teilen – condooOS',
    titel='So führst du einen <span>Videocall</span> mit deinen Kunden',
    beschreibung='Raum betreten, Gäste hereinlassen, Bildschirm teilen, chatten und aufnehmen: der Besprechungsraum in condooOS Schritt für Schritt.',
    lead='Der Raum ist angelegt, gleich kommt dein Kunde. Hier siehst du, was dich im Call erwartet, was jeder Knopf macht und was dein Gast auf seinem Bildschirm sieht.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Kalender', 'Für alle Nutzer'],
    inhalt=[
        ('html', """  <p>Du hast noch keinen Raum? Dann lies zuerst <a href="../besprechungsraeume/">Videocalls mit Besprechungsräumen</a>. Für gebuchte Online-Termine legt condooOS den Raum von selbst an.</p>"""),
        ('schritt', 1, 'Den Raum betreten', f'Klicke links auf {ui("Kalender")} und oben auf {ui("Besprechungsräume")}. In der Zeile deines Raums klickst du auf das zweite Symbol, {ui("Beitreten")}. Das erste Symbol daneben kopiert den Link, den du deinem Gast schickst.'),
        ('bild', '01-liste.jpg', 'Liste der Besprechungsräume mit den Symbolen Link kopieren und Beitreten', P((1098, 307, 36, 36), (1062, 307, 36, 36))),
        ('schritt', 2, 'Vor dem Beitritt: Bild und Ton prüfen', f'Zuerst siehst nur du dich selbst. Schau, ob du gut im Bild bist. Unter dem Bild schaltest du Mikrofon und Kamera ein oder aus. Passt alles, klickst du auf {ui("Besprechung beitreten")}.'),
        ('bild', '02-vorraum.jpg', 'Vorschau vor dem Beitritt mit Kamerabild und Knopf Besprechung beitreten', P((881, 400, 358, 55), (353, 590, 54, 54), (425, 590, 54, 54))),
        ('schritt', 3, 'Kamera und Mikrofon wechseln', f'Hört man dich nicht oder zeigt die falsche Kamera? Klicke oben rechts auf das Zahnrad und wähle das richtige Gerät aus. Hier stellst du auch ein, ob ein kurzer Ton erklingt, wenn jemand dazukommt. Danach klickst du auf {ui("Schliessen")}.'),
        ('bild', '03-geraete.jpg', 'Medieneinstellungen mit Auswahl von Kamera und Mikrofon', P((441, 267, 398, 38), (441, 347, 398, 38), (718, 517, 121, 38))),
        ('schritt', 4, 'Das sieht dein Gast', f'Dein Gast klickt auf den Link, trägt seinen Namen und eine E-Mail-Adresse oder Telefonnummer ein und klickt auf {ui("Besprechung beitreten")}. Ein Programm oder ein condooOS-Konto braucht er nicht. Den oberen Knopf „Anmelden zum Hosten“ lässt er weg, der ist nur für dich.'),
        ('bild', '04-gast.jpg', 'Beitrittsseite aus Sicht des Gastes mit Name und E-Mail', P((860, 301, 400, 48), (860, 361, 400, 48), (860, 578, 400, 56))),
        ('schritt', 5, 'Gäste aus dem Warteraum hereinlassen', f'Ist der Warteraum an, sieht dein Gast zuerst „Warten auf den Host“. Bei dir im Raum erscheint sein Name. Mit {ui("Zulassen")} kommt er herein, mit {ui("Ablehnen")} nicht. Warten mehrere, nimmst du {ui("Alle zulassen")}.'),
        ('bild', '05-warten.jpg', 'Der Gast wartet, bis der Host ihn hereinlässt', P((384, 215, 512, 345),)),
        ('hinweis', '<b>Der Gast muss warten, bis du da bist.</b> Sei deshalb ein paar Minuten vor deinem Kunden im Raum. Ein geplanter Raum öffnet 10 Minuten vor Beginn und bleibt nach dem Ende noch 15 Minuten offen.'),
        ('schritt', 6, 'Die Knöpfe im Gespräch', 'Unten liegt deine Leiste. Links sind Mikrofon und Kamera. In der Mitte findest du von links nach rechts: Whiteboard, Bildschirm teilen, Chat und Einladungslink kopieren. Rechts in Rot beendest du die Besprechung.'),
        ('bild', '06-call.jpg', 'Videocall mit zwei Personen und der Leiste mit allen Knöpfen', P((192, 625, 896, 78), (207, 637, 132, 52), (494, 637, 232, 52))),
        ('schritt', 7, 'Bildschirm teilen', f'Klicke auf das Bildschirm-Symbol und wähle im Browser das Fenster aus. Dein Gast sieht es jetzt groß, eure Kamerabilder rutschen darunter. Mit dem Stift daneben kannst du auf dem geteilten Bild etwas einzeichnen. Ein zweiter Klick auf das Bildschirm-Symbol beendet das Teilen.'),
        ('bild', '07-teilen.jpg', 'Geteilte Präsentation im Videocall', P((586, 637, 52, 52), (524, 637, 52, 52), (22, 78, 1236, 416))),
        ('hinweis', '<b>Teile nur das eine Fenster, nicht den ganzen Bildschirm.</b> So sieht dein Kunde keine Nachrichten, die nebenbei hereinkommen.'),
        ('schritt', 8, 'Chat: Links und Notizen schicken', f'Über die Sprechblase öffnest du den Chat. Schreibe unten deine Nachricht und klicke auf den blauen Pfeil. Das ist praktisch für Links. <b>Der Chat wird nicht gespeichert.</b> Was wichtig ist, schickst du nach dem Call noch einmal per E-Mail.'),
        ('bild', '08-chat.jpg', 'Geöffneter Chat im Videocall', P((1212, 617, 40, 40), (893, 617, 311, 40))),
        ('schritt', 9, 'Gemeinsam etwas aufzeichnen', f'Das erste Symbol in der Mitte öffnet ein leeres Whiteboard. Darauf skizzierst du zum Beispiel einen Ablauf, und dein Gast sieht sofort mit. Am Anfang kann nur der Host zeichnen. Oben rechts am Whiteboard schließt du es wieder.'),
        ('bild', '09-whiteboard.jpg', 'Leeres Whiteboard im Videocall', P((494, 637, 52, 52), (1222, 74, 36, 36), (22, 120, 1236, 374))),
        ('html', """  <h2>Das Gespräch aufnehmen</h2>
  <p>Hast du beim Anlegen des Raums <span class="ui">Aufnahme erlauben</span> eingeschaltet, kannst du den Call als Host aufnehmen. Danach findest du die Aufzeichnung in der Liste der Besprechungsräume. Aus der Aufnahme kann condooOS auch einen Text und eine KI-Zusammenfassung mit wichtigen Punkten, Entscheidungen und Aufgaben erstellen.</p>"""),
        ('hinweis', '<b>Frage vor jeder Aufnahme um Erlaubnis</b>, und zwar alle, die dabei sind. Heimlich mitzuschneiden ist in Deutschland verboten. Ein Satz genügt: „Ist es für dich in Ordnung, wenn ich unser Gespräch aufnehme?“'),
        ('html', """  <h2>Sauber beenden</h2>
  <p>Klicke zum Schluss auf den roten Knopf <span class="ui">Besprechung beenden</span>. Bleibt der Raum für das nächste Treffen bestehen, kannst du denselben Link wieder benutzen.</p>"""),
        ('tipp', 'Probiere alles einmal mit dir selbst aus: Öffne den Raum am Computer und den Gast-Link auf deinem Handy, am besten mit Kopfhörern. So siehst du beide Seiten und bist im ersten echten Call ganz entspannt.'),
    ],
    faq=[
        ('Mein Gast sagt, er kommt nicht hinein.', 'Meistens wartet er im Warteraum, und du hast ihn noch nicht zugelassen. Sonst prüfe, ob der Raum schon offen ist: Geplante Räume öffnen erst 10 Minuten vor Beginn.'),
        ('Ich soll Name und E-Mail eingeben, obwohl es mein Raum ist.', 'Dann bist du in diesem Browser nicht in condooOS angemeldet. Klicke auf „Anmelden zum Hosten“ und öffne den Raum danach noch einmal über die Liste.'),
        ('Man hört mich nicht.', 'Schau zuerst, ob das Mikrofon unten durchgestrichen ist. Klicke dann auf das Zahnrad und wähle das richtige Mikrofon. Hilft das nicht, erlaube dem Browser in der Adresszeile den Zugriff.'),
        ('Geht das auch am Handy?', 'Ja, dein Gast öffnet den Link einfach im Browser. Für dich als Host ist ein Computer bequemer, vor allem wenn du etwas zeigen willst.'),
        ('Wie viele Personen passen hinein?', 'Bis zu 10, dich mitgezählt. Für mehr Zuschauer nimmst du ein <a href="../webinar-erstellen/">Webinar</a>.'),
        ('Kann ich den Raum mit einem Code schützen?', 'Ja. Beim Anlegen oder Bearbeiten kannst du einen Passcode mit 6 Ziffern festlegen. Schicke ihn getrennt vom Link.'),
    ],
    weiter=[('besprechungsraeume/', 'Davor', 'Besprechungsräume anlegen und teilen'), ('webinar-live-raum/', 'Für viele Zuschauer', 'Im Live-Webinar-Raum zurechtfinden')],
))

ARTIKEL.append(dict(kat_id='webseiten', kat_name='Sites', ordner='webinar-teilnehmer', kurz='Teilnehmer & Auswertung',
    seitentitel='Webinar-Teilnehmer verwalten und auswerten – condooOS',
    titel='Webinar-<span>Teilnehmer</span> verwalten und auswerten',
    beschreibung='Wer hat sich angemeldet, wer war da, wer hat wie lange zugesehen? So findest du es in condooOS heraus und machst etwas daraus.',
    lead='Das Webinar ist vorbei, aber jetzt kommt der wertvollste Teil: Wer war da, wer nicht, und wer hat dein Angebot angeklickt? Hier findest du die Zahlen und erfährst, was du damit machst.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Sites', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Die Teilnehmerliste öffnen', f'Klicke links auf {ui("Webseiten")} und oben auf {ui("Webinare")}. Öffne dein Webinar mit dem Stift und wechsle zum Reiter {ui("Chat")}. Etwas weiter unten steht die Zahl der Teilnehmer. Klicke dort auf {ui("Registrierungen verwalten")}.'),
        ('bild', '01-chat.jpg', 'Reiter Chat mit dem Knopf Registrierungen verwalten', P((726, 600, 162, 28), (1084, 162, 164, 28))),
        ('schritt', 2, 'Die Liste lesen', 'Hier erscheint jeder, der sich angemeldet hat: mit Name, E-Mail, Telefon und dem Zeitpunkt der Anmeldung. In der Spalte <b>Teilgenommen</b> siehst du, wer wirklich da war. War jemand anders dabei, zum Beispiel am Bildschirm eines Kollegen, kannst du das von Hand ändern. Im Beispiel ist die Liste noch leer.'),
        ('bild', '02-liste.jpg', 'Teilnehmerliste eines Webinars', P((282, 156, 964, 230), (870, 165, 100, 24))),
        ('schritt', 3, 'Jemanden von Hand eintragen', f'Hat sich jemand am Telefon angemeldet? Klicke auf {ui("Teilnehmer hinzufügen")}, trage den Namen und eine E-Mail-Adresse oder Telefonnummer ein und bestätige. Gibt es die Person schon in deinen Kontakten, wird sie verwendet. Sonst legt condooOS einen neuen Kontakt an.'),
        ('bild', '03-hinzufuegen.jpg', 'Fenster zum Hinzufügen eines Teilnehmers', P((706, 543, 164, 40), (399, 233, 482, 296))),
        ('hinweis', '<b>Trage nur Menschen ein, die das wirklich möchten.</b> Fremde Adressen aus einer Liste gehören hier nicht hinein, dafür brauchst du immer eine Zustimmung.'),
        ('schritt', 4, 'Die Auswertung öffnen', f'Gehe zurück zum Webinar und klicke auf {ui("Analysen")}. Oben stehen die wichtigsten Zahlen: Wie viele haben sich angemeldet, wie viele waren da, wie viele sind nicht erschienen, und wie lange wurde im Schnitt zugesehen. Fehlt etwas, klicke auf {ui("Aktualisieren")}.'),
        ('bild', '04-analysen.jpg', 'Reiter Analysen mit den Kennzahlen des Webinars', P((914, 162, 166, 28), (228, 348, 674, 70))),
        ('schritt', 5, 'Sehen, wo die Leute aussteigen', 'Unter <b>Wie weit Zuschauer gesehen haben</b> erkennst du, wann Zuschauer gehen. Verlassen dich viele im ersten Viertel, war der Anfang zu lang oder etwas anderes versprochen. Bleiben viele bis 75 Prozent und mehr, war dein Inhalt genau richtig.'),
        ('bild', '04-analysen.jpg', 'Verteilung, wie weit Zuschauer gesehen haben', P((228, 520, 674, 194),)),
        ('schritt', 6, 'Die Daten mitnehmen', f'Mit {ui("CSV exportieren")} lädst du die Zahlen als Tabelle herunter und öffnest sie zum Beispiel in Excel. Denselben Knopf gibt es auch in der Teilnehmerliste.'),
        ('bild', '04-analysen.jpg', 'Knopf CSV exportieren in den Analysen', P((344, 288, 112, 30),)),
        ('html', """  <h2>Was heißen die Zahlen?</h2>
  <ul>
    <li><b>Registrierungen:</b> So viele haben sich angemeldet.</li>
    <li><b>Teilgenommen:</b> So viele waren da. Es ist normal, dass ein guter Teil nicht erscheint.</li>
    <li><b>Durchschnittliche Wiedergabe:</b> So lange hat eine Person im Schnitt zugesehen.</li>
    <li><b>Wiederholungszuschauer:</b> So viele haben sich die Aufzeichnung angesehen.</li>
    <li><b>Angebotsleistung:</b> Zeigt pro Angebot, wie oft es zu sehen war und wie oft geklickt wurde. Das findest du weiter unten.</li>
  </ul>
  <h2>So machst du etwas daraus</h2>
  <ul>
    <li><b>Wer nicht da war,</b> bekommt am nächsten Tag die Aufzeichnung. Eine freundliche Nachricht genügt: „Schade, dass es nicht geklappt hat. Hier kannst du alles in Ruhe ansehen.“</li>
    <li><b>Wer da war,</b> bekommt ein Danke und den Link zu deinem Angebot.</li>
    <li><b>Wer viel gefragt hat,</b> bekommt am besten einen persönlichen Anruf.</li>
  </ul>
  <p>Schreib innerhalb von ein bis zwei Tagen, solange sich alle erinnern. Wie du eine E-Mail an eine Gruppe schickst, zeigt dir <a href="../newsletter-versenden/">Newsletter versenden</a>.</p>"""),
        ('tipp', 'Gib allen, die da waren, einen Tag, zum Beispiel „Webinar Schlaf 01/2027“. Dann findest du sie auch in einem Jahr wieder und kannst sie zum nächsten Thema einladen. Mehr dazu unter <a href="../tags-vergeben/">Tags vergeben</a>.'),
    ],
    faq=[
        ('Warum steht überall noch 0?', 'Die Zahlen erscheinen nach der ersten Anmeldung oder dem ersten Zuschauer. Klicke auf „Aktualisieren“, wenn das Webinar gerade erst vorbei ist.'),
        ('Was passiert, wenn ich eine Anmeldung entferne?', 'Nur die Anmeldung zu diesem Webinar verschwindet. Der Kontakt selbst bleibt erhalten.'),
        ('Sind Teilnehmer automatisch meine Kontakte?', 'Ja, wer sich anmeldet, erscheint auch in deinen Kontakten. Für Werbung per E-Mail brauchst du trotzdem eine Zustimmung, siehe <a href="../double-opt-in-einrichten/">Double-Opt-in einrichten</a>.'),
        ('„CSV exportieren“ ist blass.', 'Dann ist die Liste noch leer. Sobald sich jemand angemeldet hat, kannst du sie herunterladen.'),
    ],
    weiter=[('webinar-live-raum/', 'Davor', 'Im Live-Raum zurechtfinden'), ('webinar-automatisch/', 'Weiter nutzen', 'Ein Webinar automatisch laufen lassen')],
))

ARTIKEL.append(dict(kat_id='crm', kat_name='Kontakte', ordner='kontakttypen', kurz='Kontakttypen anlegen',
    seitentitel='Kontakttypen: Personen, Firmen und Lieferanten trennen – condooOS',
    titel='Mit <span>Kontakttypen</span> Kunden, Firmen und Lieferanten trennen',
    beschreibung='Lege eigene Kontakttypen an, bestimme ihre Felder und filtere deine Kontakte danach. Einfach erklärt am Beispiel Lieferant.',
    lead='Nicht jeder in deiner Kontaktliste ist ein Kunde. Mit Kontakttypen trennst du Personen, Firmen und zum Beispiel Lieferanten. Jeder Typ zeigt nur die Felder, die er wirklich braucht.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Kontakte', 'Für alle Nutzer'],
    inhalt=[
        ('html', """  <h2>Kontakttyp oder Tag?</h2>
  <p>Ein <b>Kontakttyp</b> sagt, <b>was</b> jemand ist: Person, Unternehmen, Lieferant. Jeder Kontakt hat genau einen. Ein <a href="../tags-vergeben/">Tag</a> sagt, was gerade auf jemanden zutrifft: „Interessiert an Yoga“ oder „Newsletter“. Davon kann es viele geben. Im Zweifel nimm einen Tag.</p>"""),
        ('schritt', 1, 'Kontakttypen öffnen', f'Klicke links auf {ui("Kontakte")} und oben auf {ui("Kontakttypen")}. „Person“ und „Unternehmen“ sind schon da. Für einen eigenen Typ klickst du auf {ui("Neuen Typ erstellen")}.'),
        ('bild', '01-liste.jpg', 'Liste der Kontakttypen', P((1077, 80, 172, 40), (430, 14, 117, 34))),
        ('schritt', 2, 'Name und Felder festlegen', f'Trage den Namen ein, hier „Lieferant“. Darunter hakst du die Felder an, die du brauchst. Bei einem Lieferanten ist das der Firmenname („Company Name“). E-Mail, Telefon und Adresse sind immer dabei. Dann klickst du auf {ui("Neuen Typ erstellen")}.'),
        ('bild', '02-neu.jpg', 'Neuer Kontakttyp Lieferant mit angehaktem Firmennamen', P((1016, 640, 232, 48), (764, 151, 481, 40), (770, 369, 463, 32))),
        ('hinweis', '<b>Achte auf die kleinen Schilder neben den Feldern.</b> „Alle Typen“ heißt: Das Feld erscheint überall. Hakst du so ein Feld hier an, gibt es das Feld <b>nur noch</b> bei diesem Typ. Lass es also ohne Häkchen, es ist trotzdem da. Den Knopf „Alle einschränken“ lässt du am besten ganz in Ruhe, er macht das mit allen Feldern auf einmal.'),
        ('schritt', 3, 'Einen Kontakt mit diesem Typ anlegen', f'Öffne {ui("Kontakte")} und klicke auf {ui("Neuer Kontakt")}. Ganz oben wählst du den {ui("Kontakttyp")} „Lieferant“. Siehst du den Unterschied? Vorname und Nachname sind weg, übrig bleibt der Firmenname. Fülle aus, was du weißt, und klicke auf {ui("Kontakt hinzufügen")}.'),
        ('bild', '03-kontakt.jpg', 'Neuer Kontakt mit dem Kontakttyp Lieferant', P((768, 175, 473, 40), (768, 347, 473, 40), (1016, 640, 232, 48))),
        ('schritt', 4, 'Nach dem Typ filtern', f'In der Kontaktliste klickst du rechts auf {ui("Filter")}. Bei {ui("Feld")} wählst du „Kontakttyp“, bei {ui("Wert")} „Lieferant“. Dann klickst du auf {ui("Ergebnisse aktualisieren")}.'),
        ('bild', '04-filter.jpg', 'Filter nach dem Kontakttyp Lieferant', P((621, 268, 607, 40), (621, 416, 607, 40), (939, 640, 301, 48))),
        ('schritt', 5, 'Nur noch die Lieferanten sehen', f'Jetzt steht nur noch in der Liste, was du suchst. Brauchst du die Ansicht öfter, gibst du ihr im Filter-Fenster unten einen Namen und klickst auf {ui("Als Filter speichern")}. Dann genügt beim nächsten Mal ein Klick.'),
        ('bild', '05-ergebnis.jpg', 'Kontaktliste, gefiltert nach Lieferanten', P((288, 290, 960, 50),)),
        ('schritt', 6, 'Einen Typ später ändern', f'Klicke in der Liste der Kontakttypen auf den Stift. Mit dem Stern machst du einen Typ zum Standard: Ihn bekommen alle neuen Kontakte, bei denen du nichts auswählst. „Person“ ist dafür meistens richtig.'),
        ('bild', '06-bearbeiten.jpg', 'Liste der Kontakttypen mit Stern und Stift', P((1174, 406, 28, 28), (1138, 406, 28, 28))),
        ('html', """  <h2>Kontakte miteinander verbinden</h2>
  <p>Öffnest du einen Typ mit dem Stift, gibt es oben den Reiter <span class="ui">Verwandte Kontakte</span>. Dort legst du Beziehungen fest, zum Beispiel „Ansprechpartner“: Ein Lieferant hat mehrere Personen. Das lohnt sich, wenn du viel mit Firmen arbeitest. Für den Anfang brauchst du es nicht.</p>"""),
        ('tipp', 'Lege nur Typen an, die sich wirklich unterscheiden. Drei bis vier reichen fast immer. „Kunde“ und „Interessent“ sind keine guten Typen, weil aus einem Interessenten ja ein Kunde wird. Dafür sind Tags oder eine <a href="../pipeline-anlegen/">Pipeline</a> besser.'),
    ],
    faq=[
        ('Kann ich bei vielen Kontakten auf einmal den Typ ändern?', 'Ja. Hake sie in der Kontaktliste an und wähle „Kontakttyp festlegen“. Wie das geht, steht unter <a href="../sammelaktionen/">Sammelaktionen</a>.'),
        ('Ein Feld ist bei meinen Kontakten verschwunden.', 'Wahrscheinlich wurde es auf einen anderen Typ beschränkt. Öffne diesen Typ mit dem Stift, nimm das Häkchen beim Feld weg und speichere. Ohne Häkchen bei irgendeinem Typ gilt es wieder für alle. Deine Eingaben gehen dabei nicht verloren.'),
        ('Kann ich „Person“ und „Unternehmen“ löschen?', 'Nein, die beiden gehören fest zu condooOS. Eigene Typen haben einen Papierkorb.'),
        ('Kann eine Automatisierung nur für einen Typ laufen?', 'Ja, einige Auslöser haben das Feld „Kontakttyp (optional)“. So bekommen Lieferanten nicht aus Versehen deine Begrüßung für Kunden.'),
    ],
    weiter=[('kontaktfelder-anlegen/', 'Passend dazu', 'Eigene Kontaktfelder anlegen'), ('smart-listen/', 'Als Nächstes', 'Filtern und Smart-Listen')],
))

ARTIKEL.append(dict(kat_id='dashboard', kat_name='Dashboard', ordner='whiteboard', kurz='Whiteboard',
    seitentitel='Das Whiteboard: Ideen und Abläufe aufzeichnen – condooOS',
    titel='Mit dem <span>Whiteboard</span> Ideen und Abläufe aufzeichnen',
    beschreibung='Zeichne Abläufe mit Kästen, Pfeilen und Text direkt in condooOS. Einfach erklärt, mit dem Trick für den Pfeil.',
    lead='Manches versteht man erst, wenn man es aufmalt. Das Whiteboard ist deine Tafel in condooOS: für Abläufe, Ideen und Planungen. Wir zeichnen zusammen ein kleines Beispiel.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Dashboard', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Whiteboard öffnen', f'Klicke links auf {ui("Dashboard")} und oben auf {ui("Whiteboard")}. Links oben steht der Name deiner Tafel. Klickst du darauf, siehst du alle deine Tafeln. Mit {ui("Neues Whiteboard")} legst du eine weitere an.'),
        ('bild', '01-menue.jpg', 'Menü mit allen Whiteboards', P((272, 62, 212, 36), (441, 14, 103, 34), (272, 203, 246, 32))),
        ('schritt', 2, 'Der Tafel einen Namen geben', f'Klicke im Menü auf die drei Punkte und dann auf {ui("Umbenennen")}. Trage einen Namen ein, zum Beispiel „Ablauf Kursstart“, und klicke auf {ui("Änderungen speichern")}.'),
        ('bild', '02-name.jpg', 'Whiteboard umbenennen', P((706, 412, 165, 40), (409, 340, 462, 40))),
        ('schritt', 3, 'Einen Kasten zeichnen', 'Klicke oben auf das Viereck. Halte dann die Maustaste gedrückt und ziehe auf der Fläche den Kasten auf. So funktionieren auch Kreis, Dreieck und der freie Stift.'),
        ('bild', '03-kasten.jpg', 'Aufgezogener Kasten auf dem Whiteboard', P((556, 60, 40, 40), (326, 276, 248, 108))),
        ('schritt', 4, 'Text hineinschreiben', 'Klicke oben auf das T und dann in den Kasten. Schreibe los, hier „Anmeldung“. Zum Abschließen klickst du einfach auf eine freie Stelle.'),
        ('bild', '04-text.jpg', 'Text Anmeldung im Kasten', P((820, 60, 40, 40), (378, 310, 140, 40))),
        ('schritt', 5, 'Kästen mit einem Pfeil verbinden', 'Zeichne einen zweiten Kasten. Für den Pfeil klickst du oben auf das Pfeil-Symbol. <b>Jetzt nicht ziehen, sondern zweimal klicken:</b> einmal, wo der Pfeil beginnt, und einmal, wo er enden soll.'),
        ('bild', '05-pfeil.jpg', 'Zwei Kästen, verbunden mit einem Pfeil', P((776, 60, 40, 40), (572, 312, 26, 36), (704, 312, 26, 36))),
        ('hinweis', '<b>Der Pfeil verschwindet wieder?</b> Dann hast du ihn gezogen, statt zweimal zu klicken. Er ist erst fertig, wenn du auch das Ende angeklickt hast. Bei der Linie links daneben machst du es genauso.'),
        ('schritt', 6, 'Farbe geben und verschieben', 'Klicke ganz links in der Leiste auf den Mauszeiger und dann auf den Rand eines Kastens. Mit dem zweiten Farbfeld füllst du ihn, mit dem ersten änderst du den Rahmen. Ausgewählte Teile kannst du auch an eine andere Stelle ziehen.'),
        ('bild', '06-farbe.jpg', 'Auswahl der Füllfarbe für einen Kasten', P((950, 66, 28, 28), (468, 60, 40, 40), (832, 166, 265, 152))),
        ('schritt', 7, 'Speichern', f'Dein Whiteboard speichert automatisch. Das erkennst du an der kleinen Wolke rechts in der Leiste. Siehst du sie nicht, schiebe die Leiste nach links. Mit {ui("Save")} speicherst du selbst, mit dem Symbol ganz rechts zeichnest du im Vollbild.'),
        ('bild', '07-speichern.jpg', 'Fertiges Whiteboard mit dem Knopf Save und der Wolke', P((1132, 60, 80, 40), (1064, 60, 40, 40), (1229, 60, 40, 40))),
        ('html', """  <h2>Wer darf das Whiteboard sehen?</h2>
  <p>Am Anfang kann es dein ganzes Team sehen. Möchtest du das ändern, klickst du im Menü auf die drei Punkte und dann auf <span class="ui">Berechtigungen</span>. Dort wählst du aus, welche Rollen oder Personen Zugriff haben. Das gilt nur für dein Team, deine Kunden sehen deine Whiteboards nicht.</p>
  <h2>Wofür du es gut brauchen kannst</h2>
  <ul>
    <li><b>Vor einer Automatisierung:</b> Male den Ablauf erst auf. Danach baust du ihn in der Hälfte der Zeit.</li>
    <li><b>Für neue Mitarbeiter:</b> Zeige auf einen Blick, was nach einer Anfrage passiert.</li>
    <li><b>Für dich selbst:</b> Sammle Ideen für dein nächstes Angebot.</li>
  </ul>"""),
        ('tipp', 'Im Videocall gibt es auch ein Whiteboard. Dort sieht dein Gast live zu, wie du zeichnest. Wie das geht, steht unter <a href="../besprechung-durchfuehren/">Einen Videocall führen</a>.'),
    ],
    faq=[
        ('Ich habe etwas falsch gemacht.', 'Rechts in der Leiste ist ein Pfeil nach links, damit machst du den letzten Schritt rückgängig. Einzelne Teile entfernst du mit dem Radiergummi.'),
        ('Was macht der rote Papierkorb in der Leiste?', 'Vorsicht: Er löscht <b>alles</b> auf der Tafel, nicht nur ein Teil. condooOS fragt vorher nach. Lies die Frage, bevor du bestätigst.'),
        ('Kann ich den Hintergrund ändern?', 'Ja, mit dem Symbol „Zeichenflächen-Hintergrund“ rechts neben den Farben. Du hast die Wahl zwischen Raster, Punkten und einfarbig.'),
        ('Was ist der Unterschied zu Flow Maps?', 'Auf dem Whiteboard malst du frei. <a href="../flow-maps/">Flow Maps</a> sind dafür gedacht, ganze Kundenwege mit fertigen Bausteinen zu planen.'),
    ],
    weiter=[('flow-maps/', 'Für größere Pläne', 'Flow Maps'), ('besprechung-durchfuehren/', 'Zusammen zeichnen', 'Einen Videocall führen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
