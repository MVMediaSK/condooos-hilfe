"""Kategorie „Marketing“ – Runde 1b (Ausbau, nur Text + Bilder).
Neu bauen: python3 werkzeug/marketing2.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='marketing', kat_name='Marketing')
ARTIKEL = []

# ---------------------------------------------------------------- bewertungen
ARTIKEL.append(dict(K,
    ordner='bewertungen-sammeln', kurz='Bewertungen sammeln',
    seitentitel='Kundenbewertungen sammeln mit dem Bewertungs-Widget in condooOS',
    titel='Bewertungen <span>sammeln</span>',
    beschreibung='So legst du in condooOS eine Bewertungsseite an: Zufriedene Kunden landen bei Google &amp; Co., Kritik kommt erst einmal bei dir an.',
    lead='Gute Bewertungen sind das beste Marketing. Mit einem Bewertungs-Widget bekommst du eine eigene Bewertungsseite: Wer 4 oder 5 Sterne gibt, wird zu Google oder Facebook weitergeleitet. Wer weniger gibt, schreibt dir zuerst direkt.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Marketing', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Bewertungen öffnen', 'Klicke links auf <span class="ui">Marketing</span> und oben auf <span class="ui">Bewertungen</span>. Unter <b>Alle Bewertungen</b> landen später die Bewertungen deiner verbundenen Plattformen. Mit <span class="ui">Sync Reviews</span> holst du neue Bewertungen sofort ab.'),
        ('bild', '01-uebersicht.jpg', 'Bewertungen mit den Reitern Alle Bewertungen und Widgets', [[58.0, 17.8, 39.8, 3.8], [89.4, 9.6, 8.6, 4.4]]),
        ('schritt', 2, 'Widget anlegen', 'Wechsle auf den Reiter <span class="ui">Widgets</span> und klicke auf <span class="ui">Neues Widget</span>. Gib einen <b>Namen</b> ein (nur für dich) und einen <b>Slug</b>, das ist das Ende der Adresse, z.&nbsp;B. <code>sonnenhof</code>. Über <span class="ui">Aus Mediathek wählen</span> fügst du dein Logo hinzu.'),
        ('bild', '02-widget.jpg', 'Neues Bewertungs-Widget mit Name, Slug und Bewertungsplattformen', [[67.8, 19.2, 30.0, 4.8], [67.9, 50.8, 29.8, 10.6]]),
        ('schritt', 3, 'Plattformen verbinden', 'Unter <b>Bewertungsplattformen</b> legst du fest, wohin zufriedene Kunden weitergeleitet werden, z.&nbsp;B. Google oder Facebook. Die Verbindungen selbst richtest du unter <span class="ui">Einstellungen</span> › <span class="ui">Integrationen</span> ein, siehe <a href="../integrationen/">Integrationen</a>.'),
        ('schritt', 4, 'Texte und Farben', 'Ändere <b>Dankesnachricht</b>, <b>Widget-Titel</b> und <b>Widget-Untertitel</b> in deine eigenen Worte. Die Vorgaben sind teilweise Englisch und förmlich („Sie“). Unter <b>Design</b> trägst du deine Markenfarbe als <b>Primärfarbe</b> ein.'),
        ('bild', '03-texte-design.jpg', 'Texte und Farben des Bewertungs-Widgets', [[67.9, 46.8, 29.8, 22.2], [67.9, 79.0, 29.8, 5.2]]),
        ('schritt', 5, 'Speichern und Link teilen', 'Klicke auf <span class="ui">Create Widget</span>. Das Widget erscheint als Karte mit seiner Adresse. Mit <span class="ui">Copy URL</span> kopierst du den Link, mit <span class="ui">Vorschau</span> siehst du die Seite so, wie Kunden sie sehen.'),
        ('bild', '04-erstellt.jpg', 'Fertiges Widget mit Copy URL und Vorschau', [[17.9, 30.6, 26.0, 22.8], [17.9, 40.2, 11.1, 3.4]]),
        ('schritt', 6, 'Das passiert beim Kunden', 'Der Kunde öffnet den Link und klickt auf einen von fünf Sternen. Bei <b>4 oder 5 Sternen</b> erscheinen Knöpfe zu deinen Plattformen. Ist nur eine Adresse hinterlegt, leitet die Seite nach etwa 2 Sekunden automatisch weiter. Bei <b>1 bis 3 Sternen</b> erscheint stattdessen ein Feedback-Formular, und die Rückmeldung kommt bei dir an.'),
        ('tipp', 'Schicke den Link direkt nach einem guten Termin, zum Beispiel per Automatisierung oder als QR-Code auf der Rechnung. Je frischer der Eindruck, desto eher bewertet jemand.'),
        ('schritt', 7, 'Bewertungen freigeben und beantworten', 'Unter <b>Alle Bewertungen</b> filterst du rechts nach Quelle. Eine ausstehende Bewertung kannst du <span class="ui">Genehmigen</span> oder <span class="ui">Archivieren</span>. Auf Google-Bewertungen antwortest du mit <span class="ui">Antworten</span>. Deine Antwort ist dann öffentlich sichtbar.'),
    ],
    faq=[
        ('Ist es erlaubt, nur zufriedene Kunden zu Google zu schicken?', 'Alle Kunden können jederzeit selbst bei Google bewerten. Das Widget fragt nur zuerst nach, damit du bei Unzufriedenheit reagieren kannst. Formuliere die Bitte neutral und versprich keine Belohnung für gute Bewertungen.'),
        ('Wo sehe ich das Feedback aus dem Formular?', 'Unter <b>Alle Bewertungen</b>, zusammen mit den Bewertungen deiner Plattformen.'),
        ('Kann ich mehrere Widgets anlegen?', 'Ja, zum Beispiel eins pro Standort oder Angebot. Jedes bekommt seine eigene Adresse.'),
    ],
    weiter=[('tracking-links/', 'Passend dazu', 'Tracking-Links: sehen, was wirkt'), ('integrationen/', 'Voraussetzung', 'Integrationen: andere Dienste anbinden')],
))

# ---------------------------------------------------------------- social
ARTIKEL.append(dict(K,
    ordner='social-planer', kurz='Social-Planer',
    seitentitel='Social-Media-Beiträge planen mit dem Social-Planer in condooOS',
    titel='Beiträge planen mit dem <span>Social-Planer</span>',
    beschreibung='So schreibst und planst du Beiträge für Facebook, Instagram und YouTube in condooOS – mit Vorschau und Kalenderansicht.',
    lead='Statt jeden Tag selbst zu posten, schreibst du deine Beiträge einmal vor und legst Tag und Uhrzeit fest. condooOS veröffentlicht sie dann automatisch auf Facebook, Instagram oder YouTube.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Marketing', 'Für alle Nutzer'],
    inhalt=[
        ('hinweis', 'Zum Veröffentlichen brauchst du mindestens eine verbundene Facebook-Seite, ein Instagram-Konto oder einen YouTube-Kanal. Die Verbindung richtest du unter <span class="ui">Einstellungen</span> › <span class="ui">Integrationen</span> ein. Entwürfe kannst du auch ohne Verbindung schreiben.'),
        ('schritt', 1, 'Social-Planer öffnen', 'Klicke links auf <span class="ui">Marketing</span> und oben auf <span class="ui">Social-Planer</span>. Du siehst einen Monatskalender mit allen geplanten und veröffentlichten Beiträgen. Mit <span class="ui">Liste</span> wechselst du zur Listenansicht.'),
        ('bild', '01-kalender.jpg', 'Social-Planer in der Kalenderansicht', [[91.0, 9.4, 7.0, 4.6], [85.2, 9.4, 5.4, 4.6]]),
        ('schritt', 2, 'Plattform und Art wählen', 'Klicke auf <span class="ui">New Post</span>. Wähle die <b>Plattform</b> und den <b>Inhaltstyp</b>: Text, Link, Foto, Video, Karussell, Reel oder Story. Bei Instagram gibt es keine reinen Text- oder Link-Beiträge, bei YouTube nur Videos.'),
        ('schritt', 3, 'Seite wählen und Text schreiben', 'Wähle unter <b>Veröffentlichen auf</b> deine Seite oder deinen Kanal. Schreibe dann deinen Text. Für Facebook gibt es eine kleine Leiste für Überschriften, fett, kursiv und mehr: Text markieren und auf das Format klicken. Rechts siehst du sofort die Vorschau, wahlweise für <b>Desktop</b> oder <b>Mobile</b>.'),
        ('bild', '02-beitrag.jpg', 'Neuer Beitrag mit Text, Planungsdatum und Vorschau', [[31.4, 19.2, 30.2, 4.8], [31.4, 60.6, 30.2, 4.8], [48.6, 91.2, 49.4, 5.2]]),
        ('schritt', 4, 'Bilder oder Videos hinzufügen', 'Bei Foto, Video, Karussell, Reel und Story klickst du auf <span class="ui">Medien hinzufügen</span> und wählst Dateien aus deiner Mediathek. Ein Karussell braucht mindestens zwei Bilder.'),
        ('schritt', 5, 'Zeitpunkt festlegen und planen', 'Trage <b>Planungsdatum</b> und <b>Planungszeit</b> ein. Gibst du nur ein Datum an, erscheint der Beitrag um 12:00 Uhr. Dann hast du drei Möglichkeiten: <span class="ui">Entwurf speichern</span> (wird noch nicht veröffentlicht), <span class="ui">Planen</span> (erscheint zum gewählten Zeitpunkt) oder <span class="ui">Jetzt veröffentlichen</span>.'),
        ('tipp', 'Plane deine Beiträge für die ganze Woche an einem festen Tag, zum Beispiel montags. Im Kalender siehst du sofort, wo noch Lücken sind.'),
    ],
    faq=[
        ('Kann ich einen geplanten Beitrag noch ändern?', 'Ja. Klicke im Kalender oder in der Liste auf den Beitrag. Solange er noch nicht veröffentlicht ist, kannst du ihn bearbeiten oder verschieben.'),
        ('Kann ich LinkedIn oder TikTok planen?', 'Im Moment unterstützt der Social-Planer Facebook, Instagram und YouTube.'),
    ],
    weiter=[('integrationen/', 'Voraussetzung', 'Integrationen: andere Dienste anbinden'), ('tracking-links/', 'Passend dazu', 'Tracking-Links: sehen, was wirkt')],
))

# ---------------------------------------------------------------- affiliates
ARTIKEL.append(dict(K,
    ordner='affiliate-programm', kurz='Affiliate-Programm',
    seitentitel='Ein Affiliate- und Empfehlungsprogramm in condooOS einrichten',
    titel='Dein eigenes <span>Affiliate-Programm</span>',
    beschreibung='So richtest du in condooOS ein Partner- und Empfehlungsprogramm ein: Provision festlegen, Partner-Portal einstellen und Partner hinzufügen.',
    lead='Lass zufriedene Kunden und Partner für dich werben. Jeder Partner bekommt eigene Links. condooOS zählt Klicks und Verkäufe und berechnet die Provision. Über ein eigenes Partner-Portal sehen deine Partner ihre Zahlen selbst.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Marketing', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Affiliate-Center öffnen', 'Klicke links auf <span class="ui">Marketing</span> und oben auf <span class="ui">Affiliates</span>. Oben siehst du Partner, Konversionen, ausstehende und ausgezahlte Beträge. Darunter liegen die Reiter <b>Partner</b>, <b>Programme</b>, <b>Provisionen</b>, <b>Auszahlungen</b>, <b>Assets</b> und <b>URLs</b>.'),
        ('bild', '01-center.jpg', 'Affiliate-Center mit Kennzahlen und Reitern', [[87.4, 9.4, 10.6, 4.6], [17.9, 37.4, 80.2, 4.4]]),
        ('schritt', 2, 'Programm erstellen', 'Klicke auf <span class="ui">Programm erstellen</span> und gib einen <b>Programmnamen</b> ein. Schalte <b>Wiederkehrende Provisionen</b> ein, wenn Partner auch bei jeder Abo-Verlängerung verdienen sollen. Unter <b>Standard-Provision</b> wählst du <b>Prozentsatz</b> oder <b>Festbetrag</b> und trägst den Wert ein.'),
        ('bild', '02-programm.jpg', 'Neues Affiliate-Programm mit Name, wiederkehrender Provision und 20 Prozent', [[67.6, 20.6, 30.2, 4.6], [67.6, 26.8, 30.2, 7.6], [67.6, 47.8, 30.2, 4.6]]),
        ('schritt', 3, 'Sonderregeln für einzelne Produkte', 'Soll ein Produkt eine andere Provision bekommen, klicke unter <b>Produkt- und Tarif-Überschreibungen</b> auf <span class="ui">Regel hinzufügen</span>. Für alle anderen Produkte gilt der Standardsatz. Speichere mit <span class="ui">Programm speichern</span>.'),
        ('bild', '03-programme.jpg', 'Fertiges Programm als Karte mit Standardrate 20 Prozent', [[17.9, 44.4, 25.8, 31.0]]),
        ('schritt', 4, 'Partner-Portal einstellen', 'Klicke auf <span class="ui">Portaleinstellungen</span>. Ganz oben steht der Link zu deinem <b>Partner-Portal</b>. Dort melden sich deine Partner an und sehen ihre Links, Klicks und Provisionen. Darunter gibst du dem Portal einen Namen und ein Logo. Mit einer eigenen Domain wie <code>partner.deinedomain.de</code> wirkt es noch professioneller. In den Reitern <b>Design</b> und <b>Tracking</b> passt du Aussehen und Link-Adresse an.'),
        ('bild', '04-portal.jpg', 'Portaleinstellungen mit dem Link zum veröffentlichten Partner-Portal', [[67.6, 19.6, 30.0, 24.2]]),
        ('schritt', 5, 'Regeln für Anmeldung und Provision', 'Im Reiter <b>Programm</b> legst du fest, wie lange ein Klick zählt (<b>Cookie-Dauer</b>, Vorgabe 30 Tage). Du stellst auch ein, ob sich jeder selbst anmelden darf und ob neue Partner sofort freigeschaltet werden. Die <b>Haltefrist</b> hält Provisionen eine Weile zurück, damit Erstattungen noch möglich sind. Im Reiter <b>Auszahlungen</b> stellst du Methode, Mindestbetrag und Währung ein.'),
        ('bild', '05-regeln.jpg', 'Programmregeln: Selbstregistrierung, automatische Freischaltung und Haltefrist', [[69.0, 41.2, 27.6, 33.2]]),
        ('hinweis', 'Schalte <b>Neue Partner automatisch freischalten</b> aus, wenn du jede Bewerbung selbst prüfen willst. Offene Bewerbungen findest du dann unter <span class="ui">Review queue</span>.'),
        ('schritt', 6, 'Partner von Hand hinzufügen', 'Klicke auf <span class="ui">Partner hinzufügen</span>. Wähle einen bestehenden Kontakt mit <span class="ui">Kontakt auswählen</span> oder trage Vorname, Nachname und E-Mail neu ein. Lässt du das Passwort leer, erzeugt condooOS eins. Mit <span class="ui">Partner erstellen</span> legst du das Konto an. Die Anmeldedaten gibst du dann an den Partner weiter.'),
        ('bild', '06-partner.jpg', 'Partner hinzufügen mit Name und E-Mail', [[37.6, 49.6, 24.6, 23.8]]),
        ('schritt', 7, 'Links für einen Partner anlegen', 'Klicke im Reiter <b>Partner</b> auf den Namen eines Partners. Im Reiter <b>Links</b> gibst du einen Namen (z.&nbsp;B. „Preisseite“) und die <b>Ziel-URL</b> ein und klickst auf <span class="ui">Link erstellen</span>. Mit <span class="ui">Link kopieren</span> gibst du den Link weiter. Oben in der Detailseite gibst du den Partner frei oder sperrst ihn.'),
        ('tipp', 'Im Reiter <b>Assets</b> legst du fertige Werbemittel ab, zum Beispiel Banner und Texte. So können deine Partner sofort loslegen.'),
    ],
    faq=[
        ('Wann bekommt ein Partner seine Provision?', 'Nach der Haltefrist wird die Provision auszahlbar, entweder automatisch oder nach deiner Freigabe. Der Partner fordert die Auszahlung im Portal an. Du genehmigst sie im Reiter <b>Auszahlungen</b>.'),
        ('Zahlt condooOS das Geld automatisch aus?', 'Nein. condooOS rechnet die Provisionen aus und zeigt die Auszahlungswünsche an. Überweisen musst du selbst.'),
        ('Kann ich mehrere Programme haben?', 'Ja, zum Beispiel eins für Kunden-Empfehlungen und eins für Vertriebspartner mit höherer Provision.'),
    ],
    weiter=[('tracking-links/', 'Passend dazu', 'Tracking-Links: sehen, was wirkt'), ('domain-verbinden/', 'Für das Portal', 'Eigene Domain verbinden')],
))

# ---------------------------------------------------------------- kampagnen
ARTIKEL.append(dict(K,
    ordner='kampagnen', kurz='Kampagnen',
    seitentitel='Kampagnen in condooOS: Marketing-Aktionen bündeln und messen',
    titel='Kampagnen <span>bündeln &amp; messen</span>',
    beschreibung='Eine Kampagne fasst Formulare, Webseiten, QR-Codes, Kalender und mehr zu einer Aktion zusammen. So siehst du, was sie insgesamt gebracht hat.',
    lead='Eine Aktion besteht oft aus vielen Teilen, zum Beispiel Flyer mit QR-Code, Landingpage, Formular und Kalender. Eine Kampagne bündelt diese Teile. Dann siehst du an einer Stelle, wie viele Kontakte und Verkäufe die ganze Aktion gebracht hat.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Marketing', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Kampagnen öffnen', 'Klicke links auf <span class="ui">Marketing</span> und oben auf <span class="ui">Kampagnen</span>. Oben siehst du aktive Kampagnen, Kampagnenmitglieder, Interaktionen und das verwendete Budget.'),
        ('bild', '01-leer.jpg', 'Kampagnen-Übersicht mit Kennzahlen und dem Knopf Neue Kampagne', [[88.5, 8.8, 9.6, 4.6], [17.9, 22.0, 80.2, 13.4]]),
        ('schritt', 2, 'Grundlagen eintragen', 'Klicke auf <span class="ui">Neue Kampagne</span>. Gib einen <b>Namen</b> ein, z.&nbsp;B. „Frühjahrsaktion 2027“, und eine kurze <b>Beschreibung</b>. Der <b>Status</b> steht zuerst auf <b>Entwurf</b>. Das <b>Einflussfenster</b> (Vorgabe 30 Tage) legt fest, wie lange nach einer Interaktion ein Abschluss noch dieser Kampagne zugerechnet wird.'),
        ('schritt', 3, 'Zeitraum, Tracking und Budget', 'Trage <b>Startdatum</b> und <b>Enddatum</b> ein. Der <b>Tracking-Wert</b> ist der <code>utm_campaign</code>-Wert deiner Links. Links mit diesem Wert werden automatisch der Kampagne zugeordnet. Unter <b>Budget</b> trägst du ein, was die Aktion kostet. Daraus berechnet condooOS, ob sie sich gelohnt hat. Unter <b>Zielnotiz</b> notierst du, was die Kampagne erreichen soll.'),
        ('bild', '02-neu.jpg', 'Neue Kampagne mit Zeitplan, Tracking-Wert, Budget und Ziel', [[61.4, 36.2, 36.4, 5.2], [61.4, 51.0, 36.4, 5.2]]),
        ('schritt', 4, 'Speichern und Bausteine verbinden', 'Klicke auf <span class="ui">Änderungen speichern</span>. Danach verbindest du die Bausteine der Aktion mit der Kampagne, zum Beispiel Formulare, Webseiten, Funnels, Kalender, QR-Codes, Automatisierungen oder Produkte. Außerdem fügst du Kontakte hinzu.'),
        ('tipp', 'Nutze denselben Tracking-Wert in allen Links der Aktion, auch in <a href="../tracking-links/">Tracking-Links</a> und auf dem Flyer. Dann landet jeder Klick automatisch in der richtigen Kampagne.'),
    ],
    faq=[
        ('Was ist der Unterschied zu einem Tracking-Link?', 'Ein Tracking-Link misst einen einzelnen Link. Eine Kampagne fasst viele Bausteine zusammen und zeigt das Gesamtergebnis.'),
    ],
    weiter=[('tracking-links/', 'Grundlagen', 'Tracking-Links: sehen, was wirkt')],
))

# ---------------------------------------------------------------- recordings
ARTIKEL.append(dict(K,
    ordner='bildschirm-aufnehmen', kurz='Bildschirm aufnehmen',
    seitentitel='Bildschirmaufnahmen mit Ton direkt in condooOS erstellen',
    titel='Bildschirm <span>aufnehmen</span>',
    beschreibung='So nimmst du in condooOS deinen Bildschirm mit Ton auf, zum Beispiel für Erklärvideos, Angebote oder Antworten an Kunden. Ein extra Programm brauchst du nicht.',
    lead='Manchmal erklärt ein kurzes Video mehr als eine lange E-Mail. Mit <b>Recordings</b> nimmst du deinen Bildschirm, ein Fenster oder einen Browser-Tab auf, auf Wunsch mit Mikrofon und Kamera. Die Aufnahme landet direkt in condooOS.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Marketing', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Aufzeichnungen öffnen', 'Klicke links auf <span class="ui">Marketing</span> und oben auf <span class="ui">Recordings</span>. Hier liegen alle Aufnahmen von dir und deinem Team. Mit <span class="ui">Neuer Ordner</span> sortierst du sie. Gelöschte Aufnahmen landen erst im <span class="ui">Papierkorb</span>.'),
        ('bild', '01-liste.jpg', 'Liste der Aufzeichnungen mit dem Knopf Neue Aufzeichnung', [[87.4, 9.4, 10.6, 4.6]]),
        ('schritt', 2, 'Neue Aufnahme vorbereiten', 'Klicke auf <span class="ui">Neue Aufzeichnung</span>. Mit dem Stift neben dem Titel gibst du der Aufnahme einen Namen. Rechts wählst du die Optionen: <b>Mikrofon</b>, <b>Kamera-Blase</b> (ein kleiner Kreis mit deinem Gesicht), ein <b>Countdown</b> in Sekunden und <b>Transcript</b> für eine automatische Abschrift des Gesprochenen.'),
        ('bild', '02-neu.jpg', 'Neue Aufzeichnung mit Optionen, Einwilligung und Startknopf', [[66.0, 23.2, 31.2, 27.0], [66.0, 53.0, 31.0, 7.6], [18.8, 64.6, 11.8, 4.8]]),
        ('schritt', 3, 'Einwilligung bestätigen', 'Setze den Haken bei der Bestätigung, dass du alle Personen und Inhalte auf dem Bildschirm aufnehmen darfst. Ohne diesen Haken startet die Aufnahme nicht.'),
        ('schritt', 4, 'Aufnahme starten', 'Klicke auf <span class="ui">Aufzeichnung starten</span>. Dein Browser fragt, was aufgenommen werden soll: ganzer Bildschirm, ein Fenster oder ein Tab. Lass den condooOS-Tab während der Aufnahme geöffnet. Wenn du fertig bist, beendest du die Aufnahme. Sie erscheint dann in der Liste.'),
        ('hinweis', 'Schließe vor der Aufnahme E-Mails, Chats und alles mit privaten Daten. Nimm am besten nur ein einzelnes Fenster oder einen Tab auf, nicht den ganzen Bildschirm.'),
        ('tipp', 'Ein Countdown von 3 Sekunden gibt dir Zeit, zum richtigen Fenster zu wechseln, bevor die Aufnahme beginnt.'),
    ],
    faq=[
        ('Brauche ich ein Programm oder eine Erweiterung?', 'Nein, die Aufnahme läuft direkt im Browser. Beim ersten Mal fragt der Browser, ob condooOS Bildschirm und Mikrofon nutzen darf.'),
        ('Gibt es eine KI-Zusammenfassung?', 'Die Option <b>Summary</b> ist vorbereitet, aber im Moment abgeschaltet. Die Abschrift (<b>Transcript</b>) funktioniert.'),
    ],
    weiter=[('besprechungsraeume/', 'Für Live-Calls', 'Videocalls mit Besprechungsräumen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
