"""Kategorie „Automatisierungen“ – Runde 1b (KI-Assistent, Logik, Testen, Verwalten, Flow Maps).
Neu bauen: python3 werkzeug/automatisierungen2.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='automation', kat_name='Automatisierungen')
ARTIKEL = []

# ---------------------------------------------------------------- KI-Assistent
ARTIKEL.append(dict(K,
    ordner='automatisierung-ki', kurz='Mit KI erstellen',
    seitentitel='Automatisierung mit KI erstellen – condooOS baut den Ablauf aus deiner Beschreibung',
    titel='Automatisierung <span>mit KI</span> erstellen',
    beschreibung='So lässt du in condooOS eine Automatisierung vom KI-Assistenten bauen: Ablauf in eigenen Worten beschreiben, Vorschläge prüfen, übernehmen und die Schritte kontrollieren.',
    lead='Du musst nicht jeden Schritt selbst zusammenklicken. Beschreib dem KI-Assistenten in normalen Worten, was passieren soll – er baut Auslöser, Wartezeiten, Bedingungen und Aktionen für dich auf.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Automatisierungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Neue Automatisierung öffnen', 'Klicke links auf <span class="ui">Automatisierungen</span> und rechts oben auf <span class="ui">Neue Automatisierung</span>. In der Mitte erscheint „Starten Sie Ihre Automatisierung“. Klicke dort auf <span class="ui">Mit KI erstellen</span>.'),
        ('bild', '01-start.jpg', 'Leere Automatisierung mit den Knöpfen Trigger auswählen und Mit KI erstellen', [[50.2, 61.1, 13.7, 4.4]]),
        ('schritt', 2, 'Ablauf beschreiben', 'Rechts öffnet sich der <b>KI-Automatisierungs-Builder</b>. Du kannst eines der Beispiele anklicken oder unten selbst beschreiben, was passieren soll. Je genauer, desto besser – nenne Auslöser, Wartezeit, Bedingung und Aktion, z.&nbsp;B.:<br><i>„Wenn ein Termin im Kalender Erstgespräch gebucht wird: Tag ‚Erstgespräch gebucht‘ hinzufügen. Dann 2 Tage warten und prüfen, ob der Kontakt den Tag ‚Kunde‘ hat. Wenn nein, eine Aufgabe für das Team anlegen.“</i><br>Setze vorher den Haken bei <b>Änderungen vor dem Übernehmen prüfen</b>. Dann klicke auf den Pfeil zum Absenden.'),
        ('bild', '02-beschreiben.jpg', 'KI-Assistent mit Beispielen, Haken Änderungen prüfen und Beschreibung im Eingabefeld', [[75.3, 37.2, 22.5, 28.3], [75.2, 72.6, 16.0, 2.2], [74.6, 78.9, 24.6, 17.0]]),
        ('tipp', 'Statt zu tippen, kannst du auch das <b>Mikrofon</b> nutzen und deinen Ablauf einfach einsprechen.'),
        ('schritt', 3, 'Vorschläge prüfen und übernehmen', 'Nach wenigen Sekunden zeigt der Assistent eine Liste der <b>vorgeschlagenen Änderungen</b>. Ist alles so, wie du es willst, klicke auf <span class="ui">Übernehmen</span>. Mit <span class="ui">Verwerfen</span> beginnst du neu und kannst deine Beschreibung anpassen.'),
        ('bild', '03-vorschlaege.jpg', 'Liste der vorgeschlagenen Änderungen mit Übernehmen und Verwerfen', [[74.6, 56.9, 24.6, 18.5], [93.6, 58.2, 4.9, 2.6]]),
        ('schritt', 4, 'Das Ergebnis ansehen', 'Auf der Fläche steht jetzt der fertige Ablauf: Auslöser oben, darunter jede Aktion, die Wartezeit und die Bedingung mit ihren beiden Wegen <b>Wahr</b> und <b>Falsch</b>. Jeder Schritt hat einen verständlichen Namen und eine kurze Beschreibung. Rechts bestätigt der Assistent, wie viele Schritte und Verbindungen er angelegt hat.'),
        ('bild', '04-ergebnis.jpg', 'Von der KI gebauter Ablauf mit Auslöser, Tag, Warten, Bedingung und zwei Enden', [[36.3, 10.4, 27.4, 85.4], [74.8, 32.2, 21.7, 18.1]]),
        ('schritt', 5, 'Jeden Schritt kontrollieren', 'Klicke jeden Schritt einmal an und prüfe rechts die Einstellungen. Die KI kann nur Dinge auswählen, die es in deinem Konto schon gibt. Fehlt z.&nbsp;B. ein Tag, bleibt das Feld leer („Kein Tag ausgewählt“). Wähle ihn dann aus – oder tippe einen neuen Namen ein und lege ihn direkt an. Klicke danach auf <span class="ui">Speichern</span>.'),
        ('bild', '05-tag-fehlt.jpg', 'Schritt Tag hinzufügen, bei dem noch kein Tag ausgewählt ist', [[45.0, 33.6, 10.0, 2.8], [77.9, 39.9, 18.5, 4.3]]),
        ('hinweis', 'Der grüne Haken oben bedeutet nur, dass alle Schritte verbunden sind. Ob ein leeres Feld (z.&nbsp;B. ein fehlender Tag in einer Bedingung) noch ausgefüllt werden muss, prüft er nicht immer – schau deshalb selbst nach.'),
        ('schritt', 6, 'Namen geben und als Entwurf speichern', 'Klicke oben links auf den <b>Stift</b> neben dem Namen und gib der Automatisierung einen klaren Namen, z.&nbsp;B. „Nachfassen nach Erstgespräch“. Dann öffne rechts oben das <b>Speichern-Menü</b> und wähle <span class="ui">Als Entwurf speichern</span>. Live schaltest du sie erst, wenn du sie getestet hast – siehe <a href="../automatisierung-testen/">Automatisierung testen</a>.'),
        ('tipp', 'Der Assistent kann auch einen bestehenden Ablauf erklären: Öffne ihn über das <b>Sternchen-Symbol</b> oben und klicke auf <span class="ui">Diesen Flow erklären</span>.'),
    ],
    faq=[
        ('Kostet der KI-Assistent etwas?', 'Unter der Antwort siehst du, wie viele Tokens verbraucht wurden. Wie diese abgerechnet werden, hängt von deinem Tarif ab.'),
        ('Kann ich den Ablauf danach noch ändern?', 'Ja. Alles, was die KI baut, sind ganz normale Schritte. Du kannst sie verschieben, löschen, ergänzen oder neu einstellen.'),
        ('Was, wenn mir das Ergebnis nicht gefällt?', 'Klicke auf <span class="ui">Zurücksetzen</span> im Assistenten oder nutze <b>Rückgängig</b> (Strg+Z). Dann formuliere deine Beschreibung genauer.'),
    ],
    weiter=[('ki-workflow/', 'Die große Version', 'Kompletten Workflow von der KI bauen lassen'), ('automatisierung-logik/', 'Weiter', 'Bedingungen, Warten und andere Logik-Bausteine')],
))

# ---------------------------------------------------------------- Logik
ARTIKEL.append(dict(K,
    ordner='automatisierung-logik', kurz='Logik-Bausteine',
    seitentitel='Bedingung, Warten, A/B-Test – die Logik-Bausteine in condooOS-Automatisierungen',
    titel='Bedingungen, Warten &amp; <span>Logik</span>',
    beschreibung='So steuerst du in condooOS-Automatisierungen, wann und für wen etwas passiert: Bedingung (Wenn/Sonst), Warten, Auf Antwort warten, A/B-Test, Ratenbegrenzung und weitere Logik-Bausteine.',
    lead='Mit Logik-Bausteinen wird aus einer einfachen Kette ein kluger Ablauf: Er wartet, prüft etwas und geht je nach Ergebnis einen anderen Weg.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Automatisierungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Die Logik-Bausteine finden', 'Öffne eine Automatisierung und klicke oben links auf das <b>Seitenleisten-Symbol</b>. Wechsle auf den Reiter <span class="ui">Logik</span>. Ziehe einen Baustein auf die Fläche oder klicke ihn an – er wird dann am Ende des Ablaufs angehängt.'),
        ('bild', '01-palette.jpg', 'Seitenleiste mit Reiter Logik und allen Logik-Bausteinen', [[6.9, 6.9, 6.2, 3.8], [1.1, 44.7, 17.8, 50.6]]),
        ('tipp', 'Ziehe einen Baustein auf eine bestehende Verbindungslinie und halte ihn kurz dort – dann wird er automatisch zwischen die beiden Schritte eingefügt.'),
        ('schritt', 2, 'Bedingung (Wenn/Sonst)', 'Die <b>Bedingung</b> prüft etwas und teilt den Ablauf in zwei Wege: <b>Wahr</b> (grüner Punkt) und <b>Falsch</b> (roter Punkt). Rechts stellst du ein:<br>• <b>Eigenschaft</b> – was geprüft wird, z.&nbsp;B. Tags, E-Mail, ein eigenes Kontaktfeld, der Status in einer Pipeline, ein Kurs oder eine Mitgliedschaft,<br>• <b>Operator</b> – gleich, ungleich, enthält, enthält nicht, beginnt mit, endet mit, ist gesetzt, ist nicht gesetzt,<br>• <b>Wert</b> – womit verglichen wird, z.&nbsp;B. der Tag „Kunde“.<br>Mit <span class="ui">Bedingung hinzufügen</span> prüfst du mehrere Dinge auf einmal – verbunden mit <b>UND</b> (alle müssen stimmen) oder <b>ODER</b> (eines reicht).'),
        ('bild', '02-bedingung.jpg', 'Bedingung mit Eigenschaft Tags, Operator Enthält und Wert Kunde', [[77.9, 41.8, 19.9, 24.9], [46.0, 66.7, 8.0, 3.5], [77.9, 73.9, 19.9, 9.7]]),
        ('hinweis', 'Verbinde <b>beide</b> Ausgänge – Wahr und Falsch – mit einem nächsten Schritt. Soll auf einem Weg nichts mehr passieren, hänge dort den Baustein <b>Flow verlassen</b> an.'),
        ('schritt', 3, 'Mehrere Wege mit „Verzweigung hinzufügen“', 'Brauchst du mehr als zwei Wege (z.&nbsp;B. je nach Quelle des Kontakts), klicke in der Bedingung oben auf <span class="ui">Verzweigung hinzufügen</span>. Jede Verzweigung bekommt eigene Kriterien und einen eigenen Ausgang.'),
        ('schritt', 4, 'Warten', 'Der Baustein <b>Warten</b> hält den Ablauf an. Unter <b>Wartetyp</b> wählst du:<br>• <b>Dauer</b> – z.&nbsp;B. 2 Tage, 3 Stunden oder 30 Minuten,<br>• <b>Random duration / Random time</b> – eine zufällige Dauer oder Uhrzeit, damit Nachrichten natürlicher wirken,<br>• <b>Bestimmtes Datum</b> oder <b>Bestimmter Tag</b> – bis zu einem festen Termin oder Wochentag,<br>• <b>Vor Kalenderbuchung</b> – z.&nbsp;B. bis 24 Stunden vor dem gebuchten Termin,<br>• <b>Auf Feldinhalt warten</b> – bis ein Kontaktfeld ausgefüllt ist.'),
        ('bild', '03-warten.jpg', 'Schritt Warten mit Wartetyp Dauer, 2 Tage', [[77.8, 27.4, 20.6, 27.2]]),
        ('schritt', 5, 'Auf Antwort oder Link-Klick warten', '<b>Auf Antwort warten</b> pausiert, bis der Kontakt per SMS oder WhatsApp antwortet. Mit <span class="ui">Schlüsselwort-Zweig hinzufügen</span> leitest du je nach Antwort weiter (z.&nbsp;B. „JA“ oder „STOP“). Kommt keine Antwort, geht es nach der eingestellten Zeit über den Ausgang <b>Zeitüberschreitung</b> weiter.<br><b>Auf Link-Klick warten</b> geht erst weiter, wenn der Kontakt auf einen Link in deiner Nachricht klickt – oder nach der Zeitüberschreitung.'),
        ('schritt', 6, 'A/B-Test, Zufällige Route und Ziel', 'Mit <b>A/B Split</b> testest du zwei (oder mehr) Varianten gegeneinander, z.&nbsp;B. zwei verschiedene Nachrichten. Lege fest, wie viel Prozent der Kontakte welche Variante bekommen. Ein <b>Goal</b>-Schritt (Ziel) dahinter zählt, welche Variante besser funktioniert. Mit <b>Automatic winner</b> bekommt die bessere Variante nach einer bestimmten Zahl von Kontakten automatisch alle weiteren.<br>Die <b>Zufällige Route</b> verteilt Kontakte nach Prozent auf mehrere Wege – ganz ohne Auswertung.'),
        ('bild', '04-ab-split.jpg', 'A/B Split mit zwei Varianten zu je 50 Prozent', [[77.8, 44.2, 19.9, 26.1], [77.8, 87.2, 19.9, 2.6]]),
        ('hinweis', 'Speicherst du den Ablauf, während ein A/B-Test läuft, wird der Test beendet.'),
        ('schritt', 7, 'Weitere Bausteine', '• <b>Ratenbegrenzung</b> – begrenzt, wie oft ein Schritt insgesamt pro Sekunde/Minute/Stunde/Tag oder pro Kontakt laufen darf,<br>• <b>Mathematischer Ausdruck</b> – rechnet mit Zahlen (z.&nbsp;B. Punkte addieren) und speichert das Ergebnis in einem Kontaktfeld,<br>• <b>Zum Flow hinzufügen</b> – schickt den Kontakt in eine andere Automatisierung,<br>• <b>Flow verlassen</b> – beendet den Ablauf an dieser Stelle.'),
        ('schritt', 8, 'Wichtig: richtig speichern', 'Mit <span class="ui">Speichern</span> unten im Schritt übernimmst du die Einstellung nur auf der Fläche. Damit sie wirklich gesichert ist, öffne danach oben rechts das <b>Speichern-Menü</b> und wähle <span class="ui">Als Entwurf speichern</span> oder <span class="ui">Save &amp; Publish Live</span>.'),
        ('hinweis', 'Lädst du die Seite neu, ohne die ganze Automatisierung zu speichern, sind deine Änderungen an den Schritten weg.'),
    ],
    faq=[
        ('Was passiert, wenn ein Kontakt die Automatisierung zweimal auslöst?', 'Das stellst du in der Bedingung unten unter <b>Wenn bereits in diesem Flow</b> ein: jedes Mal neu starten, die aktuelle Position behalten oder von vorne beginnen.'),
        ('Kann ich nach einem eigenen Feld fragen?', 'Ja. In der Bedingung stehen unter Eigenschaft auch alle deine eigenen Kontaktfelder – zum Beispiel Antworten aus einem Formular.'),
        ('Wie teste ich, ob der richtige Weg genommen wird?', 'Mit einem Testlauf ohne echte Folgen – siehe <a href="../automatisierung-testen/">Automatisierung testen</a>.'),
    ],
    weiter=[('automatisierung-testen/', 'Weiter', 'Automatisierung testen, Versionen und Statistik')],
))

# ---------------------------------------------------------------- Testen
ARTIKEL.append(dict(K,
    ordner='automatisierung-testen', kurz='Testen & Versionen',
    seitentitel='Automatisierung in condooOS testen – Testlauf, Versionsverlauf und Statistik',
    titel='Testen, Versionen &amp; <span>Statistik</span>',
    beschreibung='So prüfst du in condooOS eine Automatisierung, bevor sie live geht: Testlauf ohne echte Folgen, frühere Versionen zurückholen und in der Statistik sehen, was bei jedem Schritt passiert ist.',
    lead='Bevor eine Automatisierung echte Kunden erreicht, solltest du sie einmal durchspielen. condooOS hat dafür einen Testlauf, in dem nichts verschickt wird – dazu Versionsverlauf und Statistik.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Automatisierungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Testlauf starten', 'Öffne die Automatisierung und klicke oben auf das <b>Reagenzglas-Symbol</b> (Test automation). Rechts wählst du einen <b>Kontakt</b>, mit dessen Daten getestet wird – am besten einen Testkontakt. Klicke dann auf <span class="ui">Run test</span>.'),
        ('schritt', 2, 'Das Ergebnis lesen', 'Unter <b>Run result</b> siehst du jeden Schritt der Reihe nach:<br>• <b>OK</b> – der Schritt hat geklappt (z.&nbsp;B. die Bedingung wurde geprüft),<br>• <b>Skipped</b> – im Test übersprungen, weil er Daten ändern oder etwas versenden würde,<br>• <b>Wait</b> – die Wartezeit wird im Test übersprungen.<br>So erkennst du sofort, welchen Weg der Kontakt nehmen würde.'),
        ('bild', '01-testlauf.jpg', 'Testlauf mit gewähltem Kontakt und dem Ergebnis jedes Schritts', [[68.8, 20.8, 29.8, 4.2], [68.8, 34.7, 29.8, 4.3], [68.8, 44.4, 29.8, 34.2]]),
        ('tipp', 'Im Testlauf wird <b>nichts verschickt, gespeichert oder abgerechnet</b>. Nachrichten werden mit den echten Platzhaltern vorbereitet und dann abgefangen. Mit <b>Run to here</b> testest du nur bis zu einem bestimmten Schritt – klicke ihn dazu vorher auf der Fläche an.'),
        ('schritt', 3, 'Versionsverlauf', 'Das <b>Uhr-Symbol</b> oben öffnet den Versionsverlauf. Hier stehen die letzten 50 Speicherungen, Veröffentlichungen und Wiederherstellungen mit Datum und Anzahl der Schritte. Mit <span class="ui">Restore</span> holst du eine frühere Fassung zurück.'),
        ('bild', '02-versionen.jpg', 'Versionsverlauf mit Version 1 und dem Knopf Restore', [[71.3, 10.0, 27.3, 11.3], [92.9, 11.5, 5.0, 3.3]]),
        ('hinweis', 'Wiederherstellen ersetzt die Fläche und legt eine neue Version „Restored“ an – du kannst es also wieder rückgängig machen. Ob die Automatisierung live ist oder nicht, ändert sich dadurch nicht.'),
        ('schritt', 4, 'Schrittstatistik', 'Das <b>Balken-Symbol</b> oben zeigt die Statistik: Wie oft der Ablauf lief, wie viele Schritte er hat und für jeden Schritt die Läufe, Erfolge, Fehler, Kontakte und die durchschnittliche Dauer. Auf jedem Schritt erscheint dazu eine kleine Zahl. Unten unter <b>Durch den Ablauf</b> stehen die letzten Kontakte – mit <span class="ui">Vollständigen Verlauf ansehen</span> öffnest du den <a href="../automatisierung-verlauf/">Ausführungsverlauf</a>.'),
        ('bild', '03-statistik.jpg', 'Schrittstatistik mit Gesamtzahlen und den Werten pro Schritt', [[75.0, 1.1, 2.2, 3.8], [76.6, 15.3, 21.6, 6.5], [76.6, 26.1, 21.6, 45.1]]),
        ('schritt', 5, 'Live-Ansicht', 'Das <b>Personen-Symbol</b> daneben schaltet die Live-Ansicht ein. Sie zeigt, wie viele Kontakte <b>gerade jetzt</b> an welchem Schritt stehen – zum Beispiel, wie viele noch in einer Wartezeit sind.'),
        ('schritt', 6, 'Prüfer und Rückgängig', 'Der Schalter <b>Prüfer</b> oben kontrolliert laufend, ob alle Schritte richtig eingestellt und verbunden sind. Ein <b>grüner Haken</b> heißt: keine Fehler. Ein <b>rotes Zeichen</b> mit Zahl zeigt Probleme – ein Klick darauf springt zum betroffenen Schritt. Mit den Pfeilen rechts machst du bis zu 50 Änderungen rückgängig (Strg+Z) oder wiederholst sie (Strg+Y).'),
    ],
    faq=[
        ('Wird beim Testen wirklich nichts verschickt?', 'Ja. Schritte, die etwas senden, speichern, anrufen oder bezahlen, werden im Test übersprungen und als „Skipped“ angezeigt.'),
        ('Taucht ein Testlauf in der Statistik auf?', 'Ja, derzeit zählt auch ein Testlauf in der Statistik und bei „Total Runs“ in der Übersicht mit.'),
        ('Wann sollte ich live gehen?', 'Wenn der Testlauf den richtigen Weg zeigt und der Prüfer einen grünen Haken hat. Dann wähle im Speichern-Menü <span class="ui">Save &amp; Publish Live</span>.'),
    ],
    weiter=[('automatisierungen-verwalten/', 'Weiter', 'Automatisierungen in Ordnern verwalten')],
))

# ---------------------------------------------------------------- Verwalten
ARTIKEL.append(dict(K,
    ordner='automatisierungen-verwalten', kurz='Ordner & Verwalten',
    seitentitel='Automatisierungen in condooOS verwalten – Ordner, Verschieben, Duplizieren',
    titel='Automatisierungen <span>verwalten</span>',
    beschreibung='So behältst du in condooOS den Überblick über viele Automatisierungen: Ordner anlegen, Rechte vergeben, mehrere Automatisierungen auf einmal verschieben, duplizieren und zwischen Liste und Kacheln wechseln.',
    lead='Mit der Zeit kommen viele Automatisierungen zusammen. Ordner, Suche und Sammelaktionen sorgen dafür, dass du und dein Team alles schnell wiederfinden.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Automatisierungen', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Die Übersicht', 'Unter <span class="ui">Automatisierungen</span> siehst du alle Abläufe mit Status, Anzahl der Durchläufe und Erstellungsdatum. Oben suchst du nach Namen. Rechts daneben wechselst du zwischen <b>Liste</b> und <b>Kacheln</b>.'),
        ('bild', '01-liste.jpg', 'Übersicht der Automatisierungen mit Neuer Ordner und Ansichts-Umschalter', [[77.6, 8.9, 8.3, 4.4], [93.7, 22.5, 4.0, 3.9]]),
        ('schritt', 2, 'Ordner anlegen', 'Klicke auf <span class="ui">Neuer Ordner</span> und gib einen Namen ein, z.&nbsp;B. „Vertrieb“ oder „Onboarding“. Unter <b>Ordnerberechtigungen</b> legst du für jede Rolle fest, wer darin erstellen, lesen, ändern oder löschen darf. Klicke dann auf <span class="ui">Ordner erstellen</span>.'),
        ('bild', '02-ordner.jpg', 'Fenster Neuen Ordner erstellen mit Name und Berechtigungen', [[67.7, 18.6, 30.8, 4.3], [67.7, 27.5, 30.8, 11.1], [83.4, 91.9, 14.6, 4.4]]),
        ('schritt', 3, 'Automatisierungen auswählen', 'Setze links das <b>Häkchen</b> vor einer oder mehreren Automatisierungen. Oben erscheint eine Leiste mit der Anzahl und den Knöpfen <span class="ui">Verschieben</span> und Löschen.'),
        ('bild', '03-auswahl.jpg', 'Eine markierte Automatisierung und die Leiste mit Verschieben', [[19.5, 50.8, 1.4, 2.5], [46.5, 23.2, 23.0, 4.4]]),
        ('schritt', 4, 'In einen Ordner verschieben', 'Klicke auf <span class="ui">Verschieben</span>, wähle den <b>Zielordner</b> und bestätige mit <span class="ui">Verschieben</span>. Über „Root (kein Ordner)“ holst du eine Automatisierung wieder heraus.'),
        ('bild', '04-verschieben.jpg', 'Fenster zum Verschieben mit Zielordner Vertrieb', [[38.1, 49.0, 23.8, 5.0], [55.2, 57.4, 6.6, 4.3]]),
        ('schritt', 5, 'Ordner öffnen und Kachelansicht', 'Ein Klick auf einen Ordner öffnet ihn. Oben zeigt die Pfadleiste, wo du bist – mit <b>Stammverzeichnis</b> kommst du zurück. In der <b>Kachelansicht</b> siehst du Ordner und Automatisierungen als Karten mit Status und Durchläufen.'),
        ('bild', '05-kacheln.jpg', 'Kachelansicht mit dem Ordner Vertrieb und zwei Automatisierungen', [[18.0, 28.5, 19.1, 20.1], [95.5, 22.5, 2.2, 3.9]]),
        ('schritt', 6, 'Duplizieren', 'Mit dem Symbol <b>zwei Blätter</b> legst du eine Kopie einer Automatisierung an. Praktisch, wenn du einen bewährten Ablauf für ein anderes Formular oder einen anderen Kalender brauchst. Die Kopie startet als Entwurf.'),
        ('hinweis', 'Der Schalter in der Spalte <b>Status</b> schaltet eine Automatisierung sofort live oder aus. Prüfe sie vorher mit einem <a href="../automatisierung-testen/">Testlauf</a>.'),
    ],
    faq=[
        ('Kann ich Ordner umbenennen?', 'Ja, über den Stift rechts in der Ordnerzeile. Dort änderst du auch die Berechtigungen.'),
        ('Was passiert mit den Automatisierungen, wenn ich einen Ordner lösche?', 'Verschiebe sie vorher sicherheitshalber ins Stammverzeichnis. Gelöschte Inhalte lassen sich nicht wiederherstellen.'),
        ('Wie sehe ich alle Verbindungen zwischen meinen Automatisierungen?', 'Mit den <a href="../flow-maps/">Flow Maps</a> – einer Karte aller Abläufe und der Dinge, die sie verwenden.'),
    ],
    weiter=[('flow-maps/', 'Weiter', 'Flow Maps: alle Abläufe auf einer Karte')],
))

# ---------------------------------------------------------------- Flow Maps
ARTIKEL.append(dict(K,
    ordner='flow-maps', kurz='Flow Maps',
    seitentitel='Flow Maps in condooOS – alle Automatisierungen und ihre Verbindungen auf einer Karte',
    titel='<span>Flow Maps</span>: alle Abläufe auf einen Blick',
    beschreibung='So nutzt du die Flow Maps in condooOS: alle Automatisierungen mit ihren Tags, Formularen, Kalendern und Listen als Karte sehen, filtern, Verwendungen finden und einen Kontakt verfolgen.',
    lead='Die Flow Maps zeigen dir alle Automatisierungen als Landkarte – und womit sie verbunden sind: welche Formulare und Kalender sie starten, welche Tags sie setzen und welche Listen sie nutzen.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Automatisierungen › Flow Maps', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Flow Maps öffnen', 'Klicke links auf <span class="ui">Automatisierungen</span> und oben auf <span class="ui">Flow Maps</span>. In der Mitte siehst du jede Automatisierung als weiße Karte, darum herum die Dinge, die sie nutzen – als farbige Punkte: Tags, Formulare, Kalender, Listen und mehr. Die Linien zeigen die Verbindungen.'),
        ('bild', '01-karte.jpg', 'Flow Maps in der 3D-Ansicht mit Filtern links und Automatisierungen auf der Karte', [[16.6, 19.4, 19.2, 77.8], [67.8, 7.6, 10.5, 3.5], [81.6, 71.1, 14.8, 5.7]]),
        ('tipp', 'Die Linien haben eine Bedeutung: Ein Asset → Automatisierung heißt, es <b>startet</b> den Ablauf (z.&nbsp;B. ein Formular). Automatisierung → Asset heißt, der Ablauf <b>ändert</b> es (z.&nbsp;B. setzt einen Tag). Gestrichelt sind reine <b>Verweise</b>, etwa eine Liste in einem Filter. Die Legende steht links ganz unten.'),
        ('schritt', 2, 'Eine Automatisierung anklicken', 'Klicke auf eine Karte. Rechts siehst du Status, Auslöser, Ausführungen, Verbindungen, Ordner und letzte Änderung. Darunter steht, <b>wodurch</b> sie startet, <b>was</b> sie ändert und worauf sie <b>verweist</b>. Mit <span class="ui">Im Builder öffnen</span> springst du direkt in den Ablauf.'),
        ('bild', '02-workflow.jpg', 'Detailfenster einer Automatisierung mit Startet wenn, Änderungen und Referenzen', [[75.9, 19.4, 23.3, 64.0], [77.0, 45.8, 21.5, 4.2]]),
        ('schritt', 3, 'Wo wird ein Tag verwendet?', 'Klicke auf ein Asset, z.&nbsp;B. einen Tag. Rechts siehst du, in wie vielen Automatisierungen es vorkommt – als Auslöser, als Aktion oder als Verweis. Unter <b>Verwendet von</b> stehen die Abläufe, mit <span class="ui">Schritt anzeigen</span> springst du zur genauen Stelle.'),
        ('bild', '03-asset.jpg', 'Detailfenster eines Tags mit Zahlen und der Liste Verwendet von', [[77.0, 28.3, 21.5, 15.7], [77.0, 56.3, 21.5, 6.3]]),
        ('hinweis', 'Das ist besonders hilfreich, bevor du einen Tag, ein Formular oder einen Kalender umbenennst oder löschst: So siehst du sofort, welche Automatisierungen davon betroffen wären.'),
        ('schritt', 4, 'Ansicht und Filter', 'Oben wechselst du zwischen <b>3D</b>, <b>3D Flach</b> und <b>2D</b>. In 3D drehst du die Karte mit gedrückter Maus, in 2D verschiebst du sie. Mit dem Mausrad zoomst du, <span class="ui">Anpassen</span> zeigt wieder alles. Links filterst du nach <b>Status</b> (Live/Entwurf), nach Art der Assets, nach <b>Ordnern</b> oder zeigst nur Abläufe, die <b>Fehler enthalten</b>.'),
        ('bild', '04-2d.jpg', 'Flow Maps in der 2D-Ansicht', [[75.5, 7.6, 2.7, 3.5]]),
        ('schritt', 5, 'Einen Kontakt verfolgen', 'Unter <b>Kontakt verfolgen</b> links oben suchst du einen Kontakt nach Name, E-Mail oder Telefon. Rechts erscheint seine <b>Contact journey</b>: wie viele Ausführungen und Abläufe er durchlaufen hat und ob es Fehler gab.'),
        ('bild', '05-kontakt.jpg', 'Kontaktsuche und die Contact journey eines Testkontakts', [[17.2, 23.6, 17.7, 4.4], [75.9, 13.2, 23.3, 39.6]]),
        ('schritt', 6, 'Anordnen und teilen', 'Du kannst jede Karte mit der Maus verschieben. <span class="ui">Automatisch anordnen</span> sortiert alles neu, <span class="ui">Layout speichern</span> merkt sich deine Anordnung auf diesem Gerät. Mit <span class="ui">Notiz</span> klebst du einen Zettel auf die Karte, mit <span class="ui">Copy view</span> kopierst du einen Link zur aktuellen Ansicht für dein Team. <span class="ui">Beispielkarte</span> zeigt eine Demo, wenn du noch wenige Abläufe hast.'),
    ],
    faq=[
        ('Sehe ich in den Flow Maps auch Warten und Bedingungen?', 'Nein. Warten, Wenn/Sonst und Sprünge bleiben im Builder. Die Karte zeigt, welche Dinge mit welchen Abläufen verbunden sind – nicht die Schritte im Einzelnen.'),
        ('Warum zeigt die Contact journey nichts an?', 'Sie wertet die neuesten 500 Durchläufe jeder Automatisierung aus. Ist ein Kontakt nur in älteren oder noch gar nicht durchgelaufen, erscheint er dort nicht.'),
        ('Kann ich hier etwas kaputt machen?', 'Nein. Die Flow Maps zeigen nur an. Ändern kannst du Abläufe ausschließlich im Builder.'),
    ],
    weiter=[('automatisierung-erstellen/', 'Zurück zum Anfang', 'Deine erste Automatisierung')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
