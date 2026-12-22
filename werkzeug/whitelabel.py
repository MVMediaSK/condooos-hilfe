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
    weiter=[('white-label-design/', 'Nächster Schritt', 'Farben und Design anpassen'), ('white-label-logos/', 'Passend dazu', 'Firmenname, Logos und Favicon')],
))

ARTIKEL.append(dict(K,
    ordner='white-label-design', kurz='Farben und Design anpassen',
    seitentitel='Farben und Design in condooOS anpassen: Theme, Seitenleiste, Knöpfe und eigenes CSS',
    titel='<span>Farben und Design</span> anpassen',
    beschreibung='So gestaltest du condooOS in deinen Farben: Markenfarbe, Seitenleiste, Knöpfe, heller und dunkler Modus und auf Wunsch eigener Code.',
    lead='Im Design-Editor bestimmst du, wie deine Plattform aussieht: Farben, Schriften, Seitenleiste und Knöpfe. Jede Änderung siehst du sofort. Gespeichert wird erst, wenn du auf „Design speichern“ klickst.',
    pills=['⏱ ca. 15 Minuten', 'Bereich: Einstellungen', 'Für White-Label-Partner'],
    inhalt=[
        ('schritt', 1, 'Design-Editor öffnen', 'Klicke links auf <span class="ui">Einstellungen</span>, dann oben auf <span class="ui">Styling</span> › <span class="ui">Theme</span>. Alle Einstellungen sind in Gruppen sortiert, die du mit einem Klick auf- und zuklappst.'),
        ('bild', '01-oeffnen.jpg', 'Design-Editor mit den aufklappbaren Gruppen', [[47.1, 1.4, 5.7, 3.8], [19.4, 34.6, 76.4, 61.0]]),
        ('schritt', 2, 'Hell oder dunkel wählen', 'Oben stellst du ein, ob du den <b>hellen</b> oder den <b>dunklen Modus</b> bearbeitest. Beide haben eigene Werte. Eine Farbe, die du im hellen Modus änderst, gilt also nicht automatisch im dunklen.'),
        ('bild', '02-modus.jpg', 'Umschalter zwischen hellem und dunklem Modus', [[19.4, 24.8, 17.8, 4.6]]),
        ('tipp', 'Mach zuerst den hellen Modus komplett fertig. Danach gehst du dieselben Gruppen im dunklen Modus noch einmal durch.'),
        ('schritt', 3, 'Marken- und Überschriftenfarbe festlegen', 'Öffne die Gruppe <span class="ui">Allgemeines Layout</span>. Trage bei <b>Akzent-/Markenfarbe</b> deinen Farbcode ein, z.&nbsp;B. <code>2247D3</code>. Darunter fallen zum Beispiel Überschriften und aktive Elemente. Daneben wählst du Farbe, Schriftart und Größe der Seitentitel. Weiter oben in der Gruppe findest du Hintergrundfarben und ein Hintergrundbild.'),
        ('bild', '03-farben.jpg', 'Akzentfarbe und Überschriftenfarbe in der Gruppe Allgemeines Layout', [[20.9, 44.4, 24.0, 13.2], [45.6, 44.4, 24.0, 13.2]]),
        ('schritt', 4, 'Seitenleiste gestalten', 'In der Gruppe <span class="ui">Seitenleisten-Elemente</span> stellst du die Logo-Höhe ein und färbst Hintergrund, Schrift und Symbole der Leiste. Schaltest du <b>Verlauf verwenden</b> ein, bekommt die Seitenleiste einen Farbverlauf statt nur einer Farbe.'),
        ('bild', '04-seitenleiste.jpg', 'Gruppe Seitenleisten-Elemente mit Logo-Höhe, Verlauf und Farben', [[20.9, 19.0, 24.0, 13.2], [20.9, 69.3, 24.0, 13.2], [45.6, 69.3, 48.6, 13.2]]),
        ('hinweis', 'Achte auf den Kontrast: Auf einem dunklen Hintergrund brauchst du helle Schrift und helle Symbole, sonst kann man das Menü kaum lesen.'),
        ('schritt', 5, 'Knöpfe einfärben', 'Unter <span class="ui">Primäre Schaltfläche</span> bestimmst du die Farbe der wichtigsten Knöpfe, ihre Schrift und die Rundung der Ecken. Unter <b>Hover-Zustand</b> legst du fest, wie der Knopf aussieht, wenn die Maus darüber ist. Für die übrigen Knöpfe gibt es eigene Gruppen.'),
        ('bild', '05-knoepfe.jpg', 'Einstellungen für die primäre Schaltfläche', [[20.9, 19.0, 48.6, 13.2], [20.9, 70.1, 48.6, 13.2]]),
        ('schritt', 6, 'Design speichern', 'Klicke oben auf <span class="ui">Design speichern</span>. Erst jetzt sehen auch alle anderen im Konto das neue Aussehen.'),
        ('bild', '07-speichern.jpg', 'Knopf Design speichern mit Erfolgsmeldung', [[64.8, 15.7, 12.4, 4.7], [76.2, 2.6, 22.3, 6.1]]),
        ('schritt', 7, 'Design auf Kundenkonten übertragen', 'Sollen deine Kunden dasselbe Design bekommen, klicke auf <span class="ui">Styling auf Unterkonten übertragen</span> und bestätige. Kundenkonten, die laut ihrem Tarif ein eigenes Design haben dürfen, behalten ihres.'),
        ('bild', '08-uebertragen.jpg', 'Rückfrage beim Übertragen des Designs auf Unterkonten', [[42.5, 15.7, 22.1, 4.7], [33.9, 39.2, 32.2, 21.6]]),
        ('h2', 'Für Fortgeschrittene: eigenes CSS'),
        ('html', '  <p>Ganz unten in der Gruppe <span class="ui">Benutzerdefinierter Code</span> kannst du eigenes CSS und JavaScript einfügen. Der mehrfarbige Verlauf auf unseren Bildern ist so entstanden. Nutze das Feld nur, wenn du dich damit auskennst: Fehlerhafter Code kann die Ansicht durcheinanderbringen.</p>'),
        ('bild', '06-code.jpg', 'Felder für eigenes CSS und JavaScript', [[20.9, 27.3, 73.3, 28.7]]),
    ],
    faq=[
        ('Kann ich zum Standard zurück?', 'Ja, mit <span class="ui">Standardeinstellungen wiederherstellen</span>. Vorsicht: Nach dem Bestätigen sind alle deine Anpassungen sofort weg und lassen sich nicht zurückholen. Notiere dir deine Farbcodes vorher.'),
        ('Woher bekomme ich meinen Farbcode?', 'Er besteht aus sechs Zeichen, z.&nbsp;B. 2247D3, und steht meist in deinen Markenunterlagen. Sonst klickst du auf das Farbfeld und suchst die Farbe selbst aus.'),
        ('Warum sieht man mein Hintergrundbild nicht?', 'Es liegt hinter dem Seitenhintergrund. Stelle bei „Page Hintergrund“ die Deckkraft unter 100&nbsp;%, dann scheint es durch.'),
        ('Warum kann ich nicht speichern?', 'Dein Tarif muss die Design-Einstellungen enthalten, und deine Rolle muss sie ändern dürfen.'),
    ],
    weiter=[('white-label-anmeldeseite/', 'Nächster Schritt', 'Anmeldeseite gestalten'), ('white-label-logos/', 'Passend dazu', 'Firmenname, Logos und Favicon')],
))

