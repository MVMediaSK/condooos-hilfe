"""Kategorie „Konto & Einstellungen“ – Runde 1 (nur Text + Bilder).
Neu bauen: python3 werkzeug/konto.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='konto', kat_name='Einstellungen')
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='einstellungen-ueberblick', kurz='Einstellungen im Überblick',
    seitentitel='Die Einstellungen von condooOS im Überblick',
    titel='Die <span>Einstellungen</span> im Überblick',
    beschreibung='Wo finde ich was? Jeder Menüpunkt der condooOS-Einstellungen mit der passenden Anleitung, von Team und Domains bis Telefon und Abrechnung.',
    lead='In den Einstellungen steuerst du alles, was dein ganzes Konto betrifft. Die vielen Menüpunkte sind in Gruppen sortiert – hier siehst du, was sich wo versteckt.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        ('schritt', 1, 'Einstellungen öffnen', 'Scrolle im Menü links ganz nach unten und klicke auf <span class="ui">Einstellungen</span>.'),
        ('bild', '01-einstellungen.jpg', 'Menüpunkt Einstellungen unten im Menü', [[0.9, 83.4, 13.4, 4.2]]),
        ('schritt', 2, 'Die Gruppen oben', 'Oben siehst du eine Leiste mit Gruppen. Fährst du mit der Maus über eine Gruppe, klappt ein Menü mit den einzelnen Seiten auf. Ein Klick auf die Gruppe selbst öffnet ihre erste Seite.'),
        ('bild', '02-menue.jpg', 'Aufgeklapptes Menü der Gruppe Daten und Inhalte', [[43.0, 7.2, 16.2, 32.4], [21.6, 1.6, 59.4, 4.0]]),
        ('schritt', 3, 'Was steckt wo?', 'Unter <b>Mein Konto</b> findest du deine Firmendaten und Domains, unter <b>Entwickler</b> die Integrationen und API-Schlüssel. Abrechnung und Wallet haben eine eigene Gruppe. Darunter steht jeder Menüpunkt in der gleichen Reihenfolge wie in condooOS. Klicke auf einen Link, und du bist bei der passenden Anleitung.'),
        ('html', """  <h2>Alle Menüpunkte mit ihrer Anleitung</h2>
  <h3>Benutzer &amp; Zugriff</h3>
  <ul>
    <li><b>Team:</b> Zugänge anlegen und verwalten. → <a href="../team-einladen/">Team einladen</a> · <a href="../mitarbeiter-verwalten/">Teammitglieder verwalten</a></li>
    <li><b>Abteilungen:</b> Team in Gruppen aufteilen und steuern, wer welche Kontakte sieht.</li>
    <li><b>Rollen:</b> festlegen, wer was sehen und tun darf. → <a href="../rollen-rechte/">Rollen und Rechte</a></li>
  </ul>
  <h3>Entwickler</h3>
  <ul>
    <li><b>Integrationen:</b> andere Dienste verbinden. → <a href="../integrationen/">Überblick</a> · <a href="../postfach-verbinden/">E-Mail-Postfach</a> · <a href="../google-analytics/">Google Analytics &amp; Facebook</a> · <a href="../google-sheets/">Google Sheets</a> · <a href="../slack-kanal/">Slack</a> · <a href="../zahlungsanbieter-verbinden/">Zahlungsanbieter</a> · <a href="../umzug-highlevel/">Umzug von HighLevel</a></li>
    <li><b>API-Schlüssel:</b> andere Programme und KI-Programme anbinden. → <a href="../api-schluessel/">API-Schlüssel</a> · <a href="../ki-programme-verbinden/">KI-Programme (MCP)</a> · <a href="../webhook-empfangen/">Webhooks</a></li>
  </ul>
  <h3>Mein Konto</h3>
  <ul>
    <li><b>Kontoeinstellungen:</b> Firmendaten, Währung, Zeitzone, Sprache. → <a href="../firmendaten-hinterlegen/">Firmendaten hinterlegen</a></li>
    <li><b>Domains:</b> eigene Internetadresse für Website, Funnel und Portal. → <a href="../domain-verbinden/">Domain verbinden</a> · <a href="../email-domain-verbinden/">E-Mail-Domain verbinden</a></li>
  </ul>
  <h3>Daten &amp; Inhalte</h3>
  <ul>
    <li><b>Kontofelder:</b> Angaben einmal ändern, überall aktuell. → <a href="../kontofelder/">Kontofelder</a></li>
    <li><b>Kontakte:</b> Punkte für Qualität und Interesse. → <a href="../kontakt-punkte/">Qualitäts- und Engagement-Wert</a> · <a href="../kontakte-bewerten/">Punkte automatisch vergeben</a></li>
    <li><b>Contact Matching:</b> doppelte Kontakte vermeiden. → <a href="../kontaktabgleich/">Kontaktabgleich einstellen</a> · <a href="../doppelte-kontakte/">Eigene Regel per Automatisierung</a></li>
    <li><b>Schnellaktionen (Pipelines):</b> eigene Knöpfe auf der Karte. → <a href="../schnellaktionen-pipeline/">Schnellaktionen auf der Karte</a></li>
    <li><b>Schnellstart:</b> Schritt-für-Schritt-Listen zur Einführung neuer Nutzer. Je nach Tarif ist dieser Bereich gesperrt.</li>
    <li><b>Blueprints:</b> ein ganzes Konto als Vorlage kopieren. → <a href="../blueprints/">Blueprints</a></li>
    <li><b>Schnellaktionen (Kontakte):</b> eigene Knöpfe im Kontaktprofil. → <a href="../schnellaktionen-kontakt/">Schnellaktionen beim Kontakt</a></li>
  </ul>
  <h3>Telefonsystem</h3>
  <ul>
    <li><b>Meine Nummern:</b> deine Nummern und wer rangeht. → <a href="../nummer-mitnehmen/">Alte Nummer mitnehmen</a> · <a href="../web-telefon/">Im Browser telefonieren</a> · <a href="../telefonmenue/">Telefonmenü bauen</a></li>
    <li><b>Nummer kaufen:</b> eine neue Nummer aussuchen. → <a href="../telefonnummer-kaufen/">Telefonnummer holen</a></li>
    <li><b>Anrufverlauf:</b> alle Anrufe, Aufnahmen und Transkripte. → <a href="../anrufverlauf/">Anrufverlauf</a></li>
    <li><b>Schnellaktionen:</b> eigene Knöpfe im Web-Telefon. → <a href="../telefon-schnellaktionen/">Schnellaktionen im Web-Telefon</a></li>
  </ul>
  <h3>Abrechnung &amp; Sicherheit</h3>
  <ul>
    <li><b>Abrechnung:</b> dein Tarif und deine Rechnungen. → <a href="../abo-rechnungen/">Abo und Rechnungen</a></li>
    <li><b>Wallet:</b> dein Guthaben für E-Mails, Telefon und KI. → <a href="../kosten-erklaert/">Kosten erklärt</a> · <a href="../karte-hinterlegen/">Karte hinterlegen</a> · <a href="../wallet-aufladen/">Aufladen</a> · <a href="../automatisch-aufladen/">Automatisch aufladen</a> · <a href="../ausgaben-ansehen/">Ausgaben ansehen</a></li>
    <li><b>Sicherheit:</b> Zwei-Faktor-Anmeldung für das ganze Team. → <a href="../zwei-faktor-pflicht/">Zwei-Faktor-Pflicht</a> · <a href="../konto-absichern/">Dein eigenes Konto absichern</a></li>
    <li><b>Audit-Protokolle:</b> sehen, wer was geändert hat. → <a href="../audit-protokolle/">Audit-Protokolle</a></li>
  </ul>
  <h3>condoo Hosting</h3>
  <ul>
    <li><b>Domain registrieren, E-Mail Postfächer, E-Mail Server:</b> führt dich zu condooHost, falls du noch eine Domain oder ein Postfach brauchst.</li>
  </ul>
  <h3>Updates</h3>
  <ul>
    <li><b>Updates und Wishlist:</b> Neuigkeiten lesen und eigene Ideen vorschlagen. → <a href="../wunschliste/">Neuigkeiten und Wunschliste</a></li>
  </ul>"""),
        ('tipp', 'Viele Änderungen speicherst du auf der jeweiligen Seite mit einem Knopf oben rechts (z.&nbsp;B. <span class="ui">Alle Änderungen speichern</span>). Verlässt du die Seite vorher, gehen sie verloren.'),
    ],
    faq=[
        ('Ich sehe manche Menüpunkte nicht.', 'Welche Einstellungen du siehst, hängt von deiner Rolle ab. Frag den Admin deines Kontos – er kann dir unter <b>Benutzer &amp; Zugriff › Rollen</b> mehr Rechte geben.'),
        ('Wo ändere ich mein eigenes Passwort oder Profilbild?', 'Das gehört zu deinem persönlichen Profil, nicht zu den Konto-Einstellungen. Siehe <a href="../profil-einrichten/">Dein Profil einrichten</a> und <a href="../konto-absichern/">Dein Konto absichern</a>.'),
    ],
    weiter=[('domain-verbinden/', 'Weiter', 'Eigene Domain verbinden')],
))

ARTIKEL.append(dict(K,
    ordner='domain-verbinden', kurz='Domain verbinden',
    seitentitel='Eine eigene Domain mit condooOS verbinden',
    titel='Eigene <span>Domain</span> verbinden',
    beschreibung='So verbindest du deine eigene Domain (z. B. www.deine-firma.de) mit einer Website, einem Funnel oder Portal in condooOS – inklusive DNS-Eintrag.',
    lead='Deine Website oder dein Funnel soll unter deiner eigenen Adresse erreichbar sein? Dafür verbindest du die Domain in condooOS und trägst bei deinem Domain-Anbieter einen kleinen Eintrag ein.',
    pills=['⏱ ca. 5 Minuten + Wartezeit', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        ('schritt', 1, 'Domains öffnen', 'Gehe zu <span class="ui">Einstellungen</span>, fahre oben mit der Maus über <span class="ui">Mein Konto</span> und klicke auf <span class="ui">Domains</span>. Unter <b>Verbundene Hostnamen</b> siehst du alle Adressen, die schon mit deinem Konto verbunden sind – die mit „System“ gehören zu condooOS selbst.'),
        ('bild', '01-domains.jpg', 'Seite Domains mit dem Bereich Domain verbinden', [[18.0, 26.0, 79.4, 29.6], [18.0, 59.0, 79.4, 6.0]]),
        ('schritt', 2, 'Domain eintragen und Ziel wählen', 'Tippe unter <b>Domäne</b> deine Adresse ein, z.&nbsp;B. <code>www.deine-firma.de</code>. Wähle unter <b>Verweist auf</b>, was dort erscheinen soll: eine Website oder ein Funnel, dein Kundenportal oder das Affiliate-Portal. Lass das Häkchen bei <b>Zusätzlich verbinden www.</b> gesetzt, damit die Adresse mit und ohne „www“ funktioniert.'),
        ('bild', '02-eingeben.jpg', 'Domain eingetragen, Website gewählt, DNS-Eintrag wird angezeigt', [[18.0, 41.6, 35.2, 6.6], [53.0, 41.6, 35.0, 6.6], [18.0, 55.6, 79.4, 12.4]]),
        ('schritt', 3, 'DNS-Eintrag beim Domain-Anbieter setzen', 'Darunter zeigt condooOS den passenden <b>DNS-Eintrag</b>: Typ <b>CNAME</b>, deine Adresse und das Ziel. Kopiere ihn mit <span class="ui">Alle kopieren</span>, melde dich bei deinem Domain-Anbieter an (z.&nbsp;B. IONOS, Strato, Cloudflare) und lege dort genau diesen Eintrag an.'),
        ('hinweis', 'Eine Domain <b>ohne</b> „www“ oder anderen Vorsatz (also nur <code>deine-firma.de</code>) kann keinen normalen CNAME-Eintrag haben. Dafür brauchst du bei deinem Anbieter einen <b>ALIAS</b>- bzw. <b>ANAME</b>-Eintrag. Am einfachsten verbindest du die Adresse mit „www“ und lässt die nackte Domain dorthin weiterleiten.'),
        ('schritt', 4, 'Verbinden und prüfen', 'Klicke in condooOS auf <span class="ui">Verbinden</span>. Die Domain erscheint in der Liste mit dem Status <b>Ausstehend</b>. Sobald dein DNS-Eintrag weltweit bekannt ist (oft Minuten, manchmal bis zu 24 Stunden), klicke in der Zeile auf das <b>Häkchen</b> zum Prüfen – oder oben auf <span class="ui">Alle prüfen</span>. Klappt es, wechselt der Status auf <b>Aktiv</b>. Ein Abzeichen in der Zeile zeigt außerdem, ob SSL (https) aktiv ist.'),
        ('tipp', 'Status bleibt auf „Ausstehend“ oder „Fehler“? Prüfe beim Domain-Anbieter, ob der Eintrag genau stimmt (keine Tippfehler, kein Punkt zu viel) und ob ein alter Eintrag für dieselbe Adresse noch im Weg ist.'),
    ],
    faq=[
        ('Kann ich das Ziel später ändern?', 'Ja. In der Liste der verbundenen Hostnamen hat jede Zeile eine eigene Auswahl „Verweist auf“. Dort leitest du die Adresse z.&nbsp;B. auf eine neue Website um, ohne den DNS-Eintrag zu ändern.'),
        ('Was ist der Unterschied zwischen „Nicht routen“ und „Trennen“?', '<b>Nicht routen</b> entfernt nur das Ziel – die Domain bleibt verbunden. <b>Trennen</b> (Papierkorb) entfernt sie ganz aus der Liste; danach musst du sie neu hinzufügen.'),
        ('Geht das auch direkt im Funnel?', 'Ja. In den Funnel-Einstellungen (Zahnrad) kannst du ebenfalls eine eigene Domain hinterlegen – siehe <a href="../funnel-erstellen/">Einen Funnel erstellen</a>.'),
    ],
    weiter=[('integrationen/', 'Weiter', 'Integrationen: andere Dienste anbinden')],
))

ARTIKEL.append(dict(K,
    ordner='integrationen', kurz='Integrationen',
    seitentitel='Integrationen in condooOS: Gmail, Bewertungen, Facebook und mehr anbinden',
    titel='<span>Integrationen</span>: andere Dienste anbinden',
    beschreibung='Welche Dienste du mit condooOS verbinden kannst – E-Mail, Bewertungsportale, Facebook-Lead-Ads, Tracking, Social Media – und wo du sie findest.',
    lead='condooOS spricht mit vielen anderen Diensten: E-Mails über dein Gmail versenden, Google-Bewertungen einsammeln oder Facebook-Leads direkt ins CRM holen. Alle Verbindungen findest du an einer Stelle.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        ('schritt', 1, 'Integrationen öffnen', 'Gehe zu <span class="ui">Einstellungen</span> und klicke oben auf <span class="ui">Entwickler</span> – die Seite <b>Integrationen</b> öffnet sich. Die Dienste sind in Reitern sortiert.'),
        ('bild', '01-uebersicht.jpg', 'Seite Integrationen mit den Reitern', [[18.0, 17.6, 80.0, 6.4], [30.8, 1.6, 6.0, 4.0]]),
        ('schritt', 2, 'Welche Dienste gibt es?', '<b>Zahlungen:</b> Stripe, PayPal und weitere Zahlungsanbieter.<br>'
            '<b>Kommunikation:</b> <a href="../email-domain-verbinden/">eigene E-Mail-Domain (CRM-Mail)</a>, Gmail, eigener SMTP/IMAP-Server, SendGrid, Mailgun, Slack, Facebook Messenger und Instagram-Direktnachrichten.<br>'
            '<b>Lead-Formulare:</b> Facebook Lead Ads.<br>'
            '<b>Reviews:</b> Google-Unternehmensprofil, Facebook, Yelp, Trustpilot.<br>'
            '<b>Konto-Importer:</b> Umzug von HighLevel.<br>'
            '<b>Tracking:</b> Facebook Conversions API, Google Analytics.<br>'
            '<b>Social:</b> YouTube, Facebook-Beiträge, Instagram-Posting.<br>'
            '<b>Weitere Apps:</b> Google Sheets.'),
        ('bild', '02-kommunikation.jpg', 'Reiter Kommunikation mit CRM-Mail, Gmail und Slack', [[28.2, 18.0, 9.6, 3.8], [18.0, 28.6, 25.4, 54.6], [45.0, 28.6, 25.4, 54.6]]),
        ('schritt', 3, 'Einen Dienst verbinden', 'Klicke auf der Karte des Dienstes auf <span class="ui">Verbinden</span>, <span class="ui">Hinzufügen</span> oder <span class="ui">Connect</span>. Meist öffnet sich ein Fenster des Anbieters (z.&nbsp;B. Google), in dem du dich anmeldest und condooOS den Zugriff erlaubst. Bei manchen Diensten trägst du stattdessen einen Schlüssel ein, den du beim Anbieter erzeugst. Karten mit <b>Demnächst</b> sind noch nicht verfügbar.'),
        ('hinweis', 'Verbinde nur Konten, die dir bzw. deiner Firma gehören, und gib dabei nur die Rechte frei, die wirklich nötig sind. Schlüssel und Passwörter teilst du nie per E-Mail oder Chat.'),
        ('schritt', 4, 'Von HighLevel umziehen', 'Kommst du von HighLevel? Im Reiter <span class="ui">Konto-Importer</span> verbindest du dein altes Konto und holst <b>Kontakte, Pipelines, Unterhaltungen und Workflows</b> nach condooOS. Alle Schritte stehen unter <a href="../umzug-highlevel/">Von HighLevel umziehen</a>.'),
        ('bild', '03-importer.jpg', 'Konto-Importer für HighLevel', [[18.0, 28.6, 25.6, 17.4]]),
    ],
    faq=[
        ('Was ist der Unterschied zwischen CRM-Mail und Gmail?', 'Mit <b>CRM-Mail</b> verschickst du E-Mails über deine eigene Domain direkt aus condooOS (dafür sind DNS-Einträge nötig). Mit <b>Gmail</b> verbindest du dein bestehendes Google-Postfach und sendest darüber.'),
        ('Wo verbinde ich meinen Google- oder Outlook-Kalender?', 'Das machst du in deinem persönlichen Profil – siehe <a href="../arbeitszeiten-kalender/">Arbeitszeiten &amp; Kalender verbinden</a>.'),
    ],
    weiter=[('einstellungen-ueberblick/', 'Überblick', 'Die Einstellungen im Überblick')],
))

ARTIKEL.append(dict(K,
    ordner='umzug-highlevel', kurz='Umzug von HighLevel',
    seitentitel='Von HighLevel zu condooOS umziehen: Kontakte, Pipelines, Workflows',
    titel='Von <span>HighLevel</span> umziehen',
    beschreibung='So holst du Kontakte, Pipelines, Unterhaltungen und Workflows aus HighLevel (GHL) nach condooOS – Schritt für Schritt mit dem Konto-Importer.',
    lead='Du kommst von HighLevel? Dann musst du nicht bei null anfangen. Mit dem Konto-Importer holst du deine wichtigsten Daten direkt nach condooOS.',
    pills=['⏱ ca. 15 Minuten', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        ('html', '''  <h2>Was kommt mit?</h2>
  <p>Der Importer holt <b>Kontakte</b>, <b>Pipelines</b>, <b>Unterhaltungen</b> und <b>Workflows</b>. Alles andere, zum Beispiel Webseiten und Kalender, richtest du in condooOS neu ein.</p>
  <h2>Vorher: Schlüssel in HighLevel holen</h2>
  <p>condooOS braucht einen Schlüssel, um deine Daten lesen zu dürfen. Er heißt dort „Private Integration“. HighLevel ist auf Englisch, darum stehen hier die englischen Namen:</p>
  <ol>
    <li>Öffne in HighLevel das Unterkonto, das du umziehen willst, und gehe zu <b>Settings</b> › <b>Private Integrations</b>.</li>
    <li>Klicke auf <b>Create New Integration</b> und gib einen Namen ein, zum Beispiel „Umzug condooOS“.</li>
    <li>Wähle die Rechte aus, die der Import braucht: das Lesen von Kontakten, Pipelines (dort „Opportunities“) und Unterhaltungen („Conversations“).</li>
    <li>Kopiere den Schlüssel sofort. HighLevel zeigt ihn dir nur einmal.</li>
  </ol>'''),
        ('hinweis', 'Der Schlüssel ist wie ein Passwort zu deinen Kundendaten. Schicke ihn niemandem per E-Mail oder Chat. Nach dem Umzug löschst du ihn in HighLevel wieder.'),
        ('schritt', 1, 'Konto-Importer öffnen', 'Gehe in condooOS zu <span class="ui">Einstellungen</span> › <span class="ui">Entwickler</span> › <span class="ui">Integrationen</span>. Klicke dann auf den Reiter <span class="ui">Konto-Importer</span>.'),
        ('bild', '01-menue.jpg', 'Integrationen mit dem Reiter Konto-Importer', P((678, 162, 135, 32), (308, 74, 238, 36))),
        ('schritt', 2, 'HighLevel auswählen', 'Klicke bei <b>HighLevel (GHL)</b> auf <span class="ui">Connect</span>.'),
        ('bild', '02-verbinden.jpg', 'Karte HighLevel mit dem Knopf Connect', P((345, 274, 103, 32))),
        ('schritt', 3, 'Schlüssel eintragen und testen', 'Füge deinen Schlüssel bei <b>Privates Integrationstoken</b> ein. Die <b>Standort-ID</b> ist freiwillig. Du findest sie in der Adresszeile von HighLevel hinter „location/“. Klicke dann auf <span class="ui">Verbindung testen und speichern</span>.'),
        ('bild', '03-token.jpg', 'Felder für Integrationstoken und Standort-ID', P((768, 183, 473, 40), (768, 261, 473, 40), (768, 317, 473, 32))),
        ('schritt', 4, 'Daten importieren', 'Klicke auf <span class="ui">Daten jetzt importieren</span>. condooOS holt nun Kontakte, Pipelines und Unterhaltungen. Das läuft im Hintergrund und kann bei vielen Kontakten etwas dauern.'),
        ('bild', '04-import.jpg', 'Knopf Daten jetzt importieren', P((768, 390, 473, 40))),
        ('schritt', 5, 'Workflows holen', 'Scrolle zu <b>Workflows importieren</b>. Hier brauchst du einen zweiten Schlüssel, den <b>Session-Token</b>. Am leichtesten bekommst du ihn mit dem kleinen <b>Chrome-Helfer</b>, die Anleitung steht direkt darunter. Füge ihn ein und klicke auf <span class="ui">Workflows importieren</span>.'),
        ('bild', '05-workflows.jpg', 'Bereich Workflows importieren mit Session-Token', P((768, 326, 473, 40), (768, 232, 473, 40), (768, 515, 473, 44))),
        ('hinweis', 'Mit dem Session-Token ist man in deinem HighLevel-Konto angemeldet. Füge ihn nur hier ein und gib ihn niemals weiter. condooOS verwendet ihn einmal und speichert ihn nicht.'),
        ('html', '''  <h2>Danach: in Ruhe prüfen</h2>
  <ul>
    <li><b>Kontakte:</b> Stimmt die Anzahl? Öffne ein paar Kontakte und vergleiche sie mit HighLevel.</li>
    <li><b>Pipelines:</b> Sind alle Phasen da, und liegen die Deals in der richtigen?</li>
    <li><b>Workflows:</b> Öffne jeden einzeln. Prüfe Absender, Texte und Links, bevor du ihn einschaltest.</li>
    <li><b>Abmeldungen:</b> Wer sich in HighLevel abgemeldet hat, darf auch hier keine Werbung bekommen. Prüfe das vor dem ersten Newsletter.</li>
  </ul>
  <p>Schalte einen Workflow in HighLevel aus, sobald er in condooOS läuft. Sonst bekommen deine Kunden alles doppelt. Kündige HighLevel erst, wenn hier alles funktioniert.</p>'''),
        ('tipp', '<b>Du möchtest das nicht allein machen?</b> Den ersten Umzugs-Call bekommst du kostenlos: bis zu 30 Minuten, persönlich und auf Deutsch. <a href="https://condoo.io/gohighlevel-alternative/#umzug">Umzugs-Call anfragen</a>'),
    ],
    faq=[
        ('Die Verbindung klappt nicht. Was kann ich tun?', 'Prüfe, ob du den ganzen Schlüssel ohne Leerzeichen kopiert hast und ob du in HighLevel die nötigen Rechte ausgewählt hast. Trage zusätzlich die Standort-ID ein.'),
        ('Ich finde „Private Integrations“ in HighLevel nicht.', 'Der Punkt ist nur für Nutzer mit den passenden Rechten sichtbar. Laut HighLevel kann es auch sein, dass du ihn dort erst unter „Labs“ einschalten musst.'),
        ('Kann ich auch nur meine Kontakte mitnehmen?', 'Ja. Exportiere sie in HighLevel als CSV-Datei und folge dann der Anleitung <a href="../kontakte-importieren/">Kontakte importieren</a>.'),
        ('Könnt ihr den Umzug für mich machen?', 'Ja, auf Wunsch übernehmen wir ihn gegen Bezahlung. Was das in deinem Fall kostet, klären wir im kostenlosen Umzugs-Call.'),
    ],
    weiter=[('kontakte-importieren/', 'Passt dazu', 'Kontakte importieren'), ('automatisierung-testen/', 'Danach', 'Automatisierung testen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
