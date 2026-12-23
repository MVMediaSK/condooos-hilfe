"""Kategorie „KI-Agenten“ – Runde 1 (nur Text + Bilder).
Neu bauen: python3 werkzeug/ki_agenten.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='ki', kat_name='KI-Agenten')
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='ki-agent-erstellen', kurz='KI-Agent erstellen',
    seitentitel='Einen KI-Agenten in condooOS erstellen und testen',
    titel='Deinen ersten <span>KI-Agenten</span> erstellen',
    beschreibung='So erstellst du in condooOS einen KI-Agenten: Vorlage wählen, Anweisungen schreiben, Werkzeuge freigeben und im Test-Chat ausprobieren.',
    lead='Ein KI-Agent ist ein digitaler Mitarbeiter: Er beantwortet Fragen im Chat oder am Telefon, bucht Termine oder legt Kontakte an. In dieser Anleitung baust du einen Kundenservice-Agenten und testest ihn, bevor ihn ein Kunde zu sehen bekommt.',
    pills=['⏱ ca. 8 Minuten', 'Bereich: KI-Agenten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neuen Agenten anlegen', 'Klicke links im Menü auf <span class="ui">KI-Agenten</span> und rechts oben auf <span class="ui">Neuer KI-Agent</span>.'),
        ('bild', '01-liste.jpg', 'Übersicht der KI-Agenten mit dem Knopf Neuer KI-Agent', [[88.8, 9.0, 9.4, 4.8]]),
        ('schritt', 2, 'Vorlage wählen', 'condooOS bietet fertige Vorlagen für typische Aufgaben – zum Beispiel Vertrieb (Leads qualifizieren, Termine vereinbaren), Kundenservice, Rezeption außerhalb der Öffnungszeiten, Bewertungen einholen oder Kunden-Onboarding. Jede Vorlage ist ein ganz normaler Agent, den du danach frei anpassen kannst. Für einen leeren Agenten klickst du auf <span class="ui">Start from scratch</span>.'),
        ('bild', '02-vorlagen.jpg', 'Vorlagen für KI-Agenten, z. B. Customer Support', [[70.4, 25.4, 23.4, 20.6], [82.2, 17.8, 11.6, 4.8]]),
        ('schritt', 3, 'Identität &amp; Anweisungen', 'Im Reiter <span class="ui">Identität &amp; Prompt</span> gibst du dem Agenten einen <b>Namen</b>, eine <b>Rolle</b> und ein <b>Ziel</b>. Ins große Feld darunter schreibst du in ganz normalen Sätzen, wie er sich verhalten soll: Duzen oder Siezen, Sprache, was er darf und was nicht. Über <span class="ui">Kontaktfeld einfügen</span> kannst du Platzhalter wie den Vornamen des Kontakts einbauen.'),
        ('bild', '03-identitaet.jpg', 'Name, Rolle, Ziel und Anweisungen des Agenten', [[17.8, 33.6, 79.8, 19.0], [17.8, 61.8, 79.8, 36.0], [45.0, 13.4, 9.8, 5.0]]),
        ('hinweis', 'Oben steht der Schalter <b>Agent aktiv / Agent offline</b>. Vorlagen starten <b>aktiv</b>. Schalte ihn auf offline, solange du noch baust und testest – sonst antwortet der Agent womöglich schon echten Kunden.'),
        ('schritt', 4, 'Speichern', 'Klicke rechts oben auf <span class="ui">Änderungen speichern</span>. Erst nach dem ersten Speichern kannst du dem Agenten Wissen geben.'),
        ('schritt', 5, 'Kanäle festlegen', 'Im Reiter <span class="ui">Kanäle</span> wählst du, wo der Agent antwortet – zum Beispiel im Live-Chat-Fenster deiner Website oder an einer Telefonnummer. Unter <b>Availability</b> legst du fest, ob er rund um die Uhr (<b>24 hours</b>) oder nur zu bestimmten Zeiten (<b>Set hours</b>) zuständig ist. So kann z.&nbsp;B. ein Agent tagsüber und ein anderer nach Feierabend antworten.'),
        ('bild', '04-kanaele.jpg', 'Kanäle und Verfügbarkeit des Agenten', [[18.0, 53.2, 79.4, 21.0], [18.0, 77.4, 79.4, 22.6]]),
        ('tipp', 'Steht dort „Keine Kanäle verbunden“, richte zuerst im <b>Posteingang</b> einen Kanal ein (z.&nbsp;B. das Chat-Widget) und komm dann hierher zurück.'),
        ('schritt', 6, 'Wissen geben', 'Im Reiter <span class="ui">Wissensdatenbank</span> gibst du dem Agenten die Informationen, aus denen er antwortet – etwa Öffnungszeiten, Preise oder häufige Fragen. Wie das genau geht, zeigt die Anleitung <a href="../wissensdatenbank/">Wissensdatenbank füllen</a>.'),
        ('schritt', 7, 'Werkzeuge freigeben', 'Im Reiter <span class="ui">Werkzeuge</span> entscheidest du, was der Agent selbst <b>tun</b> darf – sortiert nach Formulare, Kalender, Kontakte, Pipelines, Posteingang und Produkte. Beispiel: „Verfügbarkeit prüfen“ im Kalender, damit er freie Termine nennen kann. Ganz oben steht <b>Allow destructive actions</b> (Löschen, Erstattungen, Abbuchungen, Stornos): Lass das ausgeschaltet, außer du überwachst den Agenten genau.'),
        ('bild', '05-werkzeuge.jpg', 'Werkzeuge des Agenten mit dem Schalter für riskante Aktionen', [[18.0, 41.6, 79.4, 8.4], [18.0, 52.6, 79.4, 21.4]]),
        ('schritt', 8, 'Im Test-Chat ausprobieren', 'Im Reiter <span class="ui">Agent testen</span> findest du die <b>Text-Sandbox</b>. Stell dort eine Frage, wie ein Kunde sie stellen würde. Der Test funktioniert auch, wenn der Agent offline ist – echte Kunden bekommen davon nichts mit. Mit dem Kreispfeil oben rechts startest du ein neues Gespräch. <b>Wichtig:</b> Freigegebene Werkzeuge arbeiten auch im Test-Chat <b>echt</b>. Bucht der Agent dort einen Termin oder legt er einen Kontakt an, steht das danach wirklich in deinem Konto. Teste mit einem erfundenen Namen und lösche die Testeinträge wieder.'),
        ('bild', '06-testen.jpg', 'Test-Chat: Der Agent beantwortet eine Frage aus der Wissensdatenbank', [[18.0, 29.4, 39.0, 28.6]]),
        ('tipp', 'Antwortet der Agent noch nicht so, wie du willst? Ändere die Anweisungen oder das Wissen, speichere und teste erneut. Erst wenn alles passt, schaltest du ihn oben auf <b>aktiv</b>.'),
    ],
    faq=[
        ('Kann der Agent auch telefonieren?', 'Ja. Im Reiter <b>Spracheinstellungen</b> wählst du eine Stimme, unter <b>Sprachdemo</b> kannst du sie anhören und dir einen Einbettungscode für eine Sprach-Kugel auf deiner Website kopieren. Für Anrufe verbindest du den Agenten im Reiter Kanäle mit einer Telefonnummer.'),
        ('Was ist der „KI-Assistent“ oben im Menü?', 'Das ist ein eigener, kontoweiter Assistent (Standardname „Aria“), der <b>dir und deinem Team</b> hilft – nicht deinen Kunden. KI-Agenten dagegen sprechen mit deinen Kontakten.'),
        ('Wie viele Agenten kann ich haben?', 'Du kannst mehrere Agenten anlegen und mit <span class="ui">Neuer Ordner</span> sortieren. Wichtig: Zwei Agenten, die zur gleichen Zeit auf demselben Kanal antworten würden, lässt condooOS beim Speichern nicht zu.'),
    ],
    weiter=[('wissensdatenbank/', 'Nächster Schritt', 'Wissensdatenbank füllen')],
))

ARTIKEL.append(dict(K,
    ordner='wissensdatenbank', kurz='Wissensdatenbank',
    seitentitel='Die Wissensdatenbank für KI-Agenten in condooOS füllen',
    titel='<span>Wissensdatenbank</span> füllen',
    beschreibung='So gibst du deinen KI-Agenten in condooOS Wissen: als Text, von einer Website oder aus einem Dokument – einmal angelegt, für viele Agenten nutzbar.',
    lead='Ein KI-Agent ist nur so gut wie das, was er weiß. In der Wissensdatenbank hinterlegst du Öffnungszeiten, Leistungen, Preise oder häufige Fragen – der Agent antwortet dann genau daraus.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: KI-Agenten', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Wissen beim Agenten hinzufügen', 'Öffne deinen Agenten und wechsle auf den Reiter <span class="ui">Wissensdatenbank</span>. Klicke auf <span class="ui">Wissensdatenbank erstellen</span>. Hast du schon Wissen angelegt, holst du es mit <span class="ui">Bestehende verknüpfen</span> dazu.'),
        ('bild', '01-verknuepfen.jpg', 'Reiter Wissensdatenbank eines Agenten', [[72.0, 31.0, 26.2, 4.0], [44.8, 62.0, 26.4, 4.0]]),
        ('schritt', 2, 'Quelle wählen und Inhalt eintragen', 'Es gibt drei Wege: <b>Manueller Text</b> (du schreibst oder kopierst den Inhalt hinein), <b>Website-URL</b> (condooOS liest eine Seite deiner Website ein) oder <b>Dokument</b> (du lädst eine Datei hoch). Gib einen klaren <b>Titel</b> an, z.&nbsp;B. „Öffnungszeiten &amp; Leistungen“, und klicke auf <span class="ui">Zum Agenten hinzufügen</span>.'),
        ('bild', '02-text.jpg', 'Wissen als manuellen Text hinzufügen', [[31.6, 35.0, 37.0, 4.8], [31.6, 42.4, 37.0, 5.0], [31.6, 53.4, 37.0, 28.0], [57.2, 84.6, 11.4, 4.8]]),
        ('tipp', 'Schreibe kurz und eindeutig – so, wie du es einem neuen Mitarbeiter erklären würdest. Lieber mehrere kleine Einträge zu je einem Thema als ein riesiger Text.'),
        ('schritt', 3, 'Fertig – der Agent nutzt das Wissen', 'Der Eintrag erscheint jetzt beim Agenten mit dem Hinweis „Verwendet von 1 Agent(en)“. Probier es gleich im Reiter <span class="ui">Agent testen</span> aus.'),
        ('bild', '03-hinzugefuegt.jpg', 'Verknüpfter Wissenseintrag beim Agenten', [[18.0, 38.6, 80.0, 10.4]]),
        ('schritt', 4, 'Alles Wissen an einem Ort', 'Oben im Bereich KI-Agenten findest du den Reiter <span class="ui">Knowledge Bases</span>. Dort siehst du alle Wissenseinträge deines Kontos mit Quelle, Anzahl verknüpfter Agenten und Datum. Mit dem Stift bearbeitest du einen Eintrag, mit dem Ketten-Symbol verknüpfst du ihn mit weiteren Agenten. Ordner helfen, z.&nbsp;B. alle Seiten einer Website zusammenzuhalten.'),
        ('bild', '04-bibliothek.jpg', 'Übersicht aller Wissensdatenbanken', [[34.4, 2.0, 9.2, 3.8], [18.0, 34.8, 80.0, 5.4], [90.6, 35.2, 7.6, 4.6]]),
        ('hinweis', 'Änderst du einen Eintrag, gilt das für <b>alle</b> Agenten, die ihn nutzen. Das ist praktisch – Öffnungszeiten änderst du so nur an einer Stelle.'),
    ],
    faq=[
        ('Kann auch der KI-Assistent dieses Wissen nutzen?', 'Ja. Wissenseinträge lassen sich mit jedem KI-Agenten und auch mit dem KI-Assistenten verknüpfen.'),
        ('Woher weiß ich, ob der Agent das Wissen wirklich nutzt?', 'Stell im Test-Chat eine Frage, deren Antwort nur in deinem Eintrag steht. Antwortet der Agent richtig, funktioniert es.'),
    ],
    weiter=[('ki-agent-erstellen/', 'Grundlagen', 'Deinen ersten KI-Agenten erstellen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
