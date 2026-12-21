"""Kategorie „Webseiten“ – Runde 1b (Kurse, Mitgliederbereiche, Webinare, Communitys, Tracking).
Neu bauen: python3 werkzeug/webseiten2.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='webseiten', kat_name='Webseiten & Sitebuilder')
ARTIKEL = []

# ---------------------------------------------------------------- Kurs
ARTIKEL.append(dict(K,
    ordner='kurs-erstellen', kurz='Online-Kurs erstellen',
    seitentitel='Einen Online-Kurs in condooOS erstellen – Module, Lektionen, Quiz, Verkauf',
    titel='Einen <span>Online-Kurs</span> erstellen',
    beschreibung='So baust du in condooOS einen Online-Kurs: Module und Lektionen anlegen, Text und Video einfügen, ein Quiz erstellen, Inhalte schrittweise freigeben und den Kurs über ein Formular verkaufen.',
    lead='Mit dem Kurs-Builder stellst du deinen Online-Kurs aus Modulen und Lektionen zusammen – mit Text, Bildern, Videos und Quiz. Verkauft wird der Kurs über ein Checkout-Formular.',
    pills=['⏱ ca. 8 Minuten', 'Bereich: Webseiten › Kurse', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neuen Kurs anlegen', 'Klicke links auf <span class="ui">Webseiten</span> und oben auf den Reiter <span class="ui">Kurse</span>. Rechts oben klickst du auf <span class="ui">Neuer Kurs</span>.'),
        ('bild', '01-liste.jpg', 'Kursübersicht mit dem Knopf Neuer Kurs', [[90.5, 8.9, 7.6, 4.4]]),
        ('schritt', 2, 'Kurstitel eingeben', 'Gib deinem Kurs einen Namen, z.&nbsp;B. „Atem-Grundkurs online“. Den Titel kannst du später jederzeit ändern. Klicke dann auf <span class="ui">Kurs-Builder starten</span>.'),
        ('bild', '02-neu.jpg', 'Fenster Neuen Kurs erstellen mit Kurstitel', [[67.7, 21.8, 30.8, 5.3], [83.3, 91.9, 14.7, 4.4]]),
        ('schritt', 3, 'Ein Modul hinzufügen', 'Module sind die Kapitel deines Kurses. Klicke im Kurs-Builder links neben <b>Lehrplan</b> auf das <b>Plus</b>. Gib dem Modul einen Titel, z.&nbsp;B. „Woche 1: Bewusst atmen“.<br>• <b>Typ</b>: „Standard“ für eine Gruppe von Lektionen oder „Externer Link“, wenn das Modul auf eine andere Seite führen soll.<br>• <b>Nach Quiz freischalten</b>: Das Modul bleibt gesperrt, bis ein Quiz aus einem früheren Modul bestanden ist.<br>Klicke auf <span class="ui">Neues Modul hinzufügen</span>.'),
        ('bild', '03-modul.jpg', 'Fenster Neues Modul hinzufügen mit Titel, Typ und Freischaltung', [[35.5, 39.6, 28.9, 4.4], [35.5, 48.5, 28.9, 4.4], [35.5, 57.4, 28.9, 4.4]]),
        ('schritt', 4, 'Lektionen anlegen und füllen', 'Klappe das Modul links auf und klicke auf das kleine <b>Plus</b> daneben. Gib der Lektion einen Titel und klicke auf <span class="ui">Neue Lektion hinzufügen</span>. Rechts öffnet sich die Lektion. Unten fügst du Inhalte hinzu: <b>Überschrift</b>, <b>Text</b>, <b>Bild</b>, <b>Video</b> (YouTube, Vimeo, Tella oder aus deinen Medien) und <b>Iframe</b>.'),
        ('bild', '04-lektion.jpg', 'Lektion mit Textblock, Videoblock und Leiste für weitere Inhalte', [[1.4, 28.5, 17.1, 3.5], [36.7, 79.9, 46.0, 10.8], [89.0, 10.0, 9.8, 3.6]]),
        ('hinweis', 'Jede Lektion hat oben rechts einen eigenen <b>Status</b>. Neue Lektionen sind ein <b>Entwurf</b> – erst wenn du sie auf „Veröffentlicht“ stellst, sehen deine Teilnehmer sie. Speichere zwischendurch mit <span class="ui">Kurs speichern</span>.'),
        ('schritt', 5, 'Ein Quiz erstellen', 'Klicke links oben auf <span class="ui">Quiz</span> und dann auf <span class="ui">Neues Quiz</span>. Wähle die Lektion, in der das Quiz erscheinen soll, und gib einen Titel ein. Die <b>Bestehensgrenze</b> (z.&nbsp;B. 70&nbsp;%) legt fest, ab wann es bestanden ist. Schreibe deine Frage, trage die Antworten ein und klicke auf den <b>Kreis</b> neben der richtigen Antwort. Mit <span class="ui">Änderungen speichern</span> ist das Quiz fertig.'),
        ('bild', '05-quiz.jpg', 'Quiz mit Titel, Bestehensgrenze und markierter richtiger Antwort', [[59.0, 38.0, 38.8, 4.4], [59.0, 55.4, 19.0, 4.2], [61.2, 71.8, 33.6, 3.4], [79.0, 91.5, 19.0, 4.9]]),
        ('schritt', 6, 'Die Kursübersicht', 'Zurück in der Kursliste siehst du deinen Kurs mit Teilnehmerzahl und Status. Rechts stehen die Aktionen: <b>Vorschau</b>, <b>Veröffentlichen</b> (Weltkugel), <b>Kurseinstellungen</b> (Zahnrad), <b>Duplizieren</b>, <b>Inhalt bearbeiten</b> (Stift) und Löschen.'),
        ('bild', '06-liste-mit-kurs.jpg', 'Kursliste mit Status Entwurf und den Aktions-Symbolen', [[52.3, 32.0, 3.8, 3.2], [84.4, 32.2, 13.0, 3.4]]),
        ('hinweis', 'Ein Klick auf die <b>Weltkugel</b> veröffentlicht den Kurs sofort – ohne Rückfrage. Willst du ihn wieder verstecken, stelle in den Kurseinstellungen den Status zurück auf „Entwurf“.'),
        ('schritt', 7, 'Kurseinstellungen: Freigabe', 'Über das <b>Zahnrad</b> öffnest du die Kurseinstellungen. Dort änderst du Titel, Beschreibung und Status (Entwurf, Veröffentlicht, Archiviert). Unter <b>Freigabe</b> steuerst du, wann Teilnehmer Inhalte bekommen:<br>• <b>Quizze zum Fortfahren erforderlich</b> – die nächste Lektion öffnet sich erst, wenn das Quiz davor bestanden ist.<br>• <b>Inhalte schrittweise freigeben</b> – es wird immer nur eine Lektion nach der anderen freigegeben.'),
        ('bild', '07-einstellungen.jpg', 'Kurseinstellungen mit Status und Freigabe-Schaltern', [[67.7, 44.6, 30.1, 4.6], [67.7, 61.7, 30.1, 18.8]]),
        ('schritt', 8, 'Den Kurs verkaufen', 'Weiter unten in den Kurseinstellungen wählst du ein <b>Vorschaubild</b> und unter <b>Checkout</b> das Formular, über das der Kurs verkauft wird. Die Bezahlung läuft über ein <a href="../checkout-formular/">Checkout-Formular</a>: Dort legst du Produkt, Preis und Gutscheine fest. Wer bezahlt hat, bekommt den Zugang automatisch. Lässt du das Feld leer, ist der Kurs nicht käuflich.'),
        ('bild', '08-checkout.jpg', 'Kurseinstellungen mit Vorschaubild und Auswahl der Checkout-Formulare', [[67.7, 61.7, 30.1, 20.7]]),
        ('tipp', 'Mehrere Kurse bündelst du in einem <a href="../mitgliederbereich/">Mitgliederbereich</a>. Dort sehen deine Kunden alle ihre Kurse auf einer Seite.'),
    ],
    faq=[
        ('Kann ich Videos direkt hochladen?', 'Ja. Im Videoblock klickst du auf <b>Mediathek</b> und wählst ein Video aus deinen Medien. Alternativ fügst du einen Link von YouTube, Vimeo oder Tella ein.'),
        ('Sehen Teilnehmer Lektionen, die noch Entwurf sind?', 'Nein. Nur Lektionen mit dem Status „Veröffentlicht“ sind für Teilnehmer sichtbar.'),
        ('Wie sehe ich meinen Kurs mit den Augen eines Teilnehmers?', 'Klicke im Kurs-Builder oben rechts auf <span class="ui">Vorschau</span> oder in der Kursliste auf das Pfeil-Symbol.'),
        ('Kann ich einen Kurs als Vorlage nutzen?', 'Ja. Mit <b>Duplizieren</b> in der Kursliste legst du eine Kopie an und baust darauf auf.'),
    ],
    weiter=[('mitgliederbereich/', 'Weiter', 'Einen Mitgliederbereich einrichten')],
))

# ---------------------------------------------------------------- Mitgliederbereich
ARTIKEL.append(dict(K,
    ordner='mitgliederbereich', kurz='Mitgliederbereich',
    seitentitel='Einen Mitgliederbereich in condooOS einrichten – Kurse bündeln, Domain, Design',
    titel='Einen <span>Mitgliederbereich</span> einrichten',
    beschreibung='So bündelst du in condooOS deine Kurse in einem Mitgliederbereich: Name und Adresse festlegen, Kurse zuordnen, Community verknüpfen, eigene Domain, Zugang, Farben und die Passwort-Mail einstellen.',
    lead='Ein Mitgliederbereich ist das Zuhause deiner Kunden: Hier melden sie sich an und finden alle Kurse, die sie gekauft haben – auf Wunsch unter deiner eigenen Domain und in deinen Farben.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Webseiten › Mitgliedschaften', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neuen Mitgliederbereich anlegen', 'Klicke links auf <span class="ui">Webseiten</span> und oben auf <span class="ui">Mitgliedschaften</span>. Rechts oben klickst du auf <span class="ui">Neuer Mitgliederbereich</span>.'),
        ('bild', '01-liste.jpg', 'Übersicht der Mitgliederbereiche mit dem Knopf Neuer Mitgliederbereich', [[85.7, 8.9, 12.4, 4.4]]),
        ('schritt', 2, 'Name, Beschreibung und Adresse', 'Im Reiter <span class="ui">Einstellungen</span> gibst du den <b>Namen</b> ein, z.&nbsp;B. „Atemraum Akademie“, und eine kurze <b>Beschreibung</b>. Der <b>Slug</b> ist der Teil der Webadresse, z.&nbsp;B. „akademie“. Lass den <b>Status</b> vorerst auf „Entwurf“. Darunter lädst du ein <b>Logo</b> und ein eigenes <b>Logo für den Dunkelmodus</b> hoch.'),
        ('bild', '02-neu.jpg', 'Einstellungen mit Name, Slug und Status', [[67.7, 17.1, 30.1, 4.4], [67.7, 26.9, 30.1, 5.3], [67.7, 52.1, 14.6, 4.3], [83.3, 52.1, 14.5, 4.3]]),
        ('schritt', 3, 'Kurse zuordnen', 'Scrolle nach unten zu <b>Kurse auswählen</b>. Unter „Verfügbare Kurse“ klickst du bei jedem Kurs auf <span class="ui">Zur Mitgliedschaft hinzufügen</span>. Er wandert nach oben in „Kurse in dieser Mitgliedschaft“. Mit dem Griff links änderst du die Reihenfolge.'),
        ('bild', '03-kurse.jpg', 'Zugeordneter Kurs, Community-Auswahl und Schalter für die Mobile App', [[67.7, 33.5, 30.1, 8.2], [67.7, 56.9, 30.1, 4.4], [67.7, 71.5, 30.1, 4.9]]),
        ('schritt', 4, 'Community und App', 'Unter <b>Community-Integration</b> verknüpfst du den Bereich mit einer <a href="../community-erstellen/">Community</a> – dann können Mitglieder dort mitdiskutieren. Mit dem Schalter <b>PWA (Mobile App)</b> dürfen Teilnehmer den Bereich wie eine App auf ihrem Handy installieren.'),
        ('schritt', 5, 'Eigene Domain und Zugang', 'Unter <b>Benutzerdefinierte Domäne</b> trägst du eine eigene Adresse ein, z.&nbsp;B. „kurse.deinefirma.de“, und klickst auf <span class="ui">Link</span>. Darunter steht der <b>CNAME-Eintrag</b>, den du bei deinem Domain-Anbieter einträgst (siehe <a href="../domain-verbinden/">Eigene Domain verbinden</a>). Unter <b>Access &amp; checkout</b> legst du fest, wer beitreten darf: offen für alle, nur nach Freigabe, nur mit Einladung oder nur nach Kauf. Für den Kauf wählst du darunter ein Checkout-Formular.'),
        ('bild', '04-domain-zugang.jpg', 'Eigene Domain mit CNAME-Eintrag und Auswahl, wer beitreten darf', [[67.7, 35.7, 30.1, 4.4], [67.7, 41.9, 30.1, 19.9], [67.7, 78.8, 30.1, 4.4]]),
        ('hinweis', 'Die Änderung am Domain-Anbieter kann bis zu 24 Stunden dauern. Die eigene Domain zeigt den Bereich erst, wenn er veröffentlicht ist.'),
        ('schritt', 6, 'Farben und Darstellung', 'Im Reiter <span class="ui">Styling</span> wählst du oben ein fertiges <b>Farbschema</b> (Blau, Grün, Violett, Rosa, Bernstein, Schiefer) und passt danach <b>Designfarbe</b>, <b>Rahmenfarbe</b> und <b>Rahmenbreite</b> an – getrennt für den hellen und den dunklen Modus. Weiter unten stellst du die Anzahl der <b>Spalten</b>, die <b>Schriften</b> und die Breite ein und legst fest, ob Mitglieder alle Kurse sehen oder nur die, auf die sie Zugriff haben.'),
        ('bild', '05-styling.jpg', 'Reiter Styling mit Farbschemas und Farben für den hellen Modus', [[67.7, 30.1, 29.8, 7.5], [67.7, 51.8, 30.1, 4.4]]),
        ('schritt', 7, 'Die Mail „Passwort vergessen“', 'Im Reiter <span class="ui">Passwort</span> stellst du die E-Mail ein, die ein Mitglied bekommt, wenn es auf der Anmeldeseite „Passwort vergessen?“ klickt. Wähle den E-Mail-Kanal und schreibe Betreff und Text. Die Platzhalter <b>{{name}}</b>, <b>{{email}}</b> und <b>{{reset_link}}</b> werden automatisch ersetzt.'),
        ('bild', '06-passwort.jpg', 'Reiter Passwort mit E-Mail-Kanal, Betreff und Text', [[67.7, 37.5, 30.1, 4.4], [67.7, 59.9, 30.1, 24.3]]),
        ('tipp', 'Der vorgegebene Mailtext ist auf Englisch. Ersetze ihn durch einen deutschen Text, z.&nbsp;B.: „Hallo {{name}}, über diesen Link legst du ein neues Passwort fest: {{reset_link}}“.'),
        ('schritt', 8, 'Speichern und veröffentlichen', 'Klicke auf <span class="ui">Mitgliedschaft erstellen</span>. Der Bereich steht jetzt in der Liste – mit Anzahl der Kurse und Mitglieder. Über das Pfeil-Symbol öffnest du die <b>Vorschau</b>, über den Stift bearbeitest du ihn. Wenn alles passt, stellst du den Status auf „Veröffentlicht“.'),
        ('bild', '07-erstellt.jpg', 'Liste mit dem neuen Mitgliederbereich im Status Entwurf', [[18.0, 31.4, 80.0, 5.0]]),
    ],
    faq=[
        ('Was ist der Unterschied zwischen Kurs und Mitgliederbereich?', 'Ein Kurs ist ein einzelnes Lernprogramm. Der Mitgliederbereich ist die Seite, auf der deine Kunden sich anmelden und alle ihre Kurse finden.'),
        ('Kann ein Kurs in mehreren Mitgliederbereichen sein?', 'Ja. Du kannst denselben Kurs in mehreren Bereichen zuordnen, z.&nbsp;B. in einem Einsteiger- und einem Komplettpaket.'),
        ('Brauche ich eine eigene Domain?', 'Nein. Ohne eigene Domain ist der Bereich über die Adresse von condooOS erreichbar. Eine eigene Domain wirkt aber professioneller.'),
    ],
    weiter=[('webinar-erstellen/', 'Weiter', 'Ein Webinar erstellen')],
))

# ---------------------------------------------------------------- Webinar
ARTIKEL.append(dict(K,
    ordner='webinar-erstellen', kurz='Webinar erstellen',
    seitentitel='Ein Webinar in condooOS erstellen – live oder automatisiert, mit Anmeldeseite',
    titel='Ein <span>Webinar</span> erstellen',
    beschreibung='So erstellst du in condooOS ein Live- oder automatisiertes Webinar: Termin festlegen, Anmeldeseite gestalten, Angebote einblenden, Chat einstellen und direkt aus dem Browser senden.',
    lead='Mit condooOS hältst du Webinare ohne Zusatzprogramm: Du legst den Termin fest, bekommst automatisch eine Anmeldeseite und sendest direkt aus dem Browser – mit Chat und Angeboten.',
    pills=['⏱ ca. 7 Minuten', 'Bereich: Webseiten › Webinare', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neues Webinar anlegen', 'Klicke links auf <span class="ui">Webseiten</span> und oben auf <span class="ui">Webinare</span>. Rechts oben klickst du auf <span class="ui">Webinar erstellen</span>.'),
        ('bild', '01-liste.jpg', 'Webinar-Übersicht mit dem Knopf Webinar erstellen', [[88.1, 8.9, 9.9, 4.4]]),
        ('schritt', 2, 'Live oder automatisiert?', 'Gib einen <b>Namen</b> und eine <b>Beschreibung</b> ein. Unter <b>Typ</b> wählst du:<br>• <b>Live</b> – du streamst in Echtzeit, Teilnehmer chatten mit.<br>• <b>Automatisiert</b> – ein vorab aufgezeichnetes Video läuft zum geplanten Zeitpunkt ab.'),
        ('bild', '02-typ.jpg', 'Auswahl des Webinar-Typs Live oder Automatisiert', [[67.7, 44.4, 30.8, 11.4]]),
        ('schritt', 3, 'Termin festlegen', 'Trage <b>Startzeit</b> und <b>Endzeit</b> ein. Bei der <b>Zeitzone</b> nutzt „Kontostandard“ die Zeitzone deines Kontos. Klicke auf <span class="ui">Webinar erstellen</span>. Lässt du die Zeiten leer, steht das Webinar als „Nicht geplant“ in der Liste.'),
        ('bild', '03-neu.jpg', 'Neues Webinar mit Name, Start- und Endzeit', [[67.7, 17.6, 30.8, 4.4], [67.7, 47.6, 30.8, 13.1], [83.5, 91.5, 14.5, 4.9]]),
        ('schritt', 4, 'Das Webinar öffnen', 'In der Liste siehst du Name und Startzeit. Rechts öffnest du mit dem <b>Stift</b> die Einstellungen, mit dem <b>Personen-Symbol</b> die Liste der angemeldeten Teilnehmer.'),
        ('bild', '04-erstellt.jpg', 'Webinar in der Liste mit Bearbeiten und Teilnehmer anzeigen', [[91.0, 34.0, 6.3, 3.4]]),
        ('schritt', 5, 'Die sechs Reiter', 'Oben siehst du Status (Entwurf), Termin und Anzahl der Anmeldungen. Darunter liegen die Reiter <b>Details</b>, <b>Stream</b>, <b>Landingpage</b>, <b>Angebote</b>, <b>Analysen</b> und <b>Chat</b>. Rechts steht der Zeitplan und der Link zur öffentlichen Seite. Änderungen sicherst du mit <span class="ui">Änderungen speichern</span>.'),
        ('bild', '05-details.jpg', 'Webinar-Einstellungen mit Reitern, Zeitplan und Knöpfen oben', [[18.0, 21.8, 80.0, 5.1], [69.8, 8.9, 28.2, 4.4]]),
        ('schritt', 6, 'Stream vorbereiten', 'Im Reiter <span class="ui">Stream</span> hast du zwei Wege: Am einfachsten sendest du <b>aus dem Browser</b> über den <span class="ui">Host-Raum</span> – mit Kamera, Mikrofon und Bildschirmfreigabe, ganz ohne Zusatzprogramm. Profis erstellen alternativ einen Live-Stream mit Server-Adresse und Schlüssel für OBS. Darunter schaltest du <b>Countdown</b>, <b>DVR</b> (Zurückspulen) und <b>Replay aufzeichnen</b> ein oder aus.'),
        ('bild', '06-stream.jpg', 'Reiter Stream mit Senden aus dem Browser und Optionen', [[18.0, 31.4, 52.3, 8.0], [19.5, 69.3, 49.4, 22.0]]),
        ('schritt', 7, 'Anmeldeseite gestalten', 'Im Reiter <span class="ui">Landingpage</span> bekommst du automatisch eine Anmeldeseite in deinen Farben. Trage Titelbild, Name, Rolle, Foto und Kurzvorstellung des Hosts ein, ergänze eine <b>Agenda</b> und <b>Fragen &amp; Antworten</b>. Unter „Call to Action“ setzt du einen Knopf, ein <b>Platzlimit</b> mit Warteliste und den Text für Google. Mit dem <b>Einbettungscode</b> zeigst du die Anmeldung auf deiner eigenen Website.'),
        ('bild', '07-landingpage.jpg', 'Reiter Landingpage mit öffentlicher Seite und Einbettungscode', [[18.0, 31.4, 52.3, 21.7], [18.0, 56.0, 52.3, 15.4]]),
        ('schritt', 8, 'Angebote einblenden', 'Im Reiter <span class="ui">Angebote</span> verknüpfst du mit <span class="ui">Neues Angebot</span> ein Produkt aus deinem Konto. Während des Webinars blendest du es im Host-Raum per Klick ein – oder du planst es für einen festen Zeitpunkt.'),
        ('bild', '08-angebote.jpg', 'Reiter Angebote mit dem Knopf Neues Angebot', [[19.0, 40.3, 8.3, 3.5]]),
        ('schritt', 9, 'Analysen und Chat', 'Der Reiter <span class="ui">Analysen</span> zeigt nach dem Webinar Anmeldungen, Teilnahmen, Nicht-Erschienene, Wiedergabezeit, wie weit Zuschauer geschaut haben und wie deine Angebote liefen – auch als CSV-Export. Im Reiter <span class="ui">Chat</span> schaltest du den Chat ein, aktivierst bei Bedarf die <b>Moderation</b> (Nachrichten erst prüfen) und legst fest, ob jeder mit dem Link beitreten darf.'),
        ('bild', '09-analysen.jpg', 'Reiter Analysen mit Kennzahlen und CSV-Export', [[18.0, 48.3, 52.3, 21.1], [27.0, 40.3, 8.6, 3.5]]),
        ('bild', '10-chat.jpg', 'Reiter Chat mit Chat aktivieren, Moderation und Öffentlicher Beitritt', [[19.5, 40.4, 49.4, 27.5]]),
        ('schritt', 10, 'Live gehen', 'Veröffentliche das Webinar oben mit <span class="ui">Veröffentlichen</span>, damit sich Teilnehmer anmelden können. Zum Termin öffnest du den <span class="ui">Host-Raum</span>: Schalte Kamera und Mikrofon ein, teile bei Bedarf deinen Bildschirm und klicke auf <span class="ui">Live gehen</span>. Rechts siehst du Übertragung, Angebote und den Live-Chat.'),
        ('bild', '11-host-raum.jpg', 'Host-Raum mit Kamera, Mikrofon, Bildschirm teilen und Live gehen', [[18.8, 76.2, 28.3, 5.0], [65.5, 76.2, 7.1, 5.0], [75.9, 29.3, 20.4, 4.4]]),
        ('hinweis', 'Lass den Tab mit dem Host-Raum geöffnet, solange du live bist. Wechselst du den Tab, kann die Übertragung stocken.'),
    ],
    faq=[
        ('Brauche ich OBS oder ein anderes Programm?', 'Nein. Über den Host-Raum sendest du direkt aus dem Browser. OBS ist nur nötig, wenn du aufwendige Szenen mit mehreren Kameras willst.'),
        ('Wo sehe ich, wer sich angemeldet hat?', 'In der Webinar-Liste über das Personen-Symbol oder im Reiter Chat unter <b>Registrierungen verwalten</b>.'),
        ('Kann ich die Aufzeichnung später zeigen?', 'Ja. Schalte im Reiter Stream <b>Replay aufzeichnen</b> ein. Für Wiederholungen ohne Live-Auftritt nimmst du ein automatisiertes Webinar.'),
    ],
    weiter=[('community-erstellen/', 'Weiter', 'Eine Community aufbauen')],
))

# ---------------------------------------------------------------- Community
ARTIKEL.append(dict(K,
    ordner='community-erstellen', kurz='Community aufbauen',
    seitentitel='Eine Community in condooOS aufbauen – Räume, Rollen, Punkte, Design',
    titel='Eine <span>Community</span> aufbauen',
    beschreibung='So baust du in condooOS eine eigene Community für deine Kunden: Räume anlegen, Rechte vergeben, Punkte und Abzeichen, Premium-Stufen, Design, Moderation und Auswertung.',
    lead='Mit einer Community gibst du deinen Kunden einen Ort zum Austauschen – mit Diskussionsräumen, Veranstaltungen, Punkten und Abzeichen. Alles in deinem eigenen Design, ohne fremde Plattform.',
    pills=['⏱ ca. 7 Minuten', 'Bereich: Webseiten › Communitys', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Community anlegen', 'Klicke links auf <span class="ui">Webseiten</span> und oben auf <span class="ui">Communitys</span>. Rechts oben klickst du auf <span class="ui">Neue Community</span>. Gib einen <b>Namen</b> und eine kurze <b>Beschreibung</b> ein und klicke auf <span class="ui">Erste Community erstellen</span>.'),
        ('bild', '01-neu.jpg', 'Fenster Neue Community erstellen mit Name und Beschreibung', [[67.7, 19.6, 30.8, 4.9], [83.5, 91.9, 14.5, 4.4]]),
        ('hinweis', 'Eine neue Community ist sofort <b>aktiv</b>. Solange du ihren Link nicht teilst und sie nicht ins öffentliche Verzeichnis stellst, findet sie aber niemand.'),
        ('schritt', 2, 'Community verwalten', 'In der Liste siehst du Räume, Mitglieder und Status. Über das <b>Zahnrad</b> öffnest du die Verwaltung, über das Pfeil-Symbol die Vorschau.'),
        ('bild', '02-liste.jpg', 'Community-Liste mit dem Zahnrad zum Verwalten', [[18.0, 31.4, 80.0, 5.0], [93.0, 32.0, 2.4, 3.6]]),
        ('schritt', 3, 'Allgemein', 'Im Reiter <span class="ui">Allgemein</span> änderst du Name und Beschreibung. Mit <b>Öffentliches Verzeichnis</b> wird die Community im Verzeichnis deines Kontos gelistet. Unter „Community layout“ wählst du eine zentrierte oder volle Breite. Beim <b>Community-Kalender</b> verbindest du einen deiner <a href="../buchungskalender-erstellen/">Kalender</a> – dessen Termine erscheinen dann als Veranstaltungen.'),
        ('bild', '03-allgemein.jpg', 'Reiter Allgemein mit Verzeichnis-Schalter und Community-Kalender', [[19.7, 17.5, 75.9, 4.4], [19.7, 54.3, 75.9, 7.1], [19.7, 80.8, 75.9, 17.0]]),
        ('schritt', 4, 'Räume anlegen', 'Im Reiter <span class="ui">Räume</span> sind „Announcements“ und „Main Thread“ schon da. Mit <span class="ui">Raum hinzufügen</span> legst du weitere an, z.&nbsp;B. „Übungs-Tagebuch“. Für jeden Raum stellst du ein:<br>• <b>Kanal-Datenschutz</b>: öffentlich (Gäste lesen mit), privat (nur Mitglieder) oder Premium (nur zahlende Stufe),<br>• <b>Wer kann posten</b>: alle Mitglieder oder nur Moderatoren,<br>• <b>Erforderliche Stufe</b> und ob es ein <b>Ankündigungskanal</b> ist.'),
        ('bild', '04-raum.jpg', 'Fenster Diskussionsraum hinzufügen mit Datenschutz, Posting-Recht und Stufe', [[67.7, 29.6, 30.8, 4.9], [67.7, 39.7, 30.8, 4.9], [67.7, 49.9, 30.8, 4.9]]),
        ('schritt', 5, 'Widgets und Rollen', 'Unter <span class="ui">Widgets</span> blendest du rechts in der Community einen <b>Einladungslink</b> und einen <b>Veranstaltungskalender</b> ein oder aus. Unter <span class="ui">Rollen</span> legst du per Schalter fest, was jede Rolle darf: Beiträge erstellen, kommentieren, anheften, fremde Beiträge bearbeiten oder löschen, Räume, Veranstaltungen, Mitglieder und Rollen verwalten. Mit „Rolle hinzufügen“ legst du eigene Rollen an, z.&nbsp;B. „VIP“.'),
        ('bild', '05-rollen.jpg', 'Reiter Rollen mit den Rechten je Rolle', [[20.0, 29.0, 76.0, 4.4], [20.0, 35.4, 76.0, 44.4]]),
        ('hinweis', 'Eigene Rollen gelten für <b>alle</b> Communitys in deinem Konto, nicht nur für diese eine.'),
        ('schritt', 6, 'Punkte und Abzeichen', 'Im Reiter <span class="ui">Gamification</span> sammeln Mitglieder automatisch Punkte: 5 für einen Beitrag, 2 für einen Kommentar, 1 für jede Reaktion. Links stellst du die <b>Level</b> ein – Name und ab wie vielen Punkten sie gelten. Rechts bearbeitest du die <b>Abzeichen</b> (Badges), z.&nbsp;B. für 10 Beiträge oder 25 Kommentare. Benenne Level und Abzeichen am besten auf Deutsch um.'),
        ('bild', '06-gamification.jpg', 'Reiter Gamification mit Leveln und Abzeichen', [[20.7, 40.3, 35.5, 19.4], [59.2, 32.4, 35.4, 27.4]]),
        ('schritt', 7, 'Premium-Stufen', 'Im Reiter <span class="ui">Stufen</span> legst du Zugangsstufen an, z.&nbsp;B. „Premium“, mit Ebene, Farbe und einer Liste der Vorteile. Räume, die eine höhere Stufe verlangen, sind nur für diese Mitglieder offen. Verkauft wird eine Stufe über ein Produkt: Unter <b>Zahlungen › Produkte › Zugriff</b> ordnest du dem Produkt die Stufe zu – wer kauft, bekommt sie automatisch.'),
        ('bild', '07-stufen.jpg', 'Reiter Stufen mit Formular für eine neue Stufe', [[20.0, 25.6, 37.4, 45.3]]),
        ('schritt', 8, 'Design', 'Im Reiter <span class="ui">Design</span> siehst du oben eine <b>Live-Vorschau</b> – umschaltbar zwischen Computer, Tablet und Handy sowie hell und dunkel. Darunter wählst du eine <b>Voreinstellung</b> (Modern, Minimal, Midnight, Editorial, Warm, Corporate, Playful …) und passt in 19 Schritten Farben, Layout, Ecken, Schatten, Schriften, Logo, Titelbild und Hintergrund an.'),
        ('bild', '08-design.jpg', 'Reiter Design mit Live-Vorschau und Voreinstellung', [[21.0, 33.7, 73.4, 46.1], [77.3, 27.9, 17.1, 3.6], [20.7, 90.0, 36.4, 4.4]]),
        ('schritt', 9, 'Moderation und Analysen', 'Unter <span class="ui">Moderation</span> landen Beiträge, die Mitglieder gemeldet haben. Du kannst sie ausblenden oder löschen. <span class="ui">Analysen</span> zeigt Mitglieder, Beiträge, Kommentare, Reaktionen, aktive Mitglieder, die Aktivität der letzten 30 Tage und die beliebtesten Beiträge.'),
        ('tipp', 'Verknüpfe die Community mit einem <a href="../mitgliederbereich/">Mitgliederbereich</a> – dann finden deine Kursteilnehmer Kurse und Austausch an einem Ort.'),
    ],
    faq=[
        ('Wie lade ich Mitglieder ein?', 'Teile den Einladungslink aus dem Widget rechts in der Community oder verknüpfe die Community mit einem Mitgliederbereich.'),
        ('Können Gäste ohne Anmeldung mitlesen?', 'Ja, in Räumen mit dem Datenschutz „Öffentlich“. Private und Premium-Räume sehen nur Mitglieder.'),
        ('Kann ich eine kostenpflichtige Community anbieten?', 'Ja. Lege eine Stufe an, ordne sie einem Produkt zu und stelle die Räume auf „Premium“. Verkauft wird über ein <a href="../checkout-formular/">Checkout-Formular</a>.'),
    ],
    weiter=[('besucher-tracking/', 'Weiter', 'Besucher und Klicks auswerten')],
))

# ---------------------------------------------------------------- Tracking
ARTIKEL.append(dict(K,
    ordner='besucher-tracking', kurz='Besucher-Tracking',
    seitentitel='Website-Tracking in condooOS – Besucher, Klicks, Scrolltiefe und Heatmap',
    titel='Besucher und Klicks <span>auswerten</span>',
    beschreibung='So siehst du in condooOS, wie Besucher deine Websites und Funnels nutzen: Seitenaufrufe, eindeutige Besucher, Klicks, Scrolltiefe und eine Heatmap für jede einzelne Seite.',
    lead='Das Website-Tracking zeigt dir für jede Seite deiner Websites und Funnels, wie viele Menschen sie besuchen, wohin sie klicken und wie weit sie scrollen – ganz ohne zusätzliches Analyse-Werkzeug.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Webseiten › Tracking', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Tracking öffnen', 'Klicke links auf <span class="ui">Webseiten</span> und oben auf <span class="ui">Tracking</span>. Beim ersten Öffnen ist noch keine Website ausgewählt. Oben stellst du den <b>Zeitraum</b> ein – vorgegeben sind die letzten 30 Tage.'),
        ('bild', '01-start.jpg', 'Website-Tracking mit Zeitraum und Website-Auswahl', [[50.5, 12.9, 20.7, 4.4], [72.1, 12.9, 12.4, 4.4]]),
        ('schritt', 2, 'Website oder Funnel wählen', 'Klicke auf <span class="ui">Website auswählen</span>. Die Liste zeigt alle deine Websites und Funnels – erkennbar am Schildchen rechts. condooOS lädt sofort die erste Seite.'),
        ('bild', '02-auswahl.jpg', 'Liste aller Websites und Funnels zur Auswahl', [[63.4, 18.5, 29.8, 29.6]]),
        ('schritt', 3, 'Seite wählen', 'Rechts daneben wählst du die einzelne <b>Seite</b>, z.&nbsp;B. Startseite, Leistungen oder Kontakt. Die Zahlen gelten immer nur für diese eine Seite.'),
        ('bild', '03-seite.jpg', 'Auswahl der einzelnen Seite einer Website', [[81.4, 18.5, 15.0, 29.2]]),
        ('schritt', 4, 'Die vier Kennzahlen', 'Oben siehst du vier Karten:<br>• <b>Seitenaufrufe</b> – wie oft die Seite geöffnet wurde,<br>• <b>Eindeutige Besucher</b> – wie viele verschiedene Menschen,<br>• <b>Klicks insgesamt</b> – alle Klicks auf der Seite,<br>• <b>Durchschn. Scrollen</b> – wie weit Besucher im Schnitt nach unten scrollen (50&nbsp;% heißt: bis zur Hälfte).'),
        ('bild', '04-kennzahlen.jpg', 'Vier Kennzahlen und der Knopf Daten aktualisieren', [[20.2, 22.2, 75.0, 10.8], [84.7, 37.5, 8.4, 3.5]]),
        ('schritt', 5, 'Die Heatmap', 'Darunter zeigt die <b>Live-Heatmap-Vorschau</b> deine Seite mit farbigen Flecken: Je wärmer die Farbe, desto öfter wurde dort geklickt. Nach einer Änderung von Seite oder Zeitraum klickst du auf <span class="ui">Daten aktualisieren</span>.'),
        ('tipp', 'Wird ein wichtiger Knopf kaum geklickt oder scrollen die meisten nur bis zur Hälfte? Dann schiebe das Wichtigste weiter nach oben – und vergleiche nach ein, zwei Wochen die Zahlen.'),
        ('hinweis', 'Wechselst du die Website, springt die Seitenauswahl wieder auf die erste Seite der neuen Website.'),
    ],
    faq=[
        ('Kann ich alle Seiten auf einmal auswerten?', 'Nein. Statistik und Heatmap gelten immer für die gewählte Seite. Wechsle über die Seitenauswahl zwischen den Seiten.'),
        ('Warum sehe ich überall 0?', 'Die Seite hatte im gewählten Zeitraum noch keine Besucher – oder sie ist noch nicht veröffentlicht. Vergrößere den Zeitraum oder veröffentliche die Seite.'),
        ('Wer kann die Zahlen sehen?', 'Alle Nutzer, deren Rolle Zugriff auf den Bereich Webseiten hat.'),
    ],
    weiter=[('webseite-erstellen/', 'Zurück zum Anfang', 'Deine erste Website bauen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
