"""Suche und Telefon: Nummer holen, mitnehmen, Web-Telefon, Power-Dialer."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(kat_id='start', kat_name='Erste Schritte', ordner='alles-durchsuchen', kurz='Mit der Suche schneller ans Ziel',
    seitentitel='Die Suche in condooOS: Kontakte, Pipelines und mehr schnell finden',
    titel='Mit der <span>Suche</span> alles schnell finden',
    beschreibung='Ein Klick, ein Name, fertig: So findest du in condooOS Kontakte, Pipelines, Tags, Webseiten und Bilder, ohne durch Menüs zu klicken.',
    lead='Ein Kunde ruft an, und du brauchst sofort seine Daten? Mit der Suche links oben bist du in drei Sekunden dort, egal auf welcher Seite du gerade arbeitest.',
    pills=['⏱ ca. 3 Minuten', 'Bereich: Erste Schritte', 'Für alle Nutzer'],
    inhalt=[
        ('schritt', 1, 'Die Suche öffnen', f'Klicke links oben auf {ui("Alles durchsuchen")}. Noch schneller geht es mit der Tastatur: Halte am Mac die Taste {ui("Cmd")} gedrückt und drücke {ui("K")}. Unter Windows nimmst du {ui("Strg")} und {ui("K")}.'),
        ('bild', '01-feld.jpg', 'Das Suchfeld oben in der linken Leiste', P((16, 148, 223, 38),)),
        ('schritt', 2, 'Einen Namen eintippen', 'Schreibe den Namen, oft genügt schon der Vorname. Die Treffer erscheinen von selbst, du musst nichts bestätigen. Hier suchen wir „Tobias“.'),
        ('bild', '02-kontakt.jpg', 'Suche nach Tobias mit dem gefundenen Kontakt', P((278, 248, 724, 68), (280, 108, 720, 64))),
        ('schritt', 3, 'Treffer öffnen', f'Klicke auf den Treffer oder drücke die {ui("Eingabetaste")}. Mit den Pfeiltasten wechselst du zwischen mehreren Treffern. Schon bist du beim Kontakt und siehst alles über ihn.'),
        ('bild', '03-offen.jpg', 'Der geöffnete Kontakt nach der Suche', P((272, 64, 171, 272),)),
        ('schritt', 4, 'Treffer aus mehreren Bereichen', 'Die Treffer sind nach Bereichen sortiert. Bei „Miriam“ findet condooOS den Kontakt und darunter auch ein Bild aus der Mediathek, das so heißt.'),
        ('bild', '04-gruppen.jpg', 'Treffer aus Kontakten und Medien', P((278, 248, 724, 68), (278, 362, 724, 66))),
        ('schritt', 5, 'Zu einer Pipeline springen', 'Das klappt nicht nur mit Personen. Tippe den Namen deiner Pipeline ein, zum Beispiel „Vertrieb“, und öffne sie direkt.'),
        ('bild', '05-pipeline.jpg', 'Suche nach der Pipeline Vertrieb', P((278, 248, 724, 68),)),
        ('schritt', 6, 'Tags finden', 'Auch Tags findest du so. Bei „Newsletter“ erscheinen alle Tags, in denen das Wort vorkommt.'),
        ('bild', '06-tags.jpg', 'Suche nach Tags mit dem Wort Newsletter', P((278, 248, 724, 136),)),
        ('html', """  <h2>Was die Suche findet und was nicht</h2>
  <p>In unserem Test hat sie Kontakte (nach Name oder E-Mail-Adresse), Pipelines, Tags, Webseiten und Medien gefunden. <b>Nicht</b> gefunden hat sie:</p>
  <ul>
    <li><b>Menüpunkte:</b> „Rechnungen“ bringt dich nicht zur Rechnungsseite.</li>
    <li><b>Rechnungsnummern:</b> Suche stattdessen den Kunden oder nutze das Suchfeld auf der Seite <a href="../rechnung-erstellen/">Rechnungen</a>.</li>
    <li><b>Kurse:</b> Dafür gibt es ein eigenes Suchfeld auf der Kursseite.</li>
    <li><b>Telefonnummern:</b> Nimm das Suchfeld in der Kontaktliste.</li>
  </ul>"""),
        ('tipp', 'Gib deinen Pipelines, Tags und Bildern klare Namen. „Vertrieb Praxis“ findest du in einem Jahr noch, „Test 2 neu“ nicht mehr.'),
    ],
    faq=[
        ('Ich finde einen Kontakt nicht.', 'Prüfe die Schreibweise und probiere nur den Nachnamen. Hat der Kontakt keinen Namen, sondern nur eine Firma, suche ihn direkt in der Kontaktliste.'),
        ('Was sind die „Letzten Suchen“?', 'Öffnest du die Suche noch einmal, stehen dort deine letzten Begriffe. Ein Klick genügt, und du suchst wieder danach.'),
        ('Wie schließe ich die Suche?', 'Mit der Taste Esc. Du bleibst dann auf der Seite, auf der du warst.'),
        ('Sehen meine Mitarbeiter alles?', 'Was jemand öffnen darf, bestimmst du über <a href="../rollen-rechte/">Rollen und Rechte</a>.'),
    ],
    weiter=[('condooos-kennenlernen/', 'Davor', 'condooOS kennenlernen'), ('smart-listen/', 'Für Gruppen', 'Kontakte mit Smart-Listen finden')],
))

ARTIKEL.append(dict(kat_id='posteingang', kat_name='Posteingang', ordner='telefonnummer-kaufen', kurz='Eine Telefonnummer holen',
    seitentitel='Telefonnummer in condooOS kaufen und einrichten',
    titel='Eine eigene <span>Telefonnummer</span> in condooOS holen',
    beschreibung='Ortsnummer aussuchen, kaufen, als Kanal verbinden und festlegen, wer rangeht: Telefonie in condooOS einfach erklärt.',
    lead='Mit einer eigenen Nummer telefonierst du direkt aus condooOS heraus, ohne Telefonanlage und ohne extra Gerät. Hier suchst du dir eine Nummer mit deiner Vorwahl aus.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Posteingang', 'Für alle Nutzer'],
    inhalt=[
        ('hinweis', '<b>Eine Nummer kostet jeden Monat Geld, Gespräche kosten pro Minute.</b> Bezahlt wird aus deinem Wallet. Die Preise stehen in der <a href="../kosten-erklaert/">Preisliste</a>. Lade dein <a href="../wallet-aufladen/">Wallet</a> vorher auf.'),
        ('schritt', 1, 'Das Telefonsystem öffnen', f'Klicke links ganz unten auf {ui("Einstellungen")} und oben auf {ui("Telefonsystem")}. Hier stehen später alle deine Nummern. Klicke auf {ui("Nummer portieren")}, denn dort geht es auch zu den neuen Nummern.'),
        ('bild', '01-telefonsystem.jpg', 'Telefonsystem in den Einstellungen mit dem Knopf Nummer portieren', P((953, 96, 162, 40), (814, 15, 120, 32))),
        ('schritt', 2, 'Neue Nummer wählen', f'Klicke auf {ui("Neue Nummer kaufen")}. Hast du schon eine Nummer, die deine Kunden kennen? Dann bleib auf dieser Seite und lies <a href="../nummer-mitnehmen/">Deine Telefonnummer mitnehmen</a>.'),
        ('bild', '02-neue-nummer.jpg', 'Knopf Neue Nummer kaufen auf der Seite zum Portieren', P((312, 233, 181, 40),)),
        ('schritt', 3, 'Nach deiner Vorwahl suchen', f'Wähle bei {ui("Land")} „Germany“. Bei {ui("Vorwahl")} trägst du deine Vorwahl <b>ohne die 0</b> ein, für Leipzig also 341. Das Häkchen bei „Stimme“ bleibt an, denn du möchtest ja telefonieren. Klicke dann auf {ui("Search Numbers")}.'),
        ('bild', '03-suche.jpg', 'Suche nach deutschen Nummern mit der Vorwahl 341', P((770, 286, 214, 40), (312, 286, 225, 40), (686, 477, 153, 48))),
        ('schritt', 4, 'Nummer aussuchen', f'Auf jeder Karte siehst du die Nummer, den Ort und den Preis. Darunter steht, was sie kann: „VOICE“ heißt telefonieren. Gefällt dir eine, klickst du auf {ui("Nummer kaufen")}. condooOS zeigt dir noch einmal, was sofort abgebucht wird. Meistens sind das zwei Monate im Voraus. Erst wenn du bestätigst, ist sie gekauft.'),
        ('bild', '04-ergebnisse.jpg', 'Gefundene Nummern aus Leipzig, Beispielnummern', P((312, 377, 257, 40), (288, 133, 306, 309))),
        ('hinweis', '<b>Deutsche Ortsnummern können telefonieren, aber keine SMS.</b> In unserem Test gab es keine einzige deutsche Ortsnummer mit SMS. Möchtest du schreiben, nimm <a href="../whatsapp-kanal/">WhatsApp</a> oder verbinde ein Android-Handy mit eigener SIM-Karte. Das ist ein eigener Kanal mit monatlicher Gebühr.'),
        ('html', """  <h2>Nach dem Kauf: Angaben machen</h2>
  <p>In vielen Ländern muss der Anbieter wissen, wem die Nummer gehört. Steht bei deiner Nummer „Verifizierung ausstehend“, klickst du daneben auf <span class="ui">Abschließen</span>. Halte dafür deine Firmendaten und einen Nachweis deiner Adresse bereit. Erst nach der Prüfung ist die Nummer aktiv, das kann etwas dauern.</p>"""),
        ('schritt', 5, 'Nummer als Kanal verbinden', f'Damit Anrufe in deinem Posteingang erscheinen, gehst du zu {ui("Posteingang")} › {ui("Kanäle")}. Klicke auf {ui("Verbinden")} und wähle die Kachel {ui("Telefon")}.'),
        ('bild', '05-kachel.jpg', 'Kachel Telefon in der Auswahl der Kanäle', P((1018, 153, 111, 112),)),
        ('schritt', 6, 'Kanal einrichten', f'Der Anbieter bleibt „CRM-Telefon“. Wähle daneben deine neue Nummer aus. Darunter legst du fest, wer den Kanal sehen darf. Dann klickst du auf {ui("Neuer Kanal")}. Im Beispiel ist noch keine Nummer vorhanden, deshalb bleibt das Feld leer.'),
        ('bild', '06-kanal.jpg', 'Neuer Telefon-Kanal mit Anbieter und Telefonnummer', P((1012, 413, 229, 45), (768, 413, 229, 45), (1016, 640, 232, 48))),
        ('html', """  <h2>Wer geht ran?</h2>
  <p>Klicke im Telefonsystem auf deine Nummer. Dort siehst du, was bei einem Anruf passiert:</p>
  <ul>
    <li><b>Browser-Webtelefon:</b> Es klingelt bei allen, denen die Nummer zugewiesen ist. Das ist die Grundeinstellung. Wie du annimmst, zeigt dir <a href="../web-telefon/">Im Browser telefonieren</a>.</li>
    <li><b>KI-Agent:</b> Dein <a href="../ki-agent-stimme/">KI-Agent mit Stimme</a> nimmt den Anruf an.</li>
    <li><b>Automatisierung:</b> Ein Ablauf mit dem Auslöser für eingehende Anrufe übernimmt, zum Beispiel mit einem Tastenmenü („Drücke 1 für Termine“). Er hat Vorrang vor dem KI-Agenten.</li>
  </ul>
  <h2>Anrufe aufnehmen</h2>
  <p>An der gleichen Stelle schaltest du die <span class="ui">Anrufaufzeichnung</span> ein oder aus. <b>In Deutschland musst du vorher fragen,</b> und dein Gegenüber muss zustimmen. Heimliche Aufnahmen sind strafbar.</p>"""),
        ('tipp', 'Nimm eine Nummer mit der Vorwahl deiner Stadt. Viele Menschen gehen eher ran, wenn sie die Vorwahl kennen.'),
    ],
    faq=[
        ('Was passiert, wenn mein Guthaben leer ist?', 'Die Nummer wird jeden Monat aus dem Wallet bezahlt. Schalte am besten die <a href="../automatisch-aufladen/">automatische Aufladung</a> ein, damit du sie nicht verlierst.'),
        ('Kann ich die Nummer wieder abgeben?', 'Ja, mit „Nummer freigeben“. Aber Vorsicht: Sie ist dann sofort weg, und du bekommst sie vielleicht nie wieder.'),
        ('Kann ich eine Handynummer nehmen?', 'Für Deutschland standen in unserem Test nur Ortsnummern zur Auswahl.'),
        ('Was ist „A2P / 10DLC“?', 'Das betrifft nur SMS in den USA. Für Deutschland brauchst du es nicht.'),
        ('Dürfen alle im Team die Nummer benutzen?', 'Das entscheidest du. Eine Nummer gilt fürs ganze Konto oder nur für die Personen, denen du sie zuweist.'),
    ],
    weiter=[('web-telefon/', 'Nächster Schritt', 'Im Browser telefonieren'), ('nummer-mitnehmen/', 'Alternative', 'Deine alte Nummer mitnehmen')],
))

ARTIKEL.append(dict(kat_id='posteingang', kat_name='Posteingang', ordner='nummer-mitnehmen', kurz='Deine Nummer mitnehmen',
    seitentitel='Telefonnummer zu condooOS mitnehmen (portieren)',
    titel='Deine <span>Telefonnummer mitnehmen</span> zu condooOS',
    beschreibung='So überträgst du deine bestehende Nummer zu condooOS: prüfen, Angaben machen, Dokumente hochladen und Fehler vermeiden.',
    lead='Deine Kunden kennen deine Nummer, sie steht auf Visitenkarten und bei Google. Du musst sie nicht aufgeben. Du kannst sie zu condooOS mitnehmen, das nennt man „portieren“.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Posteingang', 'Für alle Nutzer'],
    inhalt=[
        ('hinweis', '<b>Kündige deinen alten Anschluss auf keinen Fall vorher.</b> Sonst ist die Nummer weg. Lass ihn laufen, bis die Übertragung fertig ist.'),
        ('schritt', 1, 'Nummer portieren öffnen', f'Klicke links auf {ui("Einstellungen")}, oben auf {ui("Telefonsystem")} und dann auf {ui("Nummer portieren")}.'),
        ('bild', '01-telefonsystem.jpg', 'Knopf Nummer portieren im Telefonsystem', P((953, 96, 162, 40), (814, 15, 120, 32))),
        ('schritt', 2, 'So läuft es ab', 'Oben siehst du die vier Schritte: Zuerst wird geprüft, ob deine Nummer übertragen werden kann. Dann lädst du Dokumente hoch. Dein alter Anbieter prüft alles und nennt ein Datum. An diesem Tag wechselt die Nummer. Das kann Tage oder Wochen dauern.'),
        ('bild', '02-ablauf.jpg', 'Die vier Schritte der Portierung', P((312, 300, 901, 76),)),
        ('schritt', 3, 'Nummer eintragen und prüfen', f'Schreibe deine Nummer mit +49 und <b>ohne die 0</b> der Vorwahl. Aus 0341 55501010 wird +49 341 55501010, aber ohne Leerzeichen. Klicke auf {ui("Portierbarkeit prüfen")}. Hast du mehrere Nummern, kommt jede in eine eigene Zeile.'),
        ('bild', '03-angaben.jpg', 'Nummer eintragen und Portierbarkeit prüfen', P((312, 184, 901, 78), (312, 293, 152, 32))),
        ('schritt', 4, 'Angaben wie auf der Rechnung', 'Nimm die letzte Rechnung deines alten Anbieters zur Hand. Trage den Anbieter, den Namen und die Kundennummer <b>genau so ein, wie sie dort stehen</b>. Steht dort „GmbH“, schreibst du es auch hier.'),
        ('bild', '03-angaben.jpg', 'Anbieter, Name auf der Rechnung und Kontonummer', P((329, 518, 427, 40), (312, 380, 443, 40), (329, 593, 427, 40))),
        ('schritt', 5, 'Adresse und Anfrage erstellen', f'Jetzt kommt die Adresse des Anschlusses, auch wieder wie auf der Rechnung. Bei {ui("Ländercode")} trägst du DE ein. Danach klickst du auf {ui("Portierungsanfrage erstellen")}. Heute kostet das noch nichts. Der Knopf bleibt blass, solange eine Pflichtangabe fehlt.'),
        ('bild', '04-adresse.jpg', 'Adresse des Anschlusses und Knopf Portierungsanfrage erstellen', P((988, 669, 225, 44), (312, 197, 901, 350), (312, 567, 901, 82))),
        ('html', """  <h2>So geht es weiter</h2>
  <p>Deine Anfrage steht jetzt weiter unten bei <b>Ihre Portierungsaufträge</b>. Klicke dort auf <span class="ui">Dokumente hinzufügen</span> und lade zwei Dinge hoch:</p>
  <ul>
    <li><b>Die unterschriebene Vollmacht.</b> Sie heißt oft „LOA“. Damit erlaubst du, dass die Nummer übertragen wird.</li>
    <li><b>Deine letzte Rechnung</b> vom alten Anbieter</li>
  </ul>
  <p>Danach klickst du auf <span class="ui">Portierung einreichen</span>. Den Stand siehst du immer am kleinen Schild:</p>
  <ul>
    <li><b>Details erforderlich:</b> Es fehlt noch etwas von dir.</li>
    <li><b>Beim Anbieter:</b> Dein alter Anbieter prüft gerade.</li>
    <li><b>Termin bestätigt:</b> Das Datum steht fest.</li>
    <li><b>Portiert:</b> Geschafft, die Nummer gehört jetzt zu deinem condooOS-Konto.</li>
    <li><b>Aktion erforderlich:</b> Etwas stimmt nicht. Öffne den Auftrag und lies den Grund.</li>
  </ul>
  <h2>Was kostet es?</h2>
  <p>Beim Beantragen nichts. Ist die Nummer übertragen, werden die ersten zwei Monate aus deinem Wallet bezahlt. Wird die Anfrage abgelehnt, kostet sie nichts. Dein alter Anbieter kann aber eine eigene Gebühr verlangen, frage dort nach.</p>"""),
        ('tipp', 'Ruf vorher kurz bei deinem alten Anbieter an und frage: „Unter welchem Namen und welcher Adresse läuft mein Anschluss?“ Falsche Angaben sind der häufigste Grund für eine Ablehnung.'),
    ],
    faq=[
        ('Bin ich zwischendurch nicht erreichbar?', 'Bis zum Termin läuft alles beim alten Anbieter weiter. Am Tag des Wechsels kann es eine kurze Unterbrechung geben. Lege ihn deshalb nicht auf deinen wichtigsten Tag.'),
        ('Was muss ich am Tag danach tun?', 'Verbinde die Nummer als Kanal und lege fest, wer rangeht. Das steht unter <a href="../telefonnummer-kaufen/">Eine Telefonnummer holen</a>, ab Schritt 5.'),
        ('Verschwindet damit auch mein Internet?', 'Das kann passieren, wenn Telefon und Internet in einem Vertrag stecken. Kläre das unbedingt vorher mit deinem Anbieter.'),
        ('Kann ich die Anfrage abbrechen?', 'Ja, mit „Portierung stornieren“. Steht der Termin schon fest, klappt es aber vielleicht nicht mehr.'),
    ],
    weiter=[('telefonnummer-kaufen/', 'Alternative', 'Eine neue Nummer holen'), ('web-telefon/', 'Danach', 'Im Browser telefonieren')],
))

ARTIKEL.append(dict(kat_id='posteingang', kat_name='Posteingang', ordner='web-telefon', kurz='Im Browser telefonieren',
    seitentitel='Mit dem Web-Telefon direkt aus condooOS anrufen',
    titel='Mit dem <span>Web-Telefon</span> direkt aus condooOS anrufen',
    beschreibung='Kunden anrufen und Anrufe annehmen, ohne extra Telefon: So benutzt du das Web-Telefon in condooOS.',
    lead='Das Web-Telefon steckt in condooOS schon drin. Du brauchst nur ein Mikrofon, am besten ein Headset. Deine Kunden sehen dabei deine Geschäftsnummer und nicht deine private.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Posteingang', 'Für alle Nutzer'],
    inhalt=[
        ('html', """  <p>Du brauchst dafür eine Telefonnummer in condooOS. Noch keine da? Dann lies zuerst <a href="../telefonnummer-kaufen/">Eine Telefonnummer holen</a>. In unserem Beispielkonto gibt es noch keine Nummer, deshalb steht dort „No Number Available“.</p>"""),
        ('schritt', 1, 'Das Web-Telefon öffnen', 'Klicke oben rechts auf den Telefonhörer. Das geht auf jeder Seite. Stört dich das Fenster, ziehst du es an den sechs Punkten oben links an eine andere Stelle.'),
        ('bild', '01-oeffnen.jpg', 'Telefonhörer oben rechts und das geöffnete Web-Telefon', P((1089, 13, 36, 36), (901, 81, 334, 48))),
        ('schritt', 2, 'Nummer wählen und anrufen', f'Bei {ui("Anrufer-ID")} steht die Nummer, die dein Kunde sieht. Tippe seine Nummer über die Tasten ein. Am sichersten ist die Schreibweise mit Ländervorwahl, also +49. Das Plus bekommst du, wenn du die 0 gedrückt hältst. Dann klickst du auf {ui("Anruf starten")}.'),
        ('bild', '02-nummer.jpg', 'Eingetippte Nummer und Knopf Anruf starten', P((925, 651, 275, 52), (925, 225, 275, 40), (925, 281, 275, 80))),
        ('hinweis', '<b>Beim ersten Anruf fragt dein Browser nach dem Mikrofon.</b> Klicke auf „Zulassen“, sonst hört dich niemand.'),
        ('schritt', 3, 'Kontakte direkt anrufen', 'Noch bequemer: Öffne den Reiter ganz rechts. Dort stehen deine Kontakte. Suche den Namen und klicke auf den Hörer daneben. So vertippst du dich nie.'),
        ('bild', '03-kontakte.jpg', 'Kontakte im Web-Telefon mit Hörer zum Anrufen', P((1180, 260, 32, 32), (1149, 135, 81, 46), (912, 197, 312, 37))),
        ('schritt', 4, 'Frühere Anrufe ansehen', 'Hinter der Uhr findest du deinen Verlauf: wen du angerufen hast und wer dich angerufen hat. Am Anfang ist er noch leer.'),
        ('bild', '04-verlauf.jpg', 'Anrufverlauf im Web-Telefon', P((1068, 135, 81, 46),)),
        ('html', """  <h2>Anrufe annehmen</h2>
  <p>Ruft jemand deine Nummer an, erscheint <b>Eingehender Anruf</b> mit den Knöpfen <span class="ui">Annehmen</span> und <span class="ui">Ablehnen</span>. Dafür muss condooOS in deinem Browser geöffnet sein, und die Nummer muss dir zugewiesen sein.</p>
  <h2>Während des Gesprächs</h2>
  <ul>
    <li><b>Stummschalten:</b> Dein Gegenüber hört dich nicht, zum Beispiel wenn es bei dir laut wird.</li>
    <li><b>Audioausgabe:</b> Wechselt zwischen Lautsprecher und Headset.</li>
    <li><b>Kontaktnotizen:</b> Schreibe gleich mit, was ihr besprecht. Die Notiz steht danach beim Kontakt.</li>
  </ul>"""),
        ('tipp', 'Nimm ein Headset mit Kabel und eine gute Internetverbindung. Damit klingst du klar und deutlich, und es gibt kein Echo.'),
    ],
    faq=[
        ('Es steht „No Number Available“.', 'Dein Konto hat noch keine Telefonnummer, oder sie ist dir nicht zugewiesen. Mehr dazu unter <a href="../telefonnummer-kaufen/">Eine Telefonnummer holen</a>.'),
        ('Man hört mich nicht.', 'Klicke in der Adresszeile des Browsers auf das Schloss oder Regler-Symbol und erlaube das Mikrofon. Schau auch, ob du dich stummgeschaltet hast.'),
        ('Was kostet ein Anruf?', 'Gespräche werden pro Minute aus deinem Wallet bezahlt. Die Preise findest du in der <a href="../kosten-erklaert/">Preisliste</a>.'),
        ('Was passiert mit verpassten Anrufen?', 'Lass condooOS <a href="../anruf-verpasst/">automatisch reagieren</a>, damit kein Kunde verloren geht.'),
        ('Darf ich damit den Notruf wählen?', 'Verlass dich darauf nicht. Nimm für 110 und 112 immer dein normales Telefon.'),
    ],
    weiter=[('power-dialer/', 'Viele Anrufe?', 'Mit dem Power-Dialer eine Liste abtelefonieren'), ('anruf-verpasst/', 'Automatisch', 'Auf verpasste Anrufe reagieren')],
))

ARTIKEL.append(dict(kat_id='posteingang', kat_name='Posteingang', ordner='power-dialer', kurz='Eine Liste abtelefonieren',
    seitentitel='Power-Dialer: viele Kontakte nacheinander anrufen – condooOS',
    titel='Mit dem <span>Power-Dialer</span> eine Liste abtelefonieren',
    beschreibung='Kontakte auswählen, an den Dialer senden und nacheinander anrufen: So sparst du dir in condooOS das ständige Suchen und Tippen.',
    lead='Zehn Interessenten zurückrufen, und nach jedem Gespräch wieder die nächste Nummer suchen? Der Power-Dialer legt alle in eine Warteschlange, und du rufst einen nach dem anderen an.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Posteingang', 'Für alle Nutzer'],
    inhalt=[
        ('hinweis', '<b>Rufe nur Menschen an, die das möchten.</b> Werbeanrufe bei Privatpersonen sind in Deutschland ohne vorherige ausdrückliche Zustimmung verboten, und es drohen hohe Bußgelder. Rückrufe auf Anfragen sind kein Problem.'),
        ('schritt', 1, 'Kontakte auswählen', f'Öffne {ui("Kontakte")} und setze links Häkchen bei allen, die du anrufen möchtest. Achte darauf, dass eine Telefonnummer eingetragen ist. Dann klickst du auf {ui("Massenaktionen")}.'),
        ('bild', '01-auswaehlen.jpg', 'Drei ausgewählte Kontakte in der Kontaktliste', P((722, 193, 189, 40), (298, 300, 940, 137))),
        ('schritt', 2, 'An den Dialer senden', f'Im Menü klickst du auf {ui("Zum Dialer senden")}. Pass auf, dass du nicht auf „Löschen“ direkt darunter kommst.'),
        ('bild', '02-senden.jpg', 'Menü Massenaktionen mit Zum Dialer senden', P((712, 499, 212, 31),)),
        ('schritt', 3, 'Der Reihe nach anrufen', f'Das Web-Telefon öffnet sich mit deiner Warteschlange. Oben steht, bei wem du gerade bist, hier 1 von 3. Mit {ui("Jetzt anrufen")} startest du das Gespräch. Mit dem Pfeil rechts gehst du zum nächsten Kontakt.'),
        ('bild', '03-warteschlange.jpg', 'Warteschlange im Power-Dialer mit dem ersten Kontakt', P((950, 387, 180, 48), (1154, 273, 32, 32), (1044, 273, 50, 34))),
        ('schritt', 4, 'Den Modus wählen', 'Unten stellst du den Dialer-Modus ein. „Klicken zum Anrufen“ heißt: Du startest jeden Anruf selbst. Bei „Auto-Wahl“ ruft condooOS nach einer kurzen Pause von selbst den nächsten an. Die Länge der Pause bestimmst du. Fang mit dem Klicken an, damit du in Ruhe Notizen machen kannst.'),
        ('bild', '03-warteschlange.jpg', 'Dialer-Modus unter der Warteschlange', P((926, 477, 285, 73),)),
        ('html', """  <h2>So wird deine Telefonstunde gut</h2>
  <ul>
    <li><b>Kleine Listen:</b> 10 bis 15 Kontakte sind genug für eine Stunde.</li>
    <li><b>Ein Ziel pro Liste:</b> zum Beispiel „Termin für ein Erstgespräch ausmachen“.</li>
    <li><b>Kurzer Einstieg:</b> „Hallo Frau Vogt, hier ist Lena von der Praxis Sonnenhof. Sie hatten uns wegen des Workshops geschrieben. Passt es gerade?“</li>
    <li><b>Gleich notieren:</b> Schreibe das Ergebnis sofort beim Kontakt auf, sonst vergisst du es beim nächsten Gespräch.</li>
  </ul>"""),
        ('tipp', 'Lege eine <a href="../smart-listen/">Smart-Liste</a> an, zum Beispiel mit allen, die den Tag „Rückruf“ haben. Dann hast du deine Anrufliste jeden Morgen mit einem Klick fertig.'),
    ],
    faq=[
        ('„Jetzt anrufen“ macht nichts.', 'Du brauchst eine eigene Nummer in condooOS, siehe <a href="../telefonnummer-kaufen/">Eine Telefonnummer holen</a>.'),
        ('Ein Kontakt hat keine Nummer.', 'Trage sie beim Kontakt nach oder springe mit dem Pfeil zum nächsten.'),
        ('Wie leere ich die Warteschlange?', 'Klicke auf das Symbol rechts neben „Jetzt anrufen“. Deine Kontakte bleiben natürlich erhalten.'),
        ('Rufen mehrere Leitungen gleichzeitig an?', 'Nein. Es wird immer nur eine Person angerufen. So bist du bei jedem Gespräch wirklich da.'),
    ],
    weiter=[('web-telefon/', 'Grundlagen', 'Im Browser telefonieren'), ('sammelaktionen/', 'Mehr mit Häkchen', 'Viele Kontakte auf einmal bearbeiten')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
