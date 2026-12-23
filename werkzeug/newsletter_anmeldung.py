"""Newsletter-Anmeldung auf der Website.
Neu bauen: python3 werkzeug/newsletter_anmeldung.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(kat_id='formulare', kat_name='Formulare',
    ordner='newsletter-anmeldung', kurz='Newsletter-Anmeldung auf der Website',
    seitentitel='Newsletter-Anmeldung für die Website erstellen – condooOS',
    titel='<span>Newsletter-Anmeldung</span> auf der Website',
    beschreibung='Anmeldeformular für deinen Newsletter erstellen, in die Website einbauen und die Adresse per Klick bestätigen lassen. Schritt für Schritt.',
    lead='Wer deinen Newsletter möchte, soll sich mit zwei Klicks anmelden können. Dafür brauchst du drei Dinge: ein kleines Formular, einen Platz auf deiner Website und eine automatische E-Mail, in der die Person ihre Anmeldung bestätigt. Hier siehst du, wie alles zusammengehört.',
    pills=pills(8, 'Formulare'),
    inhalt=[
        ('html', '  <p><b>So läuft es später ab:</b></p>\n  <ol>\n    <li>Jemand trägt auf deiner Website die E-Mail-Adresse ein.</li>\n    <li>condooOS schickt sofort eine E-Mail mit einem Bestätigungslink.</li>\n    <li>Nach dem Klick steht die Person auf deiner Newsletter-Liste.</li>\n    <li>Dein nächster Newsletter geht automatisch auch an sie.</li>\n  </ol>'),
        ('schritt', 1, 'Vorlage nehmen', f'Klicke auf {ui("Formulare")}, lege ein neues Formular an und suche nach „Newsletter“. Nimm die Vorlage <b>Newsletter signup</b>. Sie hat schon alles Wichtige: Vorname, E-Mail und ein Kästchen für die Einwilligung.'),
        ('bild', '01-vorlage.jpg', 'Vorlage Newsletter signup in der Suche', P((16, 168, 308, 238), (28, 74, 1224, 40))),
        ('schritt', 2, 'Auf Deutsch umstellen', 'Die Vorlage ist englisch. Von Hand klickst du jeden Text an und überschreibst ihn rechts. Schneller geht es mit der KI: Klicke oben auf das <b>Funken-Symbol</b>, passe unseren Text an dein Unternehmen an und schick ihn ab.'),
        ('bild', '02-auftrag.jpg', 'KI-Formular-Builder mit dem Auftrag für das Newsletter-Formular', P((938, 556, 335, 139), (945, 508, 235, 25))),
        kasten('Übersetze das Formular ins Deutsche, in der Du-Form. Überschrift: „Post vom Yogastudio Sonnenhof“. Darunter ein Satz: „Einmal im Monat Übungen für zu Hause und neue Kurstermine.“ Beim Einwilligungs-Kästchen lege eine Auswahl an: „Ja, ich möchte den Newsletter bekommen“. Auf dem Knopf steht: „Newsletter anfordern“.'),
        ('schritt', 3, 'Ergebnis prüfen', f'Warte, bis die KI fertig ist, und klicke auf {ui("Übernehmen")}. Erscheint danach noch ein gelbes Kästchen, klickst du noch einmal. Kontrolliere vor allem die Einwilligung: Das Kästchen muss da sein, und es muss am Anfang leer sein.'),
        ('bild', '03-ergebnis.jpg', 'Fertiges deutsches Formular mit Kästchen für die Einwilligung', P((300, 405, 330, 52), (290, 500, 638, 48))),
        ('html', '  <p><b>Was sollte auf dem Formular stehen?</b></p>\n  <ul>\n    <li><b>Was bekomme ich?</b> „Übungen für zu Hause“ klingt besser als „Newsletter abonnieren“.</li>\n    <li><b>Wie oft?</b> „Einmal im Monat“ nimmt die Angst vor zu vielen E-Mails.</li>\n    <li><b>So wenig Felder wie möglich:</b> Pflicht ist nur die E-Mail-Adresse. Der Vorname bleibt freiwillig.</li>\n    <li><b>Hinweis zum Datenschutz:</b> Ein kurzer Satz mit Link zu deiner Datenschutzerklärung und dass man sich jederzeit abmelden kann.</li>\n  </ul>'),
        ('schritt', 4, 'Hinweis nach dem Absenden', f'Wechsle oben auf {ui("Settings")}. Bei <b>Erfolgsmeldung</b> steht, was die Leute nach dem Absenden lesen. Weise sie auf die E-Mail hin, sonst vergessen viele den Klick auf den Link.'),
        ('bild', '04-meldung.jpg', 'Formulareinstellungen mit der Erfolgsmeldung', P((170, 239, 440, 60), (584, 8, 82, 30))),
        kasten('Fast geschafft! Bitte klicke jetzt auf den Link in unserer E-Mail.'),
        ('schritt', 5, 'Vorschau ansehen und veröffentlichen', f'Öffne die {ui("Vorschau")} und probiere das Formular aus. Schau es dir über {ui("Mobile")} auch in der Handy-Ansicht an. Passt alles, gehst du zurück und klickst auf {ui("Veröffentlichen")}.'),
        ('bild', '05-vorschau.jpg', 'Vorschau der Newsletter-Anmeldung', P((238, 287, 804, 72), (1038, 10, 66, 26))),
        ('schritt', 6, 'In die Website einbauen', f'Öffne deine Website im Bearbeiten-Modus. Klicke an die Stelle, an der das Formular stehen soll, dann auf das blaue Plus und auf den Baustein {ui("Formular")}. Wähle dein Newsletter-Formular aus und veröffentliche die Seite. Alle Einzelheiten: <a href="../formular-einbauen/">Formular oder Kalender einbauen</a>.'),
        ('bild', '06-einbauen.jpg', 'Bausteine der Website mit dem Baustein Formular', P((68, 366, 114, 74))),
        ('html', '  <p><b>Wo passt es am besten?</b></p>\n  <ul>\n    <li><b>Ganz unten in der Fußzeile:</b> Dann ist es auf jeder Seite zu sehen. So geht es: <a href="../globale-fusszeile/">Globale Fußzeile</a>.</li>\n    <li><b>Unter einem guten Text:</b> Wer bis zum Ende gelesen hat, möchte oft mehr.</li>\n    <li><b>Als Popup:</b> Fällt mehr auf, sollte aber nicht sofort erscheinen. So geht es: <a href="../popup-erstellen/">Popup erstellen</a>.</li>\n  </ul>\n  <p>Deine Website ist nicht mit condooOS gebaut? Dann kopierst du unter „Settings“ den <b>Einbettungscode</b> und fügst ihn dort ein.</p>'),
        ('schritt', 7, 'Anmeldung bestätigen lassen', 'Das Formular allein trägt noch niemanden richtig in die Liste ein. Dafür gibt es die Automatisierung: Startet, wenn das Formular abgesendet wird, dann folgt der Schritt <b>Double Opt-In</b>. Er schickt die E-Mail mit dem Bestätigungslink. Wähle beim Auslöser dein neues Newsletter-Formular aus. Wie du den Ablauf aufbaust, steht hier: <a href="../double-opt-in-einrichten/">Double-Opt-in einrichten</a>.'),
        ('bild', '07-bestaetigung.jpg', 'Automatisierung mit dem Schritt Double Opt-In', P((750, 290, 336, 152), (750, 70, 336, 174))),
        ('hinweis', '<b>Warum der Umweg?</b> Ohne Bestätigung könnte jeder eine fremde Adresse eintragen. Mit dem Klick kannst du später nachweisen, dass die Person deine E-Mails wirklich wollte. In Deutschland ist dieser Nachweis sehr wichtig.'),
        ('tipp', 'Mach zum Schluss selbst den Test: Melde dich auf deiner Website mit einer eigenen Adresse an und klicke auf den Link in der E-Mail. Erst wenn das klappt, machst du Werbung für deinen Newsletter.'),
    ],
    faq=[
        ('Wo sehe ich, wer sich angemeldet hat?', 'Beim Kontakt unter <b>Anmelde-Status</b> und in deiner Liste: <a href="../opt-in-listen/">Opt-in-Listen</a>. Alle abgeschickten Formulare findest du bei den <a href="../formular-eintraege/">Formular-Einsendungen</a>.'),
        ('Wie verschicke ich danach den Newsletter?', 'So: <a href="../newsletter-versenden/">Einen Newsletter versenden</a>. Als Empfänger wählst du deine Newsletter-Liste.'),
        ('Kann ich zur Anmeldung etwas verschenken?', 'Ja, zum Beispiel eine Checkliste als PDF. Das bringt oft deutlich mehr Anmeldungen: <a href="../freebie-verschicken/">Freebie automatisch verschicken</a>.'),
        ('Darf ich das Kästchen schon angekreuzt lassen?', 'Nein. Die Person muss es selbst anklicken, sonst gilt die Einwilligung nicht. Bei rechtlichen Fragen hilft dir deine Rechtsberatung.'),
    ],
    weiter=[('double-opt-in-einrichten/', 'Nächster Schritt', 'Double-Opt-in einrichten'), ('newsletter-versenden/', 'Danach', 'Einen Newsletter versenden')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
