"""Kategorie „Webseiten & Sitebuilder“ – Runde 1 (nur Text + Bilder).
Neu bauen: python3 werkzeug/webseiten.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='webseiten', kat_name='Sites')
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='webseite-erstellen', kurz='Website erstellen',
    seitentitel='Eine Website in condooOS erstellen – mit fertigen Bereichen',
    titel='Deine erste <span>Website</span> bauen',
    beschreibung='So erstellst du in condooOS eine neue Website, setzt sie aus fertigen Bereichen zusammen, änderst Texte und Links und speicherst sie.',
    lead='Du brauchst keine Programmierkenntnisse: Du setzt deine Seite aus fertigen Bereichen zusammen und klickst Texte direkt an, um sie zu ändern.',
    pills=['⏱ ca. 8 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neue Website anlegen', 'Klicke links im Menü auf <span class="ui">Webseiten</span>. Du siehst alle deine Websites mit Status (<b>published</b> = online, <b>draft</b> = Entwurf). Klicke rechts oben auf <span class="ui">Neue Webseite</span>.'),
        ('bild', '01-webseiten.jpg', 'Liste der Webseiten mit dem Knopf Neue Webseite', [[89.0, 8.8, 9.2, 4.8], [17.9, 28.4, 80.2, 32.0]]),
        ('schritt', 2, 'Der Website-Baukasten', 'condooOS legt sofort eine leere Website an (z.&nbsp;B. „Neue Webseite 2“) und öffnet den Baukasten. Oben links steht der Name mit dem Hinweis <b>Entwurf</b>, oben rechts der Knopf <b>Veröffentlichen</b>. Die Symbole am linken Rand öffnen die Werkzeuge.'),
        ('bild', '02-leer.jpg', 'Leerer Website-Baukasten', [[3.3, 0.6, 12.6, 4.4], [89.4, 0.8, 8.2, 3.8], [0.0, 6.4, 2.8, 45.0]]),
        ('schritt', 3, 'Einzelne Bausteine', 'Das oberste Symbol links öffnet die <b>Bausteine</b>: Abschnitte und Spalten, Überschrift, Text, Bild, Video, Schaltfläche, Formular, Kalender, Bewertungen und mehr. Ziehe einen Baustein mit der Maus auf die Seite.'),
        ('bild', '03-bloecke.jpg', 'Bausteine-Panel mit Struktur- und Basis-Elementen', [[0.3, 6.4, 2.4, 4.6], [3.6, 6.8, 19.9, 91.6]]),
        ('schritt', 4, 'Schneller: fertige Bereiche', 'Noch schneller geht es mit <span class="ui">Bereiche</span> (viertes Symbol). Dort gibt es fast 200 fertig gestaltete Bereiche – Kopfbereich, Leistungen, Preise, Kundenstimmen, FAQ, Kontakt, Fußzeile … Oben filterst du nach <b>Typ</b>, <b>Branche</b> und <b>Hell/Dunkel</b>. Mit <span class="ui">Bereich hinzufügen</span> landet der Bereich unten auf deiner Seite.'),
        ('bild', '04-bereiche.jpg', 'Fertige Bereiche mit Filter und dem Knopf Bereich hinzufügen', [[0.3, 19.0, 2.4, 4.6], [4.2, 20.5, 18.0, 5.6], [4.8, 52.4, 16.9, 3.8]]),
        ('tipp', 'Die Vorlagen-Bereiche sind auf Englisch beschriftet. Das ist nur Platzhaltertext – du ersetzt ihn im nächsten Schritt durch deinen eigenen.'),
        ('schritt', 5, 'Text ändern', 'Klicke einmal auf einen Text, um ihn auszuwählen (blauer Rahmen). Mit einem <b>Doppelklick</b> kannst du ihn bearbeiten – einfach markieren und überschreiben. Rechts siehst du die Gestaltung (Schrift, Farben, Abstände). Über die kleinen Symbole am Rahmen verschiebst, kopierst oder löschst du das Element.'),
        ('bild', '05-text.jpg', 'Überschrift auf Deutsch geändert', [[6.6, 26.0, 29.0, 21.6]]),
        ('schritt', 6, 'Knopf verlinken', 'Wähle eine Schaltfläche aus und wechsle rechts auf <span class="ui">Eigenschaften</span>. Unter <b>Link</b> wählst du, wohin der Knopf führt: <b>Link zur Seite</b> (eine Seite deiner Website), <b>Popup</b>, <b>Benutzerdefinierte URL</b> (beliebige Adresse) oder <b>Anchor</b> (Sprung zu einem Bereich auf derselben Seite). Darunter legst du fest, ob sich der Link im gleichen oder in einem neuen Fenster öffnet.'),
        ('bild', '06-link.jpg', 'Schaltfläche ausgewählt, rechts die Link-Einstellungen', [[6.8, 58.0, 11.6, 6.2], [79.8, 12.8, 19.0, 20.4]]),
        ('schritt', 7, 'Speichern', 'Klicke oben rechts auf das <b>Disketten-Symbol</b>. Die Meldung <b>„Gespeichert“</b> bestätigt es. Wichtig: Der Baukasten speichert nicht von selbst – speichere also zwischendurch.'),
        ('bild', '07-gespeichert.jpg', 'Meldung Gespeichert nach Klick auf das Disketten-Symbol', [[76.2, 3.6, 22.4, 5.4], [86.4, 0.6, 2.2, 4.4]]),
        ('hinweis', 'Gespeichert heißt noch nicht online. Erst mit <b>Veröffentlichen</b> sehen Besucher deine Website – siehe <a href="../webseite-bearbeiten/">Seiten, Einstellungen &amp; Veröffentlichen</a>.'),
    ],
    faq=[
        ('Kann die KI meine Website bauen?', 'Ja. Das Symbol mit den Funken links unten öffnet den <b>KI-Chat</b>. Wähle <b>Etwas Neues erstellen</b> und beschreibe deine Seite – oder <b>Bestehende Website klonen</b>: Du gibst die Adresse einer vorhandenen Seite ein und condooOS übernimmt sie mit Gestaltung und Bildern.<br><img src="bilder/08-ki.jpg" alt="KI-Chat mit den Optionen Website klonen und Etwas Neues erstellen" style="margin-top:10px;border-radius:10px;max-width:100%">'),
        ('Wie sieht meine Seite auf dem Handy aus?', 'Oben in der Mitte schaltest du zwischen <b>Desktop</b>, <b>Tablet</b> und <b>Mobil</b> um.'),
        ('Ich habe mich verklickt – wie mache ich das rückgängig?', 'Oben rechts gibt es die Pfeile <b>Rückgängig</b> und <b>Wiederholen</b>. Links unter <b>History</b> siehst du deine letzten Arbeitsschritte.'),
        ('Wie füge ich ein Formular oder einen Kalender ein?', 'Ziehe den Baustein <b>Formular</b> oder <b>Kalender</b> auf die Seite und wähle das gewünschte Formular bzw. den Kalender aus. Siehe auch <a href="../formular-erstellen/">Formular erstellen</a>.'),
    ],
    weiter=[('webseite-bearbeiten/', 'Nächster Schritt', 'Seiten, Einstellungen &amp; Veröffentlichen')],
))

ARTIKEL.append(dict(K,
    ordner='webseite-bearbeiten', kurz='Seiten & Veröffentlichen',
    seitentitel='Website in condooOS: Seiten hinzufügen, Google-Einstellungen und veröffentlichen',
    titel='Seiten, Einstellungen &amp; <span>Veröffentlichen</span>',
    beschreibung='So fügst du deiner condooOS-Website weitere Seiten hinzu, legst Name, Domain und Google-Beschreibung fest und stellst sie online.',
    lead='Eine Website besteht meist aus mehreren Seiten – Startseite, Leistungen, Kontakt. Hier erfährst du, wie du Seiten anlegst, wie deine Website bei Google erscheint und wie sie online geht.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Webseiten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Seitenübersicht öffnen', 'Öffne deine Website im Baukasten (in der Liste auf den <b>Stift</b> klicken) und klicke links auf das zweite Symbol <span class="ui">Seiten</span>. Jede neue Website hat schon eine <b>Home</b>-Seite (Startseite) und eine <b>404</b>-Seite (erscheint, wenn jemand eine falsche Adresse aufruft).'),
        ('bild', '01-seiten.jpg', 'Seitenliste mit Home und 404', [[0.3, 10.6, 2.4, 4.6], [3.6, 11.6, 19.6, 19.0]]),
        ('schritt', 2, 'Neue Seite hinzufügen', 'Klicke auf <span class="ui">Seite hinzufügen</span>, gib einen Namen ein (z.&nbsp;B. „Leistungen“) und klicke auf <span class="ui">Seite erstellen</span>.'),
        ('bild', '02-neue-seite.jpg', 'Fenster Neue Seite mit dem Namen Leistungen', [[37.5, 33.6, 25.0, 32.8]]),
        ('schritt', 3, 'Seite gestalten', 'Die neue Seite ist sofort ausgewählt und noch leer. Gestalte sie wie in <a href="../webseite-erstellen/">Deine erste Website bauen</a> beschrieben. Mit einem Klick auf eine andere Seite in der Liste wechselst du dorthin. Über die Symbole in der Zeile kannst du eine Seite umbenennen oder löschen.'),
        ('bild', '03-seite-erstellt.jpg', 'Neue Seite Leistungen in der Liste', [[4.1, 21.8, 18.9, 4.6]]),
        ('tipp', 'Damit Besucher die neue Seite finden, verlinke sie: Wähle einen Knopf oder Menüpunkt, gehe rechts auf <b>Eigenschaften › Link</b> und wähle <b>Link zur Seite</b>.'),
        ('schritt', 4, 'Name und Domain festlegen', 'Klicke links unten auf <span class="ui">Site Settings</span> (Weltkugel-Symbol). Unter <b>Name der Seite</b> gibst du der Website einen eindeutigen Namen. Unter <b>Benutzerdefinierte Domäne</b> trägst du deine eigene Adresse ein, z.&nbsp;B. <code>www.deine-firma.de</code>.'),
        ('bild', '04-einstellungen.jpg', 'Website-Einstellungen mit Name und eigener Domain', [[66.4, 19.4, 31.4, 5.4], [66.4, 29.4, 31.4, 5.4]]),
        ('hinweis', 'Damit deine eigene Domain wirklich auf die Website zeigt, muss sie zusätzlich bei deinem Domain-Anbieter auf condooOS eingerichtet werden (DNS-Eintrag). Die genauen Werte findest du in condooOS unter <b>Einstellungen › Domains</b>.'),
        ('schritt', 5, 'So erscheinst du bei Google', 'Weiter unten unter <b>Suche &amp; Social</b> legst du den <b>SEO-Titel</b> und die <b>SEO-Beschreibung</b> fest – das ist der Text, den Google unter deinem Link zeigt (ideal: etwa 155 Zeichen). Stelle die <b>Seitensprache</b> auf <b>Deutsch</b>. Außerdem kannst du hier ein <b>Bild zum Teilen</b> für Facebook &amp; Co., ein <b>Favicon</b> (das kleine Symbol im Browser-Tab) und den <b>Live-Chat</b> einschalten. Klicke zum Schluss auf <span class="ui">Website-Einstellungen speichern</span>.'),
        ('bild', '05-seo.jpg', 'SEO-Beschreibung und Seitensprache', [[66.4, 47.4, 31.4, 9.6], [66.4, 66.2, 31.4, 5.4]]),
        ('schritt', 6, 'Veröffentlichen', 'Klicke oben rechts auf den kleinen Pfeil am Knopf <span class="ui">Veröffentlichen</span>. Du hast drei Möglichkeiten: <b>Website veröffentlichen</b> (alle Seiten gehen online), <b>Seite veröffentlichen</b> (nur die gerade geöffnete Seite) oder <b>Seite zurückziehen</b> (die Seite wieder offline nehmen).'),
        ('bild', '06-veroeffentlichen.jpg', 'Menü Veröffentlichen mit drei Möglichkeiten', [[88.3, 5.4, 11.2, 12.2]]),
    ],
    faq=[
        ('Ich habe etwas geändert, aber online sehe ich es nicht.', 'Änderungen werden erst nach dem <b>Speichern</b> und erneuten <b>Veröffentlichen</b> sichtbar. Lade die Seite danach im Browser neu.'),
        ('Ich habe eine Seite umbenannt – alte Links führen jetzt ins Leere.', 'In den Website-Einstellungen gibt es den Bereich <b>Redirects</b> (Weiterleitungen). Trage dort den alten Pfad und die neue Seite ein. Besucher und Google landen dann automatisch auf der richtigen Seite.'),
        ('Soll eine Seite nicht bei Google erscheinen?', 'Unter <b>Suchmaschinen</b> wählst du „Aus Suchergebnissen ausblenden“. Das gilt für die ganze Website – jede einzelne Seite kann es aber in ihren <b>Page Settings</b> (unterstes Symbol links) überschreiben.'),
    ],
    weiter=[('funnel-erstellen/', 'Auch interessant', 'Einen Funnel erstellen')],
))

ARTIKEL.append(dict(K,
    ordner='funnel-erstellen', kurz='Funnel erstellen',
    seitentitel='Einen Funnel in condooOS erstellen – Landingpage, Formular, Danke-Seite',
    titel='Einen <span>Funnel</span> erstellen',
    beschreibung='So baust du in condooOS einen Funnel aus mehreren Seiten – z. B. Landingpage mit Formular und Danke-Seite – und verbindest die Schritte.',
    lead='Ein Funnel führt Besucher Schritt für Schritt zum Ziel: zum Beispiel von der Landingpage über ein Formular zur Danke-Seite. In condooOS legst du diesen Weg auf einer Arbeitsfläche an.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Webseiten › Funnels', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neuen Funnel starten', 'Klicke links auf <span class="ui">Webseiten</span> und oben auf den Reiter <span class="ui">Funnels</span>. Dann rechts oben auf <span class="ui">Neuer Funnel</span>. In der Liste öffnet das <b>Verzweigungs-Symbol</b> später den Ablauf, der <b>Stift</b> den Funnel selbst.'),
        ('bild', '01-funnels.jpg', 'Funnel-Liste mit dem Knopf Neuer Funnel', [[89.7, 8.8, 8.4, 4.8], [90.6, 33.4, 6.8, 4.6]]),
        ('schritt', 2, 'Startpunkt setzen', 'Du landest auf einer leeren Arbeitsfläche. Klicke auf <span class="ui">Add a start step</span>, um den Einstiegspunkt anzulegen. Links findest du die vier Bausteine: <b>Funnel-Start</b>, <b>Funnel-Seite</b>, <b>Split-Test</b> und <b>Bedingung</b>. Alternativ lässt du dir den Funnel <a href="../funnel-mit-ki/">mit KI erstellen</a>.'),
        ('bild', '02-leer.jpg', 'Leerer Funnel mit Startknöpfen und Bausteinen links', [[35.9, 56.4, 28.2, 11.0], [0.9, 13.2, 15.7, 31.6]]),
        ('bild', '03-start.jpg', 'Funnel-Start auf der Arbeitsfläche, rechts die Planwerte', [[47.5, 38.6, 22.5, 28.8]]),
        ('schritt', 3, 'Seiten hinzufügen', 'Klicke links auf <span class="ui">Funnel-Seite</span>. Rechts öffnen sich die Einstellungen der Seite: Gib oben einen <b>Namen</b> ein (z.&nbsp;B. „Landingpage Gratis-Beratung“), unter <b>Seitenpfad</b> den Teil der Adresse (z.&nbsp;B. <code>gratis-beratung</code>) und wähle unter <b>Formular</b> das Formular, das auf dieser Seite ausgefüllt wird. Klicke auf <span class="ui">Speichern</span>. Lege genauso eine <b>Danke-Seite</b> an.'),
        ('bild', '04-seite.jpg', 'Einstellungen einer Funnel-Seite mit Seitenpfad und Formular', [[77.8, 56.0, 20.8, 5.0], [77.8, 69.2, 20.8, 5.2]]),
        ('hinweis', 'Jede Seite braucht einen <b>Seitenpfad</b> – ohne ihn lässt sich der Funnel nicht speichern.'),
        ('schritt', 4, 'Schritte verbinden', 'Ziehe mit der Maus vom Punkt rechts am Funnel-Start zum Punkt links an der Landingpage. Dann vom rechten Punkt der Landingpage zur Danke-Seite. Die Linien zeigen den Weg deiner Besucher. Eine Verbindung entfernst du, indem du sie anklickst und die Entf- oder Rücktaste drückst.'),
        ('bild', '05-verbinden.jpg', 'Drei verbundene Schritte: Start, Landingpage, Danke-Seite', [[39.8, 35.8, 33.4, 19.8]]),
        ('schritt', 5, 'Speichern und Seiten gestalten', 'Gib dem Funnel oben links über den <b>Stift</b> einen Namen und klicke rechts oben auf <span class="ui">Änderungen speichern</span>. Über <b>Bearbeiten →</b> an einer Seite öffnest du sie im Baukasten – er funktioniert genauso wie bei <a href="../webseite-erstellen/">Websites</a>.'),
        ('bild', '06-fertig.jpg', 'Gespeicherter Funnel mit Bearbeiten-Link an der Seite', [[87.2, 0.6, 11.8, 5.0], [58.4, 29.8, 10.4, 4.4]]),
        ('schritt', 6, 'Eigene Domain und Logo', 'Das <b>Zahnrad</b> oben öffnet die Funnel-Einstellungen. Dort lädst du ein <b>Logo</b> hoch und trägst eine <b>eigene Domain</b> ein (z.&nbsp;B. <code>angebot.deine-firma.de</code>). condooOS zeigt dir den DNS-Eintrag (Typ <b>CNAME</b>), den du bei deinem Domain-Anbieter anlegst. Dann klickst du auf <span class="ui">Domain speichern und prüfen</span>.'),
        ('bild', '07-domain.jpg', 'Funnel-Einstellungen mit DNS-Konfiguration', [[67.8, 29.2, 30.0, 45.0]]),
        ('tipp', 'DNS-Änderungen brauchen etwas Zeit – meist nur Minuten, im Einzelfall bis zu 48 Stunden. Einfach später noch einmal prüfen.'),
    ],
    faq=[
        ('Was bedeuten „Live“ und „Plan“ oben?', 'Im <b>Live</b>-Modus siehst du echte Besucher, Umwandlungen und Umsatz. Im <b>Plan</b>-Modus trägst du geschätzte Werte ein (z.&nbsp;B. Besucher und Umwandlungsrate) und condooOS rechnet dir aus, was der Funnel bringen könnte. Ausführlich erklärt im <a href="../funnel-simulator/">Funnel-Simulator</a>.'),
        ('Was ist ein Split-Test?', 'Damit teilst du Besucher auf zwei Seiten-Varianten auf und siehst, welche besser funktioniert. So geht es: <a href="../split-test/">Split-Test einrichten</a>.'),
        ('Wann ist der Funnel online?', 'Erst nach Klick auf <span class="ui">Veröffentlichen</span> oben rechts. Bis dahin steht er als <b>Entwurf</b> in der Liste.'),
    ],
    weiter=[('funnel-seiten-bearbeiten/', 'Nächster Schritt', 'Funnel-Seiten bearbeiten'), ('funnel-mit-ki/', 'Dasselbe mit KI', 'Funnel mit KI erstellen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
