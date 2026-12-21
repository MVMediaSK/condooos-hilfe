"""Kategorie „Posteingang“ – Runde 1 (nur Text + Bilder).
Neu bauen: python3 werkzeug/posteingang.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='posteingang', kat_name='Posteingang')
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='posteingang-ueberblick', kurz='Posteingang nutzen',
    seitentitel='Der Posteingang in condooOS: alle Nachrichten an einem Ort',
    titel='Der <span>Posteingang</span>: alle Nachrichten an einem Ort',
    beschreibung='So arbeitest du mit dem Posteingang von condooOS: E-Mail, SMS, WhatsApp, Social Media und Website-Chat in einer Liste – lesen, antworten, sortieren.',
    lead='Egal ob ein Kunde per E-Mail, WhatsApp oder über den Chat auf deiner Website schreibt – im Posteingang landet alles in einer einzigen Liste. So verpasst dein Team keine Anfrage mehr.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Posteingang', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Posteingang öffnen', 'Klicke links im Menü auf <span class="ui">Posteingang</span>. Die Seite hat drei Spalten: links die Liste der Unterhaltungen, in der Mitte der Verlauf der gewählten Unterhaltung, rechts die Details zum Kontakt.'),
        ('bild', '01-posteingang.jpg', 'Posteingang mit Liste, Verlauf und Kontaktdetails', [[20.0, 7.2, 19.8, 92.0], [40.0, 7.2, 43.6, 92.0], [83.8, 7.2, 15.6, 92.0]]),
        ('schritt', 2, 'Filtern und suchen', 'Über der Liste findest du die Suche und die Schnellfilter <b>Ungelesen</b>, <b>Alle</b>, <b>Wichtig</b>, <b>Zurückgestellt</b> und <b>Spam</b>. Über das Trichter-Symbol öffnest du weitere Filter, mit den Pfeilen änderst du die Sortierung. Ungelesene Unterhaltungen erscheinen fett.'),
        ('bild', '01-posteingang.jpg', 'Suche und Schnellfilter im Posteingang', [[20.4, 13.2, 19.0, 4.2], [20.4, 17.6, 19.0, 6.4], [32.4, 7.4, 6.6, 3.4]]),
        ('schritt', 3, 'Antworten', 'Klicke auf eine Unterhaltung. Im Verlauf siehst du alle bisherigen Nachrichten mit diesem Kontakt. Unten schreibst du deine Antwort, mit der Büroklammer hängst du Dateien an. Tipp: Mit gespeicherten Antworten geht das noch schneller – siehe <a href="../gespeicherte-antworten/">Gespeicherte Antworten</a>.'),
        ('schritt', 4, 'Neue Nachricht schreiben', 'Willst du selbst jemanden anschreiben, klicke oben neben „Nachrichten“ auf das <b>+</b>. Wähle den <b>Kanal</b> (z.&nbsp;B. E-Mail oder SMS), suche den <b>Empfänger</b> und schreib deine Nachricht. Unten entscheidest du: <b>Jetzt senden</b> oder <b>Planen</b> für einen späteren Zeitpunkt.'),
        ('bild', '02-neue-nachricht.jpg', 'Fenster Neue Nachricht mit Kanal, Empfänger und Nachricht', [[67.6, 16.8, 31.0, 7.6], [67.6, 26.6, 31.0, 7.6], [67.6, 36.6, 31.0, 13.4], [68.0, 85.0, 12.2, 4.4]]),
        ('tipp', 'Damit Nachrichten überhaupt ankommen und rausgehen können, muss mindestens ein <b>Kanal</b> verbunden sein – siehe <a href="../kanaele-verbinden/">Kanäle verbinden</a>.'),
        ('schritt', 5, 'Ordnung halten', 'Markiere wichtige Unterhaltungen mit dem <b>Stern</b>, stelle Erledigtes für später zurück (<b>Zurückgestellt</b>) und verschiebe unerwünschte Nachrichten in den <b>Spam</b>. Aus dem Spam-Ordner holst du sie bei Bedarf wieder zurück.'),
        ('hinweis', 'Das <b>Löschen</b> einer Unterhaltung entfernt ihren ganzen Verlauf dauerhaft. Willst du sie nur aus dem Blick haben, stelle sie lieber zurück.'),
    ],
    faq=[
        ('Kann der KI-Agent im Posteingang antworten?', 'Ja. Verbinde einen KI-Agenten mit einem Kanal (z.&nbsp;B. dem Website-Chat). Er antwortet dann selbstständig und übergibt, sobald ein Teammitglied antwortet. Siehe <a href="../ki-agent-erstellen/">KI-Agent erstellen</a>.'),
        ('Was sind „Ticketing“ und die „Opt-in-Listen“ oben?', '<b>Ticketing</b> ist ein Board für Support-Fälle mit eigenen Tags und Feldern. In den <b>Opt-in-Listen</b> verwaltest du, wer welchen Nachrichten zugestimmt hat (z.&nbsp;B. Newsletter).'),
    ],
    weiter=[('kanaele-verbinden/', 'Nächster Schritt', 'Kanäle verbinden &amp; Website-Chat einrichten')],
))

ARTIKEL.append(dict(K,
    ordner='kanaele-verbinden', kurz='Kanäle & Website-Chat',
    seitentitel='Kanäle verbinden und den Website-Chat in condooOS einrichten',
    titel='Kanäle verbinden &amp; <span>Website-Chat</span> einrichten',
    beschreibung='So verbindest du Kanäle mit dem condooOS-Posteingang und richtest einen Live-Chat für deine Website ein – Aussehen, Begrüßung, Schutz und Einbau-Code.',
    lead='Kanäle sind die Wege, auf denen dich Kunden erreichen: E-Mail, SMS, WhatsApp, Telegram – oder ein Chat-Fenster direkt auf deiner Website. Hier verbindest du sie und richtest Schritt für Schritt einen Website-Chat ein.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Posteingang', 'Für Admins'],
    inhalt=[
        ('schritt', 1, 'Kanal hinzufügen', 'Öffne <span class="ui">Posteingang</span> und klicke oben auf den Reiter <span class="ui">Kanäle</span>. Rechts oben klickst du auf <span class="ui">Verbinden</span>. Zur Auswahl stehen u.&nbsp;a. E-Mail, SMS, Telefon, Team-Chat, WhatsApp, Telegram, Slack, Live-Chat und API. Ausgegraute Kacheln sind noch nicht verfügbar.'),
        ('bild', '01-kanaele.jpg', 'Auswahl der Kanäle zum Verbinden', [[67.6, 16.8, 31.0, 54.8], [67.8, 45.2, 7.0, 12.4]]),
        ('schritt', 2, 'Website-Chat: Aussehen', 'Wähle <span class="ui">Live-Chat</span>. Es öffnet sich die Konfiguration mit einer <b>Live-Vorschau</b> rechts. Im Reiter <span class="ui">Darstellung</span> gibst du dem Kanal einen Namen (z.&nbsp;B. „Website-Chat“) und passt die Farben an deine Marke an.'),
        ('schritt', 3, 'Website-Chat: Texte', 'Im Reiter <span class="ui">Inhalt</span> legst du den <b>Anzeigetitel</b> oben im Chatfenster fest, einen Untertitel (z.&nbsp;B. „Wir antworten meist in wenigen Minuten“) und die <b>erste Begrüßungsnachricht</b>. Die Vorschau zeigt sofort, wie es aussieht.'),
        ('bild', '02-inhalt.jpg', 'Reiter Inhalt mit Titel und Begrüßung, rechts die Vorschau', [[6.4, 29.8, 40.0, 16.4], [6.4, 54.4, 40.0, 14.4], [73.4, 17.0, 14.0, 5.0]]),
        ('hinweis', 'Die vorgegebene Begrüßung ist auf Englisch („Hi there! How can we help you today?“). Ersetze sie durch einen deutschen Text, bevor du den Chat einbaust.'),
        ('schritt', 4, 'KI &amp; Schutz vor Missbrauch', 'Im Reiter <span class="ui">KI &amp; Sicherheit</span> siehst du, ob ein KI-Agent den Chat beantwortet. Zuweisen kannst du ihn im KI-Agenten unter <b>Kanäle</b>. Darunter legst du Grenzen fest, wie viele Nachrichten pro Minute erlaubt sind – das schützt vor Spam.'),
        ('bild', '03-ki-sicherheit.jpg', 'KI-Agent und Missbrauchsschutz für den Website-Chat', [[6.4, 25.2, 40.0, 13.6], [6.4, 61.4, 40.0, 16.4]]),
        ('schritt', 5, 'Speichern', 'Klicke unten auf <span class="ui">Speichern</span>. Der Kanal erscheint in der Liste mit Typ und Status. Über das Regler-Symbol rechts öffnest du die Einstellungen jederzeit wieder.'),
        ('bild', '04-liste.jpg', 'Gespeicherter Website-Chat in der Kanalliste', [[18.0, 20.8, 80.0, 5.6]]),
        ('schritt', 6, 'Chat auf der Website einbauen', 'Öffne den Kanal erneut und wechsle auf <span class="ui">Installation</span>. Kopiere mit <span class="ui">Copy Code</span> den Code-Schnipsel und füge ihn in den <code>&lt;head&gt;</code> deiner Website ein. Der Chat funktioniert auf jeder Domain. Alternativ gibt es einen <b>Standalone-Link</b>, der den Chat auf einer eigenen Seite öffnet.'),
        ('bild', '05-installation.jpg', 'Einbau-Code und Standalone-Link des Website-Chats', [[6.4, 27.2, 40.0, 15.8], [6.4, 69.4, 40.0, 5.4]]),
    ],
    faq=[
        ('Sehen Besucher den Chat sofort nach dem Speichern?', 'Nein. Der Kanal ist zwar „active“, empfängt aber erst Nachrichten, wenn du den Code auf einer Website einbaust oder den Standalone-Link teilst.'),
        ('Was ist die ALTCHA-Verifizierung?', 'Eine automatische Prüfung gegen Bots vor der ersten Nachricht. Sie ist standardmäßig aus, weil sie auch echte Besucher abschrecken kann. Schalte sie nur ein, wenn du viel Spam bekommst.'),
    ],
    weiter=[('gespeicherte-antworten/', 'Weiter', 'Gespeicherte Antworten anlegen')],
))

ARTIKEL.append(dict(K,
    ordner='gespeicherte-antworten', kurz='Gespeicherte Antworten',
    seitentitel='Gespeicherte Antworten (Textbausteine) im condooOS-Posteingang',
    titel='<span>Gespeicherte Antworten</span> anlegen',
    beschreibung='So legst du in condooOS Textbausteine für häufige Fragen an und fügst sie im Posteingang mit einem Kürzel wie /termin ein.',
    lead='Manche Fragen kommen immer wieder. Statt jedes Mal neu zu tippen, speicherst du die Antwort einmal ab und rufst sie im Posteingang mit einem kurzen Kürzel auf.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Posteingang', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Gespeicherte Antworten öffnen', 'Öffne <span class="ui">Posteingang</span> und klicke oben auf den Reiter <span class="ui">Gespeicherte Antworten</span>. Rechts oben klickst du auf <span class="ui">Neue Antwort</span>.'),
        ('bild', '01-liste.jpg', 'Seite Gespeicherte Antworten mit dem Knopf Neue Antwort', [[33.6, 1.6, 10.8, 4.0], [89.4, 8.8, 8.8, 4.8]]),
        ('schritt', 2, 'Kürzel, Titel und Text', 'Das <b>Kürzel</b> beginnt immer mit einem Schrägstrich, z.&nbsp;B. <code>/termin</code>. Der <b>Titel</b> hilft dir, die Antwort in der Liste wiederzufinden. Unter <b>Inhalt</b> schreibst du den eigentlichen Text. Über <span class="ui">Zusammenführungsfelder</span> fügst du Platzhalter wie den Vornamen ein – <code>{{contact.first_name}}</code> wird beim Senden durch den echten Namen ersetzt.'),
        ('bild', '02-neue-antwort.jpg', 'Neue gespeicherte Antwort mit Kürzel /termin', [[67.6, 21.4, 31.0, 5.6], [67.6, 34.2, 31.0, 5.6], [67.6, 45.8, 31.0, 23.4], [87.8, 42.0, 10.8, 3.6]]),
        ('schritt', 3, 'Speichern', 'Klicke auf <span class="ui">Neue Antwort</span> unten rechts. Die Antwort erscheint in der Liste. Über das Regler-Symbol bearbeitest du sie später, mit <span class="ui">Neuer Ordner</span> sortierst du viele Antworten nach Themen.'),
        ('bild', '03-gespeichert.jpg', 'Gespeicherte Antwort /termin in der Liste', [[18.0, 31.2, 80.0, 5.4]]),
        ('schritt', 4, 'Im Posteingang verwenden', 'Tippe beim Antworten im Posteingang einfach das Kürzel, z.&nbsp;B. <code>/termin</code>, um die gespeicherte Antwort einzufügen. Prüfe den Text kurz und sende ihn ab.'),
        ('tipp', 'Gute Kandidaten für gespeicherte Antworten: Öffnungszeiten, Link zum Buchungskalender, Anfahrt, Preise auf Anfrage, „Danke für deine Bewertung“.'),
    ],
    faq=[
        ('Kann ich eine gespeicherte Antwort wieder löschen?', 'Ja, über den roten Papierkorb in der Liste. Prüfe vorher, ob du sie wirklich nicht mehr brauchst.'),
    ],
    weiter=[('posteingang-ueberblick/', 'Grundlagen', 'Der Posteingang: alle Nachrichten an einem Ort')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
