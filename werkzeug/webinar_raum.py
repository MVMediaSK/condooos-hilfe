"""Webinar-Praxis: Live-Raum und Teilnehmer (23.12.2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

K = dict(kat_id='webseiten', kat_name='Sites')

ARTIKEL.append(dict(K, ordner='webinar-live-raum', kurz='Im Live-Raum zurechtfinden',
    seitentitel='Der Live-Webinar-Raum erklärt: Kamera, Bildschirm, Chat – condooOS',
    titel='So findest du dich im <span>Live-Webinar-Raum</span> zurecht',
    beschreibung='Kamera und Mikrofon, Bildschirm teilen, live gehen, Angebot einblenden und chatten: der Host-Raum in condooOS Schritt für Schritt.',
    lead='Gleich geht es los, und du siehst überall Knöpfe. Keine Sorge: Nach dieser Anleitung weißt du, was jeder macht. Öffne den Raum ruhig schon Tage vorher. Solange du nicht auf „Live gehen“ klickst, sieht dich niemand.',
    pills=['⏱ ca. 8 Minuten', 'Bereich: Sites', 'Für Live-Webinare'],
    inhalt=[
        ('html', """  <p><b>Zwei Seiten, ein Webinar:</b> Du sitzt im <b>Host-Raum</b>. Das ist dein Regiepult, das nur du siehst. Deine Teilnehmer sind auf der <b>öffentlichen Seite</b> und sehen nur dein Bild, den Chat und deine Angebote.</p>"""),
        ('schritt', 1, 'Den Raum öffnen', f'Klicke links auf {ui("Webseiten")} und oben auf {ui("Webinare")}. Öffne dein Webinar mit dem Stift und klicke oben auf {ui("Host-Raum")}. Fragt der Browser nach Kamera und Mikrofon, erlaubst du beides.'),
        ('bild', '01-webinar.jpg', 'Webinar mit dem Knopf Host-Raum', P((434, 175, 114, 40),)),
        ('schritt', 2, 'So ist der Raum aufgebaut', 'Links siehst du die <b>Vorschau</b>: genau das Bild, das gesendet wird. Darunter liegen die Knöpfe für Ton, Kamera und Bildschirm. Rechts findest du alles andere, von oben nach unten: Live-Stream, Übertragung, Angebote, Chat und Geräte.'),
        ('bild', '02-raum.jpg', 'Aufbau des Host-Raums mit Vorschau links und Bedienfeldern rechts', P((288, 204, 565, 316), (288, 538, 565, 125), (878, 203, 360, 501))),
        ('schritt', 3, 'Kamera und Mikrofon auswählen', f'Scrolle rechts ganz nach unten zu {ui("Geräte")}. Hast du ein Headset oder eine zweite Kamera, wählst du sie hier aus. Ist etwas nicht dabei? Steck es ein und klicke auf {ui("Geräte aktualisieren")}.'),
        ('bild', '03-geraete.jpg', 'Auswahl von Kamera und Mikrofon', P((895, 337, 326, 40), (895, 410, 326, 40), (895, 462, 326, 32))),
        ('schritt', 4, 'Kamera einschalten', f'Klicke auf {ui("Kamera aus")}. Der Knopf heißt dann „Kamera an“, und du siehst dich in der Vorschau. Der Knopf zeigt also immer, <b>was gerade ist</b>, nicht was passieren wird. Mit {ui("Mikrofon an")} daneben schaltest du dich stumm, zum Beispiel beim Husten.'),
        ('bild', '04-kamera.jpg', 'Trainerin in der Vorschau, Kamera und Mikrofon sind an', P((445, 550, 127, 44), (300, 550, 137, 44), (288, 204, 565, 316))),
        ('schritt', 5, 'Bildschirm teilen', f'Für deine Folien klickst du auf {ui("Bildschirm teilen")} und wählst im Browser das Fenster aus. Die Folien sind jetzt groß zu sehen, und du erscheinst klein unten rechts. Mit {ui("Teilen beenden")} bist du wieder im Vollbild.'),
        ('bild', '05-teilen.jpg', 'Geteilte Folie mit kleinem Kamerabild unten rechts', P((579, 550, 159, 44), (699, 430, 148, 85), (288, 204, 565, 316))),
        ('hinweis', '<b>Teile nur das eine Fenster, nicht den ganzen Bildschirm.</b> Sonst sehen alle deine E-Mails und Nachrichten, die gerade hereinkommen. Lass auf deiner Folie unten rechts etwas Platz, dort liegt dein Kamerabild.'),
        ('schritt', 6, 'Live-Stream anlegen und veröffentlichen', f'Beides machst du nur einmal pro Webinar. Klicke rechts auf {ui("Live-Stream erstellen")}, das ist die Leitung zu deinen Zuschauern. Steht darunter „Dieses Webinar ist ein Entwurf“, klickst du auf {ui("Veröffentlichen")}. Erst dann können Teilnehmer deine Seite öffnen. Live bist du damit noch nicht.'),
        ('bild', '04-kamera.jpg', 'Knöpfe Live-Stream erstellen und Veröffentlichen', P((895, 307, 326, 40), (895, 469, 326, 40))),
        ('schritt', 7, 'Live gehen', f'Der blaue Knopf {ui("Live gehen")} ist blass, solange noch etwas fehlt: der Live-Stream, die Veröffentlichung oder ein Bild. Ist alles da, klickst du darauf, und die Übertragung startet. Rechts unter <b>Übertragung</b> siehst du, ob gesendet wird und wie lange du schon live bist.'),
        ('bild', '06-live.jpg', 'Knopf Live gehen und die Anzeige der Übertragung', P((300, 207, 112, 44), (878, 143, 360, 161))),
        ('schritt', 8, 'Angebot einblenden', f'Unter <b>Produktangebote</b> warten die Angebote, die du vorher angelegt hast. Wähle, wie lange es zu sehen sein soll, und klicke im richtigen Moment auf {ui("Jetzt senden")}. Bei „Bis zum Stopp“ bleibt es, bis du es selbst wieder ausblendest.'),
        ('bild', '07-angebot.jpg', 'Angebot mit Anzeigedauer und dem Knopf Jetzt senden', P((1102, 180, 108, 32), (906, 180, 188, 32))),
        ('schritt', 9, 'Mit den Teilnehmern chatten', f'Im <b>Live-Chat</b> liest du die Nachrichten deiner Teilnehmer. Unten schreibst du selbst und schickst es mit dem blauen Pfeil ab. Kommt nichts mehr an, hilft oben rechts am Chat das Symbol {ui("Chat neu verbinden")}.'),
        ('bild', '08-chat.jpg', 'Live-Chat mit einer Nachricht zum Absenden', P((1185, 541, 36, 36), (895, 541, 282, 36), (895, 309, 326, 224), (1193, 273, 28, 28))),
        ('html', """  <h2>Zum Schluss: sauber beenden</h2>
  <p>Verabschiede dich, warte ein paar Sekunden und klicke dann auf <span class="ui">Stream beenden</span>. Der Knopf erscheint, sobald du live bist. Die Teilnehmer sehen dich leicht verzögert, deshalb die kurze Pause.</p>
  <h2>Deine Checkliste für den Webinar-Tag</h2>
  <ul>
    <li><b>Am Tag vorher:</b> Raum öffnen, Kamera, Ton und Folien ausprobieren.</li>
    <li><b>30 Minuten vorher:</b> Computer ans Stromkabel, Internet am besten per Kabel, andere Programme schließen, Mitteilungen ausschalten.</li>
    <li><b>15 Minuten vorher:</b> Host-Raum öffnen, Kopfhörer aufsetzen, Kamera an.</li>
    <li><b>5 Minuten vorher:</b> Live gehen und eine Begrüßungsfolie zeigen. So merkt jeder, dass er richtig ist.</li>
    <li><b>Zu Beginn:</b> Frag in die Runde „Hört ihr mich? Schreibt kurz Ja in den Chat“.</li>
  </ul>"""),
        ('hinweis', f'<b>Lass den Tab mit dem Host-Raum offen.</b> Schließt du ihn, endet deine Übertragung. Am besten klickst du oben auf {ui("Im Fenster öffnen")} und legst das Fenster auf einen zweiten Bildschirm. So behältst du Chat und Vorschau im Blick, während du die Folien zeigst.'),
        ('tipp', 'Halte vor dem ersten echten Termin eine Probe mit einer Person, die dir hilft. Lege dafür ein eigenes Test-Webinar an. Sie öffnet die öffentliche Seite auf dem Handy und sagt dir, ob Bild und Ton gut ankommen.'),
    ],
    faq=[
        ('Sehen mich die Leute, sobald ich die Kamera einschalte?', 'Nein. Vor „Live gehen“ siehst nur du dich in der Vorschau. Kamera und Bildschirm bleiben bis dahin in deinem Browser.'),
        ('„Live gehen“ lässt sich nicht anklicken. Warum?', 'Prüfe drei Dinge: Ist der Live-Stream angelegt? Ist das Webinar veröffentlicht? Ist die Kamera an oder ein Bildschirm geteilt?'),
        ('Die Kamera lässt sich nicht öffnen.', 'Klicke in der Adresszeile auf das Symbol neben der Adresse und erlaube Kamera und Mikrofon. Schließe andere Programme, die die Kamera benutzen, zum Beispiel Zoom oder Teams.'),
        ('Ich möchte ein Video mit Ton zeigen.', 'Teile den Browser-Tab, in dem das Video läuft, und setze beim Teilen das Häkchen bei „Tab-Audio teilen“. Ohne das Häkchen sehen alle das Video, hören aber nichts.'),
        ('Es heißt „Eine Übertragung ist bereits geöffnet“.', 'Der Raum ist noch in einem anderen Fenster offen. Schließe es. Ist keins mehr offen, klicke auf <b>Vorherige Übertragung freigeben</b>.'),
        ('Welcher Browser ist der richtige?', 'Eine aktuelle Version von Chrome, Edge oder Firefox am Computer.'),
        ('Können mich die Teilnehmer auch sehen und mit mir sprechen?', 'Im Webinar sprichst du, die anderen schreiben im Chat. Für ein Gespräch mit Bild und Ton in beide Richtungen nimmst du einen <a href="../besprechungsraeume/">Besprechungsraum</a>, dort haben bis zu 10 Personen Platz.'),
        ('Wird mein Webinar aufgezeichnet?', 'Wenn im Reiter „Stream“ der Schalter <b>Replay aufzeichnen</b> an ist. Prüfe das vorher, nachträglich geht es nicht.'),
    ],
    weiter=[('webinar-angebot/', 'Vorher anlegen', 'Im Webinar verkaufen'), ('webinar-erstellen/', 'Noch ganz am Anfang?', 'Ein Webinar erstellen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
