"""KI-Agenten in der Praxis: sechs Anleitungen an einem Beispiel-Agenten.
Neu bauen: python3 werkzeug/ki_praxis.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m: [f'⏱ ca. {m} Minuten', 'Bereich: KI-Agenten', 'Für alle Nutzer']
K = dict(kat_id='ki', kat_name='KI-Agenten')
SPEICHERN = (1060, 86, 189, 40)
ECHT = ('hinweis', '<b>Wichtig:</b> Im Test-Chat arbeitet der Agent mit echten Werkzeugen. Bucht er dort einen Termin oder legt er einen Kontakt an, stehen sie danach wirklich in deinem Konto. Teste deshalb mit einem erfundenen Namen und lösche die Testeinträge danach wieder.')
ARTIKEL = []

VORLAGE = '''DEINE ROLLE
Du bist [Name], der digitale Assistent von [Firma]. Sag gleich in der ersten Antwort, dass du ein KI-Assistent bist.

SO SPRICHST DU
Sag immer „du“, nie „Sie“, auch wenn der Kunde dich siezt. Schreib Deutsch und antworte in höchstens drei kurzen Sätzen. Stell immer nur eine Frage auf einmal.

DEINE AUFGABEN
1. Beantworte Fragen mit den Informationen aus der Wissensdatenbank.
2. [Zweite Aufgabe, zum Beispiel: Biete bei Interesse ein kostenloses Erstgespräch an.]

DEINE GRENZEN
Erfinde nichts, auch keine Begründungen. Nenne keine Preise, die nicht in der Wissensdatenbank stehen. Versprich keine Rabatte, Erstattungen oder Liefertermine.

WENN DU NICHT WEITERWEISST
Sag es ehrlich. Behaupte nie, dass du etwas weitergeleitet hast. Verweise auf [Telefonnummer], [Zeiten].'''

ARTIKEL.append(dict(K,
    ordner='ki-agent-anweisungen', kurz='Gute Anweisungen schreiben',
    seitentitel='Gute Anweisungen für deinen KI-Agenten schreiben – condooOS',
    titel='Gute Anweisungen für deinen <span>KI-Agenten</span>',
    beschreibung='So sagst du deinem KI-Agenten klar, was er tun soll und was nicht. Mit fertiger Vorlage zum Kopieren.',
    lead='Ein KI-Agent ist wie ein neuer Mitarbeiter am ersten Tag: freundlich und schlau, aber er kennt deine Regeln nicht. Je klarer du sie aufschreibst, desto besser arbeitet er. Hier bekommst du eine Vorlage zum Kopieren.',
    pills=pills(8),
    inhalt=[
        ('schritt', 1, 'Agenten öffnen', f'Klicke links auf {ui("KI-Agenten")} und bei deinem Agenten auf den <b>Stift</b>. Du hast noch keinen? Dann starte mit <a href="../ki-agent-erstellen/">Deinen ersten KI-Agenten erstellen</a>.'),
        ('bild', '01-liste.jpg', 'Liste der KI-Agenten mit Stift zum Bearbeiten', P((1172, 306, 32, 32))),
        ('schritt', 2, 'Name, Rolle und Ziel', 'Der <b>Name</b> ist für dich, damit du den Agenten wiederfindest. Die <b>Rolle</b> sagt, was er ist, z.&nbsp;B. Kundenservice. Beim <b>Ziel</b> reicht ein einziger Satz: Was soll am Ende eines guten Gesprächs passiert sein?'),
        ('bild', '02-rolle.jpg', 'Felder Name, Rolle und Ziel des Agenten', P((97, 398, 1141, 44), (97, 290, 558, 48), (680, 290, 558, 48))),
        ('schritt', 3, 'Anweisung in Abschnitte teilen', 'Schreib nicht einen langen Text, sondern kurze Abschnitte mit Überschrift. So behältst du selbst den Überblick und kannst später gezielt etwas ändern. Kopiere die Vorlage, füge sie in das große Feld ein und ersetze alles in eckigen Klammern.'),
        ('bild', '03-anweisung.jpg', 'Anweisung mit den Abschnitten Rolle, Sprache, Aufgaben und Grenzen', P((97, 283, 1141, 430))),
        kasten(VORLAGE),
        ('html', '  <p><b>Warum diese fünf Abschnitte?</b></p>\n  <ul>\n    <li><b>Deine Rolle:</b> Wer bist du, für wen sprichst du? Hier steht auch, dass er sich als KI zu erkennen gibt.</li>\n    <li><b>So sprichst du:</b> Du oder Sie, Sprache, Länge der Antworten. Ohne „höchstens drei Sätze“ schreibt er gern halbe Romane.</li>\n    <li><b>Deine Aufgaben:</b> nummeriert und in der Reihenfolge, in der er vorgehen soll.</li>\n    <li><b>Deine Grenzen:</b> was er nie tun darf. Das ist der wichtigste Teil.</li>\n    <li><b>Wenn du nicht weiterweißt:</b> ein klarer Ausweg, damit er nicht rät.</li>\n  </ul>'),
        ('schritt', 4, 'Grenzen und Ausweg festlegen', 'Nimm dir für diese beiden Abschnitte am meisten Zeit. Überlege: Was wäre peinlich oder teuer, wenn er es sagt? Genau das kommt in die Grenzen. Der Ausweg kann eine Telefonnummer sein oder ein Stichwort wie im Bild. Wie das geht, zeigt <a href="../ki-agent-uebergabe/">An einen Menschen übergeben</a>.'),
        ('bild', '04-grenzen.jpg', 'Abschnitte Deine Grenzen und Wenn du nicht weiterweißt', P((114, 369, 1110, 66), (114, 460, 1110, 90))),
        ('schritt', 5, 'Speichern und ausprobieren', f'Klicke auf {ui("Änderungen speichern")} und wechsle auf {ui("Agent testen")}. Stell die drei Fragen, die deine Kunden am häufigsten stellen. Dann eine, die er nicht wissen kann.'),
        ('bild', '05-speichern.jpg', 'Anweisung gespeichert', P(SPEICHERN, (1094, 175, 150, 36))),
        ('html', '  <p><b>So wird aus einer schwachen eine gute Anweisung:</b></p>\n  <ul>\n    <li>Statt „Antworte kurz“ besser: „Antworte in höchstens drei kurzen Sätzen.“</li>\n    <li>Statt „Duze die Kunden“ besser: „Sag immer du, nie Sie, auch wenn der Kunde dich siezt.“</li>\n    <li>Statt „Sei vorsichtig mit Preisen“ besser: „Nenne keine Preise, die nicht in der Wissensdatenbank stehen.“</li>\n    <li>Statt „Buche Termine“ besser: „Fasse alles zusammen und frage: Soll ich das so buchen? Buche erst nach einem klaren Ja.“</li>\n  </ul>'),
        ('tipp', 'Ändere immer nur eine Sache auf einmal und teste danach. So weißt du genau, welcher Satz geholfen hat.'),
    ],
    faq=[
        ('Wo schreibe ich Preise und Öffnungszeiten hin?', 'Nicht in die Anweisung, sondern in die <a href="../wissensdatenbank/">Wissensdatenbank</a>. Merke dir: Die Anweisung sagt, <b>wie</b> er arbeitet. Die Wissensdatenbank sagt, <b>was</b> er weiß.'),
        ('Muss ich sagen, dass es eine KI ist?', 'Ja, schreib es in die Anweisung. Menschen sollen wissen, dass sie mit einer KI schreiben. In der EU ist das für Chatbots auch gesetzlich vorgesehen. Und es wirkt ehrlicher.'),
        ('Wie lang darf die Anweisung sein?', 'So kurz wie möglich, so lang wie nötig. Unsere Vorlage passt auf eine halbe Seite. Je mehr Regeln du aufschreibst, desto eher widersprechen sich zwei davon.'),
        ('Hält sich der Agent immer an alles?', 'Meistens, aber nicht garantiert. Teste deshalb gründlich und lies am Anfang regelmäßig mit. Was er auf keinen Fall tun darf, schaltest du zusätzlich bei den <a href="../ki-agent-werkzeuge/">Werkzeugen</a> ab.'),
    ],
    weiter=[('ki-agent-kundenfragen/', 'Nächster Schritt', 'Kundenfragen beantworten lassen'),
            ('ki-agent-verbessern/', 'Passt dazu', 'Agent antwortet falsch?')],
))

WISSEN = '''Was kostet [Leistung]?
[Preis und was darin enthalten ist. Auch: Wofür gilt der Preis nicht?]

Wie weit fahrt ihr?
[Umkreis oder Orte]

Wie schnell bekomme ich einen Termin?
[Ehrliche Angabe]

Wie kann ich bezahlen?
[Zahlungsarten]

Kann ich absagen oder verschieben?
[Eure Regel]'''

ARTIKEL.append(dict(K,
    ordner='ki-agent-kundenfragen', kurz='Kundenfragen beantworten lassen',
    seitentitel='KI-Agent beantwortet Kundenfragen im Website-Chat – condooOS',
    titel='Kundenfragen im Chat <span>automatisch beantworten</span>',
    beschreibung='Dein KI-Agent beantwortet häufige Fragen im Website-Chat. So gibst du ihm das richtige Wissen und testest ihn.',
    lead='Was kostet das? Kommt ihr auch zu mir? Wann habt ihr offen? Diese Fragen kommen jeden Tag, auch abends um zehn. Dein KI-Agent kann sie beantworten, wenn du ihm die Antworten einmal aufschreibst.',
    pills=pills(8),
    inhalt=[
        ('schritt', 1, 'Häufige Fragen aufschreiben', f'Öffne deinen Agenten, wechsle auf {ui("Wissensdatenbank")} und klicke auf {ui("Wissensdatenbank erstellen")}. Wähle <b>Manueller Text</b> und gib einen Titel ein. Schreib die Fragen so auf, wie deine Kunden sie stellen, und direkt darunter die Antwort.'),
        ('bild', '01-wissen.jpg', 'Häufige Fragen und Antworten als Text eintragen', P((345, 325, 579, 258), (345, 243, 579, 40), (746, 615, 178, 40))),
        kasten(WISSEN),
        ('schritt', 2, 'Wissen prüfen', f'Nach dem Klick auf {ui("Zum Agenten hinzufügen")} steht der Eintrag in der Liste. Hast du mehrere, lies sie alle noch einmal durch. Steht in einem „30 Minuten“ und im anderen „45 Minuten“, weiß der Agent nicht, was stimmt.'),
        ('bild', '02-liste.jpg', 'Zwei Wissenseinträge beim Agenten', P((97, 452, 1152, 90), (97, 351, 1152, 88))),
        ('schritt', 3, 'Mit echten Fragen testen', f'Speichere und öffne {ui("Agent testen")}. Frag etwas, das er weiß, und dann etwas, das er <b>nicht</b> wissen kann. In unserem Beispiel gilt der Preis nur bis zwei Meter Höhe. Bei drei Metern rät der Agent nicht, sondern sagt es ehrlich und bietet ein Gespräch an.'),
        ('bild', '03-test.jpg', 'Agent sagt ehrlich, dass er für hohe Hecken keinen Preis kennt', P((114, 396, 446, 129), (320, 331, 319, 48))),
        ('schritt', 4, 'Website-Chat auswählen', f'Wechsle auf {ui("Kanäle")} und klicke deinen Website-Chat an. Er bekommt einen farbigen Rahmen. Klicke dann auf {ui("Änderungen speichern")}. Erst wenn du oben den Schalter <b>Agent offline</b> umlegst, antwortet er echten Besuchern.'),
        ('bild', '04-kanal.jpg', 'Website-Chat als Kanal des Agenten ausgewählt', P((97, 394, 370, 82), SPEICHERN, (530, 84, 160, 44))),
        ('hinweis', 'Bevor du ihn online schaltest: Deine Datenschutzerklärung sollte den Chat und den Einsatz von KI erwähnen. Und plane in den ersten Tagen Zeit ein, um die Gespräche im <a href="../posteingang-ueberblick/">Posteingang</a> mitzulesen.'),
        ('tipp', 'Schau in deine letzten E-Mails und Chats. Die zehn Fragen, die dort am häufigsten vorkommen, sind dein perfekter Start.'),
    ],
    faq=[
        ('Ich sehe keinen Website-Chat zur Auswahl. Was nun?', 'Dann musst du ihn zuerst als Kanal anlegen und auf deiner Website einbauen. Das zeigt <a href="../kanaele-verbinden/">Kanäle verbinden</a>.'),
        ('Kann er nur nach Feierabend antworten?', 'Ja. Im Reiter <b>Kanäle</b> stellst du unter <b>Availability</b> feste Zeiten ein. Wie das geht, steht in <a href="../ki-agent-erreichbarkeit/">Kanäle &amp; Erreichbarkeit</a>.'),
        ('Ein Preis hat sich geändert. Wo passe ich das an?', f'Oben unter {ui("Knowledge Bases")}. Klicke beim Eintrag auf den Stift, ändere den Text und speichere. Stell die Frage danach einmal im Test-Chat.'),
        ('Kann ich auch meine Website einlesen lassen?', 'Ja, mit <b>Website-URL</b>. Prüfe danach, ob alles Wichtige drinsteht. Für Preise und Regeln ist eine kurze Liste mit Frage und Antwort meist zuverlässiger.'),
    ],
    weiter=[('ki-agent-termine/', 'Nächster Schritt', 'Termine vom Agenten buchen lassen'),
            ('ki-agent-verbessern/', 'Passt dazu', 'Agent antwortet falsch?')],
))

TERMIN = '''DEINE AUFGABEN
1. Beantworte Fragen mit den Informationen aus der Wissensdatenbank.
2. Biete bei Interesse einen kostenlosen Beratungstermin an. Nutze dafür den Kalender „[Name deines Kalenders]“.
3. Prüfe zuerst, was frei ist, und nenne höchstens drei Zeiten.
4. Frag vor dem Buchen nach Vorname, Nachname, E-Mail und Telefonnummer.
5. Fasse dann alles zusammen und frage: „Soll ich das so buchen?“ Buche erst nach einem klaren Ja und jeden Termin nur einmal.'''

ARTIKEL.append(dict(K,
    ordner='ki-agent-termine', kurz='Termine buchen lassen',
    seitentitel='KI-Agent bucht Termine selbst – condooOS',
    titel='Der KI-Agent bucht <span>Termine für dich</span>',
    beschreibung='Dein KI-Agent sieht freie Zeiten im Kalender, schlägt sie vor und trägt den Termin nach einem klaren Ja selbst ein.',
    lead='Der Kunde fragt, der Agent schaut in deinen Kalender, schlägt drei Zeiten vor und trägt den Termin ein. Ohne Hin und Her und auch dann, wenn du gerade beim Kunden bist.',
    pills=pills(10),
    inhalt=[
        ('schritt', 1, 'Kalender-Werkzeuge einschalten', f'Öffne deinen Agenten und den Reiter {ui("Werkzeuge")}. Schalte unter <b>Kalender</b> drei Dinge ein: {ui("Kalender auflisten")}, {ui("Verfügbarkeit prüfen")} und {ui("Buchung erstellen")}. Setze darunter den Haken nur bei dem Kalender, den er benutzen darf.'),
        ('bild', '01-kalender.jpg', 'Drei Kalender-Werkzeuge an, beschränkt auf den Kalender Erstgespräch', P((106, 426, 1124, 50), (106, 231, 1124, 50), (106, 296, 1124, 50), (106, 534, 1124, 36))),
        ('schritt', 2, 'Kontakt-Werkzeuge einschalten', f'Zu jedem Termin gehört ein Kontakt. Schalte deshalb unter <b>Kontakte</b> auch {ui("Kontakte suchen")} und {ui("Kontakt erstellen")} ein. Den Schalter <b>Allow destructive actions</b> ganz oben lässt du aus.'),
        ('bild', '02-kontakte.jpg', 'Kontakt-Werkzeuge des Agenten', P((106, 524, 1124, 50), (106, 459, 1124, 50))),
        ('schritt', 3, 'Ablauf genau vorgeben', f'Wechsle auf {ui("Identität &amp; Prompt")} und schreib unter „Deine Aufgaben“, in welcher Reihenfolge er vorgehen soll. Der wichtigste Satz ist die Rückfrage vor dem Buchen. In unserem ersten Test ohne diesen Satz hat der Agent sofort gebucht, ohne noch einmal zu fragen.'),
        ('bild', '03-anweisung.jpg', 'Aufgaben für die Terminbuchung in der Anweisung', P((114, 438, 1110, 156), SPEICHERN)),
        kasten(TERMIN),
        ('schritt', 4, 'Nach einem Termin fragen', f'Speichere und öffne {ui("Agent testen")}. Schreib zum Beispiel: „Ich hätte gern einen Beratungstermin.“ Der Agent prüft den Kalender und nennt dir drei freie Zeiten.'),
        ('bild', '04-zeiten.jpg', 'Agent schlägt drei freie Zeiten vor', P((97, 238, 480, 90), (114, 628, 472, 44))),
        ('schritt', 5, 'Daten angeben und bestätigen', 'Such dir eine Zeit aus und gib einen Testnamen an. Der Agent fasst alles zusammen und fragt: „Soll ich das so buchen?“ Erst nach deinem Ja trägt er den Termin ein.'),
        ('bild', '05-zusammenfassung.jpg', 'Zusammenfassung mit der Frage Soll ich das so buchen', P((114, 516, 436, 94), (246, 453, 382, 48))),
        ('schritt', 6, 'Im Kalender nachsehen', f'Klicke links auf {ui("Kalender")} und oben auf {ui("Buchungen")}. Dort steht der Termin mit Name, Datum und Uhrzeit. Den Kontakt hat der Agent gleich mit angelegt.'),
        ('bild', '06-buchung.jpg', 'Neuer Termin in der Buchungsliste', P((544, 285, 704, 48), (428, 15, 102, 32))),
        ECHT,
        ('tipp', 'Prüfe, ob Kalender und Wissensdatenbank dasselbe sagen. Steht im Kalender „30 Minuten per Video“ und im Wissen „45 Minuten vor Ort“, verspricht der Agent etwas Falsches.'),
    ],
    faq=[
        ('Woher weiß er, wann ich Zeit habe?', 'Aus den Verfügbarkeiten deines Kalenders. Stimmen sie nicht, schlägt er falsche Zeiten vor. Prüfe sie am besten vorher.'),
        ('Kann er Termine auch verschieben oder absagen?', 'Dafür müsstest du ihm weitere Kalender-Werkzeuge freigeben. Wir empfehlen, erst mit dem Buchen zu starten. Für Änderungen gibst du deinen Kunden lieber einen Ansprechpartner.'),
        ('Was ist der Unterschied zum Buchungslink?', 'Beim <a href="../buchungskalender-erstellen/">Buchungslink</a> sucht sich der Kunde seine Zeit selbst auf einer Seite aus. Der Agent macht das im Gespräch und kann vorher noch Fragen beantworten. Beides geht nebeneinander.'),
        ('Kann ich nach der Buchung automatisch etwas verschicken?', 'Ja, mit einer Automatisierung, die bei einer neuen Buchung startet. Wie das geht, siehst du in <a href="../anfrage-komplett/">Neue Anfrage komplett automatisieren</a>.'),
    ],
    weiter=[('ki-agent-interessenten/', 'Nächster Schritt', 'Interessenten abfragen lassen'),
            ('ki-agent-uebergabe/', 'Passt dazu', 'An einen Menschen übergeben')],
))

ANFRAGE = '''WENN JEMAND EIN ANGEBOT MÖCHTE
Stell diese Fragen, eine nach der anderen:
1. Um welche Arbeit geht es?
2. Wie groß ist die Fläche oder wie lang ist die Hecke?
3. Bis wann soll es erledigt sein?
4. Wie heißt du, und wie erreichen wir dich per E-Mail und Telefon?
Lege danach den Kontakt an. Gibt es ihn schon, nimm den vorhandenen. Speichere alle Antworten als Notiz beim Kontakt. Die Notiz beginnt mit „Anfrage:“.'''

ARTIKEL.append(dict(K,
    ordner='ki-agent-interessenten', kurz='Interessenten abfragen lassen',
    seitentitel='KI-Agent fragt Interessenten ab und speichert die Antworten – condooOS',
    titel='Interessenten abfragen <span>und Antworten speichern</span>',
    beschreibung='Der KI-Agent stellt Interessenten deine wichtigsten Fragen, legt den Kontakt an und speichert die Antworten als Notiz.',
    lead='„Ich hätte gern ein Angebot.“ Schön, aber wofür genau? Dein KI-Agent fragt nach und schreibt alles beim Kontakt auf. Wenn du zurückrufst, weißt du schon Bescheid.',
    pills=pills(8),
    inhalt=[
        ('schritt', 1, 'Kontakt-Werkzeuge einschalten', f'Öffne deinen Agenten und den Reiter {ui("Werkzeuge")}. Schalte unter <b>Kontakte</b> diese vier ein: suchen, erstellen, aktualisieren und abrufen. So findet er bestehende Kontakte, legt neue an und kann Notizen dazuschreiben.'),
        ('bild', '01-werkzeuge.jpg', 'Vier Kontakt-Werkzeuge eingeschaltet', P((106, 524, 1124, 50), (106, 459, 1124, 50), (106, 589, 1124, 50), (106, 654, 1124, 50))),
        ('schritt', 2, 'Deine Fragen festlegen', f'Füge in {ui("Identität &amp; Prompt")} einen neuen Abschnitt ein. Schreib drei bis vier Fragen auf, nummeriert und in der richtigen Reihenfolge. Die Frage nach Name und Telefon kommt <b>zuletzt</b>. Danach steht, was mit den Antworten passieren soll.'),
        ('bild', '02-fragen.jpg', 'Abschnitt Wenn jemand ein Angebot möchte mit vier Fragen', P((114, 288, 1110, 158), SPEICHERN)),
        kasten(ANFRAGE),
        ('schritt', 3, 'Gespräch durchspielen', f'Speichere und öffne {ui("Agent testen")}. Schreib „Ich hätte gern ein Angebot“ und antworte wie ein Kunde. Achte darauf, dass er wirklich nur <b>eine</b> Frage auf einmal stellt. Alles andere fühlt sich an wie ein Formular.'),
        ('bild', '03-gespraech.jpg', 'Agent stellt eine Frage nach der anderen', P((114, 355, 446, 70), (114, 505, 446, 70), (114, 628, 472, 44))),
        ('schritt', 4, 'Kontaktdaten angeben', 'Zum Schluss fragt er nach Name, E-Mail und Telefon. Nimm einen erfundenen Namen. Der Agent bestätigt die Anfrage und kann gleich einen Termin anbieten.'),
        ('bild', '04-daten.jpg', 'Agent bestätigt die Anfrage und bietet ein Erstgespräch an', P((114, 517, 436, 90), (236, 453, 392, 48))),
        ('schritt', 5, 'Notiz beim Kontakt ansehen', f'Klicke links auf {ui("Kontakte")} und öffne den neuen Kontakt. In der Aktivität steht die Notiz mit allen Antworten: Arbeit, Größe, Wunschtermin und Kontaktdaten.'),
        ('bild', '05-notiz.jpg', 'Notiz mit allen Antworten beim neuen Kontakt', P((517, 189, 550, 193))),
        ECHT,
        ('hinweis', 'Der Agent kann im Moment Notizen und die normalen Felder wie Name, E-Mail und Telefon ausfüllen. <b>Tags</b> und eigene <b>Kontaktfelder</b> setzt er nicht selbst. Dafür nimmst du ein Formular oder eine <a href="../tags-vergeben/">Automatisierung</a>.'),
        ('tipp', 'Weniger ist mehr. Frag nur, was du für den Rückruf wirklich brauchst. Alles andere klärst du im Gespräch.'),
    ],
    faq=[
        ('Welche Fragen soll ich nehmen?', 'Drei reichen fast immer: Worum geht es? Wie groß oder wie viel? Bis wann? Passe sie an dein Geschäft an. Eine Coachin fragt zum Beispiel: Was möchtest du erreichen? Was hast du schon versucht? Wann möchtest du starten?'),
        ('Was ist, wenn es den Kontakt schon gibt?', 'Der Satz „Gibt es ihn schon, nimm den vorhandenen“ sorgt dafür, dass er zuerst sucht. Schau am Anfang trotzdem ab und zu nach, ob doppelte Kontakte entstanden sind.'),
        ('Was ist besser, Agent oder Formular?', 'Ein <a href="../formular-erstellen/">Formular</a> ist genauer und füllt auch eigene Felder. Der Agent ist persönlicher und beantwortet nebenbei Fragen. Für kurze Anfragen im Chat ist der Agent ideal.'),
        ('Wie erfahre ich von einer neuen Anfrage?', 'Du siehst sie im Posteingang und beim Kontakt. Wenn du zusätzlich eine Nachricht möchtest, baue eine kleine Automatisierung mit <b>Benachrichtigung senden</b>.'),
    ],
    weiter=[('ki-agent-uebergabe/', 'Nächster Schritt', 'An einen Menschen übergeben'),
            ('ki-agent-termine/', 'Passt dazu', 'Termine vom Agenten buchen lassen')],
))

STICHWORT = '''WENN DU NICHT WEITERWEISST
Sag es ehrlich. Behaupte nie, dass du etwas weitergeleitet hast. Biete an: „Schreib einfach das Wort MITARBEITER, dann übernimmt ein Mensch aus unserem Team.“
Schreibt der Kunde MITARBEITER, antworte nur: „Alles klar, ein Mensch aus unserem Team meldet sich hier im Chat.“'''

ARTIKEL.append(dict(K,
    ordner='ki-agent-uebergabe', kurz='An einen Menschen übergeben',
    seitentitel='KI-Agent übergibt an einen Menschen – condooOS',
    titel='Wenn die KI nicht weiterweiß: <span>an Menschen übergeben</span>',
    beschreibung='Der Kunde schreibt ein Stichwort, die KI hört auf und dein Team bekommt ein Ticket. So richtest du die Übergabe ein.',
    lead='Nichts ärgert Kunden mehr als ein Chatbot, aus dem man nicht herauskommt. Mit einem einfachen Stichwort holt sich jeder Kunde einen Menschen, und dein Team weiß sofort Bescheid.',
    pills=pills(10),
    inhalt=[
        ('html', '  <p><b>So funktioniert es:</b> Der Agent kann das Gespräch nicht selbst weitergeben. Er nennt dem Kunden deshalb ein Stichwort. Schreibt der Kunde dieses Wort, springt eine Automatisierung an. Sie beendet die KI, erstellt ein Ticket und sagt deinem Team Bescheid.</p>'),
        ('schritt', 1, 'Dem Agenten das Stichwort beibringen', f'Öffne deinen Agenten und ergänze in {ui("Identität &amp; Prompt")} den Abschnitt „Wenn du nicht weiterweißt“. Der Agent soll das Wort <b>MITARBEITER</b> von sich aus anbieten. Danach {ui("Änderungen speichern")}.'),
        ('bild', '01-stichwort.jpg', 'Abschnitt mit dem Stichwort MITARBEITER in der Anweisung', P((114, 460, 1110, 90), SPEICHERN)),
        kasten(STICHWORT),
        ('schritt', 2, 'Auslöser: Kunde schreibt das Stichwort', f'Lege unter {ui("Automatisierungen")} einen neuen Ablauf an. Wähle als Auslöser {ui("Customer Replied")}, das heißt: Kunde hat geantwortet. Stelle bei <b>Kanal</b> „Live chat“ ein und bei <b>Nachricht enthält</b> dein Stichwort. Klicke auf {ui("Speichern")}.'),
        ('bild', '02-ausloeser.jpg', 'Auslöser Customer Replied mit Live chat und Stichwort MITARBEITER', P((925, 402, 331, 40), (925, 318, 331, 40), (16, 276, 287, 42), (1095, 664, 170, 40))),
        ('schritt', 3, 'An Menschen übergeben', f'Füge aus {ui("Aktionen")} den Schritt {ui("An Menschen übergeben")} hinzu. Wähle, wer das Ticket bekommt, und stelle die <b>Priorität</b> auf „Hoch“. In die <b>interne Notiz</b> schreibst du, was dein Team tun soll. Der Kunde sieht sie nicht.'),
        ('bild', '03-uebergeben.jpg', 'Schritt An Menschen übergeben mit Priorität und interner Notiz', P((925, 522, 320, 78), (925, 246, 320, 40), (925, 430, 320, 40), (16, 276, 287, 42))),
        ('schritt', 4, 'Team benachrichtigen', f'Füge {ui("Benachrichtigung senden")} hinzu und wähle bei <b>Senden an</b> zum Beispiel „Alle mit Zugang“. Titel und Nachricht erscheinen als Hinweis in condooOS. Im Chat zählt jede Minute, deshalb lohnt sich dieser Schritt.'),
        ('bild', '04-benachrichtigung.jpg', 'Benachrichtigung an das Team', P((925, 558, 320, 78), (925, 310, 320, 40), (925, 426, 320, 40))),
        ('schritt', 5, 'Verbinden und live schalten', f'Verbinde die drei Kästen von oben nach unten, bis oben das grüne Häkchen erscheint. Klicke auf den Pfeil neben dem Speichern-Symbol und auf {ui("Save &amp; Publish Live")}.'),
        ('bild', '05-live.jpg', 'Fertiger Ablauf mit drei Kästen und Speichern-Menü', P((1014, 106, 252, 40), (476, 86, 328, 604), (1234, 8, 34, 40))),
        ('schritt', 6, 'Agent testen', f'Stell deinem Agenten im Reiter {ui("Agent testen")} eine Frage, die er nicht beantworten kann. Er sollte das Stichwort anbieten. Antworte mit MITARBEITER und prüfe, ob er kurz bestätigt und sonst nichts mehr schreibt.'),
        ('bild', '06-test.jpg', 'Agent bietet das Stichwort an und bestätigt die Übergabe', P((114, 435, 446, 70), (524, 371, 115, 48))),
        ('hinweis', 'Hier testest du nur, was der Agent <b>sagt</b>. Ob Ticket und Benachrichtigung ankommen, prüfst du nach dem Live-Schalten einmal selbst im Chat auf deiner Website: Schreib MITARBEITER und schau danach in deine Tickets.'),
        ('tipp', 'Außerhalb der Öffnungszeiten sitzt niemand am Chat. Lass den Agenten dann ehrlich sagen, wann sich jemand meldet, zum Beispiel: „Wir melden uns am nächsten Werktag ab 8 Uhr.“'),
    ],
    faq=[
        ('Wo finde ich das Ticket?', 'In deinen Tickets. Wie du sie bearbeitest und abschließt, zeigt <a href="../tickets-bearbeiten/">Tickets bearbeiten</a>.'),
        ('Geht das auch bei WhatsApp, SMS oder E-Mail?', 'Ja. Wähle beim Auslöser den passenden Kanal. Mit „Any channel“ gilt das Stichwort überall.'),
        ('Welches Stichwort ist gut?', 'Ein Wort, das leicht zu tippen ist und sonst selten vorkommt. MITARBEITER oder MENSCH funktionieren gut. Nimm nicht „Hilfe“, denn das schreiben viele auch bei ganz normalen Fragen.'),
        ('Kann der Agent nicht von allein übergeben?', 'Im Moment gibt es dafür kein eigenes Werkzeug beim Agenten. Der Weg über das Stichwort ist einfach und hat einen Vorteil: Der Kunde entscheidet selbst, wann er einen Menschen möchte.'),
    ],
    weiter=[('ki-agent-verbessern/', 'Nächster Schritt', 'Agent antwortet falsch?'),
            ('tickets-bearbeiten/', 'Passt dazu', 'Tickets bearbeiten')],
))

ARTIKEL.append(dict(K,
    ordner='ki-agent-verbessern', kurz='Agent antwortet falsch?',
    seitentitel='KI-Agent antwortet falsch: Ursache finden und verbessern – condooOS',
    titel='Agent antwortet falsch? <span>So wird er besser</span>',
    beschreibung='Der KI-Agent sagt etwas Falsches, siezt oder erfindet Dinge? So findest du die Ursache und behebst sie Schritt für Schritt.',
    lead='Kein Agent ist beim ersten Versuch perfekt. Die gute Nachricht: Fast jeder Fehler hat eine von drei Ursachen, und jede davon behebst du in wenigen Minuten.',
    pills=pills(7),
    inhalt=[
        ('html', '  <p><b>Die drei häufigsten Ursachen:</b></p>\n  <ul>\n    <li><b>Er weiß es nicht.</b> Falsche oder fehlende Fakten: Ergänze die Wissensdatenbank.</li>\n    <li><b>Er darf es nicht.</b> „Ich habe keinen Einblick in den Kalender“: Schalte das passende Werkzeug ein.</li>\n    <li><b>Es ist nicht klar genug gesagt.</b> Falscher Ton, zu lang, erfindet etwas: Schreib die Anweisung genauer.</li>\n  </ul>'),
        ('schritt', 1, 'Fehler nachstellen', f'Öffne {ui("Agent testen")} und stell genau die Frage, bei der es schiefging. Im Beispiel sagt der Agent, er habe keinen Einblick in den Terminkalender. Das ist Ursache zwei: Ihm fehlt ein <a href="../ki-agent-werkzeuge/">Werkzeug</a>.'),
        ('bild', '01-fehler.jpg', 'Agent hat keinen Einblick in den Terminkalender', P((114, 480, 436, 130), (225, 415, 402, 48))),
        ('schritt', 2, 'Falsche Fakten: Wissen korrigieren', f'Stimmt ein Preis oder eine Uhrzeit nicht, klicke oben auf {ui("Knowledge Bases")}. Öffne den Eintrag mit dem Stift und ändere den Text. Schau auch, ob zwei Einträge sich widersprechen.'),
        ('bild', '02-wissen.jpg', 'Übersicht aller Wissenseinträge', P((1136, 354, 32, 32), (551, 15, 140, 32))),
        ('schritt', 3, 'Falscher Ton: genau hinsehen', 'Hier stimmt die Rechnung: 15 Meter mal 12 Euro sind 180 Euro. Aber der Agent schreibt „Ihre Hecke“, obwohl er duzen soll. In der Anweisung stand nur, dass er Kunden duzt. Das war nicht deutlich genug.'),
        ('bild', '03-siezt.jpg', 'Antwort ist richtig, aber der Agent siezt', P((114, 408, 446, 130))),
        ('schritt', 4, 'Regel eindeutig schreiben', f'Gehe zu {ui("Identität &amp; Prompt")} und mach aus dem Wunsch eine klare Regel: „Sag immer du, nie Sie, auch wenn der Kunde dich siezt.“ Sag also, was er tun soll <b>und</b> was nicht. Dann {ui("Änderungen speichern")}.'),
        ('bild', '04-regel.jpg', 'Neue eindeutige Regel zum Duzen', P((114, 392, 1110, 44), SPEICHERN)),
        ('schritt', 5, 'Neues Gespräch starten und prüfen', f'Klicke im Test-Chat auf den <b>Kreispfeil</b>, damit ein frisches Gespräch beginnt. Stell dieselbe Frage noch einmal. Jetzt heißt es „deine Hecke“.'),
        ('bild', '05-ergebnis.jpg', 'Agent duzt jetzt richtig', P((114, 408, 446, 130), (606, 279, 34, 34))),
        ('html', '  <p><b>Sätze, die oft helfen:</b></p>\n  <ul>\n    <li><b>Er erfindet etwas:</b> „Erfinde nichts, auch keine Begründungen. Wenn du etwas nicht weißt, sag es ehrlich.“</li>\n    <li><b>Er schreibt zu viel:</b> „Antworte in höchstens drei kurzen Sätzen.“</li>\n    <li><b>Er stellt fünf Fragen auf einmal:</b> „Stell immer nur eine Frage auf einmal.“</li>\n    <li><b>Er verspricht zu viel:</b> „Behaupte nie, dass du etwas weitergeleitet hast.“</li>\n    <li><b>Er bucht ohne zu fragen:</b> „Buche erst nach einem klaren Ja.“</li>\n  </ul>'),
        ('tipp', 'Schreib dir zehn Testfragen auf und stell sie nach jeder größeren Änderung. Manchmal verbessert ein neuer Satz eine Antwort und verschlechtert eine andere.'),
    ],
    faq=[
        ('Warum antwortet er auf dieselbe Frage mal so, mal so?', 'Das ist bei KI normal, die Worte wechseln. Wichtig ist, dass der Inhalt stimmt. Stell deshalb wichtige Fragen zwei- oder dreimal.'),
        ('Er hat einem echten Kunden etwas Falsches gesagt. Was tun?', 'Schalte ihn oben mit dem Schalter auf <b>offline</b>, melde dich persönlich beim Kunden und behebe dann in Ruhe die Ursache.'),
        ('Muss ich den Agenten nach einer Änderung neu starten?', 'Nein, speichern genügt. Beginne zum Testen aber ein neues Gespräch, sonst lehnt er sich an seine alten Antworten an.'),
        ('Wo sehe ich, was er mit Kunden schreibt?', 'Im <a href="../posteingang-ueberblick/">Posteingang</a>. Lies in den ersten Wochen regelmäßig mit. Dort findest du die besten Ideen für neues Wissen.'),
    ],
    weiter=[('ki-agent-anweisungen/', 'Passt dazu', 'Gute Anweisungen mit Vorlage'),
            ('ki-agent-uebergabe/', 'Passt dazu', 'An einen Menschen übergeben')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
