"""Kategorie „KI-Agenten“ – Runde 1b (Werkzeuge, Erreichbarkeit, Stimme & Sprach-Orb, KI-Assistent Aria).
Neu bauen: python3 werkzeug/ki_agenten2.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='ki', kat_name='KI-Agenten')
ARTIKEL = []

# ---------------------------------------------------------------- Werkzeuge
ARTIKEL.append(dict(K,
    ordner='ki-agent-werkzeuge', kurz='Werkzeuge freigeben',
    seitentitel='KI-Agent in condooOS: Werkzeuge freigeben – Termine prüfen, Kontakte anlegen, Formulare senden',
    titel='Was dein Agent <span>tun darf</span>',
    beschreibung='So legst du in condooOS fest, welche Aufgaben ein KI-Agent selbst erledigen darf: Termine prüfen und buchen, Kontakte suchen und anlegen, Formulare senden – und wie du ihn auf bestimmte Kalender oder Formulare beschränkst.',
    lead='Ohne Werkzeuge kann dein Agent nur antworten. Mit Werkzeugen wird er zum echten Mitarbeiter: Er schaut in deinen Kalender, bucht Termine oder legt neue Kontakte an. Du entscheidest genau, was er darf.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: KI-Agenten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Reiter „Werkzeuge“ öffnen', 'Klicke links auf <span class="ui">KI-Agenten</span>, öffne deinen Agenten mit dem <b>Stift</b> und wechsle oben auf den Reiter <span class="ui">Werkzeuge</span>. Die Werkzeuge sind nach Bereichen sortiert: <b>Formulare</b>, <b>Kalender</b>, <b>Kontakte</b>, <b>Pipelines</b>, <b>Posteingang</b> und <b>Produkte</b>.'),
        ('bild', '01-werkzeuge.jpg', 'Reiter Werkzeuge mit Schutzschalter und den Bereichen Formulare und Kalender', [[54.5, 19.4, 9.4, 4.4], [17.9, 37.5, 79.5, 8.3], [17.9, 48.7, 79.5, 21.0]]),
        ('schritt', 2, 'Einzelne Werkzeuge einschalten', 'Jedes Werkzeug hat einen eigenen Schalter. Schalte nur ein, was der Agent wirklich braucht. Typisch für einen Termin-Agenten:<br>• <b>Verfügbarkeit prüfen</b> – freie Zeiten im Kalender ansehen,<br>• <b>Buchung erstellen</b> – einen Termin direkt eintragen,<br>• <b>Kontakte suchen</b> und <b>Kontakt erstellen</b> – den Anfragenden im CRM finden oder neu anlegen.<br>Für reine Auskünfte (z.&nbsp;B. „Welche Kurse gibt es?“) reichen Werkzeuge wie <b>Produkte auflisten</b> oder <b>Formulare auflisten</b>.'),
        ('schritt', 3, 'Auf bestimmte Kalender oder Formulare beschränken', 'Sobald du ein Kalender-Werkzeug einschaltest, erscheint darunter <b>Auf bestimmte Kalender beschränken</b>. Setze ein Häkchen bei den Kalendern, die der Agent nutzen darf – zum Beispiel nur „Erstgespräch“. Lässt du alles leer, darf er alle Kalender verwenden. Bei Formularen, Pipelines und Produkten funktioniert das genauso.'),
        ('bild', '02-beschraenken.jpg', 'Eingeschaltetes Werkzeug Verfügbarkeit prüfen und die Auswahl Auf bestimmte Kalender beschränken', [[93.8, 44.0, 3.6, 3.2], [18.6, 64.9, 30.0, 7.4]]),
        ('tipp', 'Beschränke einen Agenten immer auf die Kalender, die zu seiner Aufgabe passen. So bucht der Kundenservice-Agent nicht aus Versehen in den Kalender deines Vertriebs.'),
        ('schritt', 4, 'Der Schutzschalter ganz oben', 'Oben steht rot hinterlegt <b>Allow destructive actions</b>. Dieser Schalter erlaubt dem Agenten Dinge, die sich nicht rückgängig machen lassen – zum Beispiel Löschen, Erstatten, Abbuchen, Stornieren oder Sammelaktionen. Lass ihn <b>aus</b>, solange du den Agenten nicht genau beobachtest.'),
        ('hinweis', 'Alles, was Daten ändert, ist standardmäßig ausgeschaltet. Der Agent darf nur, was du hier ausdrücklich freigibst.'),
        ('schritt', 5, 'Speichern und testen', 'Klicke oben rechts auf <span class="ui">Änderungen speichern</span>. Probier die neuen Werkzeuge dann im Reiter <span class="ui">Agent testen</span> aus – zum Beispiel mit „Habt ihr morgen Vormittag noch einen Termin frei?“. Wie der Test-Chat funktioniert, steht in <a href="../ki-agent-erstellen/">Deinen ersten KI-Agenten erstellen</a>. <b>Wichtig:</b> Freigegebene Werkzeuge arbeiten auch im Test-Chat <b>echt</b>. Bucht der Agent dort einen Termin oder legt er einen Kontakt an, steht das danach wirklich in deinem Konto. Teste mit einem erfundenen Namen und lösche die Testeinträge wieder.'),
    ],
    faq=[
        ('Kann der Agent E-Mails oder SMS verschicken?', 'Unter Werkzeuge gibt es dafür derzeit keinen Schalter. Für Nachrichten nach einer Buchung nutzt du am besten eine <a href="../automatisierung-erstellen/">Automatisierung</a>.'),
        ('Werden Werkzeuge auch im Sprach-Orb auf der Website genutzt?', 'Nein. Ein öffentlicher Sprachanruf über den Sprach-Orb kann die Werkzeuge des Agenten nie verwenden – er beantwortet nur Fragen.'),
        ('Was passiert, wenn ich kein Werkzeug einschalte?', 'Dann beantwortet der Agent Fragen nur aus seiner Anweisung und der <a href="../wissensdatenbank/">Wissensdatenbank</a>, ohne etwas im Konto nachzusehen oder zu ändern.'),
    ],
    weiter=[('ki-agent-erreichbarkeit/', 'Weiter', 'Kanäle, Erreichbarkeit &amp; online schalten')],
))

# ---------------------------------------------------------------- Erreichbarkeit
ARTIKEL.append(dict(K,
    ordner='ki-agent-erreichbarkeit', kurz='Kanäle & Erreichbarkeit',
    seitentitel='KI-Agent in condooOS: Kanäle, Antwortzeiten und online schalten',
    titel='Kanäle, <span>Erreichbarkeit</span> &amp; online schalten',
    beschreibung='So legst du in condooOS fest, wo und wann ein KI-Agent antwortet: Website-Chat oder Telefonnummer, rund um die Uhr oder nur außerhalb der Öffnungszeiten – und wie du ihn online schaltest.',
    lead='Ein Agent kann rund um die Uhr antworten – oder nur dann, wenn dein Team nicht da ist. Hier stellst du ein, auf welchem Kanal und zu welchen Zeiten er übernimmt.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: KI-Agenten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Kanal auswählen', 'Öffne deinen Agenten und wechsle auf den Reiter <span class="ui">Kanäle</span>. Unter <b>Einsatzkanäle</b> siehst du alle Kanäle deines Kontos als Kacheln – zum Beispiel deinen Website-Chat (<i>live_chat</i>) oder eine Telefonnummer. Klicke die Kacheln an, auf denen der Agent antworten soll. Ausgewählte Kanäle bekommen einen farbigen Rahmen und ein Häkchen.'),
        ('bild', '00-kanal.jpg', 'Reiter Kanäle mit der Kachel Website-Chat und dem Bereich Availability', [[17.9, 43.6, 26.1, 9.2], [17.9, 55.4, 79.5, 23.9]]),
        ('tipp', 'Ein Telefon-Kanal beantwortet eingehende Anrufe auf dieser Nummer. Der Agent ist außerdem der Standard für ausgehende Anrufe von dieser Nummer – auch für den Schritt „Outbound Call“ in einer Automatisierung, wenn dort kein anderer Agent gewählt ist.'),
        ('schritt', 2, 'Rund um die Uhr oder feste Zeiten', 'Darunter unter <b>Availability</b> wählst du:<br>• <b>24 hours</b> – der Agent antwortet jederzeit,<br>• <b>Set hours</b> – der Agent antwortet nur zu den Zeiten, die du einträgst.<br>Bei „Set hours“ wählst du die <b>Zeitzone</b> (normalerweise die deines Kontos) und setzt für jeden Wochentag ein Häkchen mit Uhrzeit von–bis. <b>All day</b> heißt: an diesem Tag ganztägig.'),
        ('bild', '01-zeiten.jpg', 'Availability auf Set hours mit Zeitzone und Uhrzeiten je Wochentag', [[19.2, 63.6, 11.8, 4.8], [19.2, 77.2, 77.4, 4.8], [19.2, 84.0, 25.0, 15.0]]),
        ('schritt', 3, 'Zwei Agenten auf einem Kanal', 'Ein Kanal kann mehrere Agenten haben, solange sich ihre Zeiten <b>nicht überschneiden</b>. Die übliche Lösung: ein Agent mit festen Zeiten (z.&nbsp;B. Mo–Fr 9–17 Uhr für Terminbuchungen) und ein 24-Stunden-Agent, der in der restlichen Zeit antwortet. Der Agent mit festen Zeiten hat in seinen Zeiten Vorrang. Würden zwei Agenten gleichzeitig antworten, lässt condooOS das Speichern nicht zu.'),
        ('schritt', 4, 'Speichern', 'Klicke oben rechts auf <span class="ui">Änderungen speichern</span>. Ohne Speichern gehen Kanal- und Zeitänderungen beim Verlassen der Seite verloren.'),
        ('schritt', 5, 'Agent online schalten', 'Oben neben dem Namen steht der Schalter <b>Agent offline</b>. Erst wenn du ihn einschaltest, antwortet der Agent echten Kunden auf den gewählten Kanälen. Teste ihn vorher gründlich im Reiter <span class="ui">Agent testen</span> – der Test funktioniert auch, solange er offline ist.'),
        ('bild', '02-schalter.jpg', 'Kopfbereich des Agenten mit dem Schalter Agent offline', [[45.0, 9.4, 10.0, 4.6]]),
        ('hinweis', 'Schalte einen Agenten erst online, wenn Anweisung, Wissen und Werkzeuge stimmen. Er antwortet danach sofort und selbstständig deinen Kunden.'),
        ('schritt', 6, 'Alle Agenten im Überblick', 'Unter <span class="ui">KI-Agenten</span> siehst du alle Agenten mit Typ, Anzahl beantworteter Nachrichten und Erstellungsdatum. Mit <span class="ui">Neuer Ordner</span> sortierst du sie in Ordner, mit dem Häkchen links verschiebst du mehrere auf einmal. Oben rechts wechselst du zwischen Liste und Kacheln – genau wie bei den <a href="../automatisierungen-verwalten/">Automatisierungen</a>.'),
        ('bild', '03-liste.jpg', 'Liste der KI-Agenten mit Neuer Ordner und Neuer KI-Agent', [[79.9, 8.9, 8.6, 4.4], [17.9, 33.3, 80.0, 5.0]]),
    ],
    faq=[
        ('Wo richte ich den Website-Chat oder eine Telefonnummer ein?', 'Die Kanäle selbst (Chat-Fenster, Nummern) richtest du in den Einstellungen deines Kontos ein. Im Agenten wählst du nur aus, welcher davon von ihm beantwortet wird.'),
        ('Mein Agent antwortet nicht.', 'Prüfe drei Dinge: Ist der Schalter oben auf online? Ist der richtige Kanal ausgewählt? Liegt die aktuelle Uhrzeit in seinen Zeiten (bei „Set hours“)?'),
        ('Kann ich einen Agenten nur für nachts einsetzen?', 'Ja. Gib ihm unter „Set hours“ die Zeiten außerhalb deiner Öffnungszeiten – oder gib deinem Tages-Agenten feste Zeiten und lass den Nacht-Agenten auf 24 hours.'),
    ],
    weiter=[('ki-agent-stimme/', 'Weiter', 'Stimme &amp; Sprach-Orb für die Website')],
))

# ---------------------------------------------------------------- Stimme
ARTIKEL.append(dict(K,
    ordner='ki-agent-stimme', kurz='Stimme & Sprach-Orb',
    seitentitel='KI-Agent in condooOS: Stimme wählen und Sprach-Orb auf der Website einbinden',
    titel='Stimme &amp; <span>Sprach-Orb</span>',
    beschreibung='So gibst du einem KI-Agenten in condooOS eine Stimme, testest sie mit Mikrofon und Lautsprecher und bindest den Sprach-Orb auf deiner Website ein, damit Besucher direkt mit dem Agenten sprechen können.',
    lead='Dein Agent kann nicht nur schreiben, sondern auch sprechen. Wähle eine Stimme, probier sie selbst aus – und lass Website-Besucher per Klick ein echtes Gespräch mit ihm führen.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: KI-Agenten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Spracheinstellungen öffnen', 'Öffne deinen Agenten und wechsle auf den Reiter <span class="ui">Spracheinstellungen</span>. Die Stimmen sind mehrsprachig: Sie erkennen die Sprache des Gegenübers und antworten automatisch darin – auch auf Deutsch.'),
        ('bild', '01-stimme.jpg', 'Spracheinstellungen mit Sprach-Engine, Stimmenprofil und Sprach-Testumgebung', [[19.8, 60.6, 35.4, 12.7], [19.8, 79.9, 35.4, 4.6], [58.4, 29.0, 38.9, 54.0]]),
        ('schritt', 2, 'Sprach-Engine wählen', 'Unter <b>Sprach-Engine</b> stehen zwei Varianten: <b>US-basiert</b> (sehr schnelle Antworten, über 70 Sprachen) und <b>Singapur-basiert</b> (36 Sprachen). Beide werden pro Gesprächsminute über deinen Tarif abgerechnet.'),
        ('hinweis', 'Bei beiden Varianten wird das Gespräch auf Servern außerhalb der EU verarbeitet. Prüfe vor dem Einsatz mit echten Kunden, ob das zu deiner Datenschutzerklärung passt.'),
        ('schritt', 3, 'Stimme aussuchen', 'Klicke auf <b>Aktives Stimmenprofil</b> und wähle eine Stimme aus der Liste – jede klingt anders (heller, tiefer, ruhiger, lebhafter). Unter <b>Live model</b> bleibt normalerweise „Platform default“ stehen.'),
        ('bild', '02-profile.jpg', 'Geöffnete Liste der Stimmenprofile', [[20.2, 43.8, 34.7, 35.4]]),
        ('schritt', 4, 'Stimme ausprobieren', 'Rechts in der <b>Sprach-Testumgebung</b> wählst du dein <b>Mikrofon</b> und deinen <b>Lautsprecher</b> und klickst auf <span class="ui">Sprachtest starten</span>. Dein Browser fragt einmal, ob er das Mikrofon nutzen darf – erlaube es. Dann sprichst du ganz normal mit deinem Agenten. Gefällt dir die Stimme nicht, wähle eine andere und teste erneut. Danach <span class="ui">Änderungen speichern</span>.'),
        ('tipp', 'Teste mit typischen Fragen deiner Kunden, z.&nbsp;B. „Wie lange habt ihr heute offen?“. So hörst du sofort, ob die Antworten kurz genug fürs Telefon sind. Sind sie zu lang, ergänze in der Anweisung: „Antworte am Telefon in höchstens zwei Sätzen.“'),
        ('schritt', 5, 'Sprach-Orb für die Website', 'Im Reiter <span class="ui">Sprachdemo</span> richtest du eine sprechende Kugel (Orb) für deine Website ein. Besucher klicken darauf und führen direkt im Browser ein Gespräch mit deinem Agenten – ohne Chat und ohne Telefon. Einstellen kannst du:<br>• <b>Platzierung</b> – <i>Schwebende Orb</i> (bleibt beim Scrollen in einer Ecke, unten rechts oder links) oder <i>Inline-Orb</i> (sitzt an einer festen Stelle der Seite),<br>• <b>Erscheinungsbild</b> – Text (z.&nbsp;B. „KI“) oder ein Bild, Schriftart, Schriftstärke und Abstand,<br>• <b>Kugelgröße</b> getrennt für Computer, Tablet und Handy,<br>• <b>Designfarbe</b> passend zu deiner Marke.<br>Rechts siehst du in der <b>Live-Vorschau</b> sofort, wie es aussieht.'),
        ('bild', '03-orb.jpg', 'Reiter Sprachdemo mit Schalter Sprachinteraktion, Platzierung und Live-Vorschau', [[17.9, 40.4, 55.5, 12.4], [17.9, 55.6, 55.5, 26.9], [74.8, 40.4, 22.6, 51.9]]),
        ('schritt', 6, 'Einbinden und einschalten', 'Ganz unten steht der <b>Einbettungscode</b>. Klicke auf <span class="ui">Code kopieren</span> und füge ihn auf deiner Website vor dem schließenden <code>&lt;/body&gt;</code> ein – in fast jedem Website-Baukasten (z.&nbsp;B. WordPress) gibt es dafür ein Feld für eigenen Code. Danach schaltest du oben den Schalter <b>Sprachinteraktion</b> ein. Solange er aus ist, zeigt der Code auf der Website nichts an.'),
        ('bild', '04-code.jpg', 'Einbettungscode des Sprach-Orbs mit Knopf Code kopieren', [[17.9, 78.2, 55.5, 15.9], [64.8, 77.3, 8.6, 3.8]]),
        ('hinweis', 'Ein Gespräch über den Sprach-Orb kann die <a href="../ki-agent-werkzeuge/">Werkzeuge</a> des Agenten nie nutzen – er bucht dort also keine Termine und ändert keine Daten. Er beantwortet nur Fragen.'),
    ],
    faq=[
        ('Warum sehe ich den Orb auf meiner Website nicht?', 'Prüfe, ob der Schalter „Sprachinteraktion“ eingeschaltet und gespeichert ist und ob der Code wirklich vor dem schließenden &lt;/body&gt; steht. Lade die Seite danach neu.'),
        ('Kostet ein Gespräch etwas?', 'Ja, Sprachgespräche werden pro Minute über deinen Tarif abgerechnet – auch Gespräche über den Sprach-Orb und deine eigenen Sprachtests.'),
        ('Kann ich den Orb wieder entfernen?', 'Ja. Schalte „Sprachinteraktion“ aus – dann zeigt der Code sofort nichts mehr an. Später kannst du den Code auch von deiner Website löschen.'),
    ],
    weiter=[('ki-assistent/', 'Weiter', 'Der KI-Assistent Aria')],
))

# ---------------------------------------------------------------- KI-Assistent
ARTIKEL.append(dict(K,
    ordner='ki-assistent', kurz='KI-Assistent Aria',
    seitentitel='Der KI-Assistent in condooOS – Fragen zu deinen Kontakten, Terminen und deiner Pipeline stellen',
    titel='Dein <span>KI-Assistent</span> im Konto',
    beschreibung='So nutzt du den eingebauten KI-Assistenten von condooOS: Fragen zu Kontakten, Terminen und Pipeline stellen, Nachrichten entwerfen lassen und Name, Persönlichkeit und Aussehen des Assistenten anpassen.',
    lead='Neben den KI-Agenten für deine Kunden gibt es einen Assistenten nur für dich und dein Team. Er kennt die Daten in deinem Konto und beantwortet Fragen wie „Welche Termine habe ich diese Woche?“ in Sekunden.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: KI-Agenten › KI-Assistent', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Assistent öffnen', 'Klicke oben rechts in condooOS auf den kleinen <b>runden Knopf mit dem Buchstaben</b> (z.&nbsp;B. „A“). Es öffnet sich das Fenster des Assistenten. Darin stehen Vorschläge wie <b>Meine Pipeline zusammenfassen</b>, <b>Follow-up entwerfen</b> oder <b>Kontakt finden</b> – ein Klick darauf genügt.'),
        ('bild', '03-chat.jpg', 'Geöffneter KI-Assistent mit Vorschlägen und Eingabefeld', [[31.6, 41.1, 52.9, 9.3], [16.6, 79.4, 83.0, 16.9], [89.1, 1.9, 7.9, 3.2]]),
        ('schritt', 2, 'Eine Frage stellen', 'Schreib deine Frage unten ins Feld <b>Frag mich alles…</b> und drücke Enter, zum Beispiel:<br>• „Welche Termine sind in den nächsten 7 Tagen gebucht?“<br>• „Fasse den Verlauf von Paula zusammen.“<br>• „Schreib eine kurze Nachfass-Mail an alle, die gestern ein Erstgespräch hatten.“<br>Über dem Feld gibt es außerdem <b>Was können Sie tun?</b> und <b>Diese Seite zusammenfassen</b> – praktisch, wenn du gerade auf einer langen Seite bist.'),
        ('bild', '04-antwort.jpg', 'Frage nach den Terminen und die Antwort des Assistenten', [[59.4, 8.1, 25.5, 7.2], [31.1, 17.1, 44.4, 12.4]]),
        ('tipp', 'Mit dem <b>Mikrofon</b> im Eingabefeld sprichst du deine Frage ein, mit der <b>Büroklammer</b> hängst du eine Datei an. Oben rechts startet <span class="ui">Mit KI sprechen</span> ein Sprachgespräch, <span class="ui">Zurücksetzen</span> beginnt ein neues Gespräch.'),
        ('hinweis', 'Der Assistent arbeitet mit den echten Daten deines Kontos. Bittest du ihn, etwas zu ändern, prüfe das Ergebnis danach kurz selbst.'),
        ('schritt', 3, 'Name und Persönlichkeit festlegen', 'Klicke links auf <span class="ui">KI-Agenten</span> und oben auf den Reiter <span class="ui">KI-Assistent</span>. Unter <b>Kernidentität</b> änderst du den <b>Namen des Assistenten</b> (so sehen ihn alle Nutzer) und unter <b>Persönlichkeit &amp; Auftrag</b>, wie er antworten soll – z.&nbsp;B. „Du duzt, antwortest kurz und immer auf Deutsch.“'),
        ('bild', '01-einstellungen.jpg', 'Seite KI-Assistent mit Kernidentität, verknüpften Kanälen und Wissensdatenbank', [[18.2, 26.5, 25.2, 28.4], [44.9, 18.0, 52.4, 41.8], [88.7, 9.9, 8.7, 4.4]]),
        ('schritt', 4, 'Aussehen des Orbs', 'Unter <b>Orb-Erscheinungsbild</b> stellst du ein, wie der runde Knopf aussieht: <b>Orb-Beschriftung</b> (der Name in der großen Kugel), <b>Orb-Buchstabe im Kopf</b> (der Buchstabe oben rechts, höchstens 5 Zeichen), den <b>Farbton</b> per Schieberegler sowie Schriftart, Schriftstärke und Abstand. Die Vorschau zeigt jede Änderung sofort. Klicke danach oben rechts auf Speichern.'),
        ('bild', '02-orb.jpg', 'Orb-Erscheinungsbild mit Vorschau, Beschriftung, Buchstabe und Farbton', [[18.2, 13.9, 25.2, 26.5], [18.2, 44.2, 25.2, 33.8]]),
        ('tipp', 'Schriftarten mit einem Warnzeichen sind möglicherweise nicht DSGVO-konform. Wähle lieber eine ohne Warnung.'),
        ('schritt', 5, 'Wissen geben', 'Rechts unter <b>Wissensdatenbank</b> verknüpfst du mit <span class="ui">Bestehende verknüpfen</span> vorhandenes Wissen – oder legst mit <span class="ui">Wissensdatenbank erstellen</span> neues an, z.&nbsp;B. eure internen Abläufe. Wie das geht, steht in <a href="../wissensdatenbank/">Wissensdatenbank füllen</a>.'),
        ('schritt', 6, 'Assistent per WhatsApp, SMS, E-Mail oder Telegram', 'Unter <b>Linked Channels</b> kannst du einen Nachrichtenkanal mit dem Assistenten verbinden und festlegen, welche Nutzer ihn darüber verwenden dürfen. Jeder Nutzer entsperrt den Zugang in zwei Schritten: mit seinem eigenen Code und dem Code aus seiner Authenticator-App. Fragen werden sofort beantwortet, <b>Änderungen</b> führt der Assistent erst nach einem „JA“ als Antwort aus. Der Kanal selbst muss vorher in den Einstellungen deines Kontos verbunden sein.'),
    ],
    faq=[
        ('Was ist der Unterschied zu einem KI-Agenten?', 'Ein <a href="../ki-agent-erstellen/">KI-Agent</a> spricht mit deinen <b>Kunden</b> – im Website-Chat oder am Telefon. Der KI-Assistent hilft <b>dir und deinem Team</b> innerhalb von condooOS.'),
        ('Sieht der Assistent alle Daten?', 'Er arbeitet mit den Daten, auf die der angemeldete Nutzer selbst Zugriff hat.'),
        ('Gelten die Einstellungen für alle im Team?', 'Ja. Name, Persönlichkeit und Aussehen gelten für den Assistenten aller Nutzer in deinem Konto.'),
    ],
    weiter=[('ki-agent-erstellen/', 'Zurück zum Anfang', 'Deinen ersten KI-Agenten erstellen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
