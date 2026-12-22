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
    weiter=[('white-label-domains/', 'Nächster Schritt', 'White-Label-Domains verbinden'),
            ('condooos-kennenlernen/', 'Passend dazu', 'condooOS kennenlernen')],
))

ARTIKEL.append(dict(K,
    ordner='white-label-domains', kurz='White-Label-Domains verbinden',
    seitentitel='White-Label-Domains in condooOS verbinden: Frontend, Backend, Medien und Statusseite',
    titel='<span>White-Label-Domains</span> verbinden',
    beschreibung='So läuft condooOS unter deiner eigenen Adresse: Domain eintragen, CNAME beim Domain-Anbieter anlegen, speichern und testen.',
    lead='Mit einer eigenen Domain melden sich deine Kunden unter deiner Adresse an, zum Beispiel app.deinedomain.de. Das Prinzip ist bei jeder Domain gleich: eintragen, beim Domain-Anbieter einen CNAME anlegen, speichern, testen.',
    pills=['⏱ ca. 15 Minuten', 'Bereich: Einstellungen', 'Für White-Label-Partner'],
    inhalt=[
        ('html', """  <p><b>Das brauchst du vorher:</b> eine eigene Domain und den Zugang zu ihren <b>DNS-Einstellungen</b>. Die findest du dort, wo du die Domain gekauft hast.</p>
  <p><b>Diese Domains gibt es:</b></p>
  <ul>
    <li><b>Frontend</b> – die Adresse, unter der sich alle anmelden. Die ist am wichtigsten.</li>
    <li><b>Backend (API)</b> – die technische Adresse im Hintergrund.</li>
    <li><b>CDN / Medien</b> – die Adresse, unter der Bilder und Dateien liegen.</li>
    <li><b>Statusseite</b> – zeigt öffentlich, ob das System läuft.</li>
  </ul>"""),
        ('schritt', 1, 'Domain-Bereich öffnen', 'Klicke links auf <span class="ui">Einstellungen</span>, dann oben auf <span class="ui">Mein Konto</span> › <span class="ui">Logos</span>. Rechts siehst du die Karte <b>White-Label-Domänen</b>.'),
        ('bild', '01-ueberblick.jpg', 'Karte White-Label-Domänen auf der Seite Branding und Logos', [[40.2, 1.5, 6.9, 3.6], [58.2, 17.7, 39.2, 41.0]]),
        ('schritt', 2, 'Frontend-Domain eintragen', 'Trage unter <b>Frontend</b> deine Wunschadresse ein, z.&nbsp;B. <code>app.deinedomain.de</code> – ohne https davor. Nimm am besten eine Subdomain wie „app“ oder „login“. Deine normale Website bleibt dann unberührt.'),
        ('bild', '02-frontend.jpg', 'Feld Frontend mit einer eigenen Domain', [[60.8, 44.8, 33.9, 4.8]]),
        ('schritt', 3, 'CNAME beim Domain-Anbieter anlegen', 'Unter dem Feld steht das <b>Ziel</b>, auf das deine Domain zeigen muss. Melde dich bei deinem Domain-Anbieter an, öffne die DNS-Einstellungen und lege einen neuen Eintrag an:<br>'
            '<b>Typ:</b> CNAME<br><b>Name:</b> app (der Teil vor deiner Domain)<br><b>Ziel:</b> <code>app.mycrmcdn.com</code>'),
        ('bild', '02b-cname.jpg', 'Hinweis mit dem CNAME-Ziel unter dem Feld Frontend', [[60.6, 54.3, 30.2, 2.9]]),
        ('tipp', 'Kopiere das Ziel immer direkt aus condooOS. Schon ein Tippfehler reicht, und die Domain funktioniert nicht. Nutzt du Cloudflare, schalte die orange Wolke bei diesem Eintrag zunächst aus („Nur DNS“).'),
        ('schritt', 4, 'Speichern und testen', 'Klicke bei der Domain auf <span class="ui">Speichern</span> und danach auf <span class="ui">Testen</span>. Erscheint ein <b>grüner Haken</b> mit „Reachable“, ist die Adresse erreichbar. Um das SSL-Zertifikat, also das Schloss im Browser, kümmert sich condooOS selbst.'),
        ('bild', '03-testen.jpg', 'Erfolgreicher Test der Frontend-Domain mit grünem Haken', [[60.8, 50.1, 6.3, 3.8], [60.7, 54.1, 26.6, 3.0]]),
        ('hinweis', 'Bis eine neue Domain läuft, können <b>bis zu 15 Minuten</b> vergehen. Je nach Domain-Anbieter dauert es auch länger. Klappt der Test nicht sofort, warte kurz und teste noch einmal.'),
        ('schritt', 5, 'Backend-Domain verbinden', 'Suche unter <b>Backend (API)</b> die Region mit dem Zeichen <b>Ihr Konto</b>, in Europa ist das „European Union“. Trage dort z.&nbsp;B. <code>https://api.deinedomain.de</code> ein und lege beim Domain-Anbieter den CNAME auf das Ziel darunter an, hier <code>eu1.mycrmapi.com</code>. Dann speichern und testen. Andere Regionen brauchst du nur, wenn du dort Kundenkonten hast.'),
        ('bild', '04-backend.jpg', 'Backend-Domain für die Region European Union', [[60.9, 47.4, 33.8, 15.5]]),
        ('schritt', 6, 'Adresse für Medien', 'Unter <b>CDN / Medien</b> steht die Adresse für deine Bilder und Dateien. Darunter kannst du eine <b>White-Label-CDN-Domain für Unterkonten</b> eintragen. Dann laufen auch die Dateien deiner Kunden über deine Marke, z.&nbsp;B. kundenname.deinedomain.com. Nimm dafür eine <b>eigene, sonst nicht genutzte Domain</b>, nie die Adresse deiner Anmeldung.'),
        ('bild', '05-medien.jpg', 'Felder CDN / Medien und White-Label-CDN-Domain für Unterkonten', [[60.8, 50.3, 33.9, 4.8], [60.8, 78.0, 33.9, 4.8]]),
        ('hinweis', 'Speichere die Medien-Adresse erst, wenn der DNS-Eintrag steht. Sonst können neu hochgeladene Bilder vorübergehend nicht angezeigt werden.'),
        ('schritt', 7, 'Statusseite (freiwillig)', 'Ganz unten trägst du unter <b>Statusseiten-Domain</b> z.&nbsp;B. <code>status.deinedomain.de</code> ein. Klicke hier <b>zuerst auf Speichern</b>. Danach zeigt dir condooOS das Ziel für den CNAME. Die Seite zeigt keine Kontodaten und kein Logo.'),
        ('bild', '06-status.jpg', 'Feld Statusseiten-Domain mit Speichern-Knopf', [[60.8, 78.6, 33.9, 4.7], [67.3, 83.9, 7.8, 3.8]]),
    ],
    faq=[
        ('Muss ich alle Domains einrichten?', 'Nein. Mit der Frontend-Domain sehen deine Kunden schon deine Adresse. Die übrigen Domains machen dein White Label rund.'),
        ('Was bedeutet „Trennen“?', 'Damit löschst du die gespeicherte Domain. Deine Kunden erreichen das System dann nicht mehr unter dieser Adresse. Klicke nur darauf, wenn du die Domain wirklich wechseln willst.'),
        ('Der Test zeigt ein rotes X. Was tun?', 'Vergleiche den CNAME beim Domain-Anbieter Zeichen für Zeichen mit dem Ziel in condooOS. Gibt es für denselben Namen schon einen anderen Eintrag, z.&nbsp;B. einen A-Eintrag, muss der weg. Warte danach ein paar Minuten und teste noch einmal.'),
        ('Bei einer Region steht „Demnächst“. Was heißt das?', 'Dieser Server-Standort ist noch nicht in Betrieb. Du kannst ihn einfach ignorieren.'),
        ('Ist das dasselbe wie eine Domain für meine Webseite?', 'Nein. Hier geht es um die Adresse der Plattform selbst. Domains für Webseiten und Funnels verbindest du an anderer Stelle, siehe <a href="../domain-verbinden/">Eigene Domain verbinden</a>.'),
    ],
    weiter=[('white-label-logos/', 'Passend dazu', 'Firmenname, Logos und Favicon')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
