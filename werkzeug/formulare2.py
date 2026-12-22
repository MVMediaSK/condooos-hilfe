"""Kategorie „Formulare“ – Runde 1b (alle sichtbaren Funktionen).
Neu bauen: python3 werkzeug/formulare2.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='formulare', kat_name='Formulare')
ARTIKEL = []

# ---------------------------------------------------------------- Checkout
ARTIKEL.append(dict(K,
    ordner='checkout-formular', kurz='Checkout-Formular',
    seitentitel='Ein Checkout-Formular in condooOS bauen – Produkte, Gutschein, Bezahlung',
    titel='Ein <span>Checkout-Formular</span> bauen',
    beschreibung='So baust du in condooOS ein Bestellformular mit Produktauswahl, Gutscheinfeld, Gesamtsumme und Kartenzahlung – von der Vorlage bis zur Veröffentlichung.',
    lead='Mit einem Checkout-Formular verkaufst du direkt über ein Formular: Der Kunde wählt ein Produkt, gibt seine Daten und einen Gutscheincode ein und bezahlt – alles auf einer Seite.',
    pills=['⏱ ca. 8 Minuten', 'Bereich: Formulare', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Vorlage „Order / checkout“ wählen', 'Klicke links auf <span class="ui">Formulare</span> und rechts oben auf <span class="ui">Neues Formular</span>. Wähle oben den Filter <b>Commerce</b> und klicke auf die Vorlage <span class="ui">Order / checkout</span>. Sie bringt alles mit, was ein Bestellformular braucht.'),
        ('bild', '01-vorlage.jpg', 'Vorlagen-Auswahl mit der Vorlage Order / checkout', [[31.8, 16.1, 5.6, 2.8], [1.6, 57.4, 23.3, 32.2]]),
        ('schritt', 2, 'Was im Checkout-Formular steckt', 'Die Vorlage hat vier Bereiche: die <b>Kundendaten</b> (Vorname, Nachname, E-Mail, Telefon), ein <b>Produktfeld</b>, ein <b>Gutscheinfeld</b> und darunter <b>Zwischensumme, Steuer und Gesamt</b> mit dem Zahlungsbereich. Zwischensumme und Gesamt rechnet condooOS automatisch aus.'),
        ('bild', '02-builder.jpg', 'Checkout-Vorlage im Baukasten mit Produktfeld, Gutscheinfeld und Summen', [[22.6, 54.2, 73.6, 8.6], [22.6, 66.7, 73.6, 11.1], [22.6, 81.7, 73.6, 11.4]]),
        ('tipp', 'Die Vorlage ist auf Englisch beschriftet („Your order“, „First name“ …). Klicke jedes Feld an und benenne es rechts unter <b>Feldbeschriftung</b> auf Deutsch um – so wie in <a href="../formular-erstellen/">Ein Formular erstellen</a> beschrieben.'),
        ('schritt', 3, 'Produktfeld einstellen', 'Klicke im Formular auf das Produktfeld. Rechts erscheint der Reiter <span class="ui">Produkte</span>. Dort legst du fest:<br>• <b>Auswahlmodus</b> – ob der Kunde genau ein Produkt wählt (Einzelauswahl) oder mehrere,<br>• <b>Preis anzeigen</b> – der Preis steht neben dem Produktnamen,<br>• <b>Produktbilder anzeigen</b> – mit wählbarer Bildgröße,<br>• <b>Ausgeblendet</b> – das Produkt ist im Formular unsichtbar, praktisch für 1-Klick-Upsells.'),
        ('bild', '03-produkte-leer.jpg', 'Reiter Produkte mit Auswahlmodus, Produkt hinzufügen und weiteren Schaltern', [[93.1, 8.6, 5.6, 2.9], [81.6, 26.4, 16.2, 4.4], [81.6, 36.1, 9.8, 3.5], [81.6, 55.1, 16.2, 9.3]]),
        ('schritt', 4, 'Produkt hinzufügen', 'Ist noch kein Produkt da, klicke auf <span class="ui">Produkt hinzufügen</span>. Es öffnet sich dasselbe Fenster wie unter <b>Zahlungen › Produkte</b>. Trage den <b>Produktnamen</b> ein, wähle den <b>Produkttyp</b> (Digital, Physisch oder Service) und schreibe eine kurze <b>Beschreibung</b>. Unter <b>Preisoptionen</b> legst du mit <span class="ui">Preis hinzufügen</span> den Preis und die Währung fest. Klicke dann auf <span class="ui">Produkt erstellen</span>.'),
        ('bild', '04-produkt-anlegen.jpg', 'Fenster Neues Produkt hinzufügen mit Produktname und Knopf Produkt erstellen', [[68.0, 31.4, 29.6, 4.4], [83.5, 91.1, 14.5, 5.3]]),
        ('tipp', 'Im Reiter <b>Zugriff</b> des Produktfensters kannst du festlegen, welche Mitgliedschaften oder Kurse der Käufer nach dem Kauf freigeschaltet bekommt.'),
        ('schritt', 5, 'Produkt im Formular auswählen', 'Alle Produkte mit ihren Preisen stehen rechts unter <b>Verfügbare Produkte &amp; Preise</b>. Setze einen Haken bei jedem Preis, den der Kunde wählen darf – hier Einmalzahlung und Monatsabo. Im Formular stehen sie dann mit Preis zur Auswahl, und Zwischensumme, Steuer und Gesamt rechnen automatisch mit. Wie du Produkte anlegst, steht in der Anleitung <a href="../produkt-anlegen/">Ein Produkt anlegen</a>.'),
        ('bild', '05-produkt-gewaehlt.jpg', 'Zwei ausgewählte Preise im Reiter Produkte und im Formular', [[81.6, 40.7, 16.3, 23.9], [22.6, 56.5, 54.2, 14.9]]),
        ('schritt', 6, 'Gutscheinfeld nutzen', 'Im Feld <b>Coupon code</b> geben Käufer einen Gutscheincode ein. condooOS prüft ihn sofort gegen die Gutscheine deines Kontos. Die Gutscheine selbst legst du unter <b>Zahlungen › Gutscheine</b> an. Brauchst du kein Gutscheinfeld, lösche es einfach aus dem Formular.'),
        ('hinweis', 'Das Gutscheinfeld funktioniert nur in Formularen, die auch Zahlungen entgegennehmen – also nur zusammen mit einem Produktfeld.'),
        ('schritt', 7, 'Als Entwurf speichern und testen', 'Klicke oben rechts auf das <b>Disketten-Symbol</b>. Über <span class="ui">Vorschau</span> siehst du das Formular so, wie es deine Kunden sehen. Solange es ein Entwurf ist, kann niemand darüber bezahlen.'),
        ('schritt', 8, 'Veröffentlichen', 'Prüfe vorher unter <b>Zahlungen</b>, dass dein Zahlungskonto verbunden ist. Klicke dann auf <span class="ui">Veröffentlichen</span>. Ab jetzt nimmt das Formular echte Bestellungen an – jede Zahlung findest du unter <b>Zahlungen › Transaktionen</b>.'),
    ],
    faq=[
        ('Kann ich mehrere Produkte in einem Formular anbieten?', 'Ja. Füge im Reiter Produkte mehrere Produkte hinzu und stelle den Auswahlmodus so ein, dass der Kunde eines oder mehrere wählen kann.'),
        ('Wofür ist „Ausgeblendet“?', 'Ein ausgeblendetes Produkt sieht der Kunde nicht im Formular. Das nutzt man für 1-Klick-Upsells, die erst nach dem Kauf angeboten werden.'),
        ('Wo sehe ich die Bestellungen?', 'Die Einsendung steht wie bei jedem Formular unter <a href="../formular-eintraege/">Einsendungen</a>, die Zahlung zusätzlich unter Zahlungen › Transaktionen.'),
    ],
    weiter=[('formular-gestalten/', 'Weiter', 'Formular gestalten und mit Logik versehen')],
))

# ---------------------------------------------------------------- Verwalten
ARTIKEL.append(dict(K,
    ordner='formulare-verwalten', kurz='Formulare verwalten',
    seitentitel='Formulare in condooOS ordnen, verschieben und duplizieren',
    titel='Formulare <span>verwalten</span>',
    beschreibung='So hältst du in condooOS Ordnung bei deinen Formularen: Ordner anlegen, Formulare verschieben, duplizieren und zwischen Listen- und Kachelansicht wechseln.',
    lead='Je mehr Formulare du hast, desto wichtiger wird Ordnung. Mit Ordnern, Duplikaten und der Kachelansicht behältst du den Überblick.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Formulare', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Die Formular-Übersicht', 'Unter <span class="ui">Formulare</span> siehst du alle Formulare mit <b>Status</b> (orange = Entwurf, grün = veröffentlicht), Anzahl der <b>Einsendungen</b> und Datum. Rechts in jeder Zeile stehen die Aktionen: <b>Live-Link</b> (nur bei veröffentlichten Formularen), API-Dokumentation, Einsendungen, Duplizieren, Bearbeiten und Löschen.'),
        ('bild', '01-liste.jpg', 'Formular-Übersicht mit Status, Einsendungen und Aktionen', [[80.0, 8.9, 8.3, 4.4], [83.3, 33.3, 14.8, 21.9]]),
        ('schritt', 2, 'Ordner anlegen', 'Klicke oben rechts auf <span class="ui">Neuer Ordner</span>. Gib einen <b>Ordnernamen</b> ein, z.&nbsp;B. „Kursanmeldungen“. Unter <b>Ordnerberechtigungen</b> legst du für jede Rolle fest, wer im Ordner erstellen, lesen, ändern und löschen darf. Klicke auf <span class="ui">Ordner erstellen</span>.'),
        ('bild', '02-ordner.jpg', 'Fenster Neuen Ordner erstellen mit Name und Berechtigungen', [[67.7, 18.5, 30.8, 4.6], [67.7, 27.5, 30.8, 11.1], [83.4, 91.9, 14.6, 4.4]]),
        ('bild', '03-ordner-erstellt.jpg', 'Neuer Ordner Kursanmeldungen ganz oben in der Liste', [[18.1, 35.8, 79.8, 5.3]]),
        ('schritt', 3, 'Formulare in einen Ordner verschieben', 'Setze vorne in der Zeile einen Haken. Über der Liste erscheint eine Leiste mit <span class="ui">Verschieben</span>. Klicke darauf, wähle den <b>Zielordner</b> und bestätige mit <span class="ui">Verschieben</span>. Du kannst auch mehrere Formulare auf einmal markieren.'),
        ('bild', '04-auswahl.jpg', 'Markiertes Formular und Leiste mit Verschieben', [[18.1, 57.5, 79.8, 5.3], [46.5, 26.0, 23.0, 4.2]]),
        ('bild', '04b-verschieben.jpg', 'Fenster zum Auswählen des Zielordners', [[36.8, 35.6, 26.4, 28.9]]),
        ('schritt', 4, 'Im Ordner arbeiten', 'Ein Klick auf den Ordner öffnet ihn. Oben siehst du den Pfad, z.&nbsp;B. <b>Stammverzeichnis › Kursanmeldungen</b>. Mit einem Klick auf <b>Stammverzeichnis</b> kommst du zurück.'),
        ('bild', '05-im-ordner.jpg', 'Geöffneter Ordner mit Pfad oben', [[18.1, 16.4, 20.6, 2.8]]),
        ('schritt', 5, 'Formular duplizieren', 'Willst du ein ähnliches Formular, klicke in der Zeile auf das <b>Kopier-Symbol</b>. condooOS legt eine Kopie mit dem Zusatz „(Copy)“ an – mit allen Feldern, Texten und dem Design. Die Kopie ist zunächst ein <b>Entwurf</b> und hat noch keine Einsendungen.'),
        ('bild', '06-dupliziert.jpg', 'Kopie eines Formulars als Entwurf', [[18.1, 35.7, 79.8, 5.4], [90.9, 42.0, 2.2, 3.4]]),
        ('schritt', 6, 'Kachelansicht', 'Rechts über der Liste wechselst du zwischen <b>Liste</b> und <b>Kacheln</b>. In der Kachelansicht siehst du jedes Formular als Karte mit Status und Anzahl der Einreichungen.'),
        ('bild', '07-kacheln.jpg', 'Formulare in der Kachelansicht', [[93.5, 25.1, 4.2, 4.0], [18.0, 31.2, 39.5, 18.1]]),
        ('hinweis', 'Löschen (roter Papierkorb) entfernt ein Formular samt Einsendungen. Lade wichtige Einsendungen vorher herunter.'),
    ],
    faq=[
        ('Wird beim Duplizieren auch der Live-Link kopiert?', 'Nein. Die Kopie bekommt eine eigene Adresse und ist erst nach dem Veröffentlichen erreichbar.'),
        ('Kann ich einen Ordner umbenennen?', 'Ja, über das Stift-Symbol in der Ordnerzeile.'),
    ],
    weiter=[('formular-gestalten/', 'Weiter', 'Formular gestalten und mit Logik versehen')],
))

# ---------------------------------------------------------------- Gestalten
ARTIKEL.append(dict(K,
    ordner='formular-gestalten', kurz='Gestalten & Logik',
    seitentitel='Formulare in condooOS gestalten: Designs, Logik, A/B-Test, eigenes CSS',
    titel='Formular <span>gestalten</span> und mit Logik versehen',
    beschreibung='So gibst du deinem Formular in condooOS ein Design, blendest Felder und Seiten abhängig von Antworten ein oder aus, testest zwei Varianten gegeneinander und nutzt den KI-Assistenten.',
    lead='Ein Formular soll gut aussehen und nur das fragen, was gerade wichtig ist. Mit Designs, bedingter Logik und A/B-Tests holst du mehr Anfragen heraus.',
    pills=['⏱ ca. 8 Minuten', 'Bereich: Formulare', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Ein Design anwenden', 'Öffne dein Formular und klicke oben auf <span class="ui">Styling</span>. Unter <b>Designs</b> findest du fertige Looks – filterbar nach Branche oder Stil (z.&nbsp;B. Wellness, Clinic, Dark). Ein Klick auf ein Design ändert Farben, Schrift, Ecken und Knöpfe auf einmal.'),
        ('bild', '01-designs.jpg', 'Reiter Styling mit Design-Filtern und Design-Vorschauen', [[0.9, 31.4, 17.4, 17.5], [0.9, 50.3, 17.4, 47.0]]),
        ('bild', '02-midnight.jpg', 'Formular mit dem dunklen Design Midnight', [[9.8, 50.3, 8.4, 23.0], [76.3, 3.0, 22.1, 7.4]]),
        ('tipp', 'Gefällt dir ein Design nicht, klicke in der Meldung oben rechts sofort auf <span class="ui">Rückgängig</span>.'),
        ('schritt', 2, 'Einzelne Bereiche fein einstellen', 'Unter den Designs kannst du jeden Teil einzeln anpassen: <b>Container</b>, <b>Formularkopf</b>, <b>Fortschrittsbalken</b>, <b>Beschriftungen</b>, <b>Eingabefelder</b>, die Knöpfe <b>Senden</b>, <b>Weiter</b> und <b>Zurück</b> sowie bei Checkout-Formularen <b>Gesamtsumme</b> und <b>Karte &amp; Wallets</b>. Beim Senden-Knopf stellst du z.&nbsp;B. Ausrichtung, Breite, Rahmen und Schatten ein.'),
        ('bild', '03-bereiche.jpg', 'Einstellungen des Senden-Knopfs und Liste der weiteren Bereiche', [[0.0, 5.6, 19.3, 33.3], [0.0, 67.4, 19.3, 32.3]]),
        ('schritt', 3, 'Verhalten in den Einstellungen', 'Im Reiter <span class="ui">Settings</span> legst du fest, was nach dem Absenden passiert (<b>Erfolgsmeldung</b> oder <b>Weiterleitung</b>). Außerdem gibt es drei Schalter:<br>• <b>Typeform-Modus</b> – jede Seite wird eine Vollbild-Folie,<br>• <b>Fortschritt automatisch speichern</b> – der Browser merkt sich die Eingaben,<br>• <b>Fortschritt auf dem Server speichern</b> – halb ausgefüllte Formulare landen als „Teilweise“ bei den Einsendungen.'),
        ('bild', '04-einstellungen.jpg', 'Formulareinstellungen mit Erfolgsmeldung, Typeform-Modus und Einbettungscode', [[15.2, 32.0, 31.9, 18.0], [15.2, 63.2, 31.9, 7.6], [52.2, 34.7, 31.9, 10.8]]),
        ('tipp', 'Mit „Fortschritt auf dem Server speichern“ kannst du in einer Automatisierung den Auslöser <b>Formular teilweise (abgebrochener Warenkorb)</b> nutzen und Abbrecher nachfassen.'),
        ('schritt', 4, 'Feld-Logik: Felder ein- oder ausblenden', 'Klicke im Builder auf ein Feld und rechts auf <span class="ui">Logik</span>, dann auf <span class="ui">Erste Regel erstellen</span>. Wähle die <b>Aktion</b> (z.&nbsp;B. anzeigen, ausblenden, Pflichtfeld machen, Wert setzen) und darunter die Bedingung: <b>Zielfeld</b> und <b>Bedingung</b>. Beispiel: „Telefon anzeigen, wenn <i>Welcher Kurs interessiert dich?</i> nicht leer ist“.'),
        ('bild', '06-feldlogik.jpg', 'Logik-Regel für das Feld Telefon', [[90.0, 8.6, 8.7, 2.9], [81.6, 33.8, 16.9, 34.0], [23.2, 64.2, 53.0, 7.6]]),
        ('schritt', 5, 'Seiten-Logik: Seiten überspringen', 'Bei mehrseitigen Formularen klickst du oben neben den Seiten auf das <b>Blitz-Symbol</b> (Seitenlogik). Mit <span class="ui">Seitenregel hinzufügen</span> kannst du eine Seite <b>überspringen</b>, sie <b>nur unter einer Bedingung anzeigen</b> oder nach der Seite zu einer anderen <b>springen</b>. Seiten mit Logik bekommen einen kleinen Punkt.'),
        ('bild', '07-seitenlogik.jpg', 'Seitenlogik: Seite 2 überspringen, wenn Telefon leer ist', [[21.0, 6.9, 24.4, 3.9], [81.3, 35.4, 17.4, 32.2]]),
        ('schritt', 6, 'A/B-Test: zwei Varianten vergleichen', 'Im Reiter <span class="ui">A/B Test</span> teilst du die Besucher auf zwei oder mehr Varianten auf. Die erste Variante ist dein aktuelles Formular, die zweite eine Kopie oder ein anderes Formular. Lege die <b>Aufteilung</b> fest (50/50, 70/30, 90/10), ab wie vielen Einsendungen pro Variante ein Gewinner feststeht, und ob condooOS den Gewinner <b>automatisch</b> wählen soll.'),
        ('bild', '05-ab-test.jpg', 'A/B-Test mit zwei Varianten, Aufteilung und automatischer Gewinnerwahl', [[21.3, 28.5, 57.4, 19.9], [21.3, 50.7, 36.0, 3.9], [21.3, 56.9, 57.4, 7.8], [21.3, 75.7, 57.4, 4.6]]),
        ('hinweis', 'Der A/B-Test läuft nur auf dem <b>veröffentlichten</b> Formular, nicht in der Vorschau. Pausiere den Test, bevor du eine Variante änderst.'),
        ('schritt', 7, 'Eigenes CSS und JavaScript', 'Für Profis: Über das Symbol <b>&lt;&gt;</b> oben rechts fügst du eigenes <b>CSS</b> hinzu. Eigenes <b>JavaScript</b> musst du extra einschalten – es läuft nur auf der veröffentlichten Seite.'),
        ('bild', '08-css.jpg', 'Fenster Custom CSS und JavaScript', [[35.5, 27.8, 28.9, 20.8], [35.5, 51.0, 28.9, 23.3]]),
        ('hinweis', 'Fehlerhaftes JavaScript kann dein Formular unbrauchbar machen. Nutze es nur, wenn du weißt, was du tust.'),
        ('schritt', 8, 'Der KI-Assistent', 'Das <b>Funken-Symbol</b> oben öffnet den KI-Formular-Builder. Beschreibe in eigenen Worten, was du brauchst, oder klicke auf einen Vorschlag wie <b>Kontaktformular</b> oder <b>Buchungsanfrage</b>. Mit <b>Review</b> lässt du dein Formular auf Probleme prüfen. Setze den Haken bei <b>Änderungen vor dem Übernehmen prüfen</b>, wenn du jede Änderung erst sehen willst.'),
        ('bild', '09-ki.jpg', 'KI-Formular-Builder mit Vorschlägen und Eingabefeld', [[69.3, 1.1, 2.1, 3.9], [75.3, 37.2, 23.1, 26.7], [74.5, 83.3, 24.8, 12.9]]),
    ],
    faq=[
        ('Wirkt die Logik schon in der Vorschau?', 'Ja, Feld- und Seitenlogik kannst du über <span class="ui">Vorschau</span> ausprobieren. Nur der A/B-Test braucht das veröffentlichte Formular.'),
        ('Kann ich die Ansicht für Handys prüfen?', 'Ja. Oben neben den Reitern schaltest du die Vorschau zwischen Desktop, Tablet und Handy um.'),
    ],
    weiter=[('formularfelder-speichern/', 'Weiter', 'Formularfelder speichern und wiederverwenden')],
))

# ---------------------------------------------------------------- Gespeicherte Felder
ARTIKEL.append(dict(K,
    ordner='formularfelder-speichern', kurz='Felder wiederverwenden',
    seitentitel='Gespeicherte Formularfelder in condooOS anlegen und wiederverwenden',
    titel='Formularfelder <span>speichern</span> und wiederverwenden',
    beschreibung='So legst du in condooOS ein Formularfeld einmal an – z. B. eine Kursauswahl – und nutzt es danach in jedem Formular.',
    lead='Fragst du in vielen Formularen dasselbe, z. B. welcher Kurs gewünscht ist? Dann lege das Feld einmal an und füge es überall mit einem Klick ein.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Formulare', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Gespeicherte Formularfelder öffnen', 'Klicke links auf <span class="ui">Formulare</span> und oben auf <span class="ui">Gespeicherte Formularfelder</span>. Hier liegen alle wiederverwendbaren Felder. Mit <span class="ui">Neuer Ordner</span> sortierst du sie, mit <span class="ui">Neues Element</span> legst du ein Feld an.'),
        ('bild', '01-liste.jpg', 'Seite Gespeicherte Formularelemente mit Neues Element', [[89.1, 9.6, 8.9, 4.4], [80.2, 9.6, 8.4, 4.4]]),
        ('schritt', 2, 'Feld anlegen', 'Gib einen <b>internen Namen</b> ein (sieht nur dein Team) und wähle den <b>Elementtyp</b>: Kurzer Text, Langer Text, Dropdown, Optionsfelder oder Kontrollkästchen. Die <b>Anzeigebeschriftung</b> sehen deine Besucher. Bei Auswahlfeldern fügst du mit <span class="ui">Hinzufügen</span> die Optionen hinzu – jeweils mit Beschriftung und Wert.'),
        ('bild', '02-neues-element.jpg', 'Neues Element Kursauswahl mit zwei Optionen', [[67.7, 13.9, 30.8, 31.0], [67.7, 56.0, 30.8, 13.5]]),
        ('schritt', 3, 'Mit dem Kontakt verknüpfen', 'Unter <b>Kontakteigenschaft zuordnen</b> legst du fest, in welches Kontaktfeld die Antwort geschrieben wird – z.&nbsp;B. Firmenname oder ein eigenes Kontaktfeld. Lässt du „Nicht zuordnen“ stehen, wird die Antwort nur bei der Einsendung gespeichert.'),
        ('bild', '02-neues-element.jpg', 'Auswahl Kontakteigenschaft zuordnen', [[67.7, 45.4, 30.8, 4.4]]),
        ('schritt', 4, 'Speichern', 'Klicke auf <span class="ui">Element speichern</span>. Das Feld steht jetzt in der Liste mit Typ und Feldzuordnung.'),
        ('bild', '03-gespeichert.jpg', 'Gespeichertes Feld Kursauswahl in der Liste', [[18.0, 35.4, 80.0, 7.0]]),
        ('schritt', 5, 'Im Formular einfügen', 'Öffne ein Formular im Baukasten und tippe links in die Suche den Namen des Feldes. Unter <b>Gespeicherte Formularfelder</b> erscheint es – ein Klick fügt es ein.'),
        ('bild', '04-im-baukasten.jpg', 'Suche im Formular-Baukasten findet das gespeicherte Feld', [[0.8, 7.6, 18.4, 3.9], [0.9, 30.6, 18.0, 7.8]]),
    ],
    faq=[
        ('Was ist der Unterschied zu Kontaktfeldern?', 'Kontaktfelder gehören zum Kontakt im CRM. Ein gespeichertes Formularfeld ist eine Vorlage für ein Formularfeld – es kann in ein Kontaktfeld schreiben, muss aber nicht.'),
        ('Wer darf gespeicherte Felder ändern?', 'Das regelst du über die Ordnerberechtigungen: Für jede Rolle legst du fest, wer erstellen, lesen, ändern und löschen darf.'),
    ],
    weiter=[('dokumente-unterschreiben/', 'Weiter', 'Dokumente digital unterschreiben lassen')],
))

# ---------------------------------------------------------------- Signaturen
ARTIKEL.append(dict(K,
    ordner='dokumente-unterschreiben', kurz='Dokumente unterschreiben',
    seitentitel='Dokumente in condooOS digital unterschreiben lassen',
    titel='Dokumente digital <span>unterschreiben</span> lassen',
    beschreibung='So erstellst du in condooOS ein Dokument zum Unterschreiben – aus einer PDF oder mit dem Editor –, legst die Unterzeichner fest und platzierst Unterschrift und Datum.',
    lead='Teilnahmebedingungen, Verträge oder Einverständniserklärungen: Mit Signaturen lässt du Dokumente online unterschreiben, ohne Drucker und Scanner.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Formulare', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Signaturen öffnen', 'Klicke links auf <span class="ui">Formulare</span> und oben auf <span class="ui">Signaturen</span>. Rechts oben startest du mit <span class="ui">Neues Dokument</span>.'),
        ('bild', '01-liste.jpg', 'Seite Dokumentunterschriften mit dem Knopf Neues Dokument', [[88.4, 8.9, 9.6, 4.4]]),
        ('schritt', 2, 'Hochladen oder selbst gestalten', 'Wähle, wie du das Dokument erstellst:<br>• <b>Datei hochladen</b> – du hast schon eine PDF oder ein Bild und platzierst die Unterschriftsfelder darauf,<br>• <b>Editor verwenden</b> – du baust das Dokument mit Bausteinen selbst.<br>Gib einen <b>Dokumentnamen</b> ein, wähle bei Bedarf einen Ordner und klicke auf <span class="ui">Dokument erstellen</span>.'),
        ('bild', '02-neu.jpg', 'Fenster Neues Signaturdokument mit den zwei Wegen', [[67.7, 17.1, 30.8, 17.6], [67.7, 42.9, 30.8, 5.3]]),
        ('schritt', 3, 'Inhalt schreiben', 'Im Editor fügst du links Bausteine hinzu: Überschrift, Textblock, Liste, Tabelle, Bild, dein Logo und mehr. Klicke in einen Baustein, um den Text zu schreiben. Rechts stellst du Schrift, Größe und Abstände ein. Mit <span class="ui">Merge-Feld einfügen</span> setzt du Platzhalter wie <code>{{contact.first_name}}</code> ein – sie werden für jeden Unterzeichner durch seine echten Daten ersetzt.'),
        ('bild', '03-editor.jpg', 'Signatur-Editor mit Überschrift, Textblock und Merge-Feld', [[28.8, 33.3, 41.8, 8.3], [81.6, 24.2, 16.9, 3.6], [1.5, 43.0, 16.3, 55.0]]),
        ('schritt', 4, 'Unterzeichner hinzufügen', 'Klicke links oben bei <b>Unterzeichner</b> auf das <b>+</b>. Suche einen Kontakt oder Benutzer und klicke ihn an. Bei mehreren Unterzeichnern kannst du <b>Sign in order</b> einschalten – dann unterschreiben sie nacheinander in der festgelegten Reihenfolge.'),
        ('bild', '03b-unterzeichner.jpg', 'Hinzugefügter Unterzeichner in der linken Leiste', [[1.5, 9.7, 17.4, 2.8], [1.5, 24.7, 16.0, 5.3]]),
        ('schritt', 5, 'Unterschrift und Datum platzieren', 'Unter <b>Unterzeichner-Aktionen</b> stehen die Felder, die der Unterzeichner ausfüllt: <b>Signature block</b> (Name, Titel, Datum und Unterschrift auf einmal), <b>Unterschrift</b>, <b>Initialen</b>, <b>Datum</b>, Kontrollkästchen, Auswahl, Zahl, E-Mail und Anhang. Ein Klick fügt das Feld ins Dokument ein. Rechts siehst du, welchem Unterzeichner es zugewiesen ist.'),
        ('bild', '04-unterschrift.jpg', 'Dokument mit Unterschriftsbereich und Datumsfeld', [[1.5, 46.5, 16.3, 53.0], [29.4, 45.6, 40.5, 20.0], [29.4, 68.3, 12.0, 13.6], [81.6, 21.5, 17.8, 6.3]]),
        ('schritt', 6, 'Speichern', 'Klicke oben rechts auf <span class="ui">Save Progress</span>. Das Dokument erscheint in der Liste als <b>Entwurf</b>. In der Zeile findest du Aktionen wie Duplizieren, Als Vorlage speichern, Unterzeichner verwalten und Bearbeiten.'),
        ('bild', '05-entwurf.jpg', 'Dokument als Entwurf in der Liste mit Aktionen', [[37.7, 34.4, 5.4, 2.6], [82.4, 33.9, 15.0, 3.3]]),
        ('schritt', 7, 'Zur Unterschrift senden', 'Ist alles fertig, klicke im Editor auf <span class="ui">Im Web veröffentlichen</span>. Im letzten Schritt prüfst du die Empfänger noch einmal und schickst die Unterschriftsanfrage ab. In der Liste siehst du danach, wer schon unterschrieben hat.'),
        ('hinweis', 'Prüfe vor dem Absenden Namen, E-Mail-Adressen und Text genau. Brauchst du ein versendetes Dokument nicht mehr, machst du es in der Liste über <b>Void</b> ungültig.'),
    ],
    faq=[
        ('Kann ich ein vorhandenes PDF nutzen?', 'Ja. Wähle beim Anlegen <b>Datei hochladen</b> und platziere Unterschrift, Initialen und Datum direkt auf deinem PDF.'),
        ('Kann ich dasselbe Dokument an viele Leute schicken?', 'Ja. Speichere es als Vorlage oder nutze in der Liste die Aktion zum Massenversand (Bulk send).'),
    ],
    weiter=[('formular-erstellen/', 'Grundlagen', 'Ein Formular erstellen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