ARTIKEL.append(dict(K,
    ordner='white-label-anmeldeseite', kurz='Anmeldeseite gestalten',
    seitentitel='Anmeldeseite in condooOS gestalten: Layout, Logo, Hintergrundbild und Texte',
    titel='<span>Anmeldeseite</span> gestalten',
    beschreibung='So gestaltest du die Login-Seite deiner Plattform: Layout, Logo, Farben, Hintergrundbild, Begrüßung und Rechtslinks – mit Live-Vorschau.',
    lead='Die Anmeldeseite ist das Erste, was deine Kunden sehen. Hier gibst du ihr dein Logo, deine Farben und ein eigenes Hintergrundbild. Rechts siehst du in der Vorschau sofort, wie es wirkt.',
    pills=['⏱ ca. 10 Minuten', 'Bereich: Einstellungen', 'Für White-Label-Partner'],
    inhalt=[
        ('schritt', 1, 'Anmeldeseite öffnen und Layout wählen', 'Klicke links auf <span class="ui">Einstellungen</span>, dann oben auf <span class="ui">Styling</span> › <span class="ui">Anmeldeseite</span>. Wähle unter <b>Seitenlayout</b> aus drei Aufteilungen: <b>Zentriert</b>, <b>Bild links</b> oder <b>Bild rechts</b>.'),
        ('bild', '01-layout.jpg', 'Seitenlayout und Live-Vorschau der Anmeldeseite', [[18.7, 24.2, 37.3, 16.9], [59.2, 25.0, 37.1, 49.3]]),
        ('html', '  <p>So sieht das Layout <b>Bild links</b> aus. Das Bild füllt eine Hälfte, und deine Begrüßung steht direkt darauf:</p>'),
        ('bild', '02-bild-links.jpg', 'Vorschau mit dem Layout Bild links', [[31.2, 24.2, 12.3, 16.9]]),
        ('schritt', 2, 'Logo und Schrift einstellen', 'Unter <b>Typografie &amp; Logo</b> lädst du mit <span class="ui">Hochladen</span> ein eigenes Logo für die Anmeldeseite hoch oder nimmst eins aus der <span class="ui">Mediathek</span>. Darunter stellst du Schriftart und Logogröße ein.'),
        ('bild', '03-logo.jpg', 'Logo der Anmeldeseite, Schriftart und Logogröße', [[39.6, 53.6, 13.7, 23.2], [18.7, 81.0, 37.3, 7.7]]),
        ('hinweis', 'Schriften mit einem <b>Warnzeichen ⚠️</b> kommen von Google Fonts und sind laut condooOS nicht DSGVO-konform. Nimm am besten eine Schrift ohne dieses Zeichen.'),
        ('schritt', 3, 'Farben anpassen', 'Unter <b>Farben &amp; Branding</b> gibt es für jeden Teil der Seite einen eigenen Reiter. Für den Anmelde-Knopf klickst du auf <span class="ui">Submit button</span> und trägst bei <b>Buttonfarbe</b> deinen Farbcode ein, hier mit einer Raute davor, z.&nbsp;B. <code>#2247D3</code>.'),
        ('bild', '04-farben.jpg', 'Reiter Submit button mit eigener Buttonfarbe', [[40.9, 5.9, 6.8, 4.0], [19.8, 24.0, 17.3, 5.3], [70.6, 51.7, 14.4, 3.5]]),
        ('schritt', 4, 'Hintergrundbild auswählen', 'Scrolle zu <b>Hintergrundbild</b> und klicke auf <span class="ui">Mediathek</span>. Mit <span class="ui">Hochladen</span> holst du ein Bild von deinem Computer. Dann klickst du es in der Liste an.'),
        ('bild', '05-mediathek.jpg', 'Mediathek mit hochgeladenem Hintergrundbild', [[74.8, 31.1, 12.0, 4.9], [11.7, 43.4, 75.5, 5.6]]),
        ('tipp', 'Gut geeignet ist ein ruhiges, eher dunkles Bild im Querformat, etwa 1920 × 1080 Pixel oder größer. In der Mitte sollte nichts Wichtiges sein, denn dort liegt das Anmeldefeld.'),
        ('schritt', 5, 'Bild feinjustieren', 'Unter dem Bild stellst du ein, wie es die Fläche füllt. Mit <b>Bilddeckkraft</b> machst du es schwächer, mit <b>Bildunschärfe</b> weicher. So bleibt das Anmeldefeld im Mittelpunkt.'),
        ('bild', '06-hintergrund.jpg', 'Hintergrundbild mit Einstellungen für Anpassung, Deckkraft und Unschärfe', [[18.8, 71.6, 37.2, 22.3], [59.2, 19.0, 37.1, 49.0]]),
        ('schritt', 6, 'Begrüßung und Rechtslinks eintragen', 'Weiter unten schreibst du deine eigene <b>Überschrift</b> und <b>Unterüberschrift</b>. Unter <b>Legal Links</b> trägst du die Adressen deiner Nutzungsbedingungen und deiner Datenschutzerklärung ein.'),
        ('bild', '07-texte.jpg', 'Felder für Begrüßung und Rechtslinks', [[18.7, 31.5, 37.3, 9.4], [18.7, 84.0, 37.3, 7.6]]),
        ('schritt', 7, 'Speichern', 'Klicke oben rechts auf <span class="ui">Änderungen speichern</span>. Danach öffnest du deine Anmeldeadresse in einem privaten Browserfenster und schaust dir das Ergebnis in Ruhe an.'),
        ('bild', '08-speichern.jpg', 'Erfolgsmeldung nach dem Speichern der Anmeldeseite', [[76.2, 2.6, 22.3, 8.3]]),
        ('hinweis', '<b>Logo und Hintergrundbild</b> gelten sofort, sobald du sie auswählst oder entfernst. Alles andere bleibt ein Entwurf, bis du speicherst.'),
    ],
    faq=[
        ('Kann ich hell und dunkel getrennt gestalten?', 'Nur beim Logo. Die Anmeldeseite richtet sich danach, was im Browser deines Besuchers eingestellt ist. Farben, die du selbst einträgst, gelten in beiden Fällen.'),
        ('Das Speichern klappt nicht. Woran liegt es?', 'Meist steht in einem Farbfeld kein gültiger Farbcode. Er braucht hier die Raute und sechs Zeichen, z.&nbsp;B. #2247D3.'),
        ('Wo finde ich meine Anmeldeadresse?', 'Das ist deine Frontend-Domain. Wie du sie verbindest, steht unter <a href="../white-label-domains/">White-Label-Domains verbinden</a>.'),
        ('Kann ich statt eines Bildes einen Verlauf nehmen?', 'Ja. Unter „Seitenhintergrund“ wählst du „Verlauf“ oder „Gestaltet“. Ein Hintergrundbild musst du dann entfernen, weil es darüberliegt.'),
    ],
    weiter=[('white-label-design/', 'Passend dazu', 'Farben und Design anpassen'), ('white-label-domains/', 'Auch hilfreich', 'White-Label-Domains verbinden')],
))

