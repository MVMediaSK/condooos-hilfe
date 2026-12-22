"""Warum eine eigene Mail-Adresse? (Erklärung, Video = Projekt 42). Neu bauen: python3 werkzeug/eigene_mail.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTIKEL = [dict(kat_id='start', kat_name='Erste Schritte',
    ordner='eigene-mail-adresse', kurz='Warum eine eigene Mail-Adresse?',
    seitentitel='Warum eine eigene Mail-Adresse für condooOS?',
    titel='Warum eine <span>eigene Mail-Adresse</span>?',
    beschreibung='Warum steht bei condooOS mail.deine-firma.de in der Adresse? So bleibt dein altes Postfach unberührt und dein neues ist nur für Kunden da.',
    lead='Du schreibst aus condooOS und plötzlich steht da <b>max@mail.deine-firma.de</b>? Das ist Absicht: Dein altes Postfach ist für alles. Dein neues ist nur für deine Kunden.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: E-Mail', 'Für alle Nutzer'],
    inhalt=[
        ('h2', 'Das Problem mit dem alten Postfach'),
        ('html', '  <p>Deine Adresse <code>office@deine-firma.de</code> hast du vermutlich schon seit Jahren. Dort landen Rechnungen, Newsletter, Werbung und Spam. Und irgendwo dazwischen steckt die Anfrage eines echten Kunden.</p>'),
        ('bild', '02-altes-postfach.jpg', 'Eine echte Kundenanfrage geht zwischen Rechnungen, Newslettern, Werbung und Spam unter', []),
        ('html', '  <p>Deshalb bekommst du in condooOS ein zweites Postfach mit eigener Adresse. An deinem alten Postfach in Outlook, Thunderbird oder Apple Mail ändert sich nichts.</p>'),
        ('h2', '6 Gründe für die eigene Adresse'),
        ('schritt', 1, 'Du fängst sauber an', 'Die neue Adresse steht noch in keinem Newsletter-Verteiler und in keinem Online-Shop. Dort schreiben dir Menschen, die wirklich etwas von dir wollen.'),
        ('schritt', 2, 'Du arbeitest ab, statt zu sortieren', 'E-Mail, SMS und WhatsApp laufen in einem <b>Posteingang</b> zusammen, wenn du die Kanäle verbunden hast. Du suchst nicht mehr nach der wichtigen Nachricht, du beantwortest sie.'),
        ('bild', '05-ein-posteingang.jpg', 'E-Mail, SMS und WhatsApp laufen in einem Posteingang zusammen', []),
        ('schritt', 3, 'Alles steht beim richtigen Kontakt', 'Jemand füllt dein Kontaktformular aus und ist als Kontakt gespeichert. Du antwortest aus condooOS, und die Antwort deines Kunden kommt auch dort wieder an. So siehst du immer den ganzen Verlauf.'),
        ('bild', '04-kontaktformular.jpg', 'Kontaktformular links, gespeicherter Kontakt und Unterhaltung in condooOS rechts', []),
        ('schritt', 4, 'Dein bisheriges Postfach bleibt unberührt', 'Stell dir deine Domain wie ein Haus vor. Vorne hängt dein alter Briefkasten, und der bleibt, wie er ist. Daneben bekommt condooOS einen eigenen. Technisch ist das die <b>Subdomain</b> <code>mail.deine-firma.de</code> mit einem eigenen MX-Eintrag. Der MX-Eintrag legt fest, wo E-Mails ankommen.'),
        ('bild', '06-zwei-briefkaesten.jpg', 'Ein Haus mit zwei Briefkästen: links das alte Postfach, rechts das neue Postfach für Kunden', []),
        ('schritt', 5, 'Dein guter Ruf ist besser geschützt', 'E-Mail-Anbieter merken sich, wie vertrauenswürdig ein Absender ist. Newsletter und Kampagnen laufen über die neue Adresse. Geht dabei mal etwas schief, sind die Angebote und Rechnungen von deiner Hauptadresse deutlich besser geschützt.'),
        ('bild', '07-guter-ruf.jpg', 'Eine schiefgelaufene Kampagne trifft die neue Adresse, die Hauptadresse ist besser geschützt', []),
        ('schritt', 6, 'Dein Team kann übernehmen', 'Bist du im Urlaub oder krank, steckt die Anfrage nicht in deinem persönlichen Postfach fest. Kolleginnen und Kollegen mit Zugriff auf den Posteingang sehen den Verlauf und können antworten.'),
        ('hinweis', 'Damit die neue Adresse sauber bleibt, melde dich damit nirgends an und schreib sie nicht offen auf deine Website. Nimm dort lieber ein Kontaktformular.'),
        ('h2', 'Was gehört in welches Postfach?'),
        ('html', '  <ul>\n    <li><b>Altes Postfach</b> (<code>office@deine-firma.de</code>): Rechnungen von Lieferanten, Behörden, Newsletter, Anmeldungen, Privates</li>\n    <li><b>Neues Postfach</b> (<code>max@mail.deine-firma.de</code>): Anfragen, Angebote, Termine, Newsletter an deine Kunden und alle Antworten darauf</li>\n  </ul>'),
    ],
    faq=[
        ('Sieht die Adresse für Kunden nicht komisch aus?', 'Im Posteingang deiner Kunden steht vor allem dein <b>Absendername</b>, zum Beispiel „Max Huber“. Die Adresse dahinter fällt kaum jemandem auf. Den Namen legst du beim Einrichten selbst fest.'),
        ('Welche Adresse kommt auf meine Visitenkarte?', 'Am einfachsten ein QR-Code, der zu deinem Kontaktformular führt. Dann muss niemand etwas abtippen, und die Anfrage ist sofort in condooOS.'),
        ('Kommen meine E-Mails in Outlook weiter an?', 'Ja. Du richtest eine zusätzliche Subdomain ein. Die Einträge deiner Hauptdomain bleiben dabei, wie sie sind.'),
        ('Was ist, wenn mir ein Kunde weiter an die alte Adresse schreibt?', 'Dann kommt die E-Mail wie gewohnt in deinem alten Postfach an. Antworte ihm am besten aus condooOS. Schreibt er darauf zurück, läuft die Unterhaltung dort weiter.'),
        ('Muss es genau „mail“ heißen?', 'Nein. Üblich ist <code>mail.deine-firma.de</code>, aber auch <code>mail1</code> oder <code>kontakt</code> geht. Wichtig ist nur, dass es eine Subdomain ist und nicht deine Hauptdomain.'),
        ('Machen das andere Firmen auch so?', 'Ja. Viele große Unternehmen trennen Newsletter, automatische E-Mails und die Post ihrer Mitarbeiter über eigene Adressen.'),
        ('Bekomme ich dann nie wieder Spam?', 'Das kann niemand versprechen. Eine neue Adresse, die du nur für Kunden nutzt, bleibt aber deutlich sauberer als eine, die seit Jahren überall eingetragen ist.'),
    ],
    weiter=[('email-domain-verbinden/', 'Nächster Schritt', 'Eigene Domain verbinden'), ('posteingang-ueberblick/', 'Passt dazu', 'Der Posteingang im Überblick')],
)]

if __name__ == '__main__':
    for a in ARTIKEL:
        a['video'] = a['ordner'] + '.mp4'
        bauen(a, WURZEL)
        # Vorschaubild = Kernaussage statt erstem Artikelbild
        p = os.path.join(WURZEL, a['ordner'], 'index.html'); s = open(p, encoding='utf-8').read()
        s = s.replace('poster="bilder/02-altes-postfach.jpg"', 'poster="bilder/03-neues-postfach.jpg"', 1)
        open(p, 'w', encoding='utf-8').write(s)
