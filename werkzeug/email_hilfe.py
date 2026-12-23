"""E-Mail kommt nicht an.
Neu bauen: python3 werkzeug/email_hilfe.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(kat_id='posteingang', kat_name='Posteingang',
    ordner='email-kommt-nicht-an', kurz='E-Mail kommt nicht an',
    seitentitel='E-Mail kommt nicht an: Ursache finden – condooOS',
    titel='E-Mail kommt nicht an? <span>So findest du den Grund</span>',
    beschreibung='Dein Kunde sagt, er hat keine E-Mail bekommen? Mit diesen sechs Prüfungen findest du in condooOS schnell heraus, woran es liegt.',
    lead='„Ich habe keine E-Mail bekommen.“ Den Satz hört jeder irgendwann. Meist steckt etwas Kleines dahinter: ein Tippfehler, eine gesperrte Adresse oder der Spam-Ordner. Geh die Punkte der Reihe nach durch, dann hast du den Grund in wenigen Minuten.',
    pills=pills(6, 'Posteingang'),
    inhalt=[
        ('schritt', 1, 'Wurde die E-Mail überhaupt verschickt?', f'Öffne den Kontakt. Unter {ui("Aktivität")} steht alles, was passiert ist. Findest du dort <b>Nachricht gesendet</b> mit der richtigen Uhrzeit, hat condooOS die E-Mail abgeschickt. Steht dort nichts, wurde sie nie verschickt. Dann lies bei Schritt 3 weiter.'),
        ('bild', '01-gesendet.jpg', 'Aktivität am Kontakt mit dem Eintrag Nachricht gesendet', P((517, 189, 539, 165), (498, 74, 91, 28))),
        ('schritt', 2, 'Stimmt die Adresse?', f'Klappe links {ui("E-Mails")} auf und lies die Adresse Buchstabe für Buchstabe. Typische Fehler: „gmial“ statt „gmail“, „.con“ statt „.com“ oder ein vergessener Punkt. Frag im Zweifel kurz telefonisch nach.'),
        ('bild', '02-adresse.jpg', 'Aufgeklappte E-Mail-Adresse am Kontakt', P((272, 428, 171, 108))),
        ('schritt', 3, 'Ist die Adresse gesperrt?', f'Klappe links {ui("Anmelde-Status")} auf. Siehst du dort ein <b>rotes Feld</b> mit „Suppressed“? Dann verschickt condooOS an diese Adresse nichts mehr. Der Grund steht gleich dahinter.'),
        ('bild', '03-gesperrt.jpg', 'Rotes Feld Suppressed: hard_bounce am Kontakt', P((284, 421, 147, 74), (272, 367, 171, 36))),
        ('html', '  <p><b>Was heißt „hard_bounce“?</b> Eine frühere E-Mail kam als unzustellbar zurück, meistens weil es die Adresse nicht gibt. condooOS sperrt sie dann von selbst. Das ist gut so: Wer immer wieder an falsche Adressen schreibt, landet auch bei allen anderen schneller im Spam.</p>'),
        ('schritt', 4, 'Sperre aufheben', f'Klicke im roten Feld auf {ui("Zurücksetzen")}. Oben erscheint kurz „Suppression cleared“ und das rote Feld ist weg. Mach das aber nur, wenn du die Adresse geprüft und berichtigt hast. Sonst kommt die nächste E-Mail wieder zurück.'),
        ('bild', '04-aufgehoben.jpg', 'Meldung Suppression cleared, das rote Feld ist verschwunden', P((901, 25, 354, 52), (272, 367, 171, 36))),
        ('schritt', 5, 'Ist deine Domain in Ordnung?', f'Kommt bei <b>niemandem</b> etwas an? Dann liegt es an deinem Versand. Öffne {ui("Einstellungen")}, dann {ui("Entwickler")} und {ui("Kommunikation")}. Neben deiner Domain muss ein <b>grüner Haken</b> stehen. Fehlt er, klicke auf die Domain und dann auf {ui("DNS-Prüfung aktualisieren")}.'),
        ('bild', '05-domain.jpg', 'Integrationen mit grünem Haken neben der Domain', P((298, 380, 176, 34), (404, 161, 133, 34))),
        ('schritt', 6, 'Ist noch Guthaben da?', 'E-Mails kosten einen kleinen Betrag aus deinem Wallet. Ist es leer, geht nichts mehr hinaus. Deinen Stand siehst du in den Einstellungen unter <b>Abrechnung &amp; Sicherheit</b>. So lädst du es auf: <a href="../wallet-aufladen/">Dein Wallet aufladen</a>.'),
        ('bild', '06-guthaben.jpg', 'Guthaben im Wallet', P((98, 253, 557, 316))),
        ('hinweis', '<b>Alles in Ordnung und trotzdem nichts da?</b> Dann liegt die E-Mail fast immer im Spam. Bitte deinen Kunden, dort nachzusehen und auf „Kein Spam“ zu klicken. Bei Gmail lohnt auch ein Blick in den Reiter „Werbung“.'),
        ('tipp', 'Schick dir selbst eine Test-E-Mail an eine private Adresse. Kommt sie an, funktioniert dein Versand, und du suchst nur noch beim einzelnen Kontakt. Erfinde zum Testen keine Adressen: Sie kommen zurück und schaden deinem Ruf als Absender.'),
    ],
    faq=[
        ('Im Posteingang passiert beim Senden nichts. Warum?', 'Bleibt dein Text nach dem Klick auf Senden einfach stehen, ist die Adresse wahrscheinlich gesperrt. Schau beim Kontakt unter <b>Anmelde-Status</b> nach, siehe Schritt 3.'),
        ('Nur mein Newsletter kommt nicht an, normale E-Mails schon. Woran liegt das?', 'Dann steht der Kontakt vermutlich nicht auf der Liste oder hat sich abgemeldet. Auch das siehst du im <b>Anmelde-Status</b>. Melde niemanden ohne Zustimmung wieder an. Mehr dazu: <a href="../opt-in-listen/">Opt-in-Listen anlegen und verwalten</a>.'),
        ('Die E-Mail sollte aus einer Automatisierung kommen. Was prüfe ich?', 'Ob die Automatisierung eingeschaltet ist und wirklich gestartet wurde. Schritt für Schritt: <a href="../automatisierung-laeuft-nicht/">Automatisierung läuft nicht</a>.'),
        ('Meine E-Mails landen oft im Spam. Was hilft?', 'Eine eigene Adresse, ein langsamer Start und E-Mails, auf die Menschen antworten. Warum das so ist, liest du hier: <a href="../eigene-mail-adresse/">Warum eine eigene Mail-Adresse?</a>'),
    ],
    weiter=[('automatisierung-laeuft-nicht/', 'Passt dazu', 'Automatisierung läuft nicht'), ('email-domain-verbinden/', 'Auch hilfreich', 'E-Mails mit eigener Domain verschicken')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