ARTIKEL.append(dict(K,
    ordner='white-label-menue', kurz='Menü anpassen',
    seitentitel='Menü in condooOS anpassen: Reihenfolge, Namen, Symbole und Ausblenden',
    titel='<span>Menü anpassen</span>: ordnen, umbenennen, ausblenden',
    beschreibung='So räumst du das Menü auf der linken Seite auf: Punkte verschieben, ausblenden, umbenennen und neue Seiten hinzufügen.',
    lead='Nicht jeder braucht jeden Menüpunkt. Im Menü-Editor sortierst du die linke Seitenleiste nach deinem Geschmack, gibst Punkten eigene Namen und blendest aus, was stört.',
    pills=['⏱ ca. 10 Minuten', 'Bereich: Einstellungen', 'Für White-Label-Partner'],
    inhalt=[
        ('schritt', 1, 'Menü-Editor öffnen', 'Klicke links auf <span class="ui">Einstellungen</span>, dann oben auf <span class="ui">Styling</span> › <span class="ui">Navigation</span>. Klicke auf <span class="ui">Navigation bearbeiten</span>. Die linke Seitenleiste verwandelt sich in einen Editor.'),
        ('bild', '01-oeffnen.jpg', 'Bereich Navigation mit dem Knopf Navigation bearbeiten', [[79.5, 51.8, 14.8, 5.2]]),
        ('schritt', 2, 'Reihenfolge ändern', 'Fasse einen Eintrag links an den <b>kleinen Punkten</b> an, halte die Maustaste gedrückt und ziehe ihn an die neue Stelle. Mit dem kleinen <b>Pfeil</b> daneben klappst du die Unterpunkte auf. Die kannst du genauso sortieren.'),
        ('bild', '02-verschieben.jpg', 'Einträge im Menü-Editor mit Griffpunkten zum Verschieben', [[0.8, 26.0, 13.6, 47.0]]),
        ('hinweis', 'Im Editor stehen einige Namen auf Englisch, z.&nbsp;B. „Messages“ statt „Posteingang“. Im fertigen Menü erscheinen sie wieder auf Deutsch.'),
        ('schritt', 3, 'Punkte ausblenden', 'Klicke bei einem Eintrag auf das <b>Auge</b>. Ist es rot durchgestrichen, verschwindet der Punkt nach dem Speichern aus dem Menü. Mit einem weiteren Klick holst du ihn zurück.'),
        ('bild', '03-ausblenden.jpg', 'Ausgeblendeter Menüpunkt mit rotem Auge', [[0.8, 44.7, 13.6, 4.9]]),
        ('tipp', 'Blende lieber aus, statt zu löschen. Ausgeblendete Punkte bleiben im Editor stehen und sind mit einem Klick wieder da.'),
        ('schritt', 4, 'Name und Symbol ändern', 'Klicke auf einen Eintrag. Rechts öffnet sich ein Fenster. Unter <b>Anzeige-Label</b> schreibst du einen eigenen Namen, und mit einem Klick auf das <b>Symbol</b> daneben suchst du ein anderes aus.'),
        ('bild', '04-umbenennen.jpg', 'Fenster Navigation bearbeiten mit Name und Symbol', [[72.5, 16.8, 26.2, 6.9]]),
        ('schritt', 5, 'Weitere Seiten hinzufügen', 'Unten findest du <span class="ui">Verfügbare Seiten</span>. Dort stehen Seiten, die noch nicht im Menü sind, z.&nbsp;B. Blog oder Flow Maps. Wähle oben, wohin die Seite soll, und klicke auf das <b>Plus</b>. Mit <span class="ui">Trennlinie hinzufügen</span> gliederst du ein langes Menü.'),
        ('bild', '05-seiten.jpg', 'Liste der verfügbaren Seiten mit Plus-Zeichen', [[0.7, 79.4, 14.6, 8.1], [68.7, 21.5, 30.0, 4.6], [68.7, 27.3, 30.0, 59.3]]),
        ('schritt', 6, 'Speichern', 'Klicke oben in der Leiste auf das blaue <b>Speichern-Symbol</b>. Erst dann gilt dein neues Menü. Mit dem <b>X</b> daneben verwirfst du deine Änderungen.'),
        ('bild', '06-gespeichert.jpg', 'Meldung Navigation erfolgreich aktualisiert und das neue Menü', [[76.2, 2.6, 22.3, 6.1], [0.5, 20.8, 14.8, 67.0]]),
        ('hinweis', 'Vorsicht beim <b>Kreis-Pfeil</b> neben dem X: Er setzt nach einer Rückfrage nicht nur das Menü, sondern laut Hersteller <b>dein gesamtes Design</b> auf den Standard zurück. Das lässt sich nicht rückgängig machen.'),
        ('schritt', 7, 'Aussehen des Menüs einstellen', 'Rechts im Bereich <b>Navigation</b> entscheidest du, ob Unterpunkte beim Darüberfahren aufklappen, wie groß die Symbole sind und ob das Menü links oder rechts sitzt. Diese Einstellungen speicherst du ganz oben mit <span class="ui">Design speichern</span>.'),
        ('bild', '07-ansicht.jpg', 'Schalter für Untermenü, Symbolgröße und Position der Seitenleiste', [[20.9, 19.0, 73.3, 30.8]]),
    ],
    faq=[
        ('Ich habe einen Menüpunkt gelöscht. Ist er weg?', 'Solange du nicht gespeichert hast, klickst du auf das X, und alles ist wie vorher. Nach dem Speichern schaust du unter „Verfügbare Seiten“ nach. Von dort kannst du ihn wieder hinzufügen.'),
        ('Sperre ich mit dem Ausblenden den Zugriff?', 'Nein. Der Punkt ist nur im Menü unsichtbar. Was jemand wirklich öffnen und ändern darf, bestimmst du über Rollen und Tarife.'),
        ('Warum fehlt eine Seite in „Verfügbare Seiten“?', 'Entweder ist sie schon im Menü, oder dein Tarif oder deine Rolle enthält sie nicht.'),
    ],
    weiter=[('white-label-menue-links/', 'Nächster Schritt', 'Eigene Menü-Links hinzufügen'), ('white-label-design/', 'Passend dazu', 'Farben und Design anpassen')],
))

