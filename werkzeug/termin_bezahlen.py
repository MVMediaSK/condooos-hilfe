"""Termine gegen Bezahlung.
Neu bauen: python3 werkzeug/termin_bezahlen.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(kat_id='kalender', kat_name='Kalender',
    ordner='termin-bezahlen', kurz='Termine gegen Bezahlung anbieten',
    seitentitel='Termine online buchen und gleich bezahlen lassen – condooOS',
    titel='Termine gegen <span>Bezahlung</span> anbieten',
    beschreibung='Kunden buchen online einen Termin und bezahlen ihn sofort. So verbindest du Kalender, Formular und Produkt – mit den zwei Fallen, die du kennen solltest.',
    lead='Beratung, Coaching, Massage oder Einzeltraining: Wer den Termin gleich bei der Buchung bezahlt, kommt auch. Und du musst keinem Geld hinterherlaufen. Hier richten wir das am Beispiel „Einzelstunde Rückentraining“ für 69 Euro ein.',
    pills=pills(12, 'Kalender'),
    inhalt=[
        ('html', '  <p><b>Vier Teile arbeiten zusammen:</b></p>\n  <ul>\n    <li><b>Zahlungsanbieter:</b> nimmt das Geld entgegen, zum Beispiel Stripe oder PayPal.</li>\n    <li><b>Produkt:</b> hier steht der Preis.</li>\n    <li><b>Checkout-Formular:</b> fragt Name und E-Mail ab, zeigt das Produkt und kassiert.</li>\n    <li><b>Terminart im Kalender:</b> benutzt genau dieses Formular.</li>\n  </ul>\n  <p>Den Preis suchst du bei der Terminart also vergeblich. Er kommt immer aus dem Formular.</p>'),
        ('schritt', 1, 'Zahlungsanbieter verbinden', f'Klicke auf {ui("Einstellungen")}, oben auf {ui("Entwickler")} und dann auf {ui("Integrationen")}. Verbinde dort Stripe, PayPal oder einen anderen Anbieter. Das machst du nur einmal. Genau erklärt ist es hier: <a href="../zahlungsanbieter-verbinden/">Zahlungsanbieter verbinden</a>.'),
        ('bild', '01-anbieter.jpg', 'Zahlungsanbieter Stripe, PayPal und weitere', [[44.9, 26.1, 25.5, 28.2], [72.0, 26.1, 25.3, 28.2]]),
        ('schritt', 2, 'Produkt mit Preis anlegen', f'Klicke auf {ui("Zahlungen")}, dann oben auf {ui("Produkte")} und auf {ui("Neues Produkt")}. Gib deinem Termin einen Namen, wähle als Produkttyp <b>Service</b> und trage weiter unten den Preis ein. Als Typ bleibt „Einmalig“ stehen. Zum Schluss klickst du auf {ui("Produkt erstellen")}.'),
        ('bild', '02-produkt.jpg', 'Neues Produkt mit dem Preis 69 Euro', P((1003, 315, 229, 68), (777, 386, 229, 66))),
        ('schritt', 3, 'Checkout-Formular nehmen', f'Klicke auf {ui("Formulare")} und auf {ui("Neues Formular")}. Nimm die Vorlage <b>Order / checkout</b>. Sie bringt alles mit: Kundendaten, Produktfeld, Summe und den Bereich zum Bezahlen.'),
        ('bild', '03-vorlage.jpg', 'Formularvorlage Order / checkout', P((20, 429, 298, 244))),
        ('schritt', 4, 'Auf Deutsch umstellen', 'Die Vorlage ist englisch. Von Hand klickst du jeden Text an und änderst ihn rechts. Schneller geht es mit der KI: Klicke oben auf das <b>Funken-Symbol</b> und schick ihr diesen Text. Warte, bis sie fertig ist, und klicke dann auf <span class="ui">Übernehmen</span>.'),
        ('bild', '04-ki.jpg', 'KI-Formular-Builder mit dem Auftrag zum Übersetzen', P((938, 559, 335, 135), (871, 9, 28, 28))),
        kasten('Übersetze alle Beschriftungen, Platzhalter und den Knopf ins Deutsche. Überschrift: Rückentraining buchen und bezahlen. Entferne das Gutscheinfeld. Das Produktfeld, die Summen und der Zahlungsbereich bleiben. Benenne das Formular um in: Rückentraining mit Zahlung.'),
        ('schritt', 5, 'Produkt auswählen', f'Klicke im Formular auf das Produktfeld und rechts auf den Reiter {ui("Produkte")}. Setze den Haken bei deinem Preis. Sofort steht das Produkt mit 69 Euro im Formular.'),
        ('bild', '05-auswahl.jpg', 'Produkt Einzelstunde Rückentraining ist ausgewählt', P((1052, 432, 190, 32), (1188, 63, 76, 26))),
        ('schritt', 6, 'Pflichtfeld einschalten', f'Wechsle rechts auf {ui("Einstellungen")} und schalte {ui("Pflichtfeld")} ein. Das ist wichtig: Der Kunde muss das Produkt selbst anklicken. Ohne Pflichtfeld könnte er das vergessen. Dann steht die Summe auf 0 Euro und er bucht, ohne zu bezahlen.'),
        ('bild', '06-pflichtfeld.jpg', 'Produktfeld mit eingeschaltetem Pflichtfeld', P((1032, 445, 221, 48), (292, 396, 688, 90))),
        ('schritt', 7, 'Prüfen und veröffentlichen', f'Öffne die {ui("Vorschau")} und klicke das Produkt an. Der Gesamtbetrag muss jetzt stimmen. Siehst du unten einen gelben Hinweis, ist noch kein Zahlungsanbieter verbunden. Passt alles, gehst du zurück und klickst auf {ui("Veröffentlichen")}.'),
        ('bild', '07-vorschau.jpg', 'Vorschau mit ausgewähltem Produkt und 69 Euro Gesamtbetrag', P((145, 377, 976, 70), (992, 552, 134, 44))),
        ('hinweis', '<b>Das Formular muss veröffentlicht sein.</b> Ist es noch ein Entwurf, zeigt der Kalender einfach sein normales Formular – ohne Preis und ohne Warnung. Deine Kunden würden dann buchen, ohne zu bezahlen.'),
        ('schritt', 8, 'Formular mit der Terminart verbinden', f'Klicke auf {ui("Kalender")}, öffne deinen Kalender und dann {ui("Buchungsarten")}. Lege mit {ui("Typ hinzufügen")} eine neue Terminart an oder bearbeite eine vorhandene über den Stift. Unter <b>Formular</b> wählst du dein Checkout-Formular aus und klickst auf {ui("Speichern")}.'),
        ('bild', '08-terminart.jpg', 'Terminart mit dem Formular Rückentraining mit Zahlung', P((779, 354, 451, 40), (1016, 648, 232, 40))),
        ('tipp', 'Jede Terminart kann ihr eigenes Formular haben. So bleibt das Kennenlerngespräch kostenlos und die Einzelstunde kostet Geld – im selben Kalender.'),
        ('schritt', 9, 'Rechnung automatisch verschicken', f'Öffne den Reiter {ui("Booking rules")}, das sind die Buchungsregeln. Schalte {ui("Automatisch eine bezahlte Rechnung erstellen")} ein. Dann bekommt der Kunde nach dem Bezahlen seine Rechnung per E-Mail. Klicke oben auf {ui("Änderungen speichern")} und veröffentliche den Kalender.'),
        ('bild', '09-rechnung.jpg', 'Schalter Automatisch eine bezahlte Rechnung erstellen', P((300, 618, 926, 62), (904, 96, 190, 40))),
        ('hinweis', '<b>Teste einmal alles selbst, bevor du den Link verschickst.</b> Stripe bietet dafür Test-Schlüssel und Testkarten, es fließt kein echtes Geld. Buche über deine Buchungsseite einen Termin und prüfe: Kam das Checkout-Formular? Steht die Zahlung unter „Transaktionen“? Kam die Rechnung an?'),
    ],
    faq=[
        ('Der Kunde sieht das falsche Formular. Warum?', 'Fast immer ist das Checkout-Formular noch ein Entwurf. Öffne es unter <b>Formulare</b> und klicke auf <b>Veröffentlichen</b>.'),
        ('Kann ich verschiedene Preise anbieten?', 'Ja. Lege im Produkt mehrere Preise an oder wähle im Formular mehrere Produkte aus. Der Kunde entscheidet sich dann für eines. Für ganz verschiedene Leistungen nimmst du besser eigene Terminarten.'),
        ('Geht das auch bei Workshops mit mehreren Teilnehmern?', 'Ja. Auch eine Gruppen-Terminart kann ein Checkout-Formular benutzen: <a href="../gruppentermine/">Gruppentermine und Workshops anbieten</a>.'),
        ('Wo sehe ich, wer bezahlt hat?', 'Unter <b>Zahlungen</b> im Reiter <b>Transaktionen</b>: <a href="../zahlungen-ueberblick/">Zahlungen im Überblick</a>.'),
        ('Was ist, wenn jemand absagt?', 'Plane ein, dass du das Geld selbst zurückzahlst. Lege vorher fest, bis wann eine Absage kostenlos ist, und schreib es ins Formular. Bei der Terminart kannst du unter <b>Buchungsrichtlinien</b> einstellen, wie lange vorher storniert werden darf.'),
    ],
    weiter=[('buchungskalender-erstellen/', 'Grundlage', 'Einen Buchungskalender erstellen'), ('termin-erinnerungen/', 'Passt dazu', 'Termin-Erinnerungen einrichten')],
))

ARTIKEL.append(dict(kat_id='kalender', kat_name='Kalender',
    ordner='termin-freigeben', kurz='Termine erst freigeben und Fristen festlegen',
    seitentitel='Termine freigeben, Vorlaufzeit und Stornofrist einstellen – condooOS',
    titel='Termine erst <span>freigeben</span> und Fristen festlegen',
    beschreibung='Nicht jede Online-Buchung soll sofort fest sein. So prüfst du Anfragen zuerst selbst und legst Vorlaufzeit, Stornofrist und den letzten buchbaren Tag fest.',
    lead='Eine Buchung in zehn Minuten? Ein Termin in elf Monaten? Eine Absage kurz vor Beginn? Mit ein paar Zahlen verhinderst du das. Und wenn du bei manchen Terminen erst selbst zustimmen möchtest, geht das auch. Unser Beispiel ist ein Hausbesuch, bei dem du vorher den Weg prüfen willst.',
    pills=pills(6, 'Kalender'),
    inhalt=[
        ('schritt', 1, 'Terminart öffnen', f'Klicke auf {ui("Kalender")}, öffne deinen Kalender und dann {ui("Buchungsarten")}. Mit {ui("Typ hinzufügen")} legst du eine neue Terminart an. Eine vorhandene bearbeitest du über den <b>Stift</b>. Alle folgenden Einstellungen gelten nur für diese eine Terminart.'),
        ('bild', '01-terminart.jpg', 'Terminarten im Kalender', P((1098, 278, 153, 44), (1198, 377, 36, 36))),
        ('schritt', 2, 'Fristen festlegen', 'Scrolle zu <b>Buchungsrichtlinien</b>. Dort stehen drei Felder. Hinter jeder Zahl wählst du Minuten, Stunden oder Tage. Eine 0 bedeutet: keine Grenze.'),
        ('bild', '02-fristen.jpg', 'Buchungsrichtlinien mit 60 Tagen, 24 Stunden und 24 Stunden', P((774, 192, 461, 216))),
        ('html', '  <ul>\n    <li><b>Buchen bis zu 60 Tage:</b> Kunden können höchstens 60 Tage im Voraus buchen. So bleibt dein Kalender für später frei.</li>\n    <li><b>Stornieren mindestens 24 Stunden:</b> Absagen geht nur bis einen Tag vorher.</li>\n    <li><b>Umplanen mindestens 24 Stunden:</b> Auch Verschieben geht nur bis einen Tag vorher.</li>\n  </ul>'),
        ('schritt', 3, 'Freigabe einschalten', f'Direkt darunter steht {ui("Genehmigung erforderlich")}. Schalte es ein, wenn du jede Anfrage erst selbst prüfen möchtest. Eine neue Buchung ist dann nur vorgemerkt. Fest wird sie erst, wenn du zustimmst.'),
        ('bild', '03-freigabe.jpg', 'Schalter Genehmigung erforderlich', P((774, 424, 461, 66))),
        ('schritt', 4, 'Vorlaufzeit und Puffer', f'Scrolle weiter nach unten. Bei <b>Mindestvorlaufzeit</b> trägst du ein, wie viel Zeit du vor einem Termin brauchst, hier 2 Tage. Mit <b>Puffer</b> hältst du vor und nach dem Termin Zeit frei, zum Beispiel für die Anfahrt. Danach klickst du auf {ui("Speichern")}.'),
        ('bild', '04-vorlauf.jpg', 'Dauer, Mindestvorlaufzeit und Puffer', P((922, 361, 330, 76), (757, 466, 495, 74))),
        ('schritt', 5, 'So wirkt es im Kalender', 'Beim Buchen sind jetzt nur noch die erlaubten Tage schwarz. Alles andere ist grau und lässt sich nicht anklicken: die nächsten zwei Tage und alles, was mehr als 60 Tage entfernt ist.'),
        ('bild', '05-kalender.jpg', 'Kalender mit freien und gesperrten Tagen', P((598, 478, 272, 170), (546, 662, 378, 50))),
        ('schritt', 6, 'Offene Anfragen finden', f'Hat jemand angefragt? Klicke oben auf {ui("Buchungen")} und schalte links {ui("Genehmigung ausstehend")} ein. Dann siehst du nur die Anfragen, die auf dich warten.'),
        ('bild', '06-offen.jpg', 'Buchungen mit dem Filter Genehmigung ausstehend', P((279, 497, 224, 38), (543, 285, 706, 48))),
        ('schritt', 7, 'Genehmigen oder ablehnen', f'Klicke auf die Anfrage. Oben erscheint ein gelbes Feld. Mit {ui("Genehmigen")} wird der Termin fest. Passt es nicht, klickst du auf {ui("Ablehnen")}.'),
        ('bild', '07-entscheiden.jpg', 'Anfrage mit den Knöpfen Genehmigen und Ablehnen', P((559, 239, 334, 42), (896, 239, 334, 42))),
        ('hinweis', '<b>Antworte zügig.</b> Solange du nicht entschieden hast, ist die angefragte Zeit belegt. Niemand sonst kann sie buchen. Schau am besten einmal am Tag nach.'),
        ('hinweis', '<b>Mach zuerst eine Testbuchung.</b> Buche einmal selbst mit deiner eigenen E-Mail-Adresse und genehmige die Anfrage. So siehst du genau, welche Mails deine Kunden bekommen.'),
        ('tipp', 'Schreib in die Beschreibung der Terminart, dass du jede Anfrage prüfst und dich zum Beispiel am selben Tag meldest. Dann wundert sich niemand, dass der Termin nicht sofort bestätigt ist.'),
    ],
    faq=[
        ('Wann ist die Freigabe sinnvoll?', 'Immer, wenn ein Termin nicht zu jedem passt: Hausbesuche, große Aufträge oder besondere Uhrzeiten. Für ein einfaches Kennenlerngespräch lässt du sie besser aus. Jede Wartezeit kostet Buchungen.'),
        ('Kann ich verschiedene Fristen haben?', 'Ja. Jede Terminart hat ihre eigenen Fristen. Das Telefonat geht dann noch am selben Tag, der Hausbesuch erst in zwei Tagen.'),
        ('Welche Stornofrist ist üblich?', 'Oft sind es 24 Stunden. Schreib sie deinen Kunden auch in die Beschreibung, damit sie vor der Buchung davon wissen.'),
        ('Kann ich einen Termin trotzdem verschieben?', 'Ja. Öffne die Buchung und klicke auf <b>Verschieben</b>. Mehr dazu: <a href="../buchungen-verwalten/">Buchungen verwalten</a>.'),
    ],
    weiter=[('termin-bezahlen/', 'Passt dazu', 'Termine gegen Bezahlung anbieten'), ('termin-erinnerungen/', 'Auch hilfreich', 'Termin-Erinnerungen einrichten')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
