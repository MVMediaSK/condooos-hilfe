"""Kanäle des Posteingangs, je Kanal eine Anleitung. Neu bauen: python3 werkzeug/kanaele.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='posteingang', kat_name='Posteingang')
NEU = (1016, 640, 232, 48)
def ui(t): return f'<span class="ui">{t}</span>'
OEFFNEN = f'Öffne {ui("Posteingang")} › {ui("Kanäle")} und klicke rechts oben auf {ui("Verbinden")}. '
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='kanaele-uebersicht', kurz='Welche Kanäle gibt es?',
    seitentitel='Welche Kanäle gibt es in condooOS?',
    titel='Welche <span>Kanäle</span> gibt es?',
    beschreibung='E-Mail, SMS, WhatsApp, Telegram, Slack, Team-Chat und mehr: welche Kanäle du in condooOS verbinden kannst, was du dafür brauchst und was extra kostet.',
    lead='Ein Kanal ist ein Weg, auf dem du mit Menschen schreibst. Du verbindest ihn einmal, danach landen alle Nachrichten im selben Posteingang. Hier siehst du, welche Kanäle es heute gibt und was du dafür brauchst.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Posteingang', 'Für Admins'],
    inhalt=[
        ('schritt', 1, 'Auswahl öffnen', OEFFNEN + 'Jede Kachel steht für einen Kanal. Farbige Kacheln kannst du sofort nutzen.'),
        ('bild', '01-auswahl.jpg', 'Alle Kanäle in der Auswahl', P((756, 145, 508, 381))),
        ('schritt', 2, 'Den passenden Kanal wählen', 'Überlege zuerst, wo deine Kunden dir schreiben. Für die meisten reichen am Anfang <b>E-Mail</b> und der <b>Live-Chat</b> auf der Website. SMS, WhatsApp oder Telegram kannst du später ergänzen.'),
        ('bild', '02-schreiben.jpg', 'E-Mail und Live-Chat in der Auswahl', P((764, 153, 111, 111), (764, 407, 111, 111))),
        ('html', '''<ul>
    <li><b>Email:</b> Newsletter, Bestätigungen und Antworten. Du brauchst eine eigene Domain oder ein Gmail-Konto. <a href="../email-domain-verbinden/">Zur Anleitung</a></li>
    <li><b>SMS:</b> kurze Nachrichten aufs Handy. Du brauchst eine Telefonnummer in condooOS. Zum Üben gibt es eine kostenlose Testleitung. <a href="../sms-kanal/">Zur Anleitung</a></li>
    <li><b>Telefon:</b> Anrufe über condooOS. Auch dafür brauchst du eine Telefonnummer. <a href="../telefonnummer-kaufen/">Zur Anleitung</a></li>
    <li><b>Team Chat:</b> interne Nachrichten nur für dein Team. Du brauchst nichts weiter. <a href="../team-chat/">Zur Anleitung</a></li>
    <li><b>WhatsApp Personal:</b> deine WhatsApp-Nummer im Posteingang. Du brauchst dein Handy und zahlst monatlich extra. <a href="../whatsapp-kanal/">Zur Anleitung</a></li>
    <li><b>Android SMS:</b> SMS über dein eigenes Android-Handy. Auch das kostet monatlich extra.</li>
    <li><b>Telegram:</b> Nachrichten an deinen Telegram-Bot. Du brauchst ein kostenloses Bot-Token. <a href="../telegram-kanal/">Zur Anleitung</a></li>
    <li><b>Slack:</b> Nachrichten aus deinem Slack. Du brauchst eine eigene Slack-App. <a href="../slack-kanal/">Zur Anleitung</a></li>
    <li><b>Live Chat:</b> ein Chatfenster auf deiner Website. <a href="../kanaele-verbinden/">Zur Anleitung</a></li>
    <li><b>API:</b> für Entwickler, die ein eigenes System anbinden. Ein Klick auf die Kachel legt den Kanal sofort an.</li>
  </ul>'''),
        ('schritt', 3, 'Auf Zusatzkosten achten', '<b>WhatsApp Personal</b> und <b>Android SMS</b> haben eine monatliche Gebühr pro Kanal. condooOS zeigt dir den Preis, bevor du zustimmst. Abgebucht wird er von deinem <a href="../wallet-aufladen/">Wallet</a>.'),
        ('bild', '03-kosten.jpg', 'Hinweis auf die monatliche Gebühr', P((441, 300, 398, 62))),
        ('schritt', 4, 'Was noch nicht geht', '<b>Graue Kacheln</b> lassen sich noch nicht anklicken. Das sind zurzeit Facebook Messenger, Instagram, WhatsApp Business und iMessage.'),
        ('bild', '04-demnaechst.jpg', 'Graue Kacheln in der Auswahl', P((1018, 407, 238, 111), (764, 534, 238, 111))),
        ('schritt', 5, 'Kanäle im Posteingang', 'Jeder verbundene Kanal bekommt links im Posteingang ein eigenes Symbol. Ein Klick zeigt nur die Nachrichten aus diesem Kanal. Mit dem obersten Symbol siehst du wieder alle.'),
        ('bild', '05-posteingang.jpg', 'Symbole der Kanäle links im Posteingang', P((79, 118, 43, 256), (79, 68, 43, 43))),
    ],
    faq=[
        ('Kann ich denselben Kanal mehrmals anlegen?', 'Ja. Du kannst zum Beispiel mehrere E-Mail-Adressen als eigene Kanäle anlegen. Gib ihnen klare Namen, damit dein Team sie unterscheiden kann.'),
        ('Wann kommen Instagram und Facebook?', 'Dafür gibt es noch keinen festen Termin. Sobald die Kachel farbig ist, kannst du den Kanal verbinden.'),
        ('Muss ich jeden Kanal einzeln prüfen?', 'Nein. Alle Nachrichten laufen im <a href="../posteingang-ueberblick/">Posteingang</a> zusammen.'),
    ],
    weiter=[('sms-kanal/', 'Nächster Schritt', 'SMS-Kanal einrichten'), ('kanal-bearbeiten/', 'Passt dazu', 'Kanäle anpassen und ordnen')],
))

ARTIKEL.append(dict(K,
    ordner='sms-kanal', kurz='SMS-Kanal einrichten',
    seitentitel='SMS-Kanal in condooOS einrichten und erste SMS senden',
    titel='<span>SMS-Kanal</span> einrichten und testen',
    beschreibung='So legst du in condooOS einen SMS-Kanal an, testest ihn kostenlos mit der Testleitung und schreibst deine erste SMS aus dem Posteingang.',
    lead='Eine SMS wird meist schnell gelesen. Hier richtest du den Kanal ein und schreibst deine erste SMS. Mit der Testleitung kannst du alles gefahrlos ausprobieren.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Posteingang', 'Für Admins'],
    inhalt=[
        ('schritt', 1, 'SMS auswählen', OEFFNEN + f'Wähle die Kachel {ui("SMS")}.'),
        ('bild', '01-kachel.jpg', 'Kachel SMS in der Auswahl', P((891, 153, 111, 111))),
        ('schritt', 2, 'Nummer festlegen', f'Gib dem Kanal einen Namen. Bei <b>Anbieter</b> lässt du „CRM-Telefon“ stehen. Unter <b>Telefonnummer</b> wählst du deine Nummer oder zum Üben <b>Test SMS</b>. Klicke auf {ui("Neuer Kanal")}.'),
        ('bild', '02-formular.jpg', 'Name, Anbieter und Telefonnummer', P((1012, 413, 229, 44), (768, 177, 473, 44), NEU)),
        ('hinweis', 'Die Testleitung <b>+0000000000</b> verschickt keine echten SMS und kostet nichts. Die Nachricht erscheint nur im Posteingang. Für echte SMS brauchst du eine eigene Nummer.'),
        ('schritt', 3, 'Kanal prüfen', 'Der neue Kanal steht jetzt mit seiner Nummer in der Liste. Der Status <b>active</b> bedeutet, dass er bereit ist.'),
        ('bild', '03-liste.jpg', 'SMS-Kanal in der Liste', P((98, 340, 1150, 50))),
        ('schritt', 4, 'Neue Nachricht beginnen', f'Gehe zu {ui("Posteingang")} und klicke oben neben „Nachrichten“ auf das Plus. Wähle bei <b>Kanal</b> deinen SMS-Kanal aus.'),
        ('bild', '04-auswahl.jpg', 'Kanalauswahl in einer neuen Nachricht', P((768, 325, 484, 31), (764, 175, 492, 40))),
        ('schritt', 5, 'SMS schreiben und senden', f'Suche den Empfänger und schreibe deinen Text. Unter dem Feld siehst du die Zeichen. Bleib möglichst unter 160, dann ist es <b>eine</b> SMS. Klicke auf {ui("Send Message")}.'),
        ('bild', '05-nachricht.jpg', 'Empfänger, Text und Zeichenzähler', P((764, 394, 481, 125), (764, 275, 111, 26), (772, 640, 186, 48))),
        ('schritt', 6, 'Unterhaltung ansehen', 'Deine SMS steht jetzt als Unterhaltung im Posteingang. Antwortet der Kontakt später auf deine echte Nummer, siehst du es genau hier.'),
        ('bild', '06-unterhaltung.jpg', 'SMS-Unterhaltung im Posteingang', P((584, 162, 436, 100), (81, 278, 39, 40))),
    ],
    faq=[
        ('Bei Telefonnummer steht keine eigene Nummer.', 'Dann hat dein Konto noch keine. Wie du eine bekommst, zeigt dir <a href="../telefonnummer-kaufen/">Eine Telefonnummer holen</a>. Wichtig: Deutsche Ortsnummern können in condooOS telefonieren, aber keine SMS verschicken. Wähle bei der Suche „SMS“ an und prüfe, welches Land passende Nummern hat, oder schreibe per <a href="../whatsapp-kanal/">WhatsApp</a>.'),
        ('Was kostet eine SMS?', 'Das hängt vom Land und von der Länge ab. Bezahlt wird aus deinem Wallet. Deine Preise findest du unter <a href="../ausgaben-ansehen/">Ausgaben ansehen</a>.'),
        ('Warum zählt meine SMS als zwei?', 'Lange Texte werden in mehrere Teile zerlegt. Mit Emojis passen weniger Zeichen in einen Teil. Der Zähler zeigt dir die Zahl der Teile.'),
        ('Darf ich jedem eine SMS schicken?', 'Für Werbung brauchst du vorher die Zustimmung des Empfängers.'),
    ],
    weiter=[('sms-automatisch/', 'Nächster Schritt', 'SMS automatisch senden'), ('kanaele-uebersicht/', 'Passt dazu', 'Welche Kanäle gibt es?')],
))

ARTIKEL.append(dict(K,
    ordner='whatsapp-kanal', kurz='WhatsApp verbinden',
    seitentitel='WhatsApp mit condooOS verbinden',
    titel='<span>WhatsApp</span> mit condooOS verbinden',
    beschreibung='So verbindest du deine WhatsApp-Nummer mit dem Posteingang von condooOS: Kanal wählen, Preis prüfen und mit dem Handy koppeln.',
    lead='Mit „WhatsApp Personal“ holst du deine WhatsApp-Nummer in den Posteingang. Du beantwortest Nachrichten dann direkt in condooOS und dein Team kann mithelfen.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Posteingang', 'Kostet monatlich extra'],
    inhalt=[
        ('html', '<p>Du brauchst dein Handy mit WhatsApp und genug Guthaben im <a href="../wallet-aufladen/">Wallet</a>.</p>'),
        ('schritt', 1, 'WhatsApp Personal auswählen', OEFFNEN + f'Wähle die Kachel {ui("WhatsApp Personal")}.'),
        ('bild', '01-kachel.jpg', 'Kachel WhatsApp Personal in der Auswahl', P((764, 280, 111, 111))),
        ('schritt', 2, 'Preis prüfen', 'Dieser Kanal hat eine monatliche Gebühr. condooOS zeigt dir den Betrag an. Er wird jeden Monat pro Kanal von deinem Wallet abgebucht.'),
        ('bild', '02-preis.jpg', 'Monatliche Gebühr für den Kanal', P((441, 300, 398, 62))),
        ('schritt', 3, 'Bestätigen und mit dem Handy koppeln', f'Bist du einverstanden, klicke auf {ui("Subscribe")}. Ist der Kanal angelegt, zeigt condooOS einen <b>QR-Code</b>. Öffne WhatsApp auf dem Handy, gehe zu <b>Verknüpfte Geräte</b> › <b>Gerät hinzufügen</b> und scanne den Code.'),
        ('bild', '03-bestaetigen.jpg', 'Knopf zum Bestätigen des Abos', P((682, 466, 157, 40))),
        ('schritt', 4, 'Nachrichten beantworten', 'WhatsApp bekommt links im Posteingang ein eigenes Symbol. Dort liest und beantwortest du ab jetzt deine Nachrichten.'),
        ('bild', '04-posteingang.jpg', 'Symbole der Kanäle links im Posteingang', P((79, 118, 43, 256))),
        ('hinweis', 'Nutze diesen Kanal für persönliche Gespräche und nicht für Massennachrichten. WhatsApp kann Nummern sperren, die viele unerwünschte Nachrichten verschicken.'),
    ],
    faq=[
        ('Wie kündige ich den Kanal wieder?', 'Lösche ihn in der Liste der Kanäle. Damit endet auch die monatliche Gebühr.'),
        ('Gibt es auch WhatsApp Business?', 'Die Kachel ist schon da, aber noch grau. Sie lässt sich zurzeit nicht verbinden.'),
        ('Kann ich WhatsApp weiter auf dem Handy nutzen?', 'Ja. condooOS wird als verknüpftes Gerät hinzugefügt, ähnlich wie WhatsApp Web.'),
        ('Geht das auch mit SMS vom eigenen Handy?', 'Ja, mit der Kachel <b>Android SMS</b>. Der Ablauf ist derselbe: Preis bestätigen und QR-Code mit dem Android-Handy scannen.'),
    ],
    weiter=[('gespeicherte-antworten/', 'Nächster Schritt', 'Gespeicherte Antworten anlegen'), ('kanaele-uebersicht/', 'Passt dazu', 'Welche Kanäle gibt es?')],
))

ARTIKEL.append(dict(K,
    ordner='telegram-kanal', kurz='Telegram verbinden',
    seitentitel='Telegram mit condooOS verbinden',
    titel='<span>Telegram</span> mit condooOS verbinden',
    beschreibung='So verbindest du einen Telegram-Bot mit condooOS und beantwortest Telegram-Nachrichten direkt im Posteingang.',
    lead='Deine Kunden schreiben gern über Telegram? Verbinde einen eigenen Telegram-Bot. Seine Nachrichten landen dann direkt in deinem Posteingang.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Posteingang', 'Für Admins'],
    inhalt=[
        ('html', '''<h2>Vorher: Bot in Telegram anlegen</h2>
  <ol>
    <li>Öffne Telegram und suche nach <b>@BotFather</b>. Achte auf den blauen Haken.</li>
    <li>Schreibe ihm <code>/newbot</code>.</li>
    <li>Gib deinem Bot einen Namen, z.&nbsp;B. „Praxis Sonnenhof“.</li>
    <li>Wähle einen Benutzernamen. Er muss auf <code>bot</code> enden, z.&nbsp;B. <code>praxis_sonnenhof_bot</code>.</li>
    <li>BotFather schickt dir ein <b>Token</b>, also eine lange Folge aus Zahlen und Buchstaben. Kopiere es.</li>
  </ol>'''),
        ('schritt', 1, 'Telegram auswählen', OEFFNEN + f'Wähle die Kachel {ui("Telegram")}.'),
        ('bild', '01-kachel.jpg', 'Kachel Telegram in der Auswahl', P((1018, 280, 111, 111))),
        ('schritt', 2, 'Bot-Token einfügen', 'Gib dem Kanal einen Namen und füge das Token von BotFather in das Feld <b>Bot-Token</b> ein.'),
        ('bild', '02-token.jpg', 'Feld für das Bot-Token', P((768, 413, 473, 44), (768, 177, 473, 44))),
        ('hinweis', 'Das Token ist wie ein Passwort. Wer es kennt, kann deinen Bot steuern. Gib es nicht weiter.'),
        ('schritt', 3, 'Kanal anlegen und testen', f'Klicke auf {ui("Neuer Kanal")}. Öffne dann deinen Bot in Telegram, tippe auf {ui("Starten")} und schreibe eine Nachricht. Schau danach in deinen Posteingang, ob sie angekommen ist.'),
        ('bild', '03-speichern.jpg', 'Knopf Neuer Kanal', P(NEU)),
        ('tipp', 'Dein Bot hat einen eigenen Link: <code>t.me/</code> und dahinter der Benutzername. Setze ihn auf deine Website oder in deine E-Mail-Signatur.'),
    ],
    faq=[
        ('Kann ich Kontakte über Telegram zuerst anschreiben?', 'Nein. Ein Telegram-Bot darf erst antworten, wenn die Person ihn gestartet oder ihm geschrieben hat.'),
        ('Kann ich mein privates Telegram verbinden?', 'Nein, dieser Kanal arbeitet mit einem Bot. Dein privates Telegram bleibt davon getrennt.'),
        ('Kostet der Bot etwas?', 'Bei Telegram ist das Anlegen eines Bots kostenlos.'),
        ('Ich habe das Token verloren.', 'Schreibe BotFather <code>/mybots</code>, wähle deinen Bot und öffne „API Token“. Dort siehst du es wieder.'),
    ],
    weiter=[('gespeicherte-antworten/', 'Nächster Schritt', 'Gespeicherte Antworten anlegen'), ('kanaele-uebersicht/', 'Passt dazu', 'Welche Kanäle gibt es?')],
))

ARTIKEL.append(dict(K,
    ordner='slack-kanal', kurz='Slack verbinden',
    seitentitel='Slack mit condooOS verbinden',
    titel='<span>Slack</span> mit condooOS verbinden',
    beschreibung='So verbindest du deine eigene Slack-App mit condooOS: Bot-Token, Signaturgeheimnis und Anfrage-URL Schritt für Schritt.',
    lead='Dein Team arbeitet mit Slack? Dann verbinde es mit condooOS. Du brauchst dafür eine eigene kleine Slack-App. Das klingt schwieriger, als es ist.',
    pills=['⏱ ca. 10 Minuten', 'Bereich: Posteingang', 'Für Admins'],
    inhalt=[
        ('html', '''<h2>Vorher: Slack-App anlegen</h2>
  <ol>
    <li>Öffne <code>api.slack.com/apps</code> und klicke auf <b>Create New App</b> › <b>From scratch</b>.</li>
    <li>Gib der App einen Namen und wähle deinen Slack-Workspace.</li>
    <li>Öffne <b>OAuth &amp; Permissions</b>. Füge unter <b>Bot Token Scopes</b> diese Rechte hinzu: <code>chat:write</code>, <code>im:history</code> und <code>app_mentions:read</code>.</li>
    <li>Klicke auf <b>Install to Workspace</b>. Danach siehst du das <b>Bot-Token</b>. Es beginnt mit <code>xoxb-</code>.</li>
    <li>Unter <b>Basic Information</b> findest du das <b>Signing Secret</b>. Das ist das Signaturgeheimnis.</li>
  </ol>'''),
        ('schritt', 1, 'Slack auswählen', OEFFNEN + f'Klicke auf die Kachel {ui("Slack")}. condooOS bringt dich zu den Integrationen. Öffne dort den Reiter {ui("Kommunikation")}.'),
        ('bild', '01-kachel.jpg', 'Kachel Slack in der Auswahl', P((1145, 280, 111, 111))),
        ('schritt', 2, 'Zugangsdaten eintragen', f'Füge im Feld <b>Slack</b> das Bot-Token und das Signaturgeheimnis ein. Klicke auf {ui("Verbinden")}.'),
        ('bild', '02-zugangsdaten.jpg', 'Bot-Token und Signaturgeheimnis', P((962, 453, 251, 116), (962, 585, 85, 32), (404, 161, 132, 33))),
        ('schritt', 3, 'Adresse in Slack hinterlegen', f'Kopiere die <b>Anfrage-URL</b>. Öffne in deiner Slack-App <b>Event Subscriptions</b>, schalte es ein und füge die Adresse bei <b>Request URL</b> ein. Ergänze unter <b>Subscribe to bot events</b> die Einträge <code>message.im</code> und <code>app_mention</code> und speichere.'),
        ('bild', '03-adresse.jpg', 'Anfrage-URL zum Kopieren', P((962, 656, 251, 46))),
        ('hinweis', 'Bot-Token und Signaturgeheimnis sind wie Passwörter. Gib sie nicht weiter.'),
    ],
    faq=[
        ('Welche Nachrichten kommen in condooOS an?', 'Direktnachrichten an deine Slack-App und Nachrichten, in denen sie mit @ erwähnt wird. Andere Unterhaltungen in Slack werden nicht übertragen.'),
        ('Slack will die App neu installieren.', 'Das ist normal, wenn du Rechte geändert hast. Klicke in Slack auf <b>Reinstall to Workspace</b>.'),
        ('Ich will nur bei neuen Anfragen benachrichtigt werden.', 'Verbinde Slack wie hier beschrieben und lege dann die Automation <a href="../slack-nachricht/">Slack-Nachricht bei neuer Anfrage</a> an.'),
    ],
    weiter=[('slack-nachricht/', 'Nächster Schritt', 'Slack-Nachricht bei neuer Anfrage'), ('team-chat/', 'Ohne Slack', 'Team-Chat in condooOS nutzen')],
))

ARTIKEL.append(dict(K,
    ordner='team-chat', kurz='Team-Chat nutzen',
    seitentitel='Team-Chat in condooOS einrichten',
    titel='<span>Team-Chat</span> für interne Nachrichten',
    beschreibung='So legst du in condooOS einen Team-Chat an und schreibst interne Nachrichten direkt im Posteingang, ohne zusätzliches Programm.',
    lead='Kurze Absprachen im Team müssen nicht über E-Mail laufen. Mit dem Team-Chat schreibt ihr euch direkt in condooOS. Kunden sehen davon nichts.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Posteingang', 'Für Admins'],
    inhalt=[
        ('schritt', 1, 'Team Chat auswählen', OEFFNEN + f'Wähle die Kachel {ui("Team Chat")}.'),
        ('bild', '01-kachel.jpg', 'Kachel Team Chat in der Auswahl', P((1145, 153, 111, 111))),
        ('schritt', 2, 'Name, Symbol und Zugriff', f'Gib dem Chat einen Namen, z.&nbsp;B. „Team intern“. Symbol und Farbe helfen dir beim Wiederfinden. Darunter legst du fest, ob <b>alle</b> oder <b>nur ausgewählte Benutzer</b> ihn sehen. Klicke auf {ui("Neuer Kanal")}.'),
        ('bild', '02-formular.jpg', 'Name, Symbol, Farbe und Zugriff', P((768, 177, 473, 44), (768, 273, 433, 40), (768, 413, 473, 113), NEU)),
        ('schritt', 3, 'Fertig angelegt', 'Der Team-Chat steht jetzt in der Liste deiner Kanäle.'),
        ('bild', '03-liste.jpg', 'Team-Chat in der Liste der Kanäle', P((98, 391, 1150, 50))),
        ('schritt', 4, 'Nachricht ans Team schreiben', f'Gehe zu {ui("Posteingang")} und klicke auf das Plus neben „Nachrichten“. Wähle bei <b>Kanal</b> deinen Team-Chat. Einen Empfänger brauchst du nicht. Schreibe deine Nachricht und klicke auf {ui("Send Message")}.'),
        ('bild', '04-nachricht.jpg', 'Nachricht an das ganze Team', P((764, 347, 492, 98), (764, 175, 492, 40), (772, 640, 133, 48))),
        ('schritt', 5, 'Team-Chat wiederfinden', 'Links im Posteingang hat der Team-Chat sein eigenes Symbol. Ein Klick zeigt nur eure internen Nachrichten.'),
        ('bild', '05-posteingang.jpg', 'Symbol des Team-Chats im Posteingang', P((79, 328, 43, 44))),
    ],
    faq=[
        ('Können Kunden den Team-Chat sehen?', 'Nein. Er ist nur für Benutzer deines Kontos.'),
        ('Kann ich mehrere Team-Chats anlegen?', 'Ja, zum Beispiel einen für den Vertrieb und einen für den Kundenservice. Wähle dann jeweils nur die passenden Benutzer aus.'),
        ('Wie bekommt mein Team Zugang?', 'Lade deine Kollegen als <a href="../team-einladen/">Mitarbeiter</a> ein.'),
    ],
    weiter=[('kanal-bearbeiten/', 'Nächster Schritt', 'Kanäle anpassen und ordnen'), ('posteingang-ueberblick/', 'Passt dazu', 'Der Posteingang im Überblick')],
))

ARTIKEL.append(dict(K,
    ordner='kanal-bearbeiten', kurz='Kanäle anpassen',
    seitentitel='Kanäle in condooOS anpassen: Name, Farbe, Zugriff und Reihenfolge',
    titel='Kanäle <span>anpassen und ordnen</span>',
    beschreibung='So änderst du Name, Symbol und Farbe eines Kanals in condooOS, legst fest, wer ihn sehen darf, und sortierst deine Kanäle.',
    lead='Mehrere Kanäle, ein Posteingang: Mit klaren Namen, Farben und Zugriffsrechten behält dein Team den Überblick.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Posteingang', 'Für Admins'],
    inhalt=[
        ('schritt', 1, 'Kanal öffnen', f'Gehe zu {ui("Posteingang")} › {ui("Kanäle")}. Klicke beim gewünschten Kanal rechts auf das Regler-Symbol.'),
        ('bild', '01-liste.jpg', 'Regler-Symbol rechts in der Liste', P((1172, 400, 32, 32), (98, 391, 1150, 50))),
        ('schritt', 2, 'Symbol wählen', 'Klicke auf das kleine Symbol, um die Auswahl zu öffnen. Suche mit einem englischen Wort, z.&nbsp;B. <code>users</code> oder <code>phone</code>, und klicke auf das passende Bild.'),
        ('bild', '02-symbol.jpg', 'Suche nach einem Symbol', P((773, 322, 310, 36), (768, 273, 40, 40))),
        ('schritt', 3, 'Name und Farbe ändern', 'Vergib einen klaren Namen und eine Farbe. Du kannst auch den Farbcode deiner Marke eintragen. Mit dem X daneben setzt du die Farbe zurück.'),
        ('bild', '03-farbe.jpg', 'Kanalname und Farbe', P((768, 177, 473, 44), (820, 273, 420, 40))),
        ('schritt', 4, 'Zugriff festlegen', f'Soll nicht jeder den Kanal sehen, wähle {ui("Nur ausgewählte Benutzer")}. Schalte dann die Personen ein, die ihn öffnen dürfen. Mindestens eine muss es sein. Admins sehen immer alle Kanäle.'),
        ('bild', '04-benutzer.jpg', 'Benutzer für den Kanal auswählen', P((768, 287, 473, 78), (768, 417, 473, 150))),
        ('schritt', 5, 'Reihenfolge ändern', 'Speichere deine Änderungen. In der Liste kannst du die Kanäle auch sortieren: Halte die sechs Punkte links kurz gedrückt und ziehe die Zeile an die neue Stelle.'),
        ('bild', '05-reihenfolge.jpg', 'Punkte zum Verschieben der Kanäle', P((108, 196, 28, 236))),
        ('hinweis', 'Das rote Papierkorb-Symbol löscht einen Kanal. Das lässt sich nicht rückgängig machen.'),
    ],
    faq=[
        ('Der Knopf zum Speichern ist blass.', 'Meist fehlt ein Name oder du hast „Nur ausgewählte Benutzer“ gewählt, aber noch niemanden eingeschaltet.'),
        ('Ein Kollege sieht einen Kanal nicht.', 'Öffne den Kanal und prüfe, ob diese Person unter „Zugewiesene Benutzer“ eingeschaltet ist.'),
        ('Kann ich die Telefonnummer eines SMS-Kanals ändern?', 'Beim Bearbeiten steht die Nummer nicht zur Auswahl. Lege für eine andere Nummer am besten einen neuen Kanal an.'),
    ],
    weiter=[('gespeicherte-antworten/', 'Nächster Schritt', 'Gespeicherte Antworten anlegen'), ('kanaele-uebersicht/', 'Passt dazu', 'Welche Kanäle gibt es?')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