ARTIKEL.append(dict(K,
    ordner='white-label-menue-links', kurz='Eigene Menü-Links hinzufügen',
    seitentitel='Eigene Menü-Links in condooOS: externe Tools und Seiten einbinden',
    titel='<span>Eigene Menü-Links</span> hinzufügen',
    beschreibung='So bringst du deine Tutorial-Seite, ein externes Tool oder eine Bilderdatenbank ins Menü – direkt im System geladen oder in einem neuen Tab.',
    lead='Du hast eine eigene Tutorial-Seite, ein externes Tool oder eine Bilderdatenbank? Dann häng sie einfach mit ins Menü. Du entscheidest, ob sie direkt im System lädt oder sich in einem neuen Tab öffnet.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Einstellungen', 'Für White-Label-Partner'],
    inhalt=[
        ('schritt', 1, 'Menü-Editor öffnen', 'Klicke links auf <span class="ui">Einstellungen</span>, dann oben auf <span class="ui">Styling</span> › <span class="ui">Navigation</span> und auf <span class="ui">Navigation bearbeiten</span>.'),
        ('bild', '01-oeffnen.jpg', 'Knopf Navigation bearbeiten', [[79.5, 51.8, 14.8, 5.2]]),
        ('schritt', 2, 'Neuen Link anlegen', 'Klicke unten in der linken Leiste auf <span class="ui">Benutzerdefinierten Link hinzufügen</span>.'),
        ('bild', '02-hinzufuegen.jpg', 'Knopf Benutzerdefinierten Link hinzufügen', [[0.7, 75.3, 14.8, 4.3]]),
        ('schritt', 3, 'Name und Adresse eintragen', 'Unter <b>Anzeige-Label</b> steht der Name im Menü, z.&nbsp;B. „Tutorials“. Unter <b>Ziel-URL</b> fügst du die vollständige Adresse mit <code>https://</code> ein. Bei <b>Hinzufügen zu</b> wählst du, ob der Link ins Hauptmenü kommt oder in einen bestehenden Punkt.'),
        ('bild', '03-link.jpg', 'Fenster Seitenleisten-Link erstellen mit Name und Adresse', [[73.8, 27.4, 24.9, 16.2]]),
        ('schritt', 4, 'Im System oder in neuem Tab?', 'Das steuerst du mit dem Schalter <b>In neuem Fenster öffnen</b>:<br><b>Aus:</b> Die Seite lädt direkt in deinem System, dein Menü bleibt daneben stehen. Technisch heißt das iFrame.<br><b>An:</b> Die Seite öffnet sich in einem neuen Browser-Tab.<br>Klicke danach auf <span class="ui">Zur Navigation hinzufügen</span>.'),
        ('bild', '04-neues-fenster.jpg', 'Schalter In neuem Fenster öffnen eingeschaltet', [[73.8, 59.6, 24.9, 9.0], [74.3, 91.8, 23.8, 4.9]]),
        ('hinweis', 'Manche Anbieter erlauben nicht, dass ihre Seite in einem anderen System geladen wird. Das gilt oft für Banken, Google-Dienste oder soziale Netzwerke. Bleibt die Seite leer oder erscheint eine Fehlermeldung, schalte <b>In neuem Fenster öffnen</b> ein.'),
        ('schritt', 5, 'Passendes Symbol wählen', 'Klicke in der Leiste auf deinen neuen Link und dann rechts auf das <b>Symbol</b>. Suche mit einem englischen Begriff, z.&nbsp;B. „book“, „image“ oder „graduation“. Unter <b>Bild</b> kannst du auch ein eigenes hochladen.'),
        ('bild', '05-symbol.jpg', 'Symbolauswahl mit Suchfeld', [[72.6, 17.7, 2.8, 4.8], [72.9, 23.0, 19.6, 4.5], [72.9, 34.6, 2.9, 4.9]]),
        ('schritt', 6, 'Sortieren und speichern', 'Ziehe den Link an den kleinen Punkten an die gewünschte Stelle. Klicke dann oben auf das blaue <b>Speichern-Symbol</b>.'),
        ('bild', '06-speichern.jpg', 'Neue Links in der Liste und das Speichern-Symbol', [[13.0, 21.3, 2.2, 3.8], [0.8, 65.0, 13.6, 9.5]]),
        ('schritt', 7, 'Link ausprobieren', 'Klicke im Menü auf deinen neuen Punkt. In unserem Beispiel lädt die Tutorial-Seite direkt im System, und das eigene Menü bleibt sichtbar.'),
        ('bild', '07-ergebnis.jpg', 'Tutorial-Seite, die direkt im System geladen wird', [[0.8, 72.7, 14.0, 5.6], [16.4, 6.1, 83.0, 93.0]]),
    ],
    faq=[
        ('Kann ich mehrere Links unter einem Punkt sammeln?', 'Ja. Lege zuerst einen Link an und schalte <b>Dies ist ein Abschnitt</b> ein. Das ist ein Menüpunkt mit eigenem Untermenü. Weitere Links fügst du dann über „Hinzufügen zu“ genau dort ein.'),
        ('Kann ich den Link später ändern oder löschen?', 'Ja. Öffne den Menü-Editor, klicke auf den Link und ändere ihn, oder klicke auf <span class="ui">Löschen</span>. Danach das Speichern nicht vergessen.'),
        ('Müssen sich meine Kunden beim externen Tool extra anmelden?', 'Ja, falls das Tool einen Login hat. Der Menü-Link öffnet nur die Seite, er meldet niemanden an.'),
    ],
    weiter=[('white-label-menue/', 'Passend dazu', 'Menü anpassen'), ('white-label-design/', 'Auch hilfreich', 'Farben und Design anpassen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
