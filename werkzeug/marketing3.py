"""Kategorie „Marketing“, Teil 3: QR-Codes, Affiliate (neu + überarbeitet), Vorlagen, Nachricht planen.
Neu bauen: python3 werkzeug/marketing3.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='marketing', kat_name='Marketing')
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m: [f'⏱ ca. {m} Minuten', 'Bereich: Marketing', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='qr-code-erstellen', kurz='QR-Code erstellen',
    seitentitel='QR-Code in condooOS erstellen und herunterladen',
    titel='<span>QR-Code</span> erstellen',
    beschreibung='So erstellst du in condooOS einen QR-Code für Flyer, Visitenkarte oder Aushang: Ziel wählen, Farbe und Text anpassen, als PNG oder SVG herunterladen.',
    lead='Flyer, Visitenkarte, Schaufenster: Mit einem QR-Code kommen Leute mit dem Handy direkt auf deine Seite. Ein extra Programm brauchst du dafür nicht.',
    pills=pills(3),
    inhalt=[
        ('schritt', 1, 'QR-Codes öffnen', f'Klicke links auf {ui("Marketing")}. Du landest direkt bei den {ui("QR-Codes")}. Klicke rechts oben auf {ui("Neuer QR-Code")}.'),
        ('bild', '01-start.jpg', 'Liste der QR-Codes mit dem Knopf Neuer QR-Code', P((1103, 88, 146, 36), (153, 15, 90, 32))),
        ('schritt', 2, 'Link-Typ wählen', 'Der QR-Code kann auf drei Dinge zeigen: eine <b>benutzerdefinierte URL</b>, ein <b>Formular</b> aus deinem Konto oder einen <b>Tracking-Link</b>, der die Scans zählt.'),
        ('bild', '02-typ.jpg', 'Auswahl: Benutzerdefinierte URL, Formular oder Tracking-Link', P((602, 345, 196, 92), (664, 296, 72, 40))),
        ('schritt', 3, 'Name, Ziel und Farbe', 'Gib dem QR-Code einen Namen und trage die Adresse ein, immer mit <code>https://</code>. Darunter wählst du die Farbe. Rechts siehst du sofort das Ergebnis.'),
        ('bild', '03-ziel.jpg', 'Name, Ziel-URL und Farbe des QR-Codes mit Vorschau', P((664, 375, 274, 40), (664, 217, 274, 40), (664, 520, 130, 40), (968, 244, 280, 280))),
        ('schritt', 4, 'Text dazu setzen', f'Schalte <b>Textbeschriftungen anzeigen</b> ein. Schreib darüber und darunter kurz, was die Leute erwartet. Halte den unteren Text kurz, sonst bricht er um. Klicke dann auf {ui("QR-Code erstellen")}.'),
        ('bild', '04-text.jpg', 'QR-Code mit der Beschriftung Jetzt scannen', P((889, 129, 33, 18), (664, 229, 274, 40), (664, 308, 274, 40), (768, 648, 152, 40))),
        ('schritt', 5, 'Herunterladen', 'In der Liste stehen rechts zwei Symbole zum Herunterladen. <b>PNG</b> passt für Webseite, Word und Social Media. <b>SVG</b> nimmst du für die Druckerei, das bleibt in jeder Größe scharf.'),
        ('bild', '05-fertig.jpg', 'Symbole zum Herunterladen als PNG und SVG', P((1106, 422, 20, 20), (1142, 422, 20, 20), (98, 408, 1150, 48))),
        ('hinweis', 'Scanne den Code vor dem Druck immer selbst mit dem Handy. Nimm eine dunkle Farbe auf hellem Hintergrund, sonst erkennen ihn manche Handys nicht.'),
        ('tipp', 'Nimm für Gedrucktes am besten einen <a href="../tracking-links/">Tracking-Link</a>. Dann siehst du, wie oft der Flyer wirklich gescannt wurde.'),
    ],
    faq=[
        ('Läuft der QR-Code irgendwann ab?', 'Der QR-Code selbst nicht. Er funktioniert, solange die Seite dahinter erreichbar ist.'),
        ('Wie groß muss ich ihn drucken?', 'Auf Flyern und Visitenkarten mindestens zwei mal zwei Zentimeter. Auf Plakaten deutlich größer.'),
        ('Kann ich das Ziel nach dem Druck ändern?', 'Mit einem Tracking-Link ja: Der gedruckte Code bleibt gleich, du änderst nur das Ziel des Links. Bei einer direkten Adresse geht das nicht, denn sie steckt fest im Muster.'),
    ],
    weiter=[('tracking-links/', 'Passt dazu', 'Tracking-Links: sehen, was wirkt'), ('formular-erstellen/', 'Als Ziel', 'Ein Formular erstellen')],
))

ARTIKEL.append(dict(K,
    ordner='affiliate-programm', kurz='Affiliate-Programm',
    seitentitel='Ein Affiliate- und Empfehlungsprogramm in condooOS einrichten',
    titel='Dein eigenes <span>Affiliate-Programm</span>',
    beschreibung='So richtest du in condooOS ein Partner- und Empfehlungsprogramm ein: Provision festlegen, Partner-Portal einstellen und Partner hinzufügen.',
    lead='Lass zufriedene Kunden und Partner für dich werben. Jeder Partner bekommt eigene Links. condooOS zählt Klicks und Verkäufe und berechnet die Provision. Über ein eigenes Partner-Portal sehen deine Partner ihre Zahlen selbst.',
    pills=pills(6),
    inhalt=[
        ('schritt', 1, 'Affiliate-Center öffnen', f'Klicke links auf {ui("Marketing")} und oben auf {ui("Affiliates")}. Oben stehen deine Zahlen, darunter fünf Reiter: <b>Links</b>, <b>Partner</b>, <b>Provisionen</b>, <b>Auszahlungen</b> und <b>Advanced</b>.'),
        ('bild', '01-center.jpg', 'Affiliate-Center mit Kennzahlen und Reitern', P((98, 339, 1150, 38), (465, 15, 82, 32))),
        ('schritt', 2, 'Zu den Programmen', f'Öffne den Reiter {ui("Advanced")} und klicke auf {ui("Programm erstellen")}. Fertige Programme stehen darunter als Karte.'),
        ('bild', '03-programme.jpg', 'Reiter Advanced mit dem Knopf Programm erstellen', P((1067, 402, 171, 40), (1016, 344, 228, 28), (98, 459, 363, 230))),
        ('schritt', 3, 'Provision festlegen', f'Gib einen Namen ein. Schalte <b>Wiederkehrende Provisionen</b> ein, wenn Partner auch bei jeder Abo-Verlängerung verdienen sollen. Wähle <b>Prozentsatz</b> oder <b>Festbetrag</b>. Für einzelne Produkte legst du mit {ui("Regel hinzufügen")} etwas anderes fest. Dann {ui("Programm speichern")}.'),
        ('bild', '02-programm.jpg', 'Neues Programm mit 20 Prozent wiederkehrender Provision', P((867, 347, 385, 32), (867, 150, 385, 32), (867, 195, 385, 54), (1069, 656, 185, 39))),
        ('schritt', 4, 'Partner-Portal einstellen', f'Klicke oben auf {ui("Portaleinstellungen")}. Ganz oben steht der Link zu deinem Partner-Portal. Dort melden sich deine Partner an. Weiter unten gibst du ihm einen Namen, ein Logo und auf Wunsch eine eigene Domain.'),
        ('bild', '04-portal.jpg', 'Portaleinstellungen mit dem Link zum Partner-Portal', P((786, 288, 437, 40), (785, 532, 439, 40))),
        ('schritt', 5, 'Regeln festlegen', 'Im Reiter <b>Programm</b> bestimmst du, wie lange ein Klick zählt. Üblich sind 30 Tage. Darunter legst du fest, ob sich jeder selbst anmelden darf und ob neue Partner sofort freigeschaltet werden.'),
        ('bild', '05-regeln.jpg', 'Cookie-Dauer und Selbstregistrierung im Reiter Programm', P((785, 398, 439, 40), (934, 86, 152, 28), (785, 497, 439, 82))),
        ('hinweis', 'Schalte <b>Neue Partner automatisch freischalten</b> aus, wenn du jede Bewerbung selbst prüfen möchtest.'),
        ('schritt', 6, 'Partner hinzufügen', f'Klicke auf {ui("Partner hinzufügen")}. Wähle einen bestehenden Kontakt oder trage Name und E-Mail ein. Lässt du das Passwort leer, erzeugt condooOS eins. Die Zugangsdaten gibst du dem Partner selbst weiter.'),
        ('bild', '06-partner.jpg', 'Fenster Partner hinzufügen', P((445, 274, 390, 40), (445, 376, 390, 118), (705, 604, 130, 40))),
        ('schritt', 7, 'Link für den Partner erstellen', f'Im Reiter {ui("Links")} trägst du oben die Zielseite ein, wählst den Partner und klickst auf {ui("Create tracked link")}. Der Link erscheint auch im Portal des Partners.'),
        ('bild', '07-link.jpg', 'Partner-Link im Reiter Links erstellen', P((916, 582, 300, 40), (119, 504, 785, 40), (916, 504, 252, 40))),
    ],
    faq=[
        ('Wann bekommt ein Partner seine Provision?', 'Nach der Haltefrist wird sie auszahlbar. Alles dazu steht unter <a href="../affiliate-auszahlungen/">Provisionen und Auszahlungen</a>.'),
        ('Zahlt condooOS das Geld automatisch aus?', 'Nein. condooOS rechnet die Provisionen aus und zeigt die Auszahlungswünsche an. Überweisen musst du selbst.'),
        ('Kann ich mehrere Programme haben?', 'Ja, zum Beispiel eins für Kunden-Empfehlungen und eins für Vertriebspartner mit höherer Provision.'),
    ],
    weiter=[('affiliate-links/', 'Danach', 'Links und Werbemittel für Partner'), ('affiliate-auszahlungen/', 'Danach', 'Provisionen und Auszahlungen')],
))

ARTIKEL.append(dict(K,
    ordner='affiliate-links', kurz='Links und Werbemittel für Partner',
    seitentitel='Links und Werbemittel für Affiliate-Partner in condooOS bereitstellen',
    titel='Links und <span>Werbemittel</span> für Partner',
    beschreibung='So gibst du deinen Affiliate-Partnern in condooOS fertige Links und Banner an die Hand, damit sie sofort loslegen können.',
    lead='Je weniger ein Partner selbst machen muss, desto eher empfiehlt er dich. Leg ihm deshalb die richtigen Seiten und fertige Banner in sein Portal.',
    pills=pills(3),
    inhalt=[
        ('schritt', 1, 'Seite für alle Partner eintragen', f'Öffne {ui("Marketing")}, dann {ui("Affiliates")}. Scrolle im Reiter {ui("Links")} nach unten zu <b>Program URLs</b>. Trage einen Namen, die Adresse und eine kurze Beschreibung ein. Klicke auf {ui("URL hinzufügen")}.'),
        ('bild', '01-url.jpg', 'Seite Alle Kurse für Partner eintragen', P((1104, 540, 117, 32), (114, 436, 1107, 40), (114, 488, 1107, 40), (102, 344, 228, 28))),
        ('schritt', 2, 'Fertig in der Liste', 'Die Seite steht jetzt in der Liste. Im Portal hängt condooOS bei jedem Partner automatisch seinen eigenen Code an. So weißt du, wer den Kunden gebracht hat.'),
        ('bild', '02-liste.jpg', 'Eingetragene Seite in der Liste', P((98, 648, 1139, 41))),
        ('schritt', 3, 'Banner und Dateien bereitstellen', f'Öffne den Reiter {ui("Advanced")} und scrolle zu <b>Assets</b>. Gib deinem Banner einen Namen und füge den Link zum Bild ein. Klicke auf {ui("Marketing-Asset hinzufügen")}.'),
        ('bild', '03-banner.jpg', 'Banner als Werbemittel eintragen', P((1029, 657, 192, 32), (114, 501, 1107, 40), (114, 553, 1107, 40), (1016, 344, 228, 28))),
        ('schritt', 4, 'Link für einen einzelnen Partner', f'Soll nur ein Partner einen Link bekommen, nimm im Reiter {ui("Links")} den Kasten <b>Track any URL</b>. Seite eintragen, Partner wählen und auf {ui("Create tracked link")} klicken.'),
        ('bild', '04-partnerlink.jpg', 'Link für einen einzelnen Partner erstellen', P((916, 582, 300, 40), (119, 504, 785, 40), (916, 504, 252, 40))),
        ('tipp', 'Lade deine Banner zuerst in die <b>Mediathek</b> und kopiere dort den Link. Biete zwei oder drei Größen an.'),
    ],
    faq=[
        ('Wie sieht ein Partner-Link aus?', 'Es ist die normale Adresse mit einem Zusatz am Ende, zum Beispiel <code>?ref=code</code>.'),
        ('Funktioniert das auch auf einer fremden Webseite?', 'Auf Seiten aus condooOS läuft die Zählung von selbst. Bei fremden Webseiten baust du das Snippet aus den Portaleinstellungen im Reiter <b>Tracking</b> ein.'),
        ('Kann ich fertige Werbetexte hinterlegen?', 'Ja, als Datei. Lade den Text zum Beispiel als PDF hoch und trage den Link ein. Ein eigenes Textfeld gibt es zurzeit nicht.'),
    ],
    weiter=[('affiliate-programm/', 'Grundlagen', 'Dein eigenes Affiliate-Programm'), ('affiliate-auszahlungen/', 'Danach', 'Provisionen und Auszahlungen')],
))

ARTIKEL.append(dict(K,
    ordner='affiliate-auszahlungen', kurz='Provisionen und Auszahlungen',
    seitentitel='Affiliate-Provisionen in condooOS prüfen und auszahlen',
    titel='Provisionen <span>und Auszahlungen</span>',
    beschreibung='Haltefrist, Mindestbetrag, Freigabe: So regelst du in condooOS, wann und wie deine Affiliate-Partner ihre Provision bekommen.',
    lead='Ein Partner hat dir einen Kunden gebracht. Hier legst du fest, ab wann ihm die Provision zusteht, und behältst den Überblick, was schon bezahlt ist.',
    pills=pills(4),
    inhalt=[
        ('schritt', 1, 'Haltefrist einstellen', f'Öffne unter {ui("Marketing")}, {ui("Affiliates")} die {ui("Portaleinstellungen")} und dort den Reiter {ui("Programm")}. Die <b>Haltefrist</b> schützt dich: Gibt ein Kunde in dieser Zeit etwas zurück, ist die Provision noch nicht ausgezahlt. Üblich sind 30 Tage.'),
        ('bild', '01-haltefrist.jpg', 'Haltefrist der Provision auf 30 Tagen', P((785, 262, 439, 40), (1174, 169, 33, 18), (934, 86, 152, 28))),
        ('schritt', 2, 'Methode und Mindestbetrag', f'Weiter unten wählst du die Auszahlungsmethode. Lege eine <b>Mindestauszahlung</b> fest, zum Beispiel 50, damit du nicht viele kleine Beträge überweist. Trage bei der Währung <b>EUR</b> ein und klicke auf {ui("Einstellungen speichern")}.'),
        ('bild', '02-methode.jpg', 'Auszahlungsmethode, Mindestauszahlung und Währung', P((785, 300, 211, 40), (785, 175, 439, 40), (1012, 295, 212, 40), (1016, 640, 232, 48))),
        ('schritt', 3, 'Provisionen prüfen', f'Im Reiter {ui("Provisionen")} erscheint jeder vermittelte Verkauf mit Datum, Partner, Betrag und Status. Ist die automatische Genehmigung ausgeschaltet, gibst du jede Provision selbst frei.'),
        ('bild', '03-provisionen.jpg', 'Reiter Provisionen mit Datum, Partner, Provision und Status', P((560, 344, 226, 28), (98, 459, 1150, 40))),
        ('schritt', 4, 'Auszahlen und abhaken', f'Fordert ein Partner sein Geld an, siehst du das im Reiter {ui("Auszahlungen")}. Überweise den Betrag selbst, zum Beispiel über deine Bank oder PayPal. Markiere die Anfrage danach als bezahlt.'),
        ('bild', '04-auszahlungen.jpg', 'Reiter Auszahlungen', P((781, 344, 225, 28), (97, 402, 880, 32))),
        ('hinweis', '<b>condooOS überweist kein Geld.</b> Die Auszahlungen werden hier nur festgehalten. Bezahlen musst du immer selbst.'),
        ('tipp', 'Such dir einen festen Tag im Monat für die Auszahlungen und sag das deinen Partnern. Das spart Rückfragen.'),
    ],
    faq=[
        ('Braucht ein Partner eine Rechnung oder Gutschrift?', 'Das hängt von deinem Fall ab. Kläre es bitte einmal mit deinem Steuerberater, bevor du das erste Mal auszahlst.'),
        ('Warum stehen oben Dollar-Beträge?', 'Die Übersicht zeigt zurzeit noch Dollar an. Trage in den Einstellungen als Auszahlungswährung EUR ein.'),
        ('Wozu ist „Payout batches“?', 'Damit fasst du mehrere genehmigte Auszahlungen zu einer Liste zusammen. Der Hinweis „Dry run“ bedeutet: Es wird kein Geld bewegt.'),
    ],
    weiter=[('affiliate-programm/', 'Grundlagen', 'Dein eigenes Affiliate-Programm'), ('affiliate-links/', 'Passt dazu', 'Links und Werbemittel für Partner')],
))

ARTIKEL.append(dict(K,
    ordner='nachrichten-vorlagen', kurz='Nachrichten als Vorlage speichern',
    seitentitel='Newsletter und Nachrichten in condooOS als Vorlage speichern',
    titel='Nachrichten als <span>Vorlage</span> speichern',
    beschreibung='So speicherst du in condooOS eine Broadcast-Nachricht als Vorlage und lädst sie beim nächsten Mal mit einem Klick.',
    lead='Du verschickst jeden Monat einen ähnlichen Newsletter? Speichere ihn einmal als Vorlage. Beim nächsten Mal änderst du nur noch, was neu ist.',
    pills=pills(3),
    inhalt=[
        ('schritt', 1, 'Neuen Broadcast öffnen', f'Klicke links auf {ui("Marketing")}, oben auf {ui("Broadcasts")} und dann auf {ui("Neuer Broadcast")}.'),
        ('bild', '01-start.jpg', 'Broadcasts mit dem Knopf Neuer Broadcast', P((1102, 86, 147, 40), (890, 15, 100, 32))),
        ('schritt', 2, 'Nachricht schreiben', f'Nimm zuerst den Haken bei <b>Senden starten, sobald gespeichert</b> weg, dann geht nichts aus Versehen raus. Schreib Betreff und Text. Klicke auf {ui("Als Vorlage speichern")}.'),
        ('bild', '02-schreiben.jpg', 'Broadcast mit Betreff und dem Knopf Als Vorlage speichern', P((1111, 369, 158, 32), (764, 457, 481, 40), (771, 621, 231, 15))),
        ('schritt', 3, 'Vorlage benennen', f'Gib der Vorlage einen klaren Namen und prüfe den Kanal. Klicke auf {ui("Vorlage speichern")}.'),
        ('bild', '03-speichern.jpg', 'Vorlage Kursankündigung für den Kanal E-Mail speichern', P((409, 552, 462, 40), (409, 333, 462, 40), (409, 407, 462, 40))),
        ('schritt', 4, 'Vorlage laden', f'Beim nächsten Broadcast klickst du auf {ui("Vorlagen")} und wählst sie aus der Liste.'),
        ('bild', '04-laden.jpg', 'Gespeicherte Vorlage in der Liste', P((409, 437, 462, 64), (412, 283, 152, 28))),
        ('schritt', 5, 'Fertig', 'Betreff und Text sind sofort da. Passe an, was neu ist, wähle deine Empfänger und versende wie gewohnt.'),
        ('bild', '05-fertig.jpg', 'Broadcast mit geladener Vorlage', P((764, 283, 481, 175))),
        ('tipp', 'Benutze <code>{{contact.first_name}}</code> in der Vorlage. Dann steht bei jedem Empfänger automatisch der eigene Vorname.'),
    ],
    faq=[
        ('Wird der Empfängerkreis mitgespeichert?', 'Nein. Gespeichert werden Betreff, Text, Art der E-Mail und Kanal. Die Empfänger wählst du jedes Mal neu.'),
        ('Gilt eine Vorlage für alle Kanäle?', 'Nein, sie gehört zu dem Kanal, den du beim Speichern auswählst. Für SMS oder WhatsApp legst du eigene an.'),
        ('Was sind die Vorlagen unter „System“?', 'Das sind fertige Texte für automatische E-Mails, zum Beispiel zum Zurücksetzen des Passworts. Für Newsletter brauchst du sie nicht.'),
    ],
    weiter=[('newsletter-versenden/', 'Danach', 'Einen Newsletter versenden'), ('email-design-mit-ki/', 'Passt dazu', 'E-Mail-Vorlage mit KI gestalten')],
))

ARTIKEL.append(dict(K,
    ordner='nachricht-planen', kurz='Eine einzelne Nachricht planen',
    seitentitel='Eine einzelne Nachricht in condooOS planen und nachverfolgen',
    titel='Eine einzelne Nachricht <span>planen</span>',
    beschreibung='So schreibst du in condooOS heute eine Nachricht und lässt sie später automatisch rausgehen. Und du siehst, was schon gesendet wurde.',
    lead='Dir fällt abends ein, dass Greta am Montag ihre Matte mitbringen soll? Schreib die Nachricht jetzt und lass condooOS sie zur richtigen Zeit verschicken.',
    pills=pills(3),
    inhalt=[
        ('schritt', 1, 'Nachrichten-Übersicht öffnen', f'Klicke links auf {ui("Marketing")} und oben auf {ui("Broadcasts")}. Klicke dann auf das kleine <b>Zahnrad</b> neben {ui("Vorlagen")}.'),
        ('bild', '01-start.jpg', 'Zahnrad auf der Seite Broadcasts', P((907, 88, 36, 36), (890, 15, 100, 32))),
        ('schritt', 2, 'Neue Nachricht', f'Hier stehen alle Nachrichten, die gesendet wurden oder geplant sind. Klicke auf {ui("Neue Nachricht")}.'),
        ('bild', '02-uebersicht.jpg', 'Übersicht der gesendeten und geplanten Nachrichten', P((1110, 84, 139, 40))),
        ('schritt', 3, 'Schreiben und planen', f'Wähle den Kanal und den Empfänger und schreib deinen Text. Klicke unten auf {ui("Planen")} und stelle Datum und Uhrzeit ein. Dann klickst du auf {ui("Nachricht planen")}.'),
        ('bild', '03-planen.jpg', 'Nachricht an Greta mit Datum und Uhrzeit', P((886, 565, 70, 32), (764, 175, 481, 40), (764, 387, 481, 98), (966, 565, 272, 32), (772, 640, 466, 48))),
        ('schritt', 4, 'Status prüfen', 'Mit den Knöpfen über der Liste filterst du nach <b>Geplant</b>, <b>Gesendet</b>, <b>Fehlgeschlagen</b> oder <b>Abgebrochen</b>. Rechts suchst du nach einem Namen.'),
        ('bild', '04-status.jpg', 'Filter nach Status und Suche nach Empfänger', P((97, 156, 510, 32), (993, 152, 256, 40), (803, 282, 72, 20))),
        ('hinweis', 'Prüfe vor dem Klick, ob unten <b>Planen</b> ausgewählt ist. Bei <b>Jetzt senden</b> geht die Nachricht sofort raus.'),
    ],
    faq=[
        ('Welche Uhrzeit gilt?', 'Die Zeitzone deines Kontos. Sie steht direkt unter der Uhrzeit, zum Beispiel Europe/Berlin.'),
        ('Muss mein Computer eingeschaltet sein?', 'Nein, der Versand läuft auf dem Server.'),
        ('Wann nehme ich lieber einen Broadcast?', 'Wenn die Nachricht an viele Kontakte gehen soll. Siehe <a href="../broadcast-versenden/">Einen Broadcast versenden und planen</a>.'),
    ],
    weiter=[('broadcast-versenden/', 'An viele', 'Einen Broadcast versenden und planen'), ('nachrichten-vorlagen/', 'Passt dazu', 'Nachrichten als Vorlage speichern')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
