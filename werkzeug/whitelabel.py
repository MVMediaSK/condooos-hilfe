"""Bereich „White Label“ – Kategorie „Marke & Design“.
Neu bauen: python3 werkzeug/whitelabel.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='wl-marke', kat_name='Marke &amp; Design')
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='white-label-logos', kurz='Firmenname, Logos und Favicon',
    seitentitel='White Label einrichten: Firmenname, Logos und Favicon in condooOS',
    titel='Firmenname, <span>Logos und Favicon</span> einrichten',
    beschreibung='So machst du condooOS zu deinem System: eigener Firmenname, Logo für hellen und dunklen Modus, kleines Logo, Favicon und App-Symbol.',
    lead='Mit deinem Namen und deinen Logos wird aus condooOS dein eigenes System. Deine Kunden sehen dann überall deine Marke. Das ist der erste Schritt beim Einrichten deines White Labels.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Einstellungen', 'Für White-Label-Partner'],
    inhalt=[
        ('html', '  <p><b>Das legst du dir vorher bereit:</b></p>\n  <ul>\n    <li>dein <b>Logo mit dunkler Schrift</b> für den hellen Modus</li>\n    <li>dein <b>Logo mit heller Schrift</b> für den dunklen Modus</li>\n    <li>dein <b>Zeichen ohne Schrift</b>, quadratisch, z.&nbsp;B. 512 × 512 Pixel</li>\n  </ul>\n  <p>Am besten eignen sich PNG-Dateien mit durchsichtigem Hintergrund.</p>'),
        ('schritt', 1, 'Logo-Seite öffnen', 'Klicke links unten im Menü auf <span class="ui">Einstellungen</span>. Fahre oben mit der Maus auf <span class="ui">Mein Konto</span> und klicke auf <span class="ui">Logos</span>. Links stellst du Name und Logos ein, rechts die Domains.'),
        ('bild', '01-oeffnen.jpg', 'Menü Mein Konto mit dem Punkt Logos', [[39.9, 1.5, 7.3, 3.6], [40.4, 12.4, 15.0, 4.2]]),
        ('schritt', 2, 'Firmenname eintragen', 'Trage unter <b>Öffentlicher Unternehmensname</b> den Namen ein, den deine Kunden sehen sollen. Er erscheint in der ganzen Plattform und in E-Mails. Steht dein Name nicht schon im Logo, setze zusätzlich den Haken bei <b>Unternehmensnamen neben dem Logo anzeigen</b>. Klicke dann rechts oben auf <span class="ui">Alle Änderungen speichern</span>.'),
        ('bild', '02-name.jpg', 'Feld Öffentlicher Unternehmensname und Speichern-Knopf', [[19.4, 30.9, 35.9, 4.7], [18.7, 40.0, 23.4, 4.1], [79.8, 9.5, 17.5, 4.8]]),
        ('schritt', 3, 'Großes Logo hochladen', 'Klicke unter <b>Logo (Heller Modus)</b> auf <span class="ui">Hochladen</span> und wähle dein Logo mit dunkler Schrift. Mache unter <b>Logo (Dunkler Modus)</b> dasselbe mit dem Logo mit heller Schrift.'),
        ('bild', '03-logo.jpg', 'Felder für das Logo im hellen und dunklen Modus', [[19.4, 51.2, 35.9, 10.7], [19.4, 63.2, 8.2, 3.7], [19.4, 72.2, 35.9, 10.9], [19.4, 84.3, 8.2, 3.7]]),
        ('hinweis', 'Logos werden <b>sofort gespeichert</b>, sobald du sie hochlädst, auswählst oder mit dem Papierkorb entfernst. Der Knopf „Alle Änderungen speichern“ gilt nur für den Namen und den Haken darunter.'),
        ('schritt', 4, 'Oder aus der Mediathek wählen', 'Liegt dein Logo schon in condooOS? Dann klicke auf <span class="ui">Medien</span> statt auf „Hochladen“ und wähle die Datei aus der Liste. Den Knopf gibt es nur bei den beiden großen Logos.'),
        ('bild', '04-mediathek.jpg', 'Mediathek mit den Logo-Dateien', [[14.5, 66.6, 35.6, 11.7]]),
        ('schritt', 5, 'Kleine Logos, Favicon und App-Symbol', 'Scrolle etwas nach unten. Hier lädst du dein Zeichen ohne Schrift hoch:<br>'
            '<b>Klein (Hell)</b> und <b>Klein (Dunkel)</b> – erscheinen, wenn die Seitenleiste eingeklappt ist.<br>'
            '<b>Favicon</b> – das kleine Bild oben im Browser-Tab.<br>'
            '<b>Mobile App</b> – das Symbol für die App auf dem Handy.'),
        ('bild', '05-klein.jpg', 'Felder für kleines Logo, Favicon und Mobile App', [[18.5, 29.6, 9.0, 19.2], [37.2, 29.6, 9.0, 19.2], [18.5, 50.4, 9.0, 17.4], [37.2, 50.4, 9.0, 17.4]]),
        ('schritt', 6, 'Ergebnis ansehen', 'Alle Felder sind jetzt gefüllt, und links oben in der Seitenleiste steht dein Logo.'),
        ('bild', '06-fertig.jpg', 'Alle Logos sind hochgeladen, das Logo steht in der Seitenleiste', [[1.6, 1.0, 12.8, 6.0], [18.5, 29.6, 28.0, 38.4]]),
        ('schritt', 7, 'Dunklen Modus prüfen', 'Klicke rechts oben auf den <b>Mond</b>. condooOS wechselt in den dunklen Modus. Ist dein Logo links oben auch hier gut zu lesen? Dann passt alles. Mit der <b>Sonne</b> schaltest du zurück.'),
        ('bild', '07-dunkel.jpg', 'Dunkler Modus mit gut lesbarem Logo in der Seitenleiste', [[96.5, 1.2, 2.8, 4.2], [1.6, 1.0, 12.8, 6.0]]),
        ('tipp', 'Hat dein kleines Logo im dunklen Modus einen weißen Kasten? Dann ist der Hintergrund der Datei nicht durchsichtig. Speichere das Zeichen als PNG ohne Hintergrund und lade es bei „Klein (Dunkel)“ neu hoch.'),
    ],
    faq=[
        ('Der Speichern-Knopf ist grau – warum?', 'Dann darf deine Rolle Logos und Firmenname nicht ändern. Bitte den Inhaber des Kontos, dir das Recht dafür zu geben.'),
        ('Warum sehe ich den Knopf „Medien“ nicht?', 'Die Mediathek ist in deinem Tarif nicht enthalten. Hochladen kannst du deine Logos trotzdem.'),
        ('Im Browser-Tab steht noch das alte Symbol. Was tun?', 'Browser merken sich das Favicon eine Weile. Lade die Seite neu oder schließe den Tab und öffne ihn noch einmal.'),
        ('Wie tausche ich ein Logo später aus?', 'Klicke beim gleichen Feld wieder auf <span class="ui">Hochladen</span>. Das neue Bild ersetzt das alte sofort.'),
    ],
    weiter=[('firmendaten-hinterlegen/', 'Nächster Schritt', 'Firmendaten hinterlegen'),
            ('condooos-kennenlernen/', 'Passend dazu', 'condooOS kennenlernen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
