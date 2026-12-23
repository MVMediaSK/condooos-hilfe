"""Kategorie „Sites“: Vertiefung zu Webinaren, Kursen und Communitys.
Neu bauen: python3 werkzeug/sites_vertiefung.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='webseiten', kat_name='Sites')
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: Webseiten › {b}', 'Für alle Nutzer']
WEB = f'Klicke links auf {ui("Webseiten")} und oben auf {ui("Webinare")}. '
W_SPEICHERN = (556, 175, 182, 40)
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='webinar-anmeldeseite', kurz='Webinar-Anmeldeseite',
    seitentitel='Anmeldeseite für dein Webinar gestalten – condooOS',
    titel='Die <span>Anmeldeseite</span> für dein Webinar',
    beschreibung='So füllst du in condooOS die Anmeldeseite deines Webinars: Titelbild, Host, Agenda, häufige Fragen, Platzlimit mit Warteliste und Text für Google.',
    lead='Zu jedem Webinar gibt dir condooOS eine fertige Anmeldeseite in deinen Farben. Du musst nichts bauen, sondern nur ausfüllen. Hier siehst du, welche Felder es gibt und was hineingehört.',
    pills=pills(6, 'Webinare'),
    inhalt=[
        ('schritt', 1, 'Webinar öffnen', WEB + 'Klicke bei deinem Webinar rechts auf den <b>Stift</b>. Du hast noch keins? Dann starte mit <a href="../webinar-erstellen/">Ein Webinar erstellen</a>.'),
        ('bild', '01-liste.jpg', 'Webinar-Liste mit dem Stift zum Bearbeiten', P((1136, 306, 32, 32))),
        ('schritt', 2, 'Reiter Landingpage', f'Klicke oben auf {ui("Landingpage")}. Mit {ui("Öffentliche Seite anzeigen")} schaust du dir die Seite an. Dein Logo und deine Farben sind schon drin.'),
        ('bild', '02-landingpage.jpg', 'Reiter Landingpage mit den Knöpfen zur öffentlichen Seite', P((611, 258, 155, 37), (526, 358, 197, 32))),
        ('schritt', 3, 'Titelbild und Host', 'Scrolle nach unten. Trage die Adresse deines <b>Titelbilds</b> ein. Darunter stellst du die Person vor, die das Webinar hält: Name, Rolle, Foto und zwei, drei Sätze. Schreib hinein, warum man dieser Person zuhören sollte.'),
        ('bild', '03-host.jpg', 'Felder für Titelbild, Name, Rolle, Foto und Vorstellung', P((304, 437, 288, 40), (304, 361, 592, 40), (608, 437, 288, 40), (304, 589, 592, 64))),
        ('schritt', 4, 'Agenda', f'Klicke auf {ui("Eintrag hinzufügen")} und schreibe in Stichpunkten auf, was die Teilnehmer erfahren. Drei bis fünf Punkte reichen. Schreib vom Nutzen her: „Drei Übungen zum Einschlafen“ zieht mehr als „Teil 2: Praxis“.'),
        ('bild', '04-agenda.jpg', 'Agenda mit drei Einträgen', P((741, 325, 155, 32), (317, 382, 526, 88))),
        ('schritt', 5, 'Fragen und Antworten', 'Hier nimmst du Zweifel weg, bevor sich jemand dagegen entscheidet. Typische Fragen: Kostet das etwas? Gibt es eine Aufzeichnung? Brauche ich eine Kamera?'),
        ('bild', '05-fragen.jpg', 'Frage und Antwort auf der Anmeldeseite', P((741, 329, 155, 32), (317, 386, 526, 40), (317, 434, 526, 64))),
        ('schritt', 6, 'Knopf, Platzlimit und Google', 'Bei <b>Platzlimit</b> begrenzt du die Teilnehmerzahl, 0 bedeutet unbegrenzt. Mit der <b>Warteliste</b> können sich Leute auch dann noch eintragen, wenn alles voll ist. Der <b>SEO-Titel</b> und die <b>SEO-Beschreibung</b> sind der Text, der bei Google steht.'),
        ('bild', '06-knopf.jpg', 'Felder für Knopf, Platzlimit, Warteliste und SEO', P((304, 419, 288, 40), (851, 420, 32, 18), (304, 508, 592, 40), (304, 584, 592, 64))),
        ('schritt', 7, 'Speichern und veröffentlichen', f'Klicke oben auf {ui("Änderungen speichern")} und dann auf {ui("Seite veröffentlichen")}. Erst danach können sich Leute anmelden. Den Link kopierst du rechts und verschickst ihn. Mit dem <b>Einbettungscode</b> darunter setzt du die Anmeldung auf deine eigene Website.'),
        ('bild', '07-teilen.jpg', 'Speichern, veröffentlichen und Einbettungscode kopieren', P((731, 358, 165, 32), W_SPEICHERN, (790, 652, 93, 32))),
        ('hinweis', 'Ist die Seite einmal veröffentlicht, geht jede spätere Änderung beim Speichern <b>sofort online</b>. Lies also vor dem Speichern noch einmal drüber.'),
    ],
    faq=[
        ('Wo bekomme ich die Adresse für mein Bild her?', 'Lade das Bild in deine <b>Medien</b> hoch und kopiere dort den Link.'),
        ('Muss ich alle Felder ausfüllen?', 'Nein. Wichtig sind ein gutes Bild, der Name des Hosts und eine kurze Agenda. Den Rest kannst du später ergänzen.'),
        ('Ist das Platzlimit sinnvoll?', 'Nur wenn die Plätze wirklich begrenzt sind, zum Beispiel weil du auf jede Frage eingehen willst. Erfundene Knappheit kostet Vertrauen.'),
    ],
    weiter=[('webinar-angebot/', 'Nächster Schritt', 'Im Webinar verkaufen'), ('webinar-automatisch/', 'Ohne Live-Auftritt', 'Automatisiertes Webinar')],
))

ARTIKEL.append(dict(K,
    ordner='webinar-angebot', kurz='Im Webinar verkaufen',
    seitentitel='Im Webinar verkaufen: Angebot einblenden – condooOS',
    titel='Im Webinar <span>verkaufen</span>',
    beschreibung='So blendest du in condooOS während des Webinars ein Angebot ein: Produkt wählen, Knopf beschriften und festlegen, ob du es selbst zeigst oder condooOS es zu einer festen Zeit einblendet.',
    lead='Du erzählst von deinem Kurs, und genau in diesem Moment erscheint beim Zuschauer ein Banner mit Preis und Knopf. Das bereitest du vor dem Webinar in Ruhe vor.',
    pills=pills(5, 'Webinare'),
    inhalt=[
        ('schritt', 1, 'Neues Angebot anlegen', WEB + f'Öffne dein Webinar mit dem <b>Stift</b>. Im Reiter {ui("Angebote")} klickst du auf {ui("Neues Angebot")}.'),
        ('bild', '01-leer.jpg', 'Reiter Angebote mit dem Knopf Neues Angebot', P((304, 418, 132, 32), (770, 258, 155, 37))),
        ('schritt', 2, 'Produkt wählen', 'Wähle dein Produkt aus. Name, Beschreibung, Bild und Preis übernimmt condooOS automatisch. Du kannst alles überschreiben, zum Beispiel mit einem kürzeren Titel für das Webinar. Das Produkt selbst ändert sich dadurch nicht.'),
        ('bild', '02-produkt.jpg', 'Ausgewähltes Produkt mit Angebotstitel und Beschreibung', P((304, 432, 592, 40), (304, 531, 592, 40), (304, 607, 592, 64))),
        ('schritt', 3, 'Knopf und Darstellung', 'Schreib auf den Knopf, was passiert, zum Beispiel „Platz sichern“. Bei <b>Button-Link</b> trägst du die Adresse deiner Bestellseite ein. Unter <b>Anzeigen als</b> wählst du, wo das Angebot erscheint: als Banner unten, als Karte im Chat oder beides.'),
        ('bild', '03-knopf.jpg', 'Beschriftung, Link und Darstellung des Angebots', P((304, 333, 288, 40), (608, 333, 288, 40), (304, 409, 288, 40), (608, 409, 288, 40))),
        ('html', '''  <h2>Wann soll das Angebot erscheinen?</h2>
  <ul>
    <li><b>Host veröffentlicht es:</b> Du klickst im Host-Raum selbst, wenn der Moment passt. Das ist bei Live-Webinaren meist die beste Wahl, denn man redet selten genau nach Plan.</li>
    <li><b>Geplant:</b> condooOS blendet es zu einer festen Zeit ein. Ideal für <a href="../webinar-automatisch/">automatisierte Webinare</a>, weil du dort sekundengenau weißt, wann du was sagst.</li>
  </ul>'''),
        ('schritt', 4, 'Zeitpunkt planen', 'Wähle bei <b>Wann</b> die Einstellung „Geplant“. Jetzt trägst du ein, wie viele <b>Sekunden nach dem Start</b> das Angebot kommt. Rechne Minuten mal 60: Nach 30 Minuten sind es 1800. Darunter legst du fest, wie lange es sichtbar bleibt, hier 15 Minuten.'),
        ('bild', '04-geplant.jpg', 'Angebot erscheint 1800 Sekunden nach Beginn und bleibt 15 Minuten', P((304, 485, 288, 40), (608, 409, 288, 40), (304, 610, 592, 40))),
        ('hinweis', 'Trägst du zusätzlich eine <b>genaue Uhrzeit</b> ein, gilt nur diese. Lass das Feld also leer, wenn du mit Sekunden arbeitest.'),
        ('schritt', 5, 'Farben und speichern', f'Unter <b>Stil</b> passt du die Farben an deine Marke an. Lass den Schalter {ui("Zuschauer können das Banner ausblenden")} an, sonst verdeckt es dauerhaft das Bild. Dann {ui("Änderungen speichern")}.'),
        ('bild', '05-stil.jpg', 'Farben des Banners und Speichern-Knopf', P((730, 558, 166, 40), (317, 463, 566, 36), (851, 511, 32, 18))),
        ('tipp', 'Klicke vor dem Webinar einmal selbst auf den Link deiner Bestellseite. Ein kaputter Link fällt sonst erst auf, wenn alle zuschauen.'),
    ],
    faq=[
        ('Kann ich mehrere Angebote anlegen?', 'Ja. Lege für jedes Angebot einen eigenen Eintrag an. Zeig aber am besten immer nur eins auf einmal, sonst weiß der Zuschauer nicht, was er tun soll.'),
        ('Wo sehe ich, wie das Angebot lief?', 'Nach dem Webinar im Reiter <b>Analysen</b>.'),
        ('Mein Produkt steht nicht in der Liste.', 'Dann ist es noch nicht angelegt. Wie das geht, zeigt <a href="../produkt-anlegen/">Ein Produkt anlegen</a>.'),
    ],
    weiter=[('webinar-automatisch/', 'Passt dazu', 'Automatisiertes Webinar'), ('checkout-formular/', 'Für die Bestellseite', 'Checkout-Formular bauen')],
))

ARTIKEL.append(dict(K,
    ordner='webinar-automatisch', kurz='Automatisiertes Webinar',
    seitentitel='Automatisiertes Webinar mit fertigem Video einrichten – condooOS',
    titel='Ein <span>automatisiertes</span> Webinar einrichten',
    beschreibung='So läuft dein Webinar in condooOS von allein: Typ umstellen, Video auswählen, Startzeit festlegen und Hinweise im Chat zur passenden Zeit einblenden.',
    lead='Du nimmst dein Webinar einmal gut auf, und condooOS spielt es zum geplanten Termin ab. Du musst nicht dabei sein.',
    pills=pills(6, 'Webinare'),
    inhalt=[
        ('html', '''  <h2>Live oder automatisiert?</h2>
  <ul>
    <li><b>Live:</b> Du sprichst selbst, beantwortest Fragen und reagierst auf die Gruppe. Gut für neue Themen.</li>
    <li><b>Automatisiert:</b> Ein fertiges Video läuft zum Termin. Gut, wenn du dasselbe Webinar schon ein paarmal gehalten hast und weißt, dass es funktioniert.</li>
  </ul>'''),
        ('schritt', 1, 'Typ umstellen', WEB + f'Öffne dein Webinar mit dem <b>Stift</b>. Scrolle im Reiter {ui("Details")} zu <b>Typ</b> und wähle {ui("Automatisiert")}.'),
        ('bild', '01-typ.jpg', 'Auswahl des Typs Automatisiert', P((316, 582, 568, 50), (292, 258, 155, 37))),
        ('schritt', 2, 'Start und Ende', 'Trage ein, wann das Video starten soll. Das Ende sollte zur Länge deines Videos passen. Der Knopf „Host-Raum“ verschwindet oben, denn den brauchst du jetzt nicht mehr.'),
        ('bild', '02-zeit.jpg', 'Startzeit und Endzeit des automatisierten Webinars', P((312, 471, 576, 44), (312, 554, 576, 44))),
        ('schritt', 3, 'Video auswählen', f'Im Reiter {ui("Stream")} steht jetzt „Replay-Video“. Klicke auf {ui("Video auswählen")}.'),
        ('bild', '03-stream.jpg', 'Reiter Stream mit dem Knopf Video auswählen', P((526, 596, 148, 40), (451, 258, 155, 37))),
        ('schritt', 4, 'Aus der Mediathek nehmen', f'Es öffnet sich deine Mediathek. Mit dem Filter {ui("Videos")} siehst du nur Videos. Ist deins noch nicht dabei, lädst du es mit {ui("Hochladen")} hoch. Danach klickst du es an.'),
        ('bild', '04-video.jpg', 'Mediathek mit Video-Filter und Hochladen', P((942, 265, 119, 40), (881, 201, 70, 30))),
        ('schritt', 5, 'Hinweise im Chat', f'Im Reiter {ui("Chat")} findest du <b>Zeitgesteuerter Chat</b>. Hier legst du Nachrichten an, die an einer bestimmten Stelle im Video erscheinen. Klicke auf {ui("Nachricht hinzufügen")}.'),
        ('bild', '05-chat.jpg', 'Zeitgesteuerter Chat mit dem Knopf Nachricht hinzufügen', P((329, 448, 172, 32), (1089, 258, 155, 37))),
        ('schritt', 6, 'Zeit und Text eintragen', f'Die Zeit schreibst du als Minuten und Sekunden: 2:30 heißt nach zweieinhalb Minuten. Als Name nimmst du dein Team. Dann den Text, zum Beispiel wo das Übungsblatt liegt. Zum Schluss {ui("Änderungen speichern")}.'),
        ('bild', '06-nachricht.jpg', 'Chat-Hinweis vom Team Atemraum nach 2 Minuten 30', P((341, 448, 96, 36), (445, 448, 366, 36), (341, 492, 518, 64))),
        ('hinweis', '<b>Bleib ehrlich.</b> Nutze den zeitgesteuerten Chat nur für Hinweise von dir und deinem Team. Erfundene Teilnehmer oder ein Video, das du als „live“ verkaufst, täuschen deine Kunden und können dir rechtlichen Ärger einbringen.'),
        ('tipp', 'Spiel dein Angebot genau dann ein, wenn du im Video darüber sprichst. Wie das geht, zeigt <a href="../webinar-angebot/">Im Webinar verkaufen</a>.'),
    ],
    faq=[
        ('Wer beantwortet Fragen, wenn ich nicht da bin?', 'Schreib im Chat-Hinweis, wohin man sich mit Fragen wenden kann, zum Beispiel an deine E-Mail-Adresse.'),
        ('Kann ich die Aufzeichnung eines Live-Webinars nehmen?', 'Ja. Liegt sie als Video in deiner Mediathek, wählst du sie hier einfach aus.'),
        ('Kann ich wieder auf live umstellen?', 'Ja, im Reiter Details über denselben Schalter. Mach das vor dem Termin.'),
    ],
    weiter=[('webinar-angebot/', 'Nächster Schritt', 'Im Webinar verkaufen'), ('webinar-anmeldeseite/', 'Passt dazu', 'Anmeldeseite gestalten')],
))

ARTIKEL.append(dict(K,
    ordner='kurs-lektion-gestalten', kurz='Lektionen gestalten',
    seitentitel='Kurs-Lektionen gestalten: Text, Bild, Video und Spalten – condooOS',
    titel='Kurs-Lektionen <span>schön gestalten</span>',
    beschreibung='So gestaltest du in condooOS die Lektionen deines Online-Kurses: Text und Video, weitere Bausteine, zwei oder drei Spalten nebeneinander und Lektionen mit externem Link.',
    lead='Eine gute Lektion ist mehr als ein Textblock. Mit Bausteinen und Spalten setzt du Bild und Erklärung nebeneinander, und deine Teilnehmer finden sich sofort zurecht.',
    pills=pills(6, 'Kurse'),
    inhalt=[
        ('schritt', 1, 'Lektion öffnen', f'Klicke links auf {ui("Webseiten")} und oben auf {ui("Kurse")}. Öffne deinen Kurs mit dem <b>Stift</b>. Klappe links das Modul auf und klicke auf die Lektion.'),
        ('bild', '01-lektion.jpg', 'Kurs-Builder mit aufgeklapptem Modul und Lektion', P((22, 255, 274, 35), (170, 202, 18, 18))),
        ('schritt', 2, 'Text und Video', f'Oben schreibst du deinen Text. Darunter fügst du dein Video ein: entweder als Link von YouTube, Vimeo oder Tella oder über {ui("Mediathek")} aus deinen eigenen Dateien.'),
        ('bild', '02-text-video.jpg', 'Textfeld und Videofeld der Lektion', P((444, 605, 591, 40), (444, 208, 702, 322), (1043, 609, 103, 32))),
        ('schritt', 3, 'Weitere Bausteine', 'Ganz unten steht eine Leiste mit allen Bausteinen. Ein Klick, und der Baustein wird unten angehängt. „Columns“ sind die Spalten, die schauen wir uns jetzt an.'),
        ('bild', '03-bausteine.jpg', 'Leiste mit Überschrift, Text, Bild, Video, Iframe und Columns', P((972, 526, 90, 32), (531, 526, 441, 32))),
        ('html', '''  <h2>Was macht welcher Baustein?</h2>
  <ul>
    <li><b>Überschrift:</b> gliedert lange Lektionen</li>
    <li><b>Text:</b> Erklärungen, Listen, Links</li>
    <li><b>Bild:</b> Fotos und Grafiken aus deinen Medien</li>
    <li><b>Video:</b> ein weiteres Video in derselben Lektion</li>
    <li><b>Iframe:</b> bettet eine andere Seite ein, zum Beispiel ein Formular</li>
    <li><b>Columns:</b> zwei oder drei Spalten nebeneinander</li>
  </ul>'''),
        ('schritt', 4, 'Spalten anlegen', 'Klicke auf „Columns“. Rechts oben im Baustein wählst du <b>2</b> oder <b>3</b> Spalten. Jede Spalte hat ihre eigenen kleinen Knöpfe, mit denen du sie füllst.'),
        ('bild', '04-spalten.jpg', 'Leerer Spalten-Baustein mit Auswahl 2 oder 3', P((1099, 477, 45, 28), (455, 569, 270, 50), (811, 569, 270, 50))),
        ('schritt', 5, 'Spalten füllen', 'In unserem Beispiel kommt links ein Bild der Übung hinein und rechts die Anleitung dazu. Am Computer steht beides nebeneinander. Auf dem Handy rutscht es automatisch untereinander, dort ist also auch die linke Spalte zuerst dran.'),
        ('bild', '05-gefuellt.jpg', 'Links ein Bildfeld, rechts ein Textfeld', P((455, 528, 323, 66), (812, 528, 323, 180))),
        ('schritt', 6, 'Lektion als Link', f'Liegt der Inhalt schon woanders, stelle oben den {ui("Typ")} auf „Link“ und trage die Adresse ein. Die Lektion öffnet dann diese Seite. Für normale Lektionen lässt du „Standard“ stehen.'),
        ('bild', '06-link.jpg', 'Lektion vom Typ Link mit Feld für die Adresse', P((687, 92, 106, 28), (828, 90, 201, 32))),
        ('schritt', 7, 'Status und speichern', f'Stelle die Lektion oben rechts auf „Veröffentlicht“, wenn sie fertig ist. Entwürfe sehen deine Teilnehmer nicht. Klicke danach auf {ui("Kurs speichern")}.'),
        ('bild', '07-status.jpg', 'Status der Lektion und Knopf Kurs speichern', P((1111, 15, 153, 40), (1099, 93, 150, 26))),
        ('tipp', 'Baue eine Lektion so, wie dir alle gefallen, und nimm dann das <b>Doppel-Symbol</b> neben dem Titel. Es kopiert die Lektion mitsamt Aufbau. Du tauschst nur noch die Inhalte.'),
    ],
    faq=[
        ('Wie lang sollte eine Lektion sein?', 'Lieber kurz. Fünf bis zehn Minuten und ein Thema pro Lektion lassen sich gut zwischendurch schaffen.'),
        ('Wofür ist das Symbol mit den zwei Pfeilen neben dem Titel?', 'Damit stellst du die Lektion auf volle Breite. Das lohnt sich bei großen Bildern oder drei Spalten.'),
        ('Wie sehe ich das Ergebnis?', 'Speichere und klicke oben auf <b>Vorschau</b>.'),
    ],
    weiter=[('kurs-fortschritt/', 'Nächster Schritt', 'Fortschritt der Teilnehmer sehen'), ('kurszugang-nach-kauf/', 'Verkaufen', 'Kurszugang nach dem Kauf')],
))

ARTIKEL.append(dict(K,
    ordner='kurs-fortschritt', kurz='Teilnehmer und Fortschritt',
    seitentitel='Kursteilnehmer und Fortschritt ansehen – condooOS',
    titel='Teilnehmer und <span>Fortschritt</span> im Blick',
    beschreibung='So siehst du in condooOS, wer deinen Kurs begonnen und abgeschlossen hat und wie viele aktive Mitglieder und Einnahmen dein Mitgliederbereich hat.',
    lead='Wer hat angefangen, wer ist fertig und wer hängt fest? condooOS zeigt dir das an zwei Stellen: beim Kurs und beim Mitgliederbereich.',
    pills=pills(4, 'Kurse'),
    inhalt=[
        ('schritt', 1, 'Fortschritt öffnen', f'Klicke links auf {ui("Webseiten")} und oben auf {ui("Kurse")}. Rechts neben deinem Kurs klickst du auf das <b>Diagramm-Symbol</b>.'),
        ('bild', '01-kursliste.jpg', 'Kursliste mit dem Symbol für den Fortschritt', P((1064, 290, 32, 32))),
        ('schritt', 2, 'Die vier Zahlen', 'Oben steht das Wichtigste auf einen Blick. In unserem Beispiel ist noch niemand angemeldet, deshalb steht überall eine Null.'),
        ('bild', '02-fortschritt.jpg', 'Vier Kennzahlen zum Kurs', P((664, 153, 592, 82))),
        ('html', '''  <ul>
    <li><b>Members:</b> wie viele Teilnehmer der Kurs hat</li>
    <li><b>Started:</b> wie viele davon angefangen haben</li>
    <li><b>Completed:</b> wie viele fertig sind</li>
    <li><b>Avg progress:</b> wie weit deine Teilnehmer im Durchschnitt sind</li>
  </ul>
  <p>Viele Mitglieder, aber wenige bei „Started“? Dann hilft eine freundliche Erinnerung per E-Mail. Viele fangen an, aber kaum einer wird fertig? Dann ist der Kurs an einer Stelle vermutlich zu lang oder zu schwer.</p>'''),
        ('schritt', 3, 'Einzelne Teilnehmer finden', f'Darunter suchst du nach einem Namen oder grenzt die Liste mit dem Filter ein. {ui("Refresh")} lädt den neuesten Stand.'),
        ('bild', '03-filter.jpg', 'Suche, Filter und Aktualisieren', P((664, 256, 397, 36), (1070, 256, 107, 36), (1186, 256, 70, 36))),
        ('schritt', 4, 'Zum Mitgliederbereich', f'Willst du auch Zahlungen sehen, wechsle oben zu {ui("Mitgliedschaften")} und klicke bei deinem Bereich auf den <b>Stift</b>.'),
        ('bild', '04-bereiche.jpg', 'Mitgliederbereich in der Liste mit Stift', P((1172, 290, 32, 32), (607, 15, 138, 32))),
        ('schritt', 5, 'Reiter Members', f'Klicke oben auf {ui("Members")}. Hier siehst du die Mitglieder, ihren Status und die Einnahmen. Mit den beiden Auswahlfeldern findest du zum Beispiel alle, deren Zahlung überfällig ist.'),
        ('bild', '05-members.jpg', 'Reiter Members mit Filtern und Kennzahlen', P((911, 158, 111, 32), (967, 219, 211, 36), (764, 310, 492, 98))),
        ('html', '''  <h2>Die englischen Begriffe erklärt</h2>
  <ul>
    <li><b>MRR:</b> was deine laufenden Abos zusammen pro Monat einbringen</li>
    <li><b>Revenue:</b> Umsatz der letzten 30 Tage</li>
    <li><b>New members:</b> neue Mitglieder in den letzten 30 Tagen</li>
    <li><b>Churn:</b> Anteil der Mitglieder, die gekündigt haben</li>
    <li><b>Trial:</b> in der Testphase</li>
    <li><b>Past due:</b> Zahlung überfällig</li>
    <li><b>No access:</b> kein Zugang</li>
  </ul>'''),
    ],
    faq=[
        ('Warum steht überall 0?', 'Dann hat noch niemand Zugang. Wie Käufer automatisch hineinkommen, zeigt <a href="../kurszugang-nach-kauf/">Kurszugang nach dem Kauf</a>.'),
        ('Wie oft sollte ich hineinschauen?', 'Einmal pro Woche reicht. Achte vor allem auf Leute, die nie angefangen haben. Die kündigen am ehesten.'),
    ],
    weiter=[('mitgliederbereich/', 'Grundlagen', 'Mitgliederbereich einrichten'), ('kurs-lektion-gestalten/', 'Passt dazu', 'Lektionen gestalten')],
))

COM = f'Klicke links auf {ui("Webseiten")} und oben auf {ui("Communitys")}. Beim Eintrag deiner Community klickst du rechts auf das <b>Zahnrad</b>.'

ARTIKEL.append(dict(K,
    ordner='community-premium', kurz='Bezahlte Community',
    seitentitel='Bezahlte Community mit Premium-Bereich einrichten – condooOS',
    titel='Eine <span>bezahlte Community</span> einrichten',
    beschreibung='So richtest du in condooOS einen Premium-Bereich in deiner Community ein: Stufe anlegen, Raum sperren und den Zugang über ein Produkt verkaufen.',
    lead='Der Austausch ist für alle offen, die Live-Übungen gibt es nur für zahlende Mitglieder. Dafür brauchst du drei Dinge: eine Stufe, einen gesperrten Raum und ein Produkt.',
    pills=pills(7, 'Communitys'),
    inhalt=[
        ('html', '''  <h2>So hängt alles zusammen</h2>
  <ul>
    <li><b>Die Stufe</b> ist der Schlüssel, zum Beispiel „Premium“.</li>
    <li><b>Der Raum</b> ist die Tür. Du stellst ein, welcher Schlüssel passt.</li>
    <li><b>Das Produkt</b> ist die Kasse. Wer es kauft, bekommt den Schlüssel automatisch.</li>
  </ul>'''),
        ('schritt', 1, 'Community verwalten', COM + ' Du hast noch keine? Dann starte mit <a href="../community-erstellen/">Eine Community aufbauen</a>.'),
        ('bild', '01-liste.jpg', 'Community-Liste mit dem Zahnrad', P((1172, 290, 32, 32))),
        ('schritt', 2, 'Stufe anlegen', f'Öffne den Reiter {ui("Stufen")}. Gib einen Namen ein und beschreibe, was Mitglieder bekommen. Die <b>Ebene</b> ist eine Zahl: Je höher, desto mehr darf man. Für die erste bezahlte Stufe nimmst du 1. Dann {ui("Stufe speichern")}.'),
        ('bild', '02-stufe.jpg', 'Neue Stufe Premium mit Ebene 1', P((312, 596, 127, 40), (816, 163, 99, 29), (312, 322, 426, 40), (312, 468, 207, 40))),
        ('hinweis', 'Im Feld unter der Farbe steht <code>[]</code>. Das ist eine Liste in Technik-Schreibweise. Du kannst sie einfach so stehen lassen.'),
        ('schritt', 3, 'Stufe prüfen', 'Rechts erscheint die neue Stufe. Willst du später etwas ändern, klickst du dort auf „Bearbeiten“.'),
        ('bild', '03-gespeichert.jpg', 'Gespeicherte Stufe Premium in der Liste', P((787, 275, 426, 49))),
        ('schritt', 4, 'Raum nur für zahlende Mitglieder', f'Wechsle zu {ui("Räume")} und klicke auf {ui("Raum hinzufügen")}. Gib einen Namen ein. Bei <b>Kanal-Datenschutz</b> wählst du „Premium“ und bei <b>Erforderliche Stufe</b> deine neue Stufe. Beides ist nötig.'),
        ('bild', '04-raum.jpg', 'Raum Live-Übungen nur für die Stufe Premium', P((764, 267, 481, 44), (764, 176, 481, 44), (764, 449, 481, 44), (1016, 648, 232, 40))),
        ('schritt', 5, 'Raum prüfen', 'Der neue Raum steht in der Liste. Die anderen Räume bleiben, wie sie sind. So können sich Interessenten erst einmal umsehen.'),
        ('bild', '05-raumliste.jpg', 'Raumliste mit dem Premium-Raum Live-Übungen', P((296, 500, 945, 65))),
        ('schritt', 6, 'Produkt anlegen', f'Jetzt die Kasse. Klicke links auf {ui("Zahlungen")}, oben auf {ui("Produkte")} und dann auf {ui("Neues Produkt")}. Trage Name und Preis ein. Für eine Mitgliedschaft passt meist ein monatlicher Preis. Danach öffnest du oben den Reiter {ui("Zugriff")}.'),
        ('bild', '06-produkt.jpg', 'Neues Produkt Premium-Mitgliedschaft', P((914, 159, 145, 29), (768, 283, 473, 40))),
        ('schritt', 7, 'Zugang verknüpfen', f'Klicke deine Community an <b>und</b> darunter bei „Community Tiers“ die Stufe Premium. Beide brauchen einen Haken. Dann {ui("Produkt erstellen")}.'),
        ('bild', '07-zugriff.jpg', 'Community und Stufe Premium am Produkt ausgewählt', P((768, 324, 473, 76), (768, 178, 473, 76), (1016, 640, 232, 48))),
        ('html', '''  <h2>Und wie kaufen die Leute?</h2>
  <p>Das Produkt setzt du in ein <a href="../checkout-formular/">Checkout-Formular</a>. Den Link dazu teilst du in deiner Community, auf deiner Website oder per E-Mail. Nach dem Kauf öffnet sich der Premium-Raum automatisch.</p>'''),
        ('tipp', 'Du willst jemandem den Zugang schenken? Ganz unten im Reiter „Stufen“ weist du Mitgliedern ihre Stufe auch von Hand zu.'),
    ],
    faq=[
        ('Kann ich mehrere Stufen anlegen?', 'Ja, zum Beispiel „Premium“ mit Ebene 1 und „VIP“ mit Ebene 2. Wer eine höhere Ebene hat, kommt auch in die Räume der niedrigeren.'),
        ('Muss die ganze Community kostenpflichtig sein?', 'Nein. Du entscheidest für jeden Raum einzeln.'),
        ('Kann ich einen vorhandenen Raum auf Premium umstellen?', 'Ja, bearbeite den Raum und ändere Datenschutz und Stufe. Sag deinen Mitgliedern vorher Bescheid, sonst stehen sie plötzlich vor verschlossener Tür.'),
    ],
    weiter=[('community-rollen/', 'Nächster Schritt', 'Rollen und Moderation'), ('checkout-formular/', 'Verkaufen', 'Checkout-Formular bauen')],
))

ARTIKEL.append(dict(K,
    ordner='community-rollen', kurz='Rollen und Moderation',
    seitentitel='Community: Rollen, Rechte und Moderation – condooOS',
    titel='Rollen und <span>Moderation</span> in der Community',
    beschreibung='So legst du in condooOS fest, wer in deiner Community was darf, erstellst eigene Rollen und gehst mit gemeldeten Beiträgen um.',
    lead='Sobald deine Community wächst, brauchst du Helfer und klare Regeln. Hier legst du fest, wer schreiben, anheften oder löschen darf, und kümmerst dich um gemeldete Beiträge.',
    pills=pills(5, 'Communitys'),
    inhalt=[
        ('schritt', 1, 'Community verwalten', COM),
        ('bild', '01-liste.jpg', 'Community-Liste mit dem Zahnrad', P((1172, 290, 32, 32))),
        ('schritt', 2, 'Die Rollen-Tabelle lesen', f'Öffne den Reiter {ui("Rollen")}. Links stehen die Rechte, oben die Rollen. Ein blauer Schalter heißt: Diese Rolle darf das.'),
        ('bild', '02-rollen.jpg', 'Tabelle mit Rollen und Rechten', P((611, 163, 98, 29), (295, 320, 937, 390))),
        ('html', '''  <h2>Die fünf fertigen Rollen</h2>
  <ul>
    <li><b>owner:</b> Inhaber, darf alles</li>
    <li><b>admin:</b> darf fast alles, nur keine Rollen verwalten</li>
    <li><b>moderator:</b> darf Beiträge von anderen anheften, bearbeiten und löschen</li>
    <li><b>member:</b> normales Mitglied, darf schreiben und kommentieren</li>
    <li><b>limited_member:</b> eingeschränkt, darf nur kommentieren</li>
  </ul>'''),
        ('schritt', 3, 'Eigene Rolle anlegen', f'Brauchst du etwas dazwischen, tippst du oben einen Namen ein, zum Beispiel „Kursleitung“, und klickst auf {ui("Rolle hinzufügen")}. Sie bekommt eine eigene Spalte in der Tabelle.'),
        ('bild', '03-neue-rolle.jpg', 'Feld für den neuen Rollennamen', P((1098, 262, 132, 40), (295, 262, 795, 40))),
        ('schritt', 4, 'Rechte einstellen und speichern', f'Schalte ein, was die Rolle darf. Sei mit „Jeden Beitrag löschen“ und „Mitglieder verwalten“ sparsam. Scrolle danach ganz nach unten und klicke auf {ui("Rollenberechtigungen speichern")}. Der Knopf oben rechts gehört zu den übrigen Einstellungen.'),
        ('bild', '04-rechte.jpg', 'Schalter für Bearbeiten und Löschen fremder Beiträge', P((1050, 478, 46, 72), (295, 478, 200, 72))),
        ('hinweis', 'Eigene Rollen gelten für <b>alle</b> Communitys in deinem Konto, nicht nur für diese eine.'),
        ('schritt', 5, 'Gemeldete Beiträge prüfen', f'Im Reiter {ui("Moderation")} landen Beiträge, die Mitglieder gemeldet haben. {ui("Aktualisieren")} lädt neue Meldungen. Du kannst einen Beitrag ausblenden oder löschen. Hier ist alles ruhig, es gibt keine offenen Berichte.'),
        ('bild', '05-moderation.jpg', 'Reiter Moderation ohne offene Berichte', P((1036, 163, 98, 29), (1139, 230, 98, 32), (295, 278, 945, 100))),
        ('html', '''  <h2>Ausblenden oder löschen?</h2>
  <ul>
    <li><b>Ausblenden</b> nimmt den Beitrag aus der Übersicht. Gut, wenn du erst mit der Person sprechen willst.</li>
    <li><b>Löschen</b> entfernt ihn. Gut bei Werbung und Beleidigungen.</li>
  </ul>'''),
        ('tipp', 'Schreib deine Regeln in einen Beitrag im Ankündigungsraum und hefte ihn an. Drei kurze Sätze reichen: freundlich bleiben, keine Werbung, nichts Privates weitergeben.'),
    ],
    faq=[
        ('Brauche ich von Anfang an Moderatoren?', 'Nein. Bis etwa hundert aktive Mitglieder schaffst du das meist gut selbst.'),
        ('Worin unterscheiden sich Rolle und Stufe?', 'Die <b>Rolle</b> bestimmt, was jemand tun darf. Die <b>Stufe</b> bestimmt, welche Räume jemand sehen darf. Mehr dazu unter <a href="../community-premium/">Bezahlte Community</a>.'),
    ],
    weiter=[('community-premium/', 'Passt dazu', 'Bezahlte Community'), ('community-erstellen/', 'Grundlagen', 'Eine Community aufbauen')],
))

ARTIKEL.append(dict(K,
    ordner='webseiten-ordnen', kurz='Webseiten in Ordnern sortieren',
    seitentitel='Webseiten und Funnels in Ordnern sortieren – condooOS',
    titel='Webseiten <span>in Ordnern sortieren</span>',
    beschreibung='So bringst du in condooOS Ordnung in deine Webseiten, Funnels und Kurse: Ordner anlegen, Rechte festlegen und Einträge verschieben.',
    lead='Mit der Zeit sammelt sich einiges an: Webseiten, Testseiten, Projekte für Kunden. Mit Ordnern findest du alles schnell wieder. Und du legst fest, wer welchen Ordner überhaupt sieht.',
    pills=pills(3, 'Webseiten'),
    inhalt=[
        ('schritt', 1, 'Neuen Ordner anlegen', f'Klicke links auf {ui("Webseiten")}. Oben rechts klickst du auf {ui("Neuer Ordner")}. Bei Funnels, Webinaren und Kursen gibt es denselben Knopf, dort geht alles genauso.'),
        ('bild', '01-liste.jpg', 'Webseiten-Liste mit dem Knopf Neuer Ordner', P((951, 80, 134, 40))),
        ('schritt', 2, 'Namen vergeben', 'Gib dem Ordner einen klaren Namen, zum Beispiel „Kundenprojekte“ oder „Archiv“.'),
        ('bild', '02-name.jpg', 'Name des neuen Ordners eingeben', P((764, 167, 492, 40))),
        ('schritt', 3, 'Rechte festlegen', f'Darunter steht, welche Rolle den Ordner sehen und bearbeiten darf. <b>Am Anfang ist nichts angehakt.</b> Lässt du es so, kommen deine Kollegen nicht hinein. Soll das ganze Team Zugriff haben, klicke auf {ui("Alle auswählen")}. Dann klickst du auf {ui("Ordner erstellen")}.'),
        ('bild', '03-rechte.jpg', 'Rechte der Rollen für den Ordner', P((1014, 648, 234, 40), (1178, 223, 78, 17), (764, 248, 492, 99))),
        ('schritt', 4, 'Webseiten auswählen', f'Dein Ordner steht jetzt in der Liste. Setze links einen <b>Haken</b> bei allen Webseiten, die hineinsollen. Darüber erscheint eine Leiste. Klicke dort auf {ui("Verschieben")}.'),
        ('bild', '04-auswahl.jpg', 'Zwei Webseiten ausgewählt und Knopf Verschieben', P((708, 239, 117, 28), (302, 385, 20, 20), (302, 483, 20, 20))),
        ('schritt', 5, 'Ziel wählen', f'Wähle bei <b>Zielordner</b> deinen Ordner aus und klicke auf {ui("Verschieben")}.'),
        ('bild', '05-ziel.jpg', 'Zielordner Kundenprojekte auswählen', P((723, 426, 105, 40), (453, 354, 375, 40))),
        ('schritt', 6, 'Ordner öffnen', f'Klicke auf den Ordner, dann siehst du seinen Inhalt. Über {ui("Stammverzeichnis")} oben kommst du zurück zur ganzen Liste. An deinen Webseiten selbst ändert sich nichts, auch die Adresse bleibt gleich.'),
        ('bild', '06-ordner.jpg', 'Geöffneter Ordner mit zwei Webseiten', P((296, 321, 945, 98), (291, 144, 320, 32))),
        ('tipp', 'Ein Ordner „Archiv“ ist besser als Löschen. Alte Seiten stören dort nicht, und du kannst sie später wieder hervorholen.'),
    ],
    faq=[
        ('Ist meine Webseite beim Verschieben kurz offline?', 'Nein. Der Ordner dient nur deiner Übersicht. Besucher merken davon nichts.'),
        ('Wie hole ich eine Webseite wieder aus dem Ordner?', 'Öffne den Ordner, hake die Webseite an und klicke auf <b>Verschieben</b>. Als Ziel wählst du „Root (kein Ordner)“.'),
        ('Mein Kollege sieht den Ordner nicht.', 'Dann fehlt seiner Rolle das Recht dafür. Bearbeite den Ordner und hake die Rolle an.'),
    ],
    weiter=[('webseite-bearbeiten/', 'Passt dazu', 'Seiten, Einstellungen &amp; Veröffentlichen'), ('seitenvorlage/', 'Zeit sparen', 'Seite als Vorlage speichern')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
