"""Kategorie „Erste Schritte“ – Runde 1 (nur Text + Bilder, Videos folgen).
Neu bauen: python3 werkzeug/erste_schritte.py   (aus dem Ordner condooOS-Hilfe)"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='start', kat_name='Erste Schritte')

# Markierungen: [links, oben, breite, höhe] in % des Screenshots (1280x720)
M_EINSTELLUNGEN = [0.9, 83.4, 13.4, 4.2]
M_BENUTZER = [0.4, 93.6, 15.1, 5.4]
M_MENU_PROFIL = [16.4, 83.2, 13.8, 3.5]
M_MENU_VERF = [16.4, 86.8, 13.8, 3.5]
M_MENU_SICHER = [16.4, 90.5, 13.8, 3.5]

ARTIKEL = []

# ---------------------------------------------------------------- 0 Checkliste
CHECK = [
    ('condooos-kennenlernen/', 'condooOS kennenlernen', 'Menü, Suche und Hell/Dunkel – einmal durchklicken.', '5 Min.'),
    ('profil-einrichten/', 'Dein Profil einrichten', 'Name, Foto, Telefonnummer und Sprache.', '3 Min.'),
    ('konto-absichern/', 'Dein Konto absichern', 'Sicheres Passwort, Backup-E-Mail und Zwei-Faktor-Schutz.', '5 Min.'),
    ('firmendaten-hinterlegen/', 'Firmendaten hinterlegen', 'Firmenname, Adresse, USt-ID, Währung und Zeitzone.', '5 Min.'),
    ('karte-hinterlegen/', 'Karte hinterlegen', 'Damit E-Mails, SMS und KI ohne Unterbrechung laufen.', '2 Min.', 'karte'),
    ('wallet-aufladen/', 'Guthaben prüfen & aufladen', 'Je nach Plan sind im Schnitt 10 € pro Monat schon dabei. Aufladen musst du nur, wenn du mehr verbrauchst.', '2 Min.', 'wallet'),
    ('email-domain-verbinden/', 'E-Mail-Adresse verbinden', 'Damit E-Mails mit deiner eigenen Domain verschickt werden.', '10 Min.'),
    ('arbeitszeiten-kalender/', 'Arbeitszeiten & Kalender verbinden', 'Wann du buchbar bist – und Google oder Microsoft verbinden.', '5 Min.'),
    ('team-einladen/', 'Team einladen & Rollen festlegen', 'Kolleginnen und Kollegen dazuholen und Rechte vergeben.', '5 Min.'),
    ('kontakt-anlegen/', 'Deinen ersten Kontakt anlegen', 'Der erste Schritt im CRM.', '1 Min.'),
    ('app-installieren/', 'Die App installieren', 'condooOS auf Computer, Handy und Tablet, mit Push-Benachrichtigungen.', '5 Min.', 'app'),
]
li = ''
alt = 0   # Speicher-Kennung der alten Punkte bleibt gleich, damit gesetzte Haken nicht verrutschen
for i, (u, t, txt, d, *key) in enumerate(CHECK, 1):
    if not key: alt += 1
    k = key[0] if key else alt
    titel = f'<a href="../{u}">{t}</a>' if u else t
    li += (f'    <li><label class="chk"><input type="checkbox" data-k="{k}"><span class="box"></span></label>'
           f'<div><b>{i}. {titel}</b><small>{txt}</small></div><span class="dauer">{d}</span></li>\n')
CHECK_HTML = f'''  <div class="fortschritt"><div class="balken"><i></i></div><span>0 von {len(CHECK)} erledigt</span></div>
  <ol class="checkliste">
{li}  </ol>
  <script>
  (function(){{
    var KEY='condoo-hilfe-checkliste', boxes=[].slice.call(document.querySelectorAll('.checkliste input'));
    var s={{}}; try{{s=JSON.parse(localStorage.getItem(KEY))||{{}}}}catch(e){{}}
    function zeigen(){{
      var n=boxes.filter(function(b){{return b.checked}}).length;
      document.querySelector('.fortschritt span').textContent=n+' von '+boxes.length+' erledigt'+(n===boxes.length?' – stark! 🎉':'');
      document.querySelector('.fortschritt i').style.width=(n/boxes.length*100)+'%';
      boxes.forEach(function(b){{b.closest('li').classList.toggle('ok',b.checked)}});
    }}
    boxes.forEach(function(b){{
      b.checked=!!s[b.dataset.k];
      b.addEventListener('change',function(){{s[b.dataset.k]=b.checked;try{{localStorage.setItem(KEY,JSON.stringify(s))}}catch(e){{}}zeigen()}});
    }});
    zeigen();
  }})();
  </script>'''

ARTIKEL.append(dict(K,
    ordner='erste-schritte', kurz='Checkliste',
    seitentitel='Deine ersten 30 Minuten mit condooOS',
    titel='Deine ersten <span>30 Minuten</span> mit condooOS',
    beschreibung='Die Start-Checkliste für neue condooOS-Nutzer: Profil, Sicherheit, Firmendaten, Kalender und Team in der richtigen Reihenfolge einrichten.',
    lead='Neu bei condooOS? Arbeite diese Liste einmal von oben nach unten durch. Danach ist dein Konto startklar – und alles, was später kommt, geht schneller.',
    pills=['⏱ ca. 30 Minuten', '11 Schritte', 'Für neue Nutzer'],
    inhalt=[
        ('html', CHECK_HTML),
        ('tipp', 'Hake erledigte Punkte einfach ab. Dein Fortschritt wird in diesem Browser gespeichert – du kannst also jederzeit eine Pause machen und später weitermachen.'),
        ('h2', 'Warum diese Reihenfolge?'),
        ('html', '  <p>Zuerst kümmerst du dich um <b>dich selbst</b> (Profil und Sicherheit), dann um <b>deine Firma</b> (Firmendaten, Guthaben, E-Mail) und zum Schluss um <b>andere Menschen</b> (Kalender für Kunden, Team). So stimmen Name, Zeitzone und Absender schon, bevor die erste E-Mail rausgeht oder der erste Termin gebucht wird.</p>'),
    ],
    faq=[
        ('Muss ich alles auf einmal machen?', 'Nein. Die Liste merkt sich, was du schon abgehakt hast. Am wichtigsten sind die Punkte 2 bis 4.'),
        ('Ich bin im Team eines anderen Kontos – brauche ich das alles?', 'Nur die Punkte 1 bis 3, 8 und 11. Firmendaten, Karte und Team pflegt normalerweise der Administrator eures Kontos.'),
    ],
    weiter=[('condooos-kennenlernen/', 'Schritt 1', 'condooOS kennenlernen')],
))

# ---------------------------------------------------------------- 1 Kennenlernen
ARTIKEL.append(dict(K,
    ordner='condooos-kennenlernen', kurz='condooOS kennenlernen',
    seitentitel='condooOS kennenlernen: Menü, Suche und Ansicht',
    titel='condooOS <span>kennenlernen</span>',
    beschreibung='Ein kurzer Rundgang durch condooOS: Wo du welche Bereiche findest, wie die Suche funktioniert und wie du zwischen hell und dunkel wechselst.',
    lead='Ein kurzer Rundgang: Wo ist was, wie findest du alles mit der Suche, und wie stellst du die Ansicht auf hell oder dunkel.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Oberfläche', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Das Dashboard', 'Nach dem Einloggen landest du auf dem <b>Dashboard</b>. Es ist deine Startseite. Oben findest du weitere Reiter wie <span class="ui">Whiteboard</span> und <span class="ui">Schnellstart</span>. Mit <span class="ui">Bearbeiten</span> rechts oben stellst du dir das Dashboard nach deinen Wünschen zusammen.'),
        ('bild', '01-dashboard.jpg', 'Dashboard von condooOS mit dem Menü auf der linken Seite', [[0.4, 22.6, 15.1, 61.8]]),
        ('schritt', 2, 'Das Menü links', 'Links findest du alle Bereiche, sortiert in Gruppen:<br>'
            '<b>CRM &amp; Vertrieb</b> – Posteingang, Kontakte, Pipelines, Kalender, Zahlungen<br>'
            '<b>Marketing &amp; Content</b> – Marketing, Webseiten, Formulare<br>'
            '<b>Automation &amp; KI</b> – Automatisierungen, KI-Agenten<br>'
            'Scrollst du im Menü weiter nach unten, kommen noch <b>Toolbox</b>, <b>Medien</b>, <b>Marktplatz</b> und ganz unten die <b>Einstellungen</b>.'),
        ('bild', '05-einstellungen.jpg', 'Unterer Teil des Menüs mit Toolbox, Medien, Marktplatz und Einstellungen', [[0.9, 69.4, 13.4, 18.4]]),
        ('schritt', 3, 'Alles durchsuchen', 'Ganz oben im Menü steht das Suchfeld <span class="ui">Alles durchsuchen…</span>. Klicke hinein oder drücke <b>⌘&nbsp;K</b> (Mac) bzw. <b>Strg&nbsp;K</b> (Windows). Tippe einfach los, z.&nbsp;B. einen Namen. condooOS zeigt dir sofort passende Kontakte und Seiten. Mit den Pfeiltasten wählst du aus, mit <b>Enter</b> öffnest du den Treffer, mit <b>Esc</b> schließt du die Suche.'),
        ('bild', '03-suche-treffer.jpg', 'Suchfenster mit dem Suchbegriff Mustermann und einem passenden Kontakt', [[27.6, 15.1, 44.8, 6.7], [27.6, 30.6, 44.8, 7.4]]),
        ('schritt', 4, 'Hell oder dunkel', 'Unten links über deinem Namen findest du eine <b>Sonne</b> und einen <b>Mond</b>. Ein Klick auf den Mond schaltet condooOS in die dunkle Ansicht – angenehm am Abend. Mit der Sonne geht es zurück.'),
        ('bild', '04-dunkelmodus.jpg', 'condooOS in der dunklen Ansicht', [[9.8, 88.6, 4.2, 4.2]]),
        ('schritt', 5, 'Dein Benutzermenü', 'Ganz unten links steht dein Name. Ein Klick darauf öffnet dein persönliches Menü mit <span class="ui">Sprache</span>, <span class="ui">Profil</span>, <span class="ui">Verfügbarkeit</span>, <span class="ui">Sicherheit</span> und <span class="ui">Abmelden</span>. Diese Punkte schauen wir uns in den nächsten Anleitungen an.'),
        ('bild', '../../profil-einrichten/bilder/01-benutzermenue.jpg', 'Geöffnetes Benutzermenü unten links', [M_BENUTZER, [16.2, 69.0, 14.2, 30.0]]),
        ('tipp', 'Oben rechts findest du außerdem die <b>Glocke</b> für deine Benachrichtigungen. Hier siehst du zum Beispiel, wenn dich jemand erwähnt oder dir einen Lead zuweist.'),
    ],
    faq=[
        ('Kann ich die Sprache von condooOS ändern?', 'Ja. Öffne unten links dein Benutzermenü und wähle <span class="ui">Sprache</span>. Die Einstellung gilt nur für dich.'),
        ('Warum sind manche Texte noch auf Englisch?', 'condooOS wird laufend übersetzt. Einzelne Begriffe können noch englisch sein – die Funktion ist trotzdem dieselbe.'),
        ('Ich sehe weniger Menüpunkte als hier im Bild. Warum?', 'Was du siehst, hängt von deiner Rolle ab. Fehlt dir ein Bereich, frag den Administrator eures Kontos.'),
    ],
    weiter=[('profil-einrichten/', 'Nächster Schritt', 'Dein Profil einrichten')],
))

# ---------------------------------------------------------------- 2 Profil
ARTIKEL.append(dict(K,
    ordner='profil-einrichten', kurz='Profil einrichten',
    seitentitel='Dein Profil in condooOS einrichten',
    titel='Dein <span>Profil einrichten</span>',
    beschreibung='So pflegst du in condooOS deinen Namen, dein Profilbild, deine Telefonnummer, die Sprache und deine Benachrichtigungen.',
    lead='Name, Foto und Telefonnummer – damit Kolleginnen, Kollegen und Kunden sofort sehen, mit wem sie es zu tun haben.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Benutzermenü', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Profil öffnen', 'Klicke ganz unten links auf deinen Namen. Im Menü wählst du <span class="ui">Profil</span>.'),
        ('bild', '01-benutzermenue.jpg', 'Benutzermenü unten links mit dem Punkt Profil', [M_BENUTZER, M_MENU_PROFIL]),
        ('schritt', 2, 'Profilbild hochladen', 'Bei <b>Profilbild</b> klickst du auf <span class="ui">Neu hochladen</span> und wählst ein Foto aus. Erlaubt sind JPG, GIF oder PNG bis 2&nbsp;MB. Ohne Foto zeigt condooOS deine Initialen.'),
        ('schritt', 3, 'Name, Telefon und Sprache', 'Trage <b>Vorname</b> und <b>Nachname</b> ein. Bei der <b>Telefonnummer</b> gibst du die Nummer mit Ländervorwahl ein, also z.&nbsp;B. <b>+49 151 …</b> statt 0151 … Darunter wählst du deine <b>Sprache</b>.'),
        ('bild', '02-profil.jpg', 'Profilseite mit Profilbild, Vorname, Nachname, Telefonnummer und Sprache', [[26.9, 33.9, 9.2, 3.8], [19.5, 44.3, 35.9, 7.2], [37.7, 55.2, 17.8, 6.6], [19.5, 70.2, 35.9, 4.6]]),
        ('tipp', 'Deine <b>E-Mail-Adresse</b> kannst du hier nicht ändern – sie ist dein Login. Wenn sie sich ändern muss, hilft dir der Administrator eures Kontos.'),
        ('schritt', 4, 'Benachrichtigungen wählen', 'Rechts legst du fest, worüber dich condooOS informiert: zum Beispiel bei <b>Erwähnungen</b>, <b>Zuweisungen</b>, neuen <b>Nachrichten</b> oder <b>Formulareinträgen</b>. Für jeden Punkt gibt es zwei Schalter: <b>In der App</b> (Glocke oben rechts) und <b>Auf dem Gerät</b> (Push-Nachricht im Browser).'),
        ('schritt', 5, 'Speichern', 'Klicke oben rechts auf <span class="ui">Änderungen speichern</span>. Fertig!'),
        ('bild', '02-profil.jpg', 'Profilseite mit dem Knopf Änderungen speichern oben rechts', [[85.3, 9.8, 12.2, 4.8]]),
    ],
    faq=[
        ('Ich bekomme keine Push-Nachrichten. Was tun?', 'Dein Browser muss Benachrichtigungen für condooOS erlauben. Schalte <b>Push-Benachrichtigungen auf diesem Gerät</b> ein und bestätige die Frage des Browsers mit „Zulassen“.'),
        ('Was ist der Begrüßungsbildschirm?', 'Ist er eingeschaltet, begrüßt dich condooOS nach dem Einloggen mit „Guten Morgen“, „Guten Tag“ oder „Guten Abend“. Du kannst ihn im Profil jederzeit ausschalten.'),
    ],
    weiter=[('konto-absichern/', 'Nächster Schritt', 'Dein Konto absichern')],
))

# ---------------------------------------------------------------- 3 Sicherheit
ARTIKEL.append(dict(K,
    ordner='konto-absichern', kurz='Konto absichern',
    seitentitel='Dein condooOS-Konto absichern: Passwort, Backup-E-Mail und Zwei-Faktor',
    titel='Dein <span>Konto absichern</span>',
    beschreibung='So schützt du dein condooOS-Konto: Passwort ändern, Backup-E-Mail hinterlegen und die Zwei-Faktor-Anmeldung mit einer Authenticator-App einschalten.',
    lead='In condooOS stecken Kundendaten. Mit drei kleinen Schritten machst du dein Konto deutlich sicherer.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Benutzermenü', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Sicherheit öffnen', 'Klicke ganz unten links auf deinen Namen und wähle <span class="ui">Sicherheit</span>. Es öffnet sich die Seite <b>Persönliche Sicherheit</b>.'),
        ('bild', '01-benutzermenue.jpg', 'Benutzermenü unten links mit dem Punkt Sicherheit', [M_BENUTZER, M_MENU_SICHER]),
        ('schritt', 2, 'Backup-E-Mail hinterlegen', 'Im Bereich <b>Recovery</b> siehst du oben deine Login-Adresse. Darunter kannst du eine <b>Backup email</b> eintragen – am besten eine private Adresse. Kommst du einmal nicht mehr an dein normales Postfach, schickt condooOS den Link zum Zurücksetzen des Passworts dorthin. Für Werbung wird diese Adresse nie benutzt.'),
        ('bild', '02-sicherheit-oben.jpg', 'Bereich Recovery mit Backup-E-Mail und Bereich Passwort ändern', [[19.4, 40.6, 53.2, 9.6]]),
        ('schritt', 3, 'Passwort ändern', 'Unter <b>Passwort ändern</b> gibst du zuerst dein aktuelles Passwort ein, dann zweimal das neue. Klicke danach auf <span class="ui">Passwort aktualisieren</span>.'),
        ('bild', '02-sicherheit-oben.jpg', 'Bereich Passwort ändern mit drei Feldern', [[17.9, 57.2, 56.0, 37.6]]),
        ('tipp', 'Ein gutes Passwort ist lang (mindestens 12 Zeichen) und wird nirgendwo sonst benutzt. Am einfachsten geht das mit einem Passwort-Manager.'),
        ('schritt', 4, 'Zwei-Faktor-Anmeldung einschalten', 'Bei <b>Zwei-Faktor-Authentifizierung</b> brauchst du beim Einloggen zusätzlich einen 6-stelligen Code vom Handy. Selbst wenn jemand dein Passwort kennt, kommt er so nicht in dein Konto.<br><br>'
            'So geht’s: Installiere auf deinem Handy eine Authenticator-App, zum Beispiel <b>Google Authenticator</b>, <b>Authy</b>, <b>Proton Auth</b> oder <b>1Password</b>. Klicke dann auf <span class="ui">Authenticator-App aktivieren</span>. condooOS zeigt dir einen QR-Code. Scanne ihn mit der App und tippe den 6-stelligen Code aus der App ein. Sobald der Code stimmt, ist dein Konto geschützt.'),
        ('bild', '03-passwort-2fa.jpg', 'Bereich Zwei-Faktor-Authentifizierung mit dem Knopf Authenticator-App aktivieren', [[19.4, 89.2, 14.0, 4.8]]),
        ('hinweis', 'Bewahre dein Handy gut auf. Wenn du die Authenticator-App löschst oder das Handy wechselst, richte die Zwei-Faktor-Anmeldung vorher neu ein.'),
    ],
    faq=[
        ('Ich kann den QR-Code nicht scannen. Was nun?', 'Unter dem QR-Code steht ein Schlüssel zum Abtippen. Kopiere ihn mit dem Kopier-Symbol und füge ihn in deiner Authenticator-App von Hand ein.'),
        ('Der Code wird nicht angenommen.', 'Die Codes ändern sich alle 30 Sekunden. Nimm immer den aktuellen Code. Prüfe außerdem, ob die Uhrzeit auf deinem Handy automatisch gestellt wird.'),
        ('Wie ändere ich meine Login-E-Mail?', 'Die Login-Adresse kann nur der Administrator eures Kontos ändern.'),
    ],
    weiter=[('firmendaten-hinterlegen/', 'Nächster Schritt', 'Firmendaten hinterlegen')],
))

# ---------------------------------------------------------------- 4 Firmendaten
ARTIKEL.append(dict(K,
    ordner='firmendaten-hinterlegen', kurz='Firmendaten hinterlegen',
    seitentitel='Firmendaten in condooOS hinterlegen',
    titel='Firmendaten <span>hinterlegen</span>',
    beschreibung='So trägst du in condooOS Firmennamen, Kontaktdaten, USt-ID, Adresse, Währung, Zeitzone und Sprache deines Unternehmens ein.',
    lead='Firmenname, Adresse, USt-ID, Währung und Zeitzone: Diese Angaben nutzt condooOS für Rechnungen, Formulare, Termine und E-Mails.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Einstellungen', 'Für Administratoren'],
    inhalt=[
        ('schritt', 1, 'Einstellungen öffnen', 'Scrolle im Menü links ganz nach unten und klicke auf <span class="ui">Einstellungen</span>.'),
        ('bild', '01-einstellungen.jpg', 'Menüpunkt Einstellungen unten im Menü', [M_EINSTELLUNGEN]),
        ('schritt', 2, '„Mein Konto“ wählen', 'Oben siehst du jetzt mehrere Reiter. Klicke auf <span class="ui">Mein Konto</span>. Es öffnen sich die <b>Kontoeinstellungen</b>.'),
        ('schritt', 3, 'Unternehmensidentität ausfüllen', 'Hier trägst du ein:<br>'
            '<b>Rechtlicher Unternehmensname</b> – so, wie er im Handelsregister steht (z.&nbsp;B. „Muster GmbH“). Er erscheint auf Rechnungen.<br>'
            '<b>Anzeigename</b> – der Name, den deine Kunden sehen, z.&nbsp;B. eine Marke.<br>'
            '<b>Geschäftliche E-Mail, Telefon und Webseite</b>.<br>'
            '<b>USt-ID</b> – wichtig für Rechnungen an Firmen im EU-Ausland.<br>'
            '<b>Steuerbezeichnung</b> – meistens „USt.“. Dieses Wort steht auf Rechnungen neben dem Steuerbetrag.'),
        ('bild', '02-kontoeinstellungen.jpg', 'Kontoeinstellungen mit Unternehmensidentität und Lokalisierung', [[36.5, 1.8, 6.4, 3.4], [17.9, 17.8, 52.5, 66.6]]),
        ('schritt', 4, 'Währung, Zeitzone und Sprache', 'Rechts unter <b>Lokalisierung</b> wählst du die <b>Währung</b> (z.&nbsp;B. Euro), die <b>Zeitzone</b> (für Deutschland und Österreich <b>Europe/Berlin</b> bzw. Europe/Vienna, für die Schweiz Europe/Zurich), die <b>Standardsprache</b> und das <b>Datumsformat</b>.'),
        ('bild', '02-kontoeinstellungen.jpg', 'Bereich Lokalisierung mit Währung, Zeitzone, Sprache und Datumsformat', [[71.9, 17.8, 25.5, 53.8]]),
        ('hinweis', 'Die <b>Währung</b> gilt für das ganze Konto – für Wallet, Preise, Rechnungen und Formulare. Lege sie am besten gleich am Anfang fest und ändere sie später nicht mehr.'),
        ('schritt', 5, 'Geschäftsadresse eintragen', 'Scrolle nach unten zur <b>Geschäftsadresse</b>: Straße und Hausnummer, Stadt, Postleitzahl und Land. Diese Adresse erscheint zum Beispiel auf deinen Rechnungen.'),
        ('bild', '04-adresse.jpg', 'Bereich Geschäftsadresse mit Straße, Stadt, Postleitzahl und Land', [[17.9, 49.2, 52.5, 47.5]]),
        ('html', '''  <h2>Links zu AGB und Datenschutz</h2>
  <p>Ganz unten findest du den Bereich <b>Legal links</b>. Bei <b>Terms of Service URL</b> trägst du den Link zu deinen Nutzungsbedingungen oder AGB ein, bei <b>Privacy Policy URL</b> den Link zu deiner Datenschutzerklärung. Beide erscheinen auf deinen Anmelde- und Registrierungsseiten. Lässt du die Felder leer, werden die voreingestellten Links gezeigt.</p>'''),
        ('bild', '05-rechtstexte.jpg', 'Bereich Legal links mit den Feldern für AGB und Datenschutz', [[24.4, 75.6, 21.6, 5.5], [47.8, 75.6, 21.6, 5.5]]),
        ('schritt', 6, 'Speichern', 'Klicke oben rechts auf <span class="ui">Alle Änderungen speichern</span>. Oben erscheint die Meldung <b>„Kontoeinstellungen erfolgreich aktualisiert“</b>.'),
        ('bild', '03-gespeichert.jpg', 'Erfolgsmeldung Kontoeinstellungen erfolgreich aktualisiert', [[76.2, 3.3, 22.4, 4.8], [83.9, 9.7, 13.6, 4.8]]),
    ],
    faq=[
        ('Ich sehe den Reiter „Mein Konto“ nicht.', 'Die Firmendaten darf nur ein Administrator ändern. Bitte den Administrator eures Kontos darum.'),
        ('Was ist der Unterschied zwischen dieser Zeitzone und meiner eigenen?', 'Die Zeitzone hier gilt für die Firma, zum Beispiel für Berichte und Rechnungen. Deine eigene Zeitzone für Termine stellst du unter <a href="../arbeitszeiten-kalender/">Arbeitszeiten &amp; Kalender</a> ein. Meistens sind beide gleich.'),
    ],
    weiter=[('arbeitszeiten-kalender/', 'Nächster Schritt', 'Arbeitszeiten & Kalender verbinden')],
))

# ---------------------------------------------------------------- 6 Verfügbarkeit
ARTIKEL.append(dict(K,
    ordner='arbeitszeiten-kalender', kurz='Arbeitszeiten & Kalender',
    seitentitel='Arbeitszeiten festlegen und Kalender verbinden',
    titel='Arbeitszeiten & <span>Kalender verbinden</span>',
    beschreibung='So legst du in condooOS fest, wann du für Termine buchbar bist, stellst deine Zeitzone ein und verbindest deinen Google- oder Microsoft-Kalender.',
    lead='Lege fest, wann Kunden Termine bei dir buchen können – und verbinde deinen Kalender, damit es keine doppelten Termine gibt.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Benutzermenü', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Verfügbarkeit öffnen', 'Klicke ganz unten links auf deinen Namen und wähle <span class="ui">Verfügbarkeit</span>.'),
        ('bild', '01-benutzermenue.jpg', 'Benutzermenü unten links mit dem Punkt Verfügbarkeit', [M_BENUTZER, M_MENU_VERF]),
        ('schritt', 2, 'Zeitzone prüfen', 'Ganz oben steht deine <b>Zeitzone</b>. Für Deutschland wählst du <b>Europe/Berlin</b>. Stimmt die Zeitzone nicht, sehen deine Kunden falsche Uhrzeiten.'),
        ('bild', '02-verfuegbarkeit.jpg', 'Seite Verfügbarkeit mit Zeitzone Europe/Berlin', [[17.9, 17.8, 42.5, 19.4]]),
        ('schritt', 3, 'Wöchentliche Zeiten festlegen', 'Darunter stellst du für jeden Wochentag ein, von wann bis wann du buchbar bist. Mit dem Schalter links machst du einen Tag frei. Über die Schnellknöpfe geht es noch schneller:<br>'
            '<span class="ui">9-5</span> – 9 bis 17 Uhr&nbsp;&nbsp;·&nbsp;&nbsp;<span class="ui">9-12, 1-5</span> – mit Mittagspause&nbsp;&nbsp;·&nbsp;&nbsp;<span class="ui">Ganze Woche</span> – auch am Wochenende&nbsp;&nbsp;·&nbsp;&nbsp;<span class="ui">Löschen</span> – alles leeren.<br>'
            'Mit dem <b>+</b> rechts fügst du an einem Tag einen zweiten Zeitraum hinzu, zum Beispiel für eine Pause.'),
        ('bild', '02-verfuegbarkeit.jpg', 'Wöchentliche Zeiten mit Schnellknöpfen und Montag bis Freitag 9 bis 17 Uhr', [[19.3, 47.6, 20.7, 4.4], [19.3, 56.6, 39.7, 40.2]]),
        ('schritt', 4, 'Speichern', 'Scrolle nach unten und klicke auf <span class="ui">Save Availability</span>. Oben rechts erscheint eine grüne Bestätigung.'),
        ('bild', '03-zeiten-speichern.jpg', 'Samstag und Sonntag nicht verfügbar, darunter der Knopf zum Speichern', [[19.3, 55.4, 39.7, 12.0], [50.8, 91.9, 9.7, 4.8]]),
        ('schritt', 5, 'Kalender verbinden', 'Rechts unter <span class="ui">Calendar connections</span> verbindest du deinen eigenen Kalender. Klicke bei <b>Google Kalender</b> oder <b>Microsoft 365</b> auf <span class="ui">Hinzufügen</span>, melde dich mit deinem Konto an und erlaube den Zugriff. Danach prüft condooOS, wann du schon belegt bist, und trägt neue Buchungen direkt in deinen Kalender ein. Apple iCloud folgt demnächst.'),
        ('bild', '02-verfuegbarkeit.jpg', 'Kalenderverbindungen für Google Kalender, Microsoft 365 und Apple iCloud', [[61.9, 25.8, 35.5, 66.0]]),
        ('tipp', 'Die Verbindung gilt nur für dich persönlich. Jedes Teammitglied verbindet seinen eigenen Kalender.'),
    ],
    faq=[
        ('Kann ich mehrere Google-Kalender verbinden?', 'Ja. condooOS kann Termine über mehrere Google-Konten hinweg prüfen, damit nichts doppelt gebucht wird.'),
        ('Wie trage ich Urlaub ein?', 'Dafür gibt es unten die <b>Sperrzeiten</b>. Sie erscheinen, sobald du einem Buchungskalender zugeordnet bist.'),
        ('Gilt das für alle meine Buchungsseiten?', 'Ja. Deine Verfügbarkeit gilt für alle Buchungskalender, in denen du eingetragen bist.'),
    ],
    weiter=[('team-einladen/', 'Nächster Schritt', 'Team einladen & Rollen festlegen')],
))

# ---------------------------------------------------------------- 7 Team
ARTIKEL.append(dict(K,
    ordner='team-einladen', kurz='Team einladen & Rollen',
    seitentitel='Team einladen und Rollen festlegen',
    titel='Team einladen & <span>Rollen festlegen</span>',
    beschreibung='So legst du in condooOS neue Teammitglieder an, vergibst Rollen und bestimmst mit eigenen Rollen genau, wer was sehen und tun darf.',
    lead='Hole deine Kolleginnen und Kollegen dazu – und bestimme genau, wer was sehen und bearbeiten darf.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Einstellungen', 'Für Administratoren'],
    inhalt=[
        ('schritt', 1, 'Teamverwaltung öffnen', 'Klicke im Menü links ganz unten auf <span class="ui">Einstellungen</span>. Oben ist der Reiter <span class="ui">Benutzer &amp; Zugriff</span> schon ausgewählt. Du siehst die <b>Teamverwaltung</b> mit allen Mitgliedern und ihrer Rolle.'),
        ('bild', '02-teamverwaltung.jpg', 'Teamverwaltung mit einem Mitglied und dem Knopf Neues Teammitglied', [[21.4, 1.8, 9.2, 3.4], [87.2, 9.7, 11.0, 4.8]]),
        ('schritt', 2, 'Neues Teammitglied anlegen', 'Klicke oben rechts auf <span class="ui">Neues Teammitglied</span>. Rechts öffnet sich ein Formular. Trage <b>E-Mail-Adresse</b>, <b>Vorname</b> und <b>Nachname</b> ein und wähle eine <b>Rolle</b>.'),
        ('schritt', 3, 'Passwort festlegen', 'Lege ein Startpasswort fest (mindestens 6 Zeichen) oder lass dir mit dem Pfeil-Symbol rechts eines erzeugen. Klicke dann auf <span class="ui">Mitglied erstellen</span>. Die Person kann sich sofort mit diesem Passwort einloggen.'),
        ('bild', '03-neues-mitglied.jpg', 'Formular Neues Teammitglied mit Beispieldaten', [[68.0, 19.2, 30.4, 38.6], [83.4, 91.7, 14.8, 4.8]]),
        ('hinweis', 'Gib das Startpasswort persönlich oder auf einem sicheren Weg weiter – nicht in derselben E-Mail wie die Login-Adresse. Bitte das neue Mitglied, das Passwort gleich nach dem ersten Login unter <a href="../konto-absichern/">Sicherheit</a> zu ändern.'),
        ('schritt', 4, 'Rollen verstehen', 'Die Rolle bestimmt, was jemand sehen und tun darf. Du findest alle Rollen unter <b>Einstellungen › Benutzer &amp; Zugriff › Rollen &amp; Berechtigungen</b>. Von Anfang an gibt es zwei Systemrollen, zum Beispiel den <b>Account Admin</b> mit vollem Zugriff auf euer Konto.'),
        ('bild', '04-rollen.jpg', 'Seite Rollen und Berechtigungen mit zwei Systemrollen', [[18.0, 28.5, 80.0, 15.0]]),
        ('schritt', 5, 'Eigene Rolle anlegen (optional)', 'Soll jemand nicht alles sehen – zum Beispiel eine Aushilfe im Support –, lege eine eigene Rolle an: Klicke auf <span class="ui">Neue Rolle</span>, gib einen Namen ein (z.&nbsp;B. „Support“) und speichere. Danach setzt du in der Berechtigungsliste Häkchen für <b>Lesen</b>, <b>Erstellen</b>, <b>Aktualisieren</b> und <b>Löschen</b> – je Bereich, also etwa nur für Kontakte und den Posteingang. Zum Schluss auf <span class="ui">Speichern</span> klicken.'),
        ('bild', '05-neue-rolle.jpg', 'Formular Neue Rolle erstellen mit Rollenname und Beschreibung', [[67.6, 16.5, 31.0, 18.2]]),
        ('tipp', 'Am schnellsten geht es mit dem <b>Kopier-Symbol</b> neben einer bestehenden Rolle: Du erhältst eine Kopie mit allen Rechten und nimmst nur noch weg, was nicht gebraucht wird.'),
    ],
    faq=[
        ('Kann ich die Rolle eines Mitglieds später ändern?', 'Ja. In der Teamverwaltung klickst du in der Spalte <b>Rolle</b> auf die aktuelle Rolle und wählst eine andere aus.'),
        ('Ein Mitglied hat sein Passwort vergessen.', 'Es kann sich über „Passwort vergessen“ auf der Login-Seite selbst ein neues setzen. Deshalb ist eine <a href="../konto-absichern/">Backup-E-Mail</a> so wichtig.'),
        ('Kann ich eine Systemrolle löschen?', 'Nein. Systemrollen bleiben immer bestehen. Eigene Rollen kannst du löschen – das ist endgültig und lässt sich nicht rückgängig machen.'),
    ],
    weiter=[('kontakt-anlegen/', 'Und jetzt loslegen', 'Deinen ersten Kontakt anlegen'), ('erste-schritte/', 'Übersicht', 'Zur Start-Checkliste')],
))

ARTIKEL.append(dict(K,
    ordner='app-installieren', kurz='App installieren',
    seitentitel='condooOS als App installieren: Computer, iPhone, iPad, Android',
    titel='Die condooOS-<span>App installieren</span>',
    beschreibung='So installierst du condooOS als App auf Windows, Mac, iPhone, iPad und Android und schaltest die Push-Benachrichtigungen ein.',
    lead='Mit der App öffnest du condooOS mit einem Klick, ohne Browser und in voller Größe. Und du bekommst neue Nachrichten direkt auf dein Gerät.',
    pills=['⏱ ca. 5 Minuten', 'Computer, Handy & Tablet', 'Für alle Nutzer'],
    inhalt=[
        ('html', '''  <p>Du brauchst dafür <b>keinen App Store</b>. Die App kommt direkt aus deinem Browser und ist in wenigen Sekunden fertig. Installiere sie auf jedem Gerät, auf dem du condooOS nutzt.</p>
  <h2>Computer und Laptop</h2>'''),
        ('schritt', 1, 'App herunterladen öffnen', 'Öffne condooOS in <b>Chrome</b> oder <b>Edge</b> und melde dich an. Gehe zum <span class="ui">Dashboard</span> und klicke oben auf <span class="ui">App herunterladen</span>. Auf dem Handy tippst du dafür oben auf <span class="ui">Dashboard</span>, dann klappt das Menü auf.'),
        ('bild', '01-menue.jpg', 'Dashboard mit dem Menüpunkt App herunterladen', P((655, 15, 146, 32))),
        ('schritt', 2, 'App jetzt installieren', 'Klicke auf <span class="ui">App jetzt installieren</span>. Dein Browser fragt noch einmal nach. Bestätige dort mit <span class="ui">Installieren</span>. Fertig: condooOS öffnet sich in einem eigenen Fenster.'),
        ('bild', '02-installieren.jpg', 'Knopf App jetzt installieren', P((452, 450, 431, 56))),
        ('schritt', 3, 'Kein blauer Knopf?', 'Steht dort stattdessen „Use the install steps below“, installierst du die App über das Menü deines Browsers. Scrolle nach unten, dort findest du eine Kurzanleitung. Die genauen Wege:<br>'
            '<b>Chrome:</b> Klicke rechts in der Adresszeile auf <span class="ui">Installieren</span>. Oder über die drei Punkte oben rechts: <span class="ui">Streamen, speichern und teilen</span> › <span class="ui">Seite als App installieren</span>.<br>'
            '<b>Edge:</b> Drei Punkte oben rechts › <span class="ui">Weitere Tools</span> › <span class="ui">Apps</span> › <span class="ui">Diese Website als App installieren</span>.<br>'
            '<b>Safari auf dem Mac:</b> Oben im Menü <span class="ui">Ablage</span> › <span class="ui">Zum Dock hinzufügen</span>. Das geht ab macOS Sonoma 14.'),
        ('bild', '03-computer.jpg', 'Kurzanleitung für Chrome, Edge und Safari', P((260, 247, 396, 365), (680, 247, 396, 365))),
        ('html', '  <h2>iPhone und iPad</h2>'),
        ('schritt', 4, 'In Safari auf „Teilen“ tippen', 'Öffne condooOS auf deinem iPhone oder iPad in <b>Safari</b>. Tippe auf <span class="ui">Teilen</span>, das ist das Quadrat mit dem Pfeil nach oben. Siehst du es nicht, tippe zuerst auf den Menü-Knopf neben der Adresszeile. Auf dem iPad sitzt das Symbol oben.'),
        ('bild', '04-iphone-teilen.jpg', 'Gezeichnetes iPhone mit dem Teilen-Symbol in Safari', P((904, 634, 38, 34))),
        ('schritt', 5, 'Zum Home-Bildschirm', 'Wische in der Liste nach unten und tippe auf <span class="ui">Zum Home-Bildschirm</span>. Manchmal musst du vorher auf <span class="ui">Mehr anzeigen</span> tippen.'),
        ('bild', '05-iphone-home.jpg', 'Gezeichnete Teilen-Liste mit Zum Home-Bildschirm', P((785, 607, 276, 48))),
        ('schritt', 6, 'Hinzufügen', 'Lass <b>Als Web-App öffnen</b> eingeschaltet. Als Name steht dort „condooOS“. Tippe oben rechts auf <span class="ui">Hinzufügen</span>. Das Symbol liegt jetzt auf deinem Home-Bildschirm.'),
        ('bild', '06-iphone-hinzufuegen.jpg', 'Gezeichnetes Fenster mit dem Knopf Hinzufügen', P((966, 113, 101, 32))),
        ('html', '  <h2>Android-Handy und -Tablet</h2>\n  <p>Auch hier gibt es unter <b>App herunterladen</b> oft den blauen Knopf aus Schritt 2. Falls nicht, geht es so:</p>'),
        ('schritt', 7, 'Menü in Chrome öffnen', 'Öffne condooOS in <b>Chrome</b> und tippe oben rechts auf die <b>drei Punkte</b>.'),
        ('bild', '07-android-menue.jpg', 'Gezeichnetes Android-Handy mit den drei Punkten in Chrome', P((1033, 79, 34, 40))),
        ('schritt', 8, 'App installieren', 'Tippe auf <span class="ui">App installieren</span> und bestätige mit <span class="ui">Installieren</span>. Je nach Gerät heißt der Punkt auch „Zum Startbildschirm hinzufügen“ oder „Installieren und Verknüpfung erstellen“.'),
        ('bild', '08-android-installieren.jpg', 'Gezeichnetes Chrome-Menü mit App installieren', P((841, 315, 226, 46))),
        ('html', '  <h2>Push-Benachrichtigungen einschalten</h2>\n  <p>Damit dein Gerät sich meldet, wenn etwas passiert. Mach das <b>auf jedem Gerät einmal</b>, und zwar in der App, die du gerade installiert hast.</p>'),
        ('schritt', 9, 'Profil öffnen', 'Klicke unten links auf deinen Namen und dann auf <span class="ui">Profil</span>. Auf dem Handy öffnest du dafür zuerst das Menü mit dem Symbol ganz oben links.'),
        ('bild', '09-profil.jpg', 'Benutzermenü mit dem Punkt Profil', P((57, 570, 214, 32))),
        ('schritt', 10, 'Push einschalten', 'Schalte bei <b>Push-Benachrichtigungen auf diesem Gerät</b> den Schalter ein. Dein Gerät fragt, ob condooOS dir Mitteilungen senden darf. Tippe auf <span class="ui">Erlauben</span>. Darunter wählst du, worüber du informiert wirst, und klickst oben auf <span class="ui">Änderungen speichern</span>.'),
        ('bild', '10-push.jpg', 'Schalter für Push-Benachrichtigungen im Profil', P((1181, 286, 32, 18), (1075, 425, 138, 48))),
        ('hinweis', 'Auf <b>iPhone und iPad</b> gibt es Push nur, wenn condooOS auf dem Home-Bildschirm liegt und du es von dort öffnest. Dein Gerät braucht dafür mindestens iOS 16.4.'),
    ],
    faq=[
        ('Ich finde die App nach dem Installieren nicht.', 'Am Computer findest du sie im Startmenü oder im Ordner Programme, auf dem Handy auf dem Startbildschirm. Suche dort nach „condooOS“.'),
        ('Die App lässt sich nicht installieren.', 'Prüfe, ob du ein privates Fenster (Inkognito) benutzt. Dort geht es nicht. Nimm am Computer Chrome, Edge oder Safari.'),
        ('Muss ich mich in der App neu anmelden?', 'Das kann beim ersten Öffnen passieren. Danach bleibst du normalerweise angemeldet.'),
        ('Muss ich die App aktualisieren?', 'Nein. Die App zeigt immer die aktuelle Fassung von condooOS.'),
        ('Es steht dort „Benachrichtigungen sind für diese Website blockiert“.', 'Dann hast du sie früher einmal abgelehnt. Erlaube Mitteilungen für condooOS in den Einstellungen deines Browsers oder Geräts und schalte den Schalter danach noch einmal ein.'),
        ('Wie lösche ich die App wieder?', 'Wie jede andere App auf dem Handy: Symbol gedrückt halten und entfernen. Am Computer in Chrome: App öffnen, drei Punkte oben rechts, dann „deinstallieren“. Deine Daten in condooOS bleiben erhalten.'),
    ],
    weiter=[('profil-einrichten/', 'Passt dazu', 'Dein Profil einrichten'), ('posteingang-ueberblick/', 'Danach', 'Der Posteingang')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
