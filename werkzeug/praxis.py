"""Kategorie „Automationen in der Praxis“ – kurze „Wie kann ich ...?“-Anleitungen.
Neu bauen: python3 werkzeug/praxis.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='praxis', kat_name='Automationen in der Praxis')
ARTIKEL = []

def P(*b):
    """Markierungen in Pixeln (x, y, breite, höhe) einer 1280x720-Aufnahme; wichtigste zuerst."""
    return [[round(x/12.8,1), round(y/7.2,1), round(w/12.8,1), round(h/7.2,1)] for x, y, w, h in b]

def code(t):
    return ('html', '  <pre style="background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:18px 20px;overflow-x:auto;font-size:14px;line-height:1.6;margin:18px 0">' + t + '</pre>')

ARTIKEL.append(dict(K,
    ordner='webhook-empfangen', kurz='Daten per Webhook empfangen',
    seitentitel='Eingehende Webhooks in condooOS – Daten aus anderen Tools empfangen',
    titel='Daten per <span>Webhook</span> empfangen',
    beschreibung='So empfängst du in condooOS Daten aus anderen Tools per Webhook: Adresse holen, Felder zuordnen, Kontakt automatisch anlegen und testen.',
    lead='Mit einem Webhook schickt ein anderes Tool deine Daten direkt an condooOS, zum Beispiel dein Shop, ein externes Formular oder Zapier und Make. condooOS legt daraus einen Kontakt an und startet deine Automatisierung.',
    pills=['⏱ ca. 7 Minuten', 'Bereich: Automatisierungen', 'Für Fortgeschrittene'],
    inhalt=[
        ('html', '  <p><b>So kannst du es dir vorstellen:</b> Der Webhook ist ein Briefkasten mit eigener Adresse. Das andere Tool wirft die Daten ein, condooOS leert ihn sofort und arbeitet damit weiter.</p>'),
        ('schritt', 1, 'Auslöser „Eingehender Webhook“ einfügen', 'Klicke links auf <span class="ui">Automatisierungen</span>, dann auf <span class="ui">Neue Automatisierung</span> und <span class="ui">Trigger auswählen</span>. Tippe „Webhook“ in die Suche und klicke auf <span class="ui">Eingehender Webhook</span>.'),
        ('bild', '01-ausloeser.jpg', 'Suche nach Webhook in der Liste der Auslöser', [[1.2, 38.3, 22.4, 5.8], [0.9, 17.1, 23.0, 5.0]]),
        ('schritt', 2, 'Kennung vergeben und Adresse kopieren', 'Trage rechts bei <b>Benutzerdefinierte Kennung (Slug)</b> einen kurzen Namen ein, nur Kleinbuchstaben und Bindestriche, z.&nbsp;B. <code>neue-anfrage</code>. Darunter steht jetzt deine fertige <b>Webhook-URL</b>. Mit dem Symbol daneben kopierst du sie.'),
        ('bild', '02-adresse.jpg', 'Kennung neue-anfrage und fertige Webhook-URL mit Kopieren-Symbol', [[72.3, 35.3, 25.0, 5.6], [72.3, 62.5, 25.0, 6.9]]),
        ('schritt', 3, 'Mit einem geheimen Schlüssel absichern', 'Klicke bei <b>Geheimer Schlüssel</b> auf <span class="ui">Generieren</span>. Danach muss das andere Tool diesen Schlüssel mitschicken. So kann niemand Fremdes Daten an deine Adresse senden. Kopiere dir den Schlüssel und gib ihn nicht weiter.'),
        ('bild', '03-schluessel.jpg', 'Geheimer Schlüssel mit dem Knopf Generieren', [[72.3, 57.2, 25.0, 5.6]]),
        ('schritt', 4, 'Felder zuordnen', 'Unter <b>Zuordnung eingehender Felder</b> klickst du auf das <b>Plus</b>. Links trägst du ein, wie das Feld im anderen Tool heißt, darunter wählst du das passende Feld in condooOS. Für jedes weitere Feld klickst du wieder auf das Plus. Ordne auf jeden Fall <b>E-Mail</b> oder <b>Telefon</b> zu: Daran erkennt condooOS, ob es den Kontakt schon gibt. Sonst legt es einen neuen an. Dann <span class="ui">Speichern</span>.'),
        ('bild', '04-zuordnung.jpg', 'Zugeordnete Felder nachname, email und telefon', [[72.3, 52.6, 25.0, 28.8], [72.3, 22.2, 25.0, 28.8]]),
        ('hinweis', 'Die Feldnamen müssen genau so geschrieben sein, wie das andere Tool sie sendet, auch bei Groß- und Kleinschreibung. Liegt ein Feld in einer Gruppe, schreibst du einen Punkt dazwischen, z.&nbsp;B. <code>customer.email</code>.'),
        ('schritt', 5, 'Festlegen, was danach passiert', 'Hänge jetzt deine Aktionen an, z.&nbsp;B. <span class="ui">Tag hinzufügen</span> und <span class="ui">Benachrichtigung senden</span>. Alle Daten aus dem Webhook kannst du in Texten verwenden, auch die nicht zugeordneten: Schreibe dafür <code>{{webhook.feldname}}</code>, z.&nbsp;B. <code>{{webhook.interesse}}</code>. Verbinde zum Schluss alle Schritte mit einer Linie.'),
        ('bild', '05-benachrichtigung.jpg', 'Benachrichtigung mit dem Platzhalter webhook.interesse', [[72.3, 59.3, 25.0, 8.9], [72.3, 41.0, 25.0, 5.6]]),
        ('schritt', 6, 'Live schalten', 'Klicke auf den Pfeil am Speichern-Knopf und dann auf <span class="ui">Save &amp; Publish Live</span>.'),
        ('bild', '06-live.jpg', 'Speichern-Menü mit Save und Publish Live', [[79.3, 14.7, 19.6, 6.1], [93.9, 1.1, 5.2, 5.4]]),
        ('hinweis', 'Solange die Automatisierung ein <b>Entwurf</b> ist, nimmt die Adresse nichts an. Das andere Tool bekommt dann den Fehler <b>404 – Webhook not found</b>.'),
        ('schritt', 7, 'Adresse im anderen Tool eintragen', 'Öffne im anderen Tool den Bereich „Webhooks“ und füge deine Webhook-URL ein. Als Methode wählst du <b>POST</b>, als Format <b>JSON</b>. Hast du einen geheimen Schlüssel, trägst du ihn als <b>Bearer-Token</b> im Header <code>Authorization</code> ein. Geht das im anderen Tool nicht, hänge ihn an die Adresse an: <code>?secret=DEIN-SCHLÜSSEL</code>. So sehen die Daten aus, die passend zu diesem Beispiel ankommen:'),
        code('{\n  "vorname": "Lena",\n  "nachname": "Sommer",\n  "email": "lena.sommer@example.com",\n  "telefon": "+4915100000000",\n  "interesse": "Atem-Grundkurs online"\n}'),
        ('schritt', 8, 'Verbindung testen', 'Öffne den Webhook-Schritt noch einmal. Es gibt zwei Möglichkeiten:<br>'
            '<b>60 s mithören</b> – condooOS wartet eine Minute auf echte Daten. Löse in dieser Zeit im anderen Tool einen Test aus. Dafür muss die Automatisierung live sein.<br>'
            '<b>Webhook testen</b> – condooOS schickt sich selbst einen Test. Das klappt auch im Entwurf. <b>HTTP 200</b> in Grün heißt: angekommen.'),
        ('bild', '08-testen.jpg', 'Test mit HTTP 200 und den letzten Webhook-Nutzlasten', [[72.3, 42.8, 25.0, 9.7], [72.3, 31.7, 13.8, 10.0]]),
        ('schritt', 9, 'Im Verlauf prüfen', 'Öffne in der Liste deiner Automatisierungen über das <b>Schriftrollen-Symbol</b> den Verlauf. Hier siehst du jeden Schritt. Achte auf die Zeile <b>SKIPPED</b>: Dieser Schritt wurde übersprungen, auch wenn daneben „Success“ steht.'),
        ('bild', '09-verlauf.jpg', 'Ausführungsverlauf mit übersprungenen Schritten', [[34.8, 56.2, 21.6, 2.9], [34.2, 37.2, 60.4, 22.8]]),
        ('tipp', 'Beim Knopf „Webhook testen“ ist kein Kontakt dabei. Schritte wie „Tag hinzufügen“ werden dann übersprungen. Das ist normal. Ob wirklich ein Kontakt entsteht, siehst du erst mit echten Daten aus dem anderen Tool.'),
    ],
    faq=[
        ('Ich bekomme den Fehler 404. Woran liegt das?', 'Meistens ist die Automatisierung noch ein Entwurf. Schalte sie live. Prüfe sonst, ob die Kennung am Ende der Adresse genau stimmt.'),
        ('Der Webhook kommt an, aber es entsteht kein Kontakt.', 'Dann fehlt die Zuordnung für E-Mail oder Telefon, oder der Feldname ist anders geschrieben. Vergleiche ihn mit den Daten unter <b>Letzte Webhook-Nutzlasten</b>.'),
        ('Funktioniert das auch mit Zapier und Make?', 'Ja, mit jedem Tool, das Daten per POST an eine Webadresse senden kann. In Zapier und Make gibt es dafür einen eigenen Webhook-Baustein.'),
        ('Kann ich mehrere Webhooks anlegen?', 'Ja. Lege für jeden Zweck eine eigene Automatisierung mit eigener Kennung an, dann behältst du den Überblick.'),
    ],
    weiter=[('automatisierung-verlauf/', 'Nächster Schritt', 'Automatisierung einschalten &amp; Verlauf prüfen'),
            ('automatisierung-logik/', 'Passend dazu', 'Bedingungen, Warten &amp; Logik')],
))

# ---------------------------------------------------------------- Kurszugang nach Kauf
ARTIKEL.append(dict(K,
    ordner='kurszugang-nach-kauf', kurz='Kurszugang nach dem Kauf',
    seitentitel='Kurszugang nach dem Kauf automatisch freischalten – condooOS',
    titel='Kurszugang nach dem Kauf <span>automatisch freischalten</span>',
    beschreibung='So bekommen Käufer in condooOS automatisch Zugang zu deinem Kurs: direkt über das Produkt oder mit einer Automatisierung samt Zugangs-Mail.',
    lead='Jemand kauft deinen Kurs, und der Zugang ist sofort da, ohne dass du etwas tust. Dafür gibt es zwei Wege: direkt am Produkt oder mit einer Automatisierung.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Automatisierungen', 'Für alle Nutzer'],
    inhalt=[
        ('html', '  <p><b>Welcher Weg passt zu dir?</b></p>\n  <ul>\n    <li><b>Weg 1 – am Produkt (Schritt 1):</b> der einfachste Weg. Du verkaufst den Kurs als Produkt, z.&nbsp;B. über ein Checkout-Formular. Mehr als einen Haken brauchst du nicht.</li>\n    <li><b>Weg 2 – mit Automatisierung (Schritte 2 bis 7):</b> wenn du eine eigene Zugangs-Mail schicken oder nach der Bezahlung noch mehr passieren lassen willst.</li>\n  </ul>'),
        ('schritt', 1, 'Weg 1: Kurs am Produkt anhaken', 'Klicke links auf <span class="ui">Zahlungen</span>, dann oben auf <span class="ui">Produkte</span> und öffne dein Produkt. Im Reiter <span class="ui">Zugriff</span> klickst du bei <b>Einzelne Kurse</b> auf deinen Kurs, sodass der blaue Haken erscheint. Du kannst auch einen ganzen Mitgliederbereich oder eine Community wählen. Dann <span class="ui">Produkt aktualisieren</span>. Wer das Produkt kauft, bekommt den Zugang automatisch.'),
        ('bild', '01-zugriff.jpg', 'Reiter Zugriff am Produkt mit angehaktem Kurs', P((768, 451, 473, 76), (1016, 640, 232, 48))),
        ('schritt', 2, 'Weg 2: Auslöser „Rechnung bezahlt“', 'Klicke auf <span class="ui">Automatisierungen</span>, <span class="ui">Neue Automatisierung</span> und <span class="ui">Trigger auswählen</span>. Suche nach „Rechnung bezahlt“ und klicke darauf. Die Automatisierung startet, sobald eine Rechnung bezahlt ist.'),
        ('bild', '02-ausloeser.jpg', 'Auslöser Rechnung bezahlt in der Suche', P((16, 276, 287, 42), (12, 123, 295, 36))),
        ('schritt', 3, 'Auf die richtigen Käufer eingrenzen', 'Ohne Einschränkung startet der Ablauf bei <b>jeder</b> bezahlten Rechnung. Verkaufst du noch andere Dinge, wähle rechts bei <b>Kontakt-Tag</b> ein Tag aus, das nur deine Kurs-Kunden haben, z.&nbsp;B. „Atem-Grundkurs“. Dann <span class="ui">Speichern</span>.'),
        ('bild', '03-tag.jpg', 'Auslöser mit der Auswahl Kontakt-Tag', P((925, 563, 320, 40))),
        ('hinweis', 'Das Tag muss der Kontakt schon haben, <b>bevor</b> die Rechnung bezahlt ist. Vergib es also beim Erstellen der Rechnung. Ist dir das zu umständlich, nimm Weg 1: Dort hängt der Zugang fest am Produkt.'),
        ('schritt', 4, 'Mitglied anlegen lassen', 'Wechsle links auf <span class="ui">Aktionen</span>, suche nach „Mitglied“ und klicke auf <span class="ui">Mitgliedschaftsbenutzer erstellen</span>. Wähle rechts deine <b>Mitgliedschaft</b>. E-Mail, Passwort und Name lässt du einfach <b>leer</b>: condooOS nimmt die Daten des Kontakts und erzeugt ein zufälliges Passwort.'),
        ('bild', '04-mitglied.jpg', 'Schritt Mitgliedschaftsbenutzer erstellen mit gewählter Mitgliedschaft', P((925, 250, 320, 40), (925, 334, 320, 257))),
        ('schritt', 5, 'Kurs auswählen', 'Scrolle rechts nach unten. Die <b>Mitgliedsrolle</b> bleibt auf „Mitglied“. Bei <b>Kurszugriff</b> wählst du <b>Nur die Kurse, die ich auswähle</b> und darunter deinen Kurs. „Alle Kurse“ öffnet auch Kurse, die du erst später hinzufügst. Dann <span class="ui">Speichern</span>.'),
        ('bild', '05-kurs.jpg', 'Kurszugriff auf ausgewählte Kurse mit dem Atem-Grundkurs', P((925, 401, 320, 40), (925, 523, 320, 100))),
        ('schritt', 6, 'Zugangs-Mail schreiben', 'Hänge die Aktion <span class="ui">E-Mail senden</span> an und verbinde alle Schritte mit einer Linie. Die Platzhalter findest du unter <span class="ui">Merge-Felder</span> im Bereich <b>Mitglieds-Benutzer</b>. Zwei brauchst du:<br><code>{{membership.user.password_reset_link}}</code> – Link, mit dem der Käufer sein Passwort selbst festlegt<br><code>{{membership.user.email}}</code> – seine E-Mail für die Anmeldung'),
        ('bild', '06-mail.jpg', 'Zugangs-Mail mit Platzhaltern für Passwort-Link und E-Mail', P((925, 325, 320, 258), (925, 237, 320, 32))),
        ('tipp', 'Schicke lieber den Link zum Festlegen des Passworts als das Passwort selbst. Das ist sicherer. Die Mail muss immer <b>nach</b> dem Schritt „Mitgliedschaftsbenutzer erstellen“ kommen, sonst bleiben die Platzhalter leer.'),
        ('schritt', 7, 'Live schalten und testen', 'Klicke auf den Pfeil am Speichern-Knopf und dann auf <span class="ui">Save &amp; Publish Live</span>. Probiere es vor dem ersten echten Verkauf einmal mit deiner eigenen E-Mail-Adresse aus: Kommt die Mail an, und öffnet sich der Kurs? Kurs und Mitgliederbereich müssen dafür veröffentlicht sein.'),
        ('bild', '07-live.jpg', 'Speichern-Menü mit Save und Publish Live', P((1015, 106, 251, 44), (1202, 8, 66, 39))),
    ],
    faq=[
        ('Was passiert, wenn der Käufer schon Mitglied ist?', 'Er wird nicht doppelt angelegt. condooOS ergänzt den Zugang, und sein Passwort bleibt gleich.'),
        ('Brauche ich beide Wege?', 'Nein, einer reicht. Weg 1 ist für den normalen Kursverkauf am einfachsten.'),
        ('Die Zugangs-Mail kommt nicht an. Was kann ich tun?', 'Öffne den Verlauf der Automatisierung und schau, ob der Schritt „E-Mail senden“ übersprungen wurde. Prüfe im E-Mail-Schritt auch die <b>Opt-in-Liste</b>: Ist dort eine Liste gewählt, bekommen nur Abonnenten dieser Liste die Mail.'),
        ('Kann ich den Zugang wieder entziehen?', 'Ja, mit der Aktion „Mitgliedschaftszugriff aktualisieren“. Zugänge, die über ein gekauftes Produkt kamen, bleiben dabei bestehen.'),
    ],
    weiter=[('kurs-erstellen/', 'Vorher', 'Einen Online-Kurs erstellen'),
            ('mitgliederbereich/', 'Passend dazu', 'Einen Mitgliederbereich einrichten')],
))

# ---------------------------------------------------------------- 14-Tage-Sequenz
ARTIKEL.append(dict(K,
    ordner='email-sequenz-14-tage', kurz='E-Mail-Sequenz über 14 Tage',
    seitentitel='E-Mail-Sequenz über 14 Tage erstellen – condooOS',
    titel='Eine <span>E-Mail-Sequenz</span> über 14 Tage erstellen',
    beschreibung='So baust du in condooOS eine automatische E-Mail-Serie: fünf Mails in 14 Tagen, mit Wartezeiten dazwischen und Start bei der Newsletter-Anmeldung.',
    lead='Jemand trägt sich in deinen Newsletter ein und bekommt in den nächsten 14 Tagen fünf Mails von dir. Du schreibst sie einmal, condooOS verschickt sie automatisch, für jeden Kontakt ab seinem eigenen Starttag.',
    pills=['⏱ ca. 15 Minuten', 'Bereich: Automatisierungen', 'Für alle Nutzer'],
    inhalt=[
        ('html', '  <p><b>So sieht unser Plan aus:</b></p>\n  <ul>\n    <li><b>Sofort:</b> Mail 1 – Willkommen</li>\n    <li><b>Nach 2 Tagen:</b> Mail 2 – eine kleine Übung</li>\n    <li><b>Nach 5 Tagen:</b> Mail 3 – deine Geschichte</li>\n    <li><b>Nach 9 Tagen:</b> Mail 4 – häufige Fragen</li>\n    <li><b>Nach 14 Tagen:</b> Mail 5 – dein Angebot</li>\n  </ul>'),
        ('schritt', 1, 'Auslöser „Liste beigetreten“ einfügen', 'Klicke links auf <span class="ui">Automatisierungen</span>, dann auf <span class="ui">Neue Automatisierung</span> und <span class="ui">Trigger auswählen</span>. Suche nach „Liste“ und klicke auf <span class="ui">Liste beigetreten</span>.'),
        ('bild', '01-ausloeser.jpg', 'Suche nach dem Auslöser Liste beigetreten', P((16, 276, 287, 42), (12, 123, 295, 36))),
        ('schritt', 2, 'Liste auswählen', 'Wähle rechts die Liste, bei der die Sequenz starten soll, z.&nbsp;B. <b>Newsletter</b>. Dann <span class="ui">Speichern</span>. Ab jetzt startet der Ablauf für jeden, der neu in diese Liste kommt.'),
        ('bild', '02-liste.jpg', 'Auslöser mit der ausgewählten Liste Newsletter', P((925, 254, 331, 40), (1095, 664, 170, 40))),
        ('schritt', 3, 'Erste E-Mail: Empfänger festlegen', 'Wechsle links auf <span class="ui">Aktionen</span> und klicke auf <span class="ui">E-Mail senden</span>. Gib dem Schritt oben einen klaren Namen, z.&nbsp;B. „Mail 1 – Willkommen“. <b>Senden an</b> bleibt auf „Kontakt im Ablauf“. Bei <b>Opt-in-Liste</b> wählst du wieder deine Newsletter-Liste. So geht die Mail nur an Kontakte, die diese Liste abonniert haben.'),
        ('bild', '03-empfaenger.jpg', 'E-Mail-Schritt mit Empfänger und Opt-in-Liste Newsletter', P((925, 356, 320, 40), (925, 224, 320, 40))),
        ('schritt', 4, 'Betreff und Text schreiben', 'Scrolle rechts nach unten und trage Betreff und Text ein. Mit <code>{{contact.first_name}}</code> steht der Vorname des Empfängers in der Mail. Weitere Platzhalter findest du unter <span class="ui">Merge-Felder</span>. Willst du die Mail gestalten, nimm oben den <span class="ui">Visuellen Builder</span>. Dann <span class="ui">Speichern</span>.'),
        ('bild', '04-mail.jpg', 'Betreff, Merge-Felder und Text der ersten Mail', P((925, 356, 320, 40), (925, 448, 320, 32), (925, 216, 320, 32))),
        ('schritt', 5, 'Wartezeit einfügen', 'Wechsle links auf <span class="ui">Logik</span> und klicke auf <span class="ui">Warten</span>. Der <b>Wartetyp</b> bleibt auf „Dauer“. Trage die Zahl ein und wähle als Einheit <b>Tage</b>. Dann <span class="ui">Speichern</span>.'),
        ('bild', '05-warten.jpg', 'Warten-Schritt mit zwei Tagen', P((925, 346, 331, 40), (925, 430, 331, 40))),
        ('hinweis', 'Die Wartezeit zählt immer ab dem Schritt davor, nicht ab der Anmeldung. Für die Tage 2, 5, 9 und 14 trägst du deshalb <b>2, 3, 4 und 5 Tage</b> ein.'),
        ('schritt', 6, 'Restliche Mails anhängen und alles verbinden', 'Wiederhole die Schritte 3 bis 5, bis alle fünf Mails da sind: Mail, Warten, Mail, Warten und so weiter. Verbinde dann jeden Schritt mit dem nächsten: Punkt unten am Schritt anklicken, gedrückt halten und zum Punkt oben am nächsten Schritt ziehen. Ein roter Rand heißt: Dieser Schritt ist noch nicht verbunden oder es fehlt etwas.'),
        ('bild', '06-ablauf.jpg', 'Fertiger Ablauf mit Mails und Wartezeiten im Wechsel', P((583, 100, 114, 360), (832, 10, 36, 36))),
        ('schritt', 7, 'Live schalten', 'Gib der Automatisierung oben einen Namen, z.&nbsp;B. „Willkommen 14 Tage“. Klicke dann auf den Pfeil am Speichern-Knopf und auf <span class="ui">Save &amp; Publish Live</span>. Trage dich danach selbst in die Liste ein und prüfe, ob Mail 1 ankommt.'),
        ('bild', '07-live.jpg', 'Speichern-Menü mit Save und Publish Live', P((1015, 106, 251, 44), (1202, 8, 66, 39))),
        ('tipp', 'Zum Testen stellst du die Wartezeiten kurz auf <b>Minuten</b>. Dann siehst du alle fünf Mails in einer Viertelstunde. Vergiss nicht, sie danach wieder auf Tage zu stellen.'),
    ],
    faq=[
        ('Jemand kauft schon nach der zweiten Mail. Wie stoppe ich die Serie?', 'Lege eine zweite Automatisierung an, z.&nbsp;B. mit dem Auslöser „Rechnung bezahlt“. Hänge die Aktion <b>Aus Flow entfernen</b> an und wähle deine Sequenz aus.'),
        ('Bekommen auch Kontakte die Mails, die schon in der Liste sind?', 'Nein. Der Ablauf startet nur, wenn jemand neu in die Liste kommt.'),
        ('Eine Mail wurde nicht verschickt. Woran liegt das?', 'Schau in den Verlauf der Automatisierung. Häufig hat der Kontakt die gewählte <b>Opt-in-Liste</b> nicht abonniert oder sich inzwischen abgemeldet. Dann wird der Schritt übersprungen.'),
        ('Brauche ich eine Einwilligung?', 'Ja, für Werbe-Mails brauchst du die Zustimmung des Empfängers. Am sichersten geht das mit <a href="../double-opt-in-einrichten/">Double-Opt-in</a>.'),
    ],
    weiter=[('double-opt-in-einrichten/', 'Passend dazu', 'Double-Opt-in einrichten'),
            ('automatisierung-verlauf/', 'Nächster Schritt', 'Automatisierung einschalten &amp; Verlauf prüfen')],
))

# ---------------------------------------------------------------- Doppelte Kontakte
ARTIKEL.append(dict(K,
    ordner='doppelte-kontakte', kurz='Doppelte Kontakte zusammenführen',
    seitentitel='Doppelte Kontakte automatisch zusammenführen – condooOS',
    titel='Doppelte Kontakte <span>automatisch zusammenführen</span>',
    beschreibung='So vermeidest du doppelte Kontakte in condooOS: Kontaktabgleich für das ganze Konto einstellen oder Kontakte in einer Automatisierung zusammenführen.',
    lead='Jemand füllt dein Formular zweimal aus oder bucht einen Termin und ist schon in deiner Kontaktliste. condooOS erkennt das und führt beide Einträge zusammen. Hier siehst du, wo du das prüfst und anpasst.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Einstellungen & Automatisierungen', 'Für alle Nutzer'],
    inhalt=[
        ('html', '  <p><b>Zwei Möglichkeiten:</b></p>\n  <ul>\n    <li><b>Kontaktabgleich (Schritte 1 bis 3):</b> gilt für dein ganzes Konto. Für die meisten reicht das völlig.</li>\n    <li><b>Schritt in einer Automatisierung (Schritte 4 bis 6):</b> wenn du für einen bestimmten Ablauf eine eigene Regel brauchst.</li>\n  </ul>'),
        ('schritt', 1, 'Kontaktabgleich öffnen', 'Öffne die <span class="ui">Einstellungen</span>. Fahre oben mit der Maus auf <span class="ui">Daten &amp; Inhalte</span> und klicke auf <span class="ui">Contact Matching</span>. Das ist der Kontaktabgleich.'),
        ('bild', '01-menue.jpg', 'Menü Daten und Inhalte mit dem Eintrag Contact Matching', P((695, 153, 238, 36), (687, 14, 124, 34))),
        ('schritt', 2, 'Prüfen, was eingestellt ist', 'Jede Zeile ist ein Weg, auf dem ein Kontakt zu dir kommt, z.&nbsp;B. Formulare, Webhooks oder Kalenderbuchungen. Daneben steht, was bei einem Treffer passiert. Von Haus aus vergleicht condooOS <b>E-Mail oder Telefon</b> und führt den neuen Eintrag mit dem älteren zusammen. Passt das für dich, bist du schon fertig.'),
        ('bild', '02-uebersicht.jpg', 'Übersicht Kontaktabgleich mit allen Eingängen', P((290, 313, 945, 38), (533, 236, 420, 36))),
        ('schritt', 3, 'Eine Regel ändern', 'Klicke auf die Zeile, die du ändern willst. Unter <b>Was tun, wenn ein Kontakt übereinstimmt</b> wählst du, was passieren soll. Bei <b>Abgleichskriterien</b> legst du fest, welche Felder verglichen werden. <b>ODER</b> heißt: Ein Feld muss gleich sein. <b>UND</b> heißt: Alle Felder müssen gleich sein. Dann <span class="ui">Speichern</span>.'),
        ('bild', '03-regel.jpg', 'Regel für Formularübermittlungen bearbeiten', P((760, 397, 469, 40), (1125, 497, 104, 27), (760, 535, 469, 40))),
        ('hinweis', '<b>Vorsicht bei „Alle älteren Kontakte löschen und neuere behalten“:</b> Der ältere Kontakt wird in den neuen übernommen und danach gelöscht. Nimm im Zweifel immer den Standard „Mit älterem Kontakt zusammenführen“.'),
        ('schritt', 4, 'Eigene Regel: Automatisierung anlegen', 'Klicke auf <span class="ui">Automatisierungen</span>, <span class="ui">Neue Automatisierung</span> und <span class="ui">Trigger auswählen</span>. Suche nach „Kontakt“, klicke auf <span class="ui">Kontakt erstellt</span> und speichere rechts.'),
        ('bild', '04-ausloeser.jpg', 'Auslöser Kontakt erstellt in der Suche', P((16, 276, 287, 42), (12, 123, 295, 36))),
        ('schritt', 5, 'Schritt „Kontakte zusammenführen“ einfügen', 'Wechsle auf <span class="ui">Aktionen</span> und klicke auf <span class="ui">Kontakte zusammenführen</span>. Die Strategie lässt du auf „Mit älterem bestehendem Kontakt zusammenführen“. Klicke bei <b>Abgleichkriterien</b> auf das <b>Plus</b> und wähle <b>Primäre E-Mail</b>. Klicke noch einmal auf das Plus und wähle <b>Primäres Telefon</b>. Stelle die Logik auf <b>ODER</b>. Dann <span class="ui">Speichern</span>.'),
        ('bild', '05-abgleich.jpg', 'Abgleich nach E-Mail oder Telefon', P((925, 343, 320, 281), (1091, 305, 108, 30), (1200, 244, 32, 32))),
        ('schritt', 6, 'Verbinden und live schalten', 'Verbinde beide Schritte mit einer Linie. Klicke dann auf den Pfeil am Speichern-Knopf und auf <span class="ui">Save &amp; Publish Live</span>.'),
        ('bild', '06-live.jpg', 'Fertiger Ablauf und Speichern-Menü', P((1015, 106, 251, 44), (1202, 8, 66, 39))),
        ('tipp', 'Die Regel in einer Automatisierung hat immer Vorrang vor dem Kontaktabgleich in den Einstellungen.'),
    ],
    faq=[
        ('Welche Felder soll ich vergleichen?', 'Am besten E-Mail oder Telefon. Nur der Name reicht nicht: Zwei Menschen können gleich heißen, und dann würden fremde Daten vermischt.'),
        ('Woher weiß ich, welcher Kontakt übrig bleibt?', 'Beim Standard bleibt der ältere Kontakt. Die neuen Angaben werden bei ihm eingetragen.'),
        ('Was bedeutet „Nichts tun“?', 'Im Kontaktabgleich legt condooOS dann jeden Kontakt neu an, auch wenn es ihn schon gibt. In einer Automatisierung bekommst du stattdessen zwei Wege, JA und NEIN, je nachdem, ob ein passender Kontakt gefunden wurde.'),
        ('Gilt das auch beim Import einer CSV-Datei?', 'Ja. Dafür gibt es im Kontaktabgleich eine eigene Zeile „CSV-Importe“.'),
    ],
    weiter=[('kontakte-importieren/', 'Passend dazu', 'Kontakte importieren'),
            ('automatisierung-logik/', 'Mehr dazu', 'Bedingungen, Warten &amp; Logik')],
))

# ---------------------------------------------------------------- Newsletter
ARTIKEL.append(dict(K,
    ordner='newsletter-versenden', kurz='Einen Newsletter versenden',
    seitentitel='Einen Newsletter versenden – condooOS',
    titel='Einen <span>Newsletter</span> versenden',
    beschreibung='So verschickst du in condooOS einen einzelnen Newsletter: Betreff und Text schreiben, Empfänger wählen, testen und absenden.',
    lead='Du willst eine einzelne E-Mail an viele Kontakte schicken, zum Beispiel deinen Monats-Newsletter? Das machst du mit einem Broadcast. So heißt in condooOS eine Nachricht an viele Empfänger auf einmal.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Marketing', 'Für alle Nutzer'],
    inhalt=[
        ('html', '  <p><b>Das brauchst du vorher:</b></p>\n  <ul>\n    <li>einen verbundenen <b>E-Mail-Kanal</b> (<a href="../kanaele-verbinden/">so verbindest du ihn</a>)</li>\n    <li>Kontakte, die dem Empfang zugestimmt haben (<a href="../double-opt-in-einrichten/">Double-Opt-in einrichten</a>)</li>\n  </ul>'),
        ('schritt', 1, 'Neuen Broadcast anlegen', 'Klicke links auf <span class="ui">Marketing</span> und oben auf <span class="ui">Broadcasts</span>. Siehst du den Punkt nicht, schiebe die obere Leiste nach links. Klicke dann auf <span class="ui">Neuer Broadcast</span>.'),
        ('bild', '01-broadcasts.jpg', 'Seite Broadcasts mit dem Knopf Neuer Broadcast', P((1102, 86, 147, 40), (16, 519, 222, 35))),
        ('hinweis', '<b>Nimm als Erstes unten den Haken bei „Senden starten, sobald gespeichert“ heraus.</b> Dann heißt der Knopf „Entwurf speichern“, und du kannst nichts aus Versehen abschicken.'),
        ('schritt', 2, 'Kanal und Betreff festlegen', 'Gib einen <b>internen Namen</b> ein, den nur du siehst, z.&nbsp;B. „Newsletter Januar“. Wähle bei <b>Senden über</b> deinen E-Mail-Kanal. Trage dann den <b>Betreff</b> ein. Hast du eine fertige E-Mail-Vorlage, kannst du sie rechts auswählen.'),
        ('bild', '02-betreff.jpg', 'Interner Name, Kanal und Betreff des Newsletters', P((764, 457, 481, 40), (764, 239, 481, 40), (764, 321, 235, 40))),
        ('schritt', 3, 'Text schreiben', 'Scrolle nach unten und schreibe deine Nachricht. Mit <code>{{contact.first_name}}</code> wird jeder mit seinem Vornamen angesprochen. Unter <b>Anhänge</b> kannst du eine Datei mitschicken. Halte sie klein, sonst dauert der Versand länger.'),
        ('bild', '03-text.jpg', 'Text des Newsletters mit persönlicher Anrede', P((764, 194, 481, 196), (764, 456, 139, 26))),
        ('schritt', 4, 'Empfänger auswählen', 'Klicke oben auf <span class="ui">Zielgruppe</span> und dann auf <span class="ui">Nach Tag</span>. Wähle das Tag deiner Newsletter-Abonnenten. Bei <b>Erreicht</b> siehst du sofort, wie viele Kontakte es sind. Wähle hier nicht „Alle“, denn nicht jeder Kontakt hat deinem Newsletter zugestimmt.'),
        ('bild', '04-empfaenger.jpg', 'Zielgruppe nach Tag Newsletter', P((1107, 465, 85, 27), (1008, 258, 224, 86), (772, 596, 56, 17))),
        ('schritt', 5, 'Als Entwurf speichern', 'Prüfe, ob der Haken bei <b>Senden starten, sobald gespeichert</b> wirklich draußen ist. Klicke dann auf <span class="ui">Entwurf speichern</span>.'),
        ('bild', '05-entwurf.jpg', 'Knopf Entwurf speichern ohne Haken bei Senden starten', P((772, 644, 231, 44), (770, 618, 234, 20))),
        ('schritt', 6, 'Testen und absenden', 'Jetzt siehst du deinen Newsletter in der Übersicht. Klicke zuerst auf <span class="ui">Test senden</span> und lies die Mail in Ruhe durch. Passt alles, klicke auf <span class="ui">Starten</span>. Ab dann geht der Newsletter an alle Empfänger.'),
        ('bild', '06-start.jpg', 'Übersicht mit den Knöpfen Test senden und Starten', P((798, 80, 121, 40), (927, 80, 94, 40))),
        ('tipp', 'Prüfe im Test drei Dinge: Stimmt der Name in der Anrede? Funktionieren alle Links? Sieht die Mail auch auf dem Handy gut aus?'),
    ],
    faq=[
        ('Was passiert mit Kontakten, die sich abgemeldet haben?', 'condooOS überspringt sie automatisch. Du findest sie danach unter „Übersprungen“.'),
        ('Kann ich den Newsletter später verschicken?', 'Ja. Im Reiter „Zustellung“ trägst du Datum und Uhrzeit ein. Wie das geht, steht unter <a href="../broadcast-versenden/">Broadcast versenden und planen</a>.'),
        ('Was ist der Unterschied zur E-Mail-Sequenz?', 'Ein Newsletter geht einmal an alle gleichzeitig. Eine <a href="../email-sequenz-14-tage/">Sequenz</a> startet für jeden Kontakt einzeln und schickt mehrere Mails nacheinander.'),
        ('Kann ich den Newsletter zurückholen?', 'Nein. Bereits verschickte Mails sind weg. Läuft der Versand noch, kannst du ihn pausieren oder abbrechen.'),
    ],
    weiter=[('broadcast-empfaenger/', 'Nächster Schritt', 'Empfänger genau auswählen'),
            ('broadcast-versenden/', 'Passend dazu', 'Broadcast versenden, planen &amp; auswerten')],
))

# ---------------------------------------------------------------- Broadcast
ARTIKEL.append(dict(K,
    ordner='broadcast-versenden', kurz='Broadcast versenden und planen',
    seitentitel='Broadcast versenden, planen und auswerten – condooOS',
    titel='Einen <span>Broadcast</span> versenden und planen',
    beschreibung='So sendest du in condooOS eine Nachricht an viele Kontakte: Kanal wählen, Zeitpunkt planen, Tempo begrenzen und das Ergebnis ansehen.',
    lead='Ein Broadcast ist eine Nachricht an viele Kontakte auf einmal. Du bestimmst, über welchen Kanal sie geht, wer sie bekommt und wann sie rausgeht.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Marketing', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neuen Broadcast anlegen', 'Klicke links auf <span class="ui">Marketing</span>, oben auf <span class="ui">Broadcasts</span> und dann auf <span class="ui">Neuer Broadcast</span>.'),
        ('bild', '01-neu.jpg', 'Seite Broadcasts mit dem Knopf Neuer Broadcast', P((1102, 86, 147, 40), (16, 519, 222, 35))),
        ('schritt', 2, 'Kanal wählen und Nachricht schreiben', 'Bei <b>Senden über</b> stehen alle Kanäle, die du verbunden hast. Wähle den passenden aus und schreibe deine Nachricht. Fehlt ein Kanal, <a href="../kanaele-verbinden/">verbinde ihn zuerst</a>.'),
        ('bild', '02-nachricht.jpg', 'Kanal und Inhalt des Broadcasts', P((764, 321, 235, 40), (764, 239, 481, 40), (764, 457, 481, 40))),
        ('schritt', 3, 'Empfänger festlegen', 'Klicke oben auf <span class="ui">Zielgruppe</span>. Du kannst alle Kontakte nehmen oder nach Tag, gespeicherter Liste oder Filter eingrenzen. Bei <b>Erreicht</b> steht, wie viele Kontakte es sind.'),
        ('bild', '03-zielgruppe.jpg', 'Zielgruppe mit vier Auswahlmöglichkeiten', P((776, 257, 457, 165), (1162, 229, 71, 18))),
        ('schritt', 4, 'Zeitpunkt planen', 'Klicke oben auf <span class="ui">Zustellung</span>. Trage bei <b>Planen</b> Datum und Uhrzeit ein. Der Knopf heißt jetzt <span class="ui">Broadcast planen</span>. Klickst du darauf, geht die Nachricht zum geplanten Zeitpunkt von allein raus.'),
        ('bild', '04-planen.jpg', 'Broadcast für den 5. Januar um 9 Uhr geplant', P((764, 239, 492, 40), (772, 644, 363, 44))),
        ('hinweis', 'Unter dem Feld steht, welche Zeitzone gilt. Lässt du das Feld leer und ist der Haken bei <b>Senden starten, sobald gespeichert</b> gesetzt, geht die Nachricht <b>sofort</b> raus.'),
        ('schritt', 5, 'Tempo begrenzen', 'Bei <b>Maximum pro Minute</b> legst du fest, wie viele Nachrichten pro Minute rausgehen. <b>0</b> heißt: so schnell wie möglich. Bei großen Listen ist ein Limit sinnvoll, z.&nbsp;B. 50. So kommen nicht alle Antworten und Anrufe gleichzeitig.'),
        ('bild', '05-tempo.jpg', 'Feld Maximum pro Minute', P((764, 362, 492, 40))),
        ('schritt', 6, 'Ergebnis ansehen', 'Klicke in der Liste auf deinen Broadcast. Oben siehst du, wie viele Nachrichten <b>gesendet</b>, <b>fehlgeschlagen</b> oder <b>übersprungen</b> sind. Darunter steht der Fortschritt und ganz unten jeder einzelne Empfänger.'),
        ('bild', '06-auswertung.jpg', 'Auswertung mit Empfängern, gesendet, fehlgeschlagen und übersprungen', P((287, 153, 962, 71), (287, 248, 962, 66))),
        ('tipp', 'Hast du einen Fehler entdeckt? Solange der Broadcast noch geplant ist oder läuft, kannst du ihn auf dieser Seite mit <span class="ui">Abbrechen</span> stoppen.'),
    ],
    faq=[
        ('Was bedeutet „Übersprungen“?', 'Diese Kontakte haben die Nachricht absichtlich nicht bekommen, zum Beispiel weil sie sich abgemeldet haben.'),
        ('Was mache ich mit fehlgeschlagenen Nachrichten?', 'Prüfe beim Kontakt, ob E-Mail oder Telefonnummer stimmt. Danach kannst du den Versand für die fehlgeschlagenen Empfänger erneut versuchen.'),
        ('Muss mein Computer eingeschaltet bleiben?', 'Nein. Der Broadcast läuft im Hintergrund auf dem Server.'),
        ('Darf ich einfach alle Kontakte anschreiben?', 'Für Werbung brauchst du die Zustimmung des Empfängers, egal ob per E-Mail, SMS oder WhatsApp.'),
    ],
    weiter=[('newsletter-versenden/', 'Passend dazu', 'Einen Newsletter versenden'),
            ('broadcast-empfaenger/', 'Mehr dazu', 'Empfänger genau auswählen')],
))

# ---------------------------------------------------------------- Empfänger
ARTIKEL.append(dict(K,
    ordner='broadcast-empfaenger', kurz='Empfänger auswählen',
    seitentitel='Empfänger für Newsletter und Broadcast auswählen – condooOS',
    titel='Empfänger für Newsletter und Broadcast <span>auswählen</span>',
    beschreibung='So bestimmst du in condooOS genau, wer deinen Newsletter bekommt: nach Tag, gespeicherter Liste oder Filter, und wen du ausschließt.',
    lead='Nicht jede Nachricht passt für jeden. Hier siehst du, wie du nur die richtigen Kontakte anschreibst und andere gezielt auslässt.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Marketing', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Zielgruppe öffnen', 'Lege unter <span class="ui">Marketing</span> › <span class="ui">Broadcasts</span> einen neuen Broadcast an und klicke oben auf <span class="ui">Zielgruppe</span>. Du hast vier Möglichkeiten. Rechts oben bei <b>Erreicht</b> siehst du immer sofort, wie viele Kontakte es gerade sind.'),
        ('bild', '01-zielgruppe.jpg', 'Zielgruppe mit Alle, Nach Tag, Gespeicherte Liste und Nach Filter', P((776, 257, 457, 165), (1162, 229, 71, 18))),
        ('schritt', 2, 'Nach Tag', 'Klicke auf <span class="ui">Nach Tag</span> und wähle ein oder mehrere Tags. Bei mehreren Tags legst du darunter fest: <b>Beliebiger Tag</b> heißt, eines davon reicht. <b>Alle Tags</b> heißt, der Kontakt muss sie alle haben.'),
        ('bild', '02-tag.jpg', 'Auswahl nach dem Tag Newsletter', P((1107, 465, 85, 27), (1008, 258, 224, 86), (886, 499, 177, 23))),
        ('schritt', 3, 'Gespeicherte Liste', 'Hast du dir in den Kontakten schon eine <a href="../smart-listen/">Smart-Liste</a> gebaut, wähle <span class="ui">Gespeicherte Liste</span> und dann deine Liste. Der Broadcast erreicht genau die Kontakte, die in dieser Liste stehen.'),
        ('bild', '03-liste.jpg', 'Auswahl einer gespeicherten Liste', P((777, 431, 455, 40), (777, 349, 224, 71))),
        ('schritt', 4, 'Nach Filter', 'Mit <span class="ui">Nach Filter</span> grenzt du nach Kontaktdaten ein, z.&nbsp;B. nur Kunden, nur Kontakte eines Kollegen oder nur Kontakte mit E-Mail-Adresse. Weiter unten kannst du eigene Regeln hinzufügen. Alle Bedingungen gelten zusammen.'),
        ('bild', '04-filter.jpg', 'Zielgruppe nach Kontakttyp und Kontaktstatus filtern', P((1008, 351, 224, 71), (776, 480, 457, 56))),
        ('schritt', 5, 'Kontakte ausschließen', 'Scrolle nach unten. Bei <b>Tags ausschließen</b> klickst du alle Tags an, deren Kontakte die Nachricht <b>nicht</b> bekommen sollen, z.&nbsp;B. „Kunde“ bei einem Angebot für Neukunden. Mit <b>Kürzlich kontaktierte überspringen</b> lässt du alle aus, die in den letzten Tagen schon einen Broadcast bekommen haben.'),
        ('bild', '05-ausschliessen.jpg', 'Tags ausschließen und kürzlich kontaktierte überspringen', P((790, 275, 415, 58), (790, 345, 353, 33), (777, 443, 455, 67))),
        ('tipp', 'Schau vor dem Absenden noch einmal auf die Zahl bei <b>Erreicht</b>. Kommt sie dir viel zu hoch oder zu niedrig vor, stimmt meistens etwas an der Auswahl nicht.'),
    ],
    faq=[
        ('Warum bekommen am Ende weniger Kontakte die Nachricht als angezeigt?', 'Abgemeldete Kontakte werden erst beim Versand übersprungen. In der Zahl bei „Erreicht“ sind sie noch enthalten.'),
        ('Bekommen auch neue Kontakte einen Broadcast, der schon raus ist?', 'Nein. Für Kontakte, die später dazukommen, nimmst du eine <a href="../email-sequenz-14-tage/">E-Mail-Sequenz</a>.'),
        ('Wie gebe ich vielen Kontakten auf einmal ein Tag?', 'Das geht in der Kontaktliste mit den <a href="../sammelaktionen/">Sammelaktionen</a>.'),
    ],
    weiter=[('smart-listen/', 'Vorher', 'Smart-Listen anlegen'),
            ('broadcast-versenden/', 'Nächster Schritt', 'Broadcast versenden &amp; planen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
