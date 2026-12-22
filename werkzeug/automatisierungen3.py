"""Kategorie „Automatisierungen“ – Double-Opt-in.
Neu bauen: python3 werkzeug/automatisierungen3.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='automation', kat_name='Automatisierungen')
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='double-opt-in-einrichten', kurz='Double-Opt-in einrichten',
    seitentitel='Double-Opt-in in condooOS einrichten – Newsletter-Anmeldung bestätigen lassen',
    titel='<span>Double-Opt-in</span> einrichten',
    beschreibung='So richtest du in condooOS ein Double-Opt-in ein: Liste anlegen, Bestätigungsmail mit Link verschicken und festlegen, was mit und ohne Bestätigung passiert.',
    lead='Beim Double-Opt-in bestätigt ein neuer Kontakt seine Anmeldung noch einmal per Klick in einer E-Mail. So weißt du, dass die Adresse wirklich ihm gehört und er deine E-Mails haben möchte. Einmal eingerichtet, läuft das von selbst.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Automatisierungen', 'Für alle Nutzer'],
    inhalt=[
        ('html', '  <p><b>Das brauchst du vorher:</b> ein <a href="../formular-erstellen/">Formular</a>, über das sich Leute anmelden, und einen <a href="../kanaele-verbinden/">verbundenen E-Mail-Kanal</a>, der die Bestätigungsmail verschickt.</p>'),
        ('schritt', 1, 'Opt-in-Listen öffnen', 'Klicke links auf <span class="ui">Posteingang</span> und oben auf <span class="ui">Opt-in-Listen</span>. Hier legst du fest, wofür dir jemand seine Zustimmung gibt. Klicke rechts oben auf <span class="ui">Neue Liste</span>.'),
        ('bild', '01-listen.jpg', 'Seite Opt-in-Listen mit dem Knopf Neue Liste', [[44.5, 1.8, 7.0, 3.4], [90.6, 8.8, 7.5, 4.7]]),
        ('schritt', 2, 'Liste „Newsletter“ anlegen', 'Gib der Liste einen <b>Namen</b> und eine kurze <b>Beschreibung</b> – beides sehen deine Kontakte auf der Abmeldeseite. Als <b>Kanal</b> wählst du E-Mail, als <b>Typ</b> Marketing. Den Haken bei <b>Standard-Einschreibung</b> lässt du weg, sonst landet jeder neue Kontakt automatisch auf der Liste, auch ohne Bestätigung. Klicke auf <span class="ui">Liste erstellen</span>.'),
        ('bild', '02-neue-liste.jpg', 'Neue Opt-in-Liste Newsletter mit Kanal E-Mail', [[67.6, 14.0, 31.0, 17.0], [67.6, 33.2, 31.0, 7.4], [67.6, 52.2, 22.0, 4.8], [83.4, 91.0, 14.7, 5.5]]),
        ('schritt', 3, 'Automatisierung mit Auslöser anlegen', 'Klicke links auf <span class="ui">Automatisierungen</span>, dann auf <span class="ui">Neue Automatisierung</span> und auf <span class="ui">Trigger auswählen</span>. Suche im Reiter <b>Auslöser</b> nach „Formular“ und klicke auf <span class="ui">Formular gesendet</span>. Rechts wählst du dein Anmeldeformular. Unter <b>Opt-in-Liste</b> nimmst du deine allgemeine Liste – nicht die Newsletter-Liste, denn dorthin soll der Kontakt erst nach der Bestätigung. Dann <span class="ui">Speichern</span>.'),
        ('bild', '03-ausloeser.jpg', 'Auslöser Formular gesendet mit Formular und allgemeiner Liste', [[77.8, 28.2, 20.7, 4.6], [77.8, 38.4, 20.7, 11.3], [88.4, 93.7, 10.6, 4.6]]),
        ('schritt', 4, 'Aktion „Double-Opt-in“ einfügen', 'Wechsle links auf den Reiter <span class="ui">Aktionen</span>, tippe „Opt“ in die Suche und klicke auf <span class="ui">Double-Opt-in</span>. Der neue Schritt erscheint unter dem Auslöser.'),
        ('bild', '04-aktion.jpg', 'Aktion Double-Opt-in in der Liste der Aktionen', [[13.4, 6.8, 6.2, 4.1], [0.9, 13.7, 18.4, 4.1], [0.9, 30.6, 18.2, 4.7]]),
        ('schritt', 5, 'Zeitraum und Liste einstellen', 'Rechts stellst du ein:<br>'
            '<b>Bestätigungszeitraum</b> – so viele Stunden hat der Kontakt Zeit zum Bestätigen, z.&nbsp;B. 48.<br>'
            '<b>Opt-in-Liste</b> – hier wählst du deine Liste „Newsletter“.<br>'
            '<b>Weiterleitung nach Bestätigung</b> – deine eigene Danke-Seite. Bleibt das Feld leer, zeigt condooOS eine fertige Bestätigungsseite.<br>'
            '<b>Senden via</b> – das Postfach, von dem die E-Mail kommt. Leer heißt: jeder verfügbare Kanal.'),
        ('bild', '05-einstellen.jpg', 'Einstellungen der Aktion Double-Opt-in', [[77.8, 38.3, 6.2, 4.8], [77.8, 54.7, 20.1, 4.8], [77.8, 65.0, 20.1, 4.7], [77.8, 81.5, 20.1, 5.0]]),
        ('schritt', 6, 'Bestätigungsmail schreiben', 'Scrolle rechts nach unten. Trage einen klaren <b>Betreff</b> ein, z.&nbsp;B. „Bitte bestätige deine Anmeldung zum Newsletter“. Schreibe darunter einen kurzen Text und klicke auf <span class="ui">Bestätigungslink einfügen</span>. condooOS setzt dann <code>{confirm_link}</code> in den Text – daraus wird in der E-Mail der persönliche Link. Dann <span class="ui">Speichern</span>.'),
        ('bild', '06-mail.jpg', 'Betreff und Text der Bestätigungsmail mit Bestätigungslink', [[77.8, 30.9, 20.1, 4.6], [77.8, 68.6, 12.4, 3.8], [77.8, 73.2, 20.1, 15.4], [88.4, 93.7, 10.6, 4.6]]),
        ('hinweis', 'Ohne <code>{confirm_link}</code> im Text kann niemand bestätigen. Halte die E-Mail außerdem werbefrei: Sie soll nur um die Bestätigung bitten.'),
        ('schritt', 7, 'Beide Ausgänge verbinden', 'Ziehe eine Linie vom Auslöser zum Schritt Double-Opt-in. Der Schritt hat unten zwei Ausgänge, und <b>beide</b> müssen verbunden sein:<br>'
            '<b>Opted In</b> (grün) – der Kontakt hat bestätigt und ist für die Liste angemeldet. Hier hängst du z.&nbsp;B. <span class="ui">Tag hinzufügen</span> mit dem Tag „Newsletter bestätigt“ an, danach vielleicht eine Willkommensmail.<br>'
            '<b>Nicht angemeldet</b> (orange) – die Zeit ist ohne Bestätigung abgelaufen. Soll nichts weiter passieren, nimmst du aus dem Reiter <b>Logik</b> den Schritt <span class="ui">Flow verlassen</span>.'),
        ('bild', '07-ablauf.jpg', 'Fertiger Ablauf mit den Ausgängen Opted In und Nicht angemeldet', [[58.8, 40.6, 25.8, 26.6], [32.6, 72.6, 25.6, 23.4], [61.4, 71.8, 26.4, 22.2]]),
        ('tipp', 'Möchtest du unbestätigte Kontakte gar nicht behalten? Dann hänge bei „Nicht angemeldet“ statt „Flow verlassen“ die Aktion <span class="ui">Kontakt löschen</span> an. Vorsicht: Das kann auch bestehende Kunden treffen, die das Formular ausfüllen und nicht bestätigen. Prüfe das vorher z.&nbsp;B. mit einer <a href="../automatisierung-logik/">Bedingung</a>.'),
        ('schritt', 8, 'Speichern und live schalten', 'Gib der Automatisierung über den <b>Stift</b> neben dem Namen einen klaren Namen. Oben zeigt ein <b>grüner Haken</b>, dass alles verbunden ist. Klicke dann auf den Pfeil am Speichern-Knopf: <b>Als Entwurf speichern</b> lässt sie noch aus, <b>Save &amp; Publish Live</b> schaltet sie ein.'),
        ('bild', '08-speichern.jpg', 'Speichern-Menü mit Entwurf und Save und Publish Live', [[72.0, 1.0, 2.3, 4.2], [83.3, 5.8, 15.9, 11.2]]),
        ('schritt', 9, 'Testen und Status prüfen', 'Fülle dein Formular einmal selbst mit deiner eigenen E-Mail-Adresse aus und klicke auf den Link in der E-Mail. Öffne danach deinen Kontakt und klappe links <span class="ui">Anmelde-Status</span> auf. Bei jeder Liste steht, ob der Kontakt <b>angemeldet</b> ist oder nicht (<b>Not subscribed</b>).'),
        ('bild', '09-status.jpg', 'Anmelde-Status eines Kontakts mit allen Opt-in-Listen', [[16.9, 40.6, 14.9, 35.0]]),
    ],
    faq=[
        ('Wo finde ich den Nachweis der Einwilligungen?', 'Unter <b>Posteingang › Opt-in-Listen</b> lädst du mit <span class="ui">Einwilligung exportieren</span> eine Übersicht herunter.'),
        ('Geht Double-Opt-in auch per SMS?', 'Ja. In der Aktion Double-Opt-in stellst du den <b>Kanaltyp</b> von E-Mail auf SMS um.'),
        ('Kann ich die Bestätigungsmail schöner gestalten?', 'Ja. Stelle das <b>E-Mail-Format</b> auf „HTML (formatiert)“. Dann sind Knöpfe, Bilder und dein Layout möglich. Der Platzhalter <code>{confirm_link}</code> muss auch dort vorkommen.'),
        ('Die Bestätigungsmail kommt nicht an – woran liegt das?', 'Prüfe zuerst den Spam-Ordner. Schau dann, ob die Automatisierung auf <b>Live</b> steht und ein E-Mail-Kanal verbunden ist. Im <a href="../automatisierung-verlauf/">Verlauf</a> siehst du, ob der Schritt gelaufen ist.'),
    ],
    weiter=[('automatisierung-verlauf/', 'Nächster Schritt', 'Automatisierung einschalten &amp; Verlauf prüfen'),
            ('formular-erstellen/', 'Passend dazu', 'Ein Formular erstellen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
