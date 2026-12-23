"""Einstellungen: Contact Matching, Punkte, Team, Telefonmenü, Anrufverlauf, Telefon-Schnellaktionen, Wunschliste, Tracking, Postfach."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

K = dict(kat_id='konto', kat_name='Einstellungen')

ARTIKEL.append(dict(K, ordner='kontaktabgleich', kurz='Kontaktabgleich einstellen',
    seitentitel='Contact Matching in condooOS: Kontaktabgleich richtig einstellen',
    titel='Contact Matching: den <span>Kontaktabgleich</span> einstellen',
    beschreibung='Contact Matching einfach erklärt: So legst du in condooOS fest, wann ein neuer Eintrag zu einem vorhandenen Kontakt gehört und was dann passiert.',
    lead='Eine Kundin füllt dein Formular aus, bucht später einen Termin und schreibt dir dann noch per WhatsApp. Ist das eine Person oder sind es drei? Genau das entscheidet der Kontaktabgleich.',
    pills=pills(6, 'Einstellungen'),
    inhalt=[
        ('html', """  <h2>Was macht Contact Matching?</h2>
  <p>Jedes Mal, wenn ein Kontakt hereinkommt, vergleicht condooOS ihn mit deiner Kontaktliste. Stimmt zum Beispiel die E-Mail-Adresse überein, ist es dieselbe Person. Dann wird kein zweiter Eintrag angelegt, sondern der vorhandene ergänzt. Von Haus aus ist das schon sinnvoll eingestellt. Du musst hier also nichts ändern, damit es funktioniert.</p>"""),
        ('schritt', 1, 'Contact Matching öffnen', f'Öffne die {ui("Einstellungen")} und fahre oben mit der Maus auf {ui("Daten & Inhalte")}. Klicke auf {ui("Contact Matching")}.'),
        ('bild', '01-menue.jpg', 'Menü Daten und Inhalte mit dem Punkt Contact Matching', P((695, 153, 239, 35), (686, 15, 125, 32))),
        ('schritt', 2, 'Die Liste verstehen', 'Jede Zeile ist ein Weg, auf dem Kontakte zu dir kommen: Formulare, E-Mails, WhatsApp, Kalenderbuchungen, CSV-Importe und viele mehr. Daneben steht, was bei einem Treffer passiert und welche Felder verglichen werden. Ganz oben steht die Standardregel für alle Wege ohne eigene Regel.'),
        ('bild', '02-liste.jpg', 'Liste aller Wege mit ihrer Abgleichregel', P((288, 312, 950, 39), (288, 273, 950, 39), (1030, 96, 208, 40))),
        ('schritt', 3, 'Eine Zeile öffnen', 'Klicke auf den Weg, den du ändern möchtest, zum Beispiel „Formularübermittlungen“. Rechts öffnet sich die Regel. Sie gilt nur für diesen einen Weg.'),
        ('bild', '03-regel.jpg', 'Geöffnete Regel für Formularübermittlungen', P((760, 397, 469, 40), (1125, 497, 104, 26), (760, 535, 469, 40))),
        ('schritt', 4, 'Festlegen, was bei einem Treffer passiert', f'Unter {ui("Was tun, wenn ein Kontakt übereinstimmt")} hast du drei Möglichkeiten. Der Standard „Mit älterem vorhandenem Kontakt zusammenführen“ passt fast immer.'),
        ('bild', '04-auswahl.jpg', 'Drei Möglichkeiten bei einem Treffer', P((760, 448, 469, 34), (760, 482, 469, 66))),
        ('html', """  <h2>Die drei Möglichkeiten im Vergleich</h2>
  <ul>
    <li><b>Mit älterem Kontakt zusammenführen (Standard):</b> Die neuen Angaben landen beim ältesten passenden Kontakt. Der ganze Verlauf bleibt an einer Stelle.</li>
    <li><b>Alle älteren löschen und neuere behalten:</b> Der neue Eintrag bleibt, die alten werden in ihn übernommen und danach gelöscht.</li>
    <li><b>Nichts tun:</b> Es entsteht immer ein neuer Kontakt, auch wenn es die Person schon gibt. So bekommst du doppelte Einträge.</li>
  </ul>"""),
        ('schritt', 5, 'Felder wählen: UND oder ODER', f'Bei {ui("Abgleichskriterien")} steht, was verglichen wird, meist E-Mail und Telefon. „ODER“ heißt: Eines von beiden muss gleich sein. „UND“ heißt: Beides muss gleich sein. Mit dem Papierkorb nimmst du ein Feld heraus. Klicke zum Schluss auf {ui("Speichern")}.'),
        ('bild', '03-regel.jpg', 'Abgleichskriterien mit UND und ODER und Knopf Speichern', P((1125, 497, 104, 26), (760, 535, 469, 40), (1140, 656, 108, 32))),
        ('html', """  <h2>Ein Beispiel</h2>
  <p>Familie Vogt teilt sich eine Telefonnummer. Mutter und Sohn melden sich beide an, jeder mit eigener E-Mail-Adresse.</p>
  <ul>
    <li><b>Mit ODER</b> werden beide zu einem Kontakt, denn die Telefonnummer ist gleich.</li>
    <li><b>Mit UND</b> bleiben es zwei Kontakte, denn die E-Mail-Adressen sind verschieden.</li>
  </ul>
  <p>Hast du viele Familien oder Firmen mit einer gemeinsamen Nummer? Dann vergleiche am besten nur die E-Mail-Adresse.</p>"""),
        ('hinweis', '<b>Vergleiche nie nur den Namen.</b> Zwei Menschen können gleich heißen. Dann würden fremde Daten vermischt, und das bekommst du kaum wieder auseinander.'),
        ('tipp', f'Du hast dich vertan? Öffne die Zeile und klicke unten auf {ui("Konto-Standard verwenden")}. Danach gilt für diesen Weg wieder die Standardregel.'),
    ],
    faq=[
        ('Werden doppelte Kontakte von früher jetzt auch zusammengeführt?', 'Der Abgleich greift, wenn ein Kontakt hereinkommt. Alte doppelte Einträge räumt er nicht rückwirkend auf.'),
        ('Kann eine Automatisierung eine eigene Regel haben?', 'Ja, mit dem Schritt „Kontakte zusammenführen“. Er hat immer Vorrang vor dieser Seite. Wie das geht, steht in <a href="../doppelte-kontakte/">Doppelte Kontakte automatisch zusammenführen</a>.'),
        ('Muss ich alle Zeilen einzeln einstellen?', 'Nein. Ändere nur, was bei dir wirklich anders sein soll.'),
        ('Warum steht bei WhatsApp zuerst das Telefon?', 'Weil dort die Nummer bekannt ist und oft keine E-Mail-Adresse.'),
    ],
    weiter=[('doppelte-kontakte/', 'Passt dazu', 'Doppelte Kontakte automatisch zusammenführen'), ('kontakte-importieren/', 'Auch hilfreich', 'Kontakte importieren')],
))

ARTIKEL.append(dict(K, ordner='kontakt-punkte', kurz='Punkte für Kontakte',
    seitentitel='Qualitätswert und Engagement-Wert in condooOS einstellen',
    titel='<span>Qualitätswert und Engagement-Wert</span> einstellen',
    beschreibung='Was bedeuten Qualitätswert und Engagement-Wert bei deinen Kontakten? So schaltest du die Punkte in condooOS ein und legst die Grenzen fest.',
    lead='Bei jedem Kontakt kann condooOS zwei Punktzahlen führen. Die eine zeigt, wie gut jemand zu dir passt. Die andere zeigt, wie aktiv jemand gerade ist. Hier stellst du beides ein.',
    pills=pills(4, 'Einstellungen'),
    inhalt=[
        ('html', """  <h2>Zwei Werte, zwei Fragen</h2>
  <ul>
    <li><b>Qualitätswert:</b> Passt diese Person zu meinem Angebot? Das hängt von festen Angaben ab, zum Beispiel Branche, Firmengröße oder Beruf.</li>
    <li><b>Engagement-Wert:</b> Interessiert sie sich gerade? Das hängt davon ab, was sie tut, zum Beispiel E-Mails öffnen, Links anklicken oder ein Formular ausfüllen.</li>
  </ul>
  <p>Am liebsten rufst du Menschen an, bei denen beide Werte hoch sind.</p>"""),
        ('schritt', 1, 'Die Seite öffnen', f'Öffne die {ui("Einstellungen")}, fahre oben auf {ui("Daten & Inhalte")} und klicke auf {ui("Kontakte")}.'),
        ('bild', '01-menue.jpg', 'Menü Daten und Inhalte mit dem Punkt Kontakte', P((695, 113, 239, 36), (686, 15, 125, 32))),
        ('schritt', 2, 'Werte ein- oder ausschalten', 'Links steht der Qualitätswert, rechts der Engagement-Wert. Mit dem Schalter oben in jedem Kasten schaltest du ihn ein oder aus. Brauchst du nur einen von beiden, lässt du den anderen einfach aus.'),
        ('bild', '02-werte.jpg', 'Schalter für Qualitätswert und Engagement-Wert', P((707, 176, 32, 18), (1200, 176, 32, 18))),
        ('schritt', 3, 'Die Grenzen festlegen', f'Bei {ui("Min. Punktzahl")} und {ui("Max. Punktzahl")} trägst du ein, wie niedrig und wie hoch ein Wert sein darf. 1 bis 100 ist ein guter Rahmen, denn das versteht jeder im Team sofort.'),
        ('bild', '02-werte.jpg', 'Felder für die kleinste und größte Punktzahl', P((312, 316, 427, 40), (805, 316, 419, 40))),
        ('schritt', 4, 'Speichern', f'Klicke oben rechts auf {ui("Änderungen speichern")}.'),
        ('bild', '02-werte.jpg', 'Knopf Änderungen speichern', P((1067, 86, 182, 40),)),
        ('hinweis', '<b>Die Punkte vergibst du mit einer Automatisierung.</b> Diese Seite legt nur den Rahmen fest. Wer wofür wie viele Punkte bekommt, bestimmst du selbst: <a href="../kontakte-bewerten/">Kontakte automatisch mit Punkten bewerten</a>.'),
        ('html', """  <h2>Ein einfacher Start</h2>
  <ul>
    <li><b>Anfrage über das Formular:</b> 10 Punkte Engagement</li>
    <li><b>Termin gebucht:</b> 20 Punkte Engagement</li>
    <li><b>Arbeitet in deiner Wunschbranche:</b> 30 Punkte Qualität</li>
    <li><b>Termin ohne Absage verpasst:</b> 10 Punkte Engagement abziehen</li>
  </ul>"""),
        ('tipp', 'Speichere dir einen Filter „Engagement-Wert ab 30“ als <a href="../smart-listen/">Smart-Liste</a>. Dann siehst du jeden Morgen, wen du zuerst anrufst.'),
    ],
    faq=[
        ('Muss ich die Punkte nutzen?', 'Nein. Hast du nur wenige Kontakte, brauchst du sie nicht.'),
        ('Wo sehe ich die Punkte?', 'Beim Kontakt und in der Kontaktliste. Dort kannst du auch danach filtern.'),
        ('Zählt condooOS die Punkte von allein?', 'Du sagst mit einer Automatisierung, wofür es Punkte gibt. Danach läuft es von selbst.'),
    ],
    weiter=[('kontakte-bewerten/', 'Nächster Schritt', 'Kontakte automatisch mit Punkten bewerten'), ('smart-listen/', 'Passt dazu', 'Smart-Listen nutzen')],
))

ARTIKEL.append(dict(K, ordner='mitarbeiter-verwalten', kurz='Teammitglieder verwalten',
    seitentitel='Teammitglieder in condooOS verwalten: Rolle ändern, Profil ansehen, entfernen',
    titel='<span>Teammitglieder</span> verwalten',
    beschreibung='Rolle ändern, Profil ansehen und Zugang wieder entziehen: So verwaltest du dein Team in condooOS.',
    lead='Eine Kollegin übernimmt neue Aufgaben, eine Aushilfe hört auf? In der Teamverwaltung passt du Zugänge an, ohne lange zu suchen.',
    pills=['⏱ ca. 4 Minuten', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        ('schritt', 1, 'Die Teamverwaltung öffnen', f'Klicke links ganz unten auf {ui("Einstellungen")}. Du landest direkt bei {ui("Benutzer & Zugriff")} in der Teamverwaltung. Hier stehen alle, die Zugang zu deinem Konto haben.'),
        ('bild', '01-team.jpg', 'Teamverwaltung mit einem Mitglied', P((288, 257, 960, 48), (343, 15, 144, 32))),
        ('schritt', 2, 'Die Rolle ändern', 'Klicke in der Spalte „Rolle“ auf die jetzige Rolle und wähle eine andere aus. Die Rolle bestimmt, was jemand sehen und tun darf. Welche Rechte dahinterstecken, zeigt <a href="../rollen-rechte/">Rollen und Rechte festlegen</a>.'),
        ('bild', '01-team.jpg', 'Auswahl der Rolle in der Zeile des Mitglieds', P((585, 268, 148, 28),)),
        ('schritt', 3, 'Das Profil ansehen', 'Klicke rechts in der Zeile auf das kleine Personen-Symbol. Das Profil öffnet sich. Unter „Schnellstart“ siehst du, welche Einführungsschritte die Person schon erledigt hat. Unter „Formulare“ findest du ihre ausgefüllten Formulare.'),
        ('bild', '02-profil.jpg', 'Profil eines Teammitglieds mit drei Reitern', P((764, 299, 492, 40), (861, 226, 116, 24))),
        ('schritt', 4, 'Zeitprotokolle lesen', f'Der Reiter {ui("Zeitprotokolle")} listet die aufgezeichneten Zeiten dieser Person auf, mit Datum, Uhrzeit und Dauer.'),
        ('bild', '03-zeiten.jpg', 'Zeitprotokolle eines Teammitglieds', P((1084, 305, 156, 28), (765, 363, 480, 236))),
        ('html', """  <h2>Jemand verlässt das Team</h2>
  <ol>
    <li><b>Aufgaben übergeben:</b> Weise offene Kontakte, Deals und Termine jemand anderem zu.</li>
    <li><b>Zugang entfernen:</b> Entferne die Person in der Teamverwaltung mit „Mitglied entfernen“ in ihrer Zeile. Mach das gleich am letzten Arbeitstag.</li>
    <li><b>Gemeinsame Passwörter ändern,</b> falls sie welche kannte, zum Beispiel für euer E-Mail-Postfach.</li>
  </ol>
  <p>In unserem Beispielkonto gibt es nur einen Admin. Bei ihm ist der Knopf zum Entfernen nicht zu sehen.</p>"""),
        ('hinweis', '<b>Gib jeder Person einen eigenen Zugang.</b> Teilt ihr euch einen, sieht niemand mehr, wer was geändert hat. Außerdem müsstest du bei jedem Wechsel das Passwort für alle ändern.'),
        ('tipp', 'Schau zweimal im Jahr in diese Liste. Oft stehen dort noch Zugänge von Menschen, die längst nicht mehr bei dir arbeiten.'),
    ],
    faq=[
        ('Wie lade ich jemanden neu ein?', f'Mit {ui("Neues Teammitglied")} oben rechts. Schritt für Schritt steht das in <a href="../team-einladen/">Team einladen</a>.'),
        ('Dürfen Mitarbeiter ihre Zeitprotokolle kennen?', 'Sag deinem Team offen, was aufgezeichnet wird. In Deutschland hat ein Betriebsrat hier meist mitzureden. Frag im Zweifel jemanden, der sich mit Arbeitsrecht auskennt.'),
        ('Wo sehe ich, was jemand geändert hat?', 'In den <a href="../audit-protokolle/">Audit-Protokollen</a>.'),
        ('Ich kann die Rolle nicht ändern.', 'Das dürfen nur Admins oder Personen, deren Rolle das ausdrücklich erlaubt.'),
    ],
    weiter=[('rollen-rechte/', 'Passt dazu', 'Rollen und Rechte festlegen'), ('team-einladen/', 'Grundlage', 'Team einladen')],
))

ARTIKEL.append(dict(K, ordner='telefonmenue', kurz='Telefonmenü bauen',
    seitentitel='Telefonmenü (IVR) in condooOS bauen: „Drücken Sie die 1“',
    titel='Ein <span>Telefonmenü</span> bauen: „Drücken Sie die 1“',
    beschreibung='Anrufer begrüßen, Tasten belegen, weiterleiten und Nachrichten aufnehmen: So baust du in condooOS ein Telefonmenü (IVR).',
    lead='„Für einen Termin drücken Sie die 1.“ So ein Menü klingt nach großer Firma, dabei baust du es in wenigen Minuten selbst. In condooOS heißt es IVR und ist eine ganz normale Automatisierung.',
    pills=pills(10, 'Telefonsystem'),
    inhalt=[
        ('html', """  <h2>Das bauen wir</h2>
  <ul>
    <li>Jemand ruft an und hört eine Begrüßung.</li>
    <li><b>Taste 1:</b> Der Anruf geht an die Praxis weiter.</li>
    <li><b>Taste 2:</b> Eine Nachricht wird aufgenommen.</li>
    <li><b>Keine Taste:</b> Auch dann kann man eine Nachricht hinterlassen.</li>
  </ul>
  <p>Du brauchst dafür eine eigene <a href="../telefonnummer-kaufen/">Telefonnummer in condooOS</a>. Vorbereiten kannst du das Menü auch schon ohne.</p>"""),
        ('schritt', 1, 'Auslöser: Eingehender Anruf', f'Lege unter {ui("Automatisierungen")} eine neue Automatisierung an. Suche links bei {ui("Auslöser")} nach „Anruf“ und klicke auf {ui("Eingehender Anruf")}. Hast du mehrere Nummern, wählst du rechts aus, für welche das Menü gilt. Lässt du es leer, gilt es für alle.'),
        ('bild', '01-ausloeser.jpg', 'Auslöser Eingehender Anruf', P((16, 276, 287, 42),)),
        ('schritt', 2, 'Begrüßung und Tasten', f'Wechsle auf {ui("Aktionen")}, suche „IVR“ und klicke auf {ui("IVR-Menü abspielen")}. Schreibe bei {ui("Menütext")}, was der Anrufer hören soll. condooOS liest den Text vor. Mit dem Plus fügst du Tasten hinzu und gibst jeder einen kurzen Namen.'),
        ('bild', '02-menue.jpg', 'Menütext und zwei belegte Tasten', P((925, 250, 320, 96), (925, 398, 320, 65), (925, 471, 320, 65), (1217, 362, 28, 28))),
        ('html', """  <h2>So klingt ein guter Menütext</h2>
  <p><i>„Willkommen bei der Praxis Sonnenhof. Für einen Termin drücken Sie die 1. Für eine Nachricht drücken Sie die 2.“</i></p>
  <ul>
    <li><b>Erst der Wunsch, dann die Taste.</b> So muss sich niemand die Zahl merken.</li>
    <li><b>Höchstens vier Tasten.</b> Mehr behält keiner im Kopf.</li>
    <li><b>Das Häufigste zuerst.</b></li>
  </ul>"""),
        ('schritt', 3, 'Wartezeit und Stimme', f'Weiter unten legst du bei {ui("Zeitüberschreitung")} fest, wie viele Sekunden condooOS auf eine Taste wartet. 8 bis 10 sind angenehm. Daneben wählst du die Stimme aus. Dann {ui("Speichern")}.'),
        ('bild', '03-stimme.jpg', 'Wartezeit und Stimme unter den Tasten', P((925, 556, 200, 66), (1094, 664, 170, 40))),
        ('schritt', 4, 'Taste 1: Anruf weiterleiten', f'Füge {ui("Anruf weiterleiten")} hinzu. Trage die Nummer mit +49 und ohne die erste 0 ein, zum Beispiel +49341… für Leipzig. Bei {ui("Zeitüberschreitung")} steht, wie lange es klingelt, hier 20 Sekunden. Die Anrufer-ID lässt du leer.'),
        ('bild', '04-weiterleiten.jpg', 'Anruf weiterleiten mit Zielnummer und Klingelzeit', P((925, 250, 331, 40), (1096, 330, 160, 40), (16, 460, 287, 42))),
        ('schritt', 5, 'Taste 2: Nachricht aufnehmen', f'Füge {ui("Voicemail")} hinzu und schreibe eine kurze Ansage. Bei {ui("Max. Länge")} sind 120 Sekunden genug. Setze das Häkchen bei {ui("Transkribieren")}, dann soll die Nachricht zusätzlich als Text ankommen.'),
        ('bild', '05-voicemail.jpg', 'Voicemail mit Ansage, Länge und Häkchen bei Transkribieren', P((925, 294, 331, 96), (925, 430, 160, 40), (1096, 441, 130, 18))),
        ('schritt', 6, 'Alles verbinden', 'Ziehe eine Linie vom Anruf zum Menü. Unten am Menü hat jede Taste einen eigenen Punkt. Ziehe von „1“ zum Weiterleiten und von „2“ zur Voicemail. Wichtig ist auch der Punkt „Standard“: Er greift, wenn niemand eine Taste drückt. Verbinde ihn ebenfalls mit der Voicemail.'),
        ('bild', '06-verbinden.jpg', 'Fertig verbundenes Telefonmenü', P((531, 437, 260, 42), (633, 187, 75, 76), (400, 569, 20, 20), (860, 562, 20, 20))),
        ('schritt', 7, 'Speichern und live schalten', f'Klicke oben rechts auf den Pfeil neben dem Speichern-Symbol. Mit {ui("Als Entwurf speichern")} passiert noch nichts. Mit {ui("Save & Publish Live")} geht dein Menü ans Netz.'),
        ('bild', '07-live.jpg', 'Als Entwurf speichern oder live schalten', P((1016, 104, 248, 46), (1016, 58, 248, 44))),
        ('hinweis', '<b>Rufe dich vor dem Start selbst an.</b> Probiere jede Taste aus und auch, was passiert, wenn du nichts drückst. Achte darauf, ob die Stimme deinen Text gut ausspricht. Klingt ein Wort seltsam, schreibe es so, wie man es spricht.'),
        ('html', """  <h2>Diese Bausteine gibt es außerdem</h2>
  <ul>
    <li><b>Text ansagen:</b> liest einen Text vor, zum Beispiel deine Öffnungszeiten.</li>
    <li><b>Audio abspielen:</b> spielt eine eigene Aufnahme ab. Deine echte Stimme klingt immer am nettesten.</li>
    <li><b>Zifferneingabe:</b> fragt eine längere Zahl ab, zum Beispiel eine Kundennummer.</li>
    <li><b>Auflegen:</b> beendet den Anruf.</li>
  </ul>"""),
        ('tipp', 'Hänge an die Voicemail den Schritt „Benachrichtigung senden“. Dann weiß dein Team sofort, dass jemand auf einen Rückruf wartet.'),
    ],
    faq=[
        ('Was ist mit dem Ausgang „Nächste“?', 'Den brauchst du hier nicht. Er stammt aus einer älteren Bauweise ohne eigene Tasten-Ausgänge.'),
        ('Ein Kasten ist rot umrandet.', 'Dann ist er noch nicht mit dem eingehenden Anruf verbunden. Sobald die Linien stimmen, verschwindet das Rot.'),
        ('Geht statt des Menüs auch ein KI-Agent ran?', 'Ja, siehe <a href="../ki-agent-stimme/">KI-Agent mit Stimme</a>. Hast du beides eingerichtet, hat die Automatisierung Vorrang.'),
        ('Kostet die Weiterleitung etwas?', 'Ja, Gespräche werden pro Minute abgerechnet, auch weitergeleitete. Die Preise findest du auf <a href="https://condoo.io/gebuehren" target="_blank" rel="noopener">condoo.io/gebuehren</a>.'),
        ('Darf ich Nachrichten aufnehmen?', 'Bei einer Voicemail weiß der Anrufer, dass er eine Nachricht hinterlässt. Nimm trotzdem einen Satz dazu in deine Datenschutzerklärung auf.'),
    ],
    weiter=[('anruf-verpasst/', 'Passt dazu', 'Nach einem verpassten Anruf eine SMS senden'), ('telefonnummer-kaufen/', 'Grundlage', 'Eine Telefonnummer holen')],
))

ARTIKEL.append(dict(K, ordner='anrufverlauf', kurz='Anrufverlauf & Aufzeichnung',
    seitentitel='Anrufverlauf in condooOS: Anrufe, Aufnahmen und Transkripte finden',
    titel='Der <span>Anrufverlauf</span>: Anrufe, Aufnahmen, Transkripte',
    beschreibung='Wer hat wann angerufen, wie lange und mit welchem Ergebnis? So liest du den Anrufverlauf in condooOS und schaltest Aufzeichnungen richtig ein.',
    lead='Wer hat gestern angerufen? Und was wurde besprochen? Der Anrufverlauf sammelt alle Telefonate deines Kontos an einer Stelle.',
    pills=pills(4, 'Telefonsystem'),
    inhalt=[
        ('schritt', 1, 'Den Anrufverlauf öffnen', f'Öffne die {ui("Einstellungen")}, fahre oben mit der Maus auf {ui("Telefonsystem")} und klicke auf {ui("Anrufverlauf")}.'),
        ('bild', '01-menue.jpg', 'Menü Telefonsystem mit dem Punkt Anrufverlauf', P((822, 153, 239, 35), (814, 15, 121, 32))),
        ('schritt', 2, 'Die Spalten lesen', 'Jede Zeile ist ein Anruf. Du siehst das Datum, die Richtung, wer wen angerufen hat, die Dauer und den Status. Im Beispiel ist die Liste noch leer, weil noch niemand telefoniert hat.'),
        ('bild', '02-liste.jpg', 'Spalten im Anrufverlauf', P((288, 141, 680, 40),)),
        ('html', """  <h2>Das steht in den Spalten</h2>
  <ul>
    <li><b>Richtung:</b> eingehend (jemand hat dich angerufen) oder ausgehend (du hast angerufen)</li>
    <li><b>Von / An:</b> die beiden Telefonnummern</li>
    <li><b>Dauer:</b> wie lange gesprochen wurde. Danach richten sich auch die Kosten.</li>
    <li><b>Status:</b> zum Beispiel, ob der Anruf angenommen wurde</li>
  </ul>"""),
        ('schritt', 3, 'Aufnahme und Transkript', f'Ganz rechts findest du die {ui("Aufnahme")} zum Anhören und das {ui("Transkript")}, also das Gespräch als Text. Beides gibt es nur, wenn du die Aufzeichnung für deine Nummer eingeschaltet hast.'),
        ('bild', '02-liste.jpg', 'Spalten Aufnahme und Transkript', P((972, 141, 276, 40),)),
        ('schritt', 4, 'Aufzeichnung ein- oder ausschalten', f'Öffne im Telefonsystem {ui("Meine Nummern")} und klicke auf deine Nummer. Dort findest du den Schalter {ui("Anrufaufzeichnung")}. Er gilt immer nur für diese eine Nummer.'),
        ('bild', '01-menue.jpg', 'Menüpunkt Meine Nummern im Telefonsystem', P((822, 74, 239, 35),)),
        ('hinweis', '<b>Gespräche aufnehmen ist in Deutschland nur mit Zustimmung erlaubt.</b> Dein Gegenüber muss vor der Aufnahme Ja sagen. Heimliche Aufnahmen sind strafbar (§ 201 StGB). Lass die Aufzeichnung im Zweifel ausgeschaltet.'),
        ('html', """  <h2>So fragst du richtig</h2>
  <p><i>„Ich würde unser Gespräch gern aufnehmen, damit ich nichts vergesse. Ist das für Sie in Ordnung?“</i></p>
  <p>Sagt die Person Nein, darfst du nicht aufnehmen. Schreibe die Aufzeichnung auch in deine Datenschutzerklärung.</p>"""),
        ('tipp', 'Schreibe nach jedem Gespräch zwei Sätze als Notiz zum Kontakt. Das geht schneller als jede Aufnahme, und dein Team ist sofort im Bilde.'),
    ],
    faq=[
        ('Wo sehe ich nur die Anrufe von einem Kunden?', 'Öffne den Kontakt. Dort findest du den Verlauf mit dieser Person.'),
        ('Gibt es den Verlauf auch im Web-Telefon?', 'Ja, hinter dem Uhr-Symbol. Dort rufst du auch gleich zurück. Siehe <a href="../web-telefon/">Im Browser telefonieren</a>.'),
        ('Bei einem Anruf fehlt die Aufnahme.', 'Dann war die Aufzeichnung für diese Nummer zu dem Zeitpunkt aus. Nachträglich geht das nicht.'),
        ('Wie reagiere ich automatisch auf verpasste Anrufe?', 'Zum Beispiel mit einer SMS: <a href="../anruf-verpasst/">Nach einem verpassten Anruf automatisch eine SMS senden</a>.'),
    ],
    weiter=[('web-telefon/', 'Passt dazu', 'Im Browser telefonieren'), ('anruf-verpasst/', 'Automatisch', 'Auf verpasste Anrufe reagieren')],
))

ARTIKEL.append(dict(K, ordner='telefon-schnellaktionen', kurz='Schnellaktionen im Web-Telefon',
    seitentitel='Schnellaktionen im Web-Telefon von condooOS einrichten',
    titel='<span>Schnellaktionen</span> im Web-Telefon',
    beschreibung='Eigene Knöpfe im Web-Telefon: So schickst du deinem Kunden schon während des Gesprächs ein Formular oder setzt einen Tag.',
    lead='„Ich schicke Ihnen das Formular gleich zu.“ Mit einem eigenen Knopf im Web-Telefon erledigst du das noch während des Gesprächs.',
    pills=pills(5, 'Telefonsystem'),
    inhalt=[
        ('schritt', 1, 'Schnellaktionen öffnen', f'Öffne die {ui("Einstellungen")}, fahre oben auf {ui("Telefonsystem")} und klicke auf {ui("Schnellaktionen")}. Klicke dort auf {ui("Aktionsschaltfläche hinzufügen")}.'),
        ('bild', '01-menue.jpg', 'Menü Telefonsystem mit dem Punkt Schnellaktionen', P((822, 193, 239, 35), (814, 15, 121, 32))),
        ('schritt', 2, 'Name und Symbol wählen', 'Gib dem Knopf einen Namen, hier „Formular schicken“. Im Telefon siehst du später nur das Symbol. Wähle also eines, das du sofort erkennst. Die Farben kannst du ebenfalls ändern.'),
        ('bild', '02-name.jpg', 'Name, Symbol und Farben der Schnellaktion', P((764, 211, 481, 40), (764, 297, 232, 40), (1105, 285, 48, 48))),
        ('schritt', 3, 'Festlegen, was passiert', f'Bei {ui("Aktionstyp")} wählst du „Open Form“ und darunter dein Formular aus. Klicke auf {ui("Aktion speichern")}.'),
        ('bild', '03-aktion.jpg', 'Aktionstyp Open Form mit dem Formular Angebotsanfrage', P((764, 425, 481, 40), (764, 511, 481, 40), (1016, 640, 232, 48))),
        ('schritt', 4, 'Im Web-Telefon anklicken', 'Öffne das Web-Telefon mit dem Hörer oben rechts. Dein neuer Knopf sitzt ganz unten, auch während du telefonierst.'),
        ('bild', '04-telefon.jpg', 'Neuer Knopf unten im Web-Telefon', P((917, 639, 44, 44), (1089, 13, 36, 36))),
        ('schritt', 5, 'Formular senden', f'Ein kleines Fenster öffnet sich, dein Formular ist schon ausgewählt. Mit {ui("Senden")} verschickst du es an den Kontakt.'),
        ('bild', '05-senden.jpg', 'Fenster Formular senden mit vorausgewähltem Formular', P((737, 431, 102, 40), (441, 360, 398, 38))),
        ('schritt', 6, 'Später ändern', 'Fahre in der Liste mit der Maus über deinen Knopf. Mit dem Stift bearbeitest du ihn, mit dem Papierkorb löschst du ihn. Hast du mehrere, ziehst du sie an den sechs Punkten in die richtige Reihenfolge.'),
        ('bild', '06-aendern.jpg', 'Schnellaktion mit Stift, Papierkorb und Ziehpunkten', P((1160, 189, 72, 32), (309, 195, 18, 20))),
        ('html', """  <h2>Diese Knöpfe sind beim Telefonieren praktisch</h2>
  <ul>
    <li><b>Add Tag:</b> setzt einen Tag, zum Beispiel „Rückruf“. So findest du die Person später sofort wieder.</li>
    <li><b>Trigger Automation:</b> startet eine Automatisierung, zum Beispiel eine Mail mit deiner Preisliste.</li>
    <li><b>Add to Pipeline:</b> legt aus dem Gespräch einen neuen Deal an.</li>
    <li><b>Create Support Ticket:</b> hält eine Beschwerde als Ticket fest.</li>
    <li><b>Redirect to URL:</b> öffnet eine Seite, zum Beispiel deinen Gesprächsleitfaden.</li>
  </ul>"""),
        ('tipp', 'Drei bis vier Knöpfe reichen. Während eines Gesprächs möchtest du nicht lange suchen.'),
    ],
    faq=[
        ('Kann jede Rolle eigene Knöpfe haben?', f'Ja. Oben bei {ui("Konfigurieren für")} wählst du statt „Kontostandard“ eine Rolle aus.'),
        ('Sind das dieselben Knöpfe wie beim Kontakt?', 'Nein, sie werden getrennt eingerichtet. Die Knöpfe im Profil findest du unter <a href="../schnellaktionen-kontakt/">Schnellaktionen beim Kontakt</a>.'),
        ('Mein Knopf fehlt im Telefon.', 'Lade die Seite einmal neu. Prüfe dann, ob du ihn für die richtige Rolle angelegt hast.'),
    ],
    weiter=[('web-telefon/', 'Grundlage', 'Im Browser telefonieren'), ('schnellaktionen-kontakt/', 'Passt dazu', 'Schnellaktionen beim Kontakt')],
))

ARTIKEL.append(dict(K, ordner='wunschliste', kurz='Updates & Wunschliste',
    seitentitel='Neues in condooOS sehen und eigene Wünsche einreichen',
    titel='<span>Neuigkeiten</span> sehen und <span>Wünsche</span> einreichen',
    beschreibung='Was ist neu in condooOS, und wie bringst du eigene Ideen ein? So nutzt du die Updates und die Wunschliste mit Abstimmung.',
    lead='condooOS wird laufend weiterentwickelt, und du kannst mitreden. Hier siehst du, was neu ist, stimmst über Ideen ab und schlägst eigene vor.',
    pills=pills(4, 'Einstellungen'),
    inhalt=[
        ('schritt', 1, 'Updates öffnen', f'Öffne die {ui("Einstellungen")}. Ganz rechts in der oberen Leiste steht {ui("Updates")}. Siehst du es nicht, schiebe die Leiste nach links. {ui("Updates (Deutsch)")} zeigt dir die Neuigkeiten verständlich auf Deutsch. Die {ui("Entwickler-Updates")} sind sehr technisch und auf Englisch.'),
        ('bild', '01-menue.jpg', 'Menü Updates mit drei Einträgen', P((895, 74, 238, 35), (895, 153, 238, 35), (885, 15, 81, 32))),
        ('schritt', 2, 'Die Wunschliste ansehen', f'Klicke auf {ui("Wishlist / Feature Voting")}. Jede Karte ist eine Idee. Links stehen neue Ideen, daneben die geplanten, und unter „In Dev“ wird gerade gebaut.'),
        ('bild', '02-tafel.jpg', 'Wunschliste mit den Spalten New Ideas, Planned und In Dev', P((288, 124, 319, 52), (629, 124, 319, 52), (971, 124, 302, 52))),
        ('schritt', 3, 'Abstimmen und übersetzen', f'Gefällt dir eine Idee, klicke auf den Daumen. Viele Stimmen zeigen den Entwicklern, was wirklich gebraucht wird. Ist eine Idee auf Englisch, wählst du „Deutsch“ und klickst auf {ui("Übersetzen")}.'),
        ('bild', '02-tafel.jpg', 'Daumen zum Abstimmen und Knopf Übersetzen', P((309, 280, 40, 25), (329, 329, 245, 28))),
        ('schritt', 4, 'Eine eigene Idee vorschlagen', f'Suche zuerst, ob es deinen Wunsch schon gibt. Wenn nicht, klickst du auf {ui("Idee hinzufügen")}. Schreibe einen kurzen Titel und beschreibe darunter, wobei dir die Funktion helfen würde. Dann {ui("Änderungen speichern")}.'),
        ('bild', '03-idee.jpg', 'Formular für eine neue Idee', P((672, 223, 576, 40), (672, 399, 576, 120), (966, 648, 282, 40))),
        ('hinweis', '<b>Deine Idee ist für andere condooOS-Nutzer sichtbar,</b> auch dein Name. Schreibe keine Kundendaten, Passwörter oder Firmengeheimnisse hinein.'),
        ('html', """  <h2>So wird deine Idee verstanden</h2>
  <p>Beschreibe nicht nur den Knopf, den du dir wünschst, sondern dein Problem:</p>
  <ul>
    <li><b>Nicht so gut:</b> „Bitte Rechnungen verbessern.“</li>
    <li><b>Besser:</b> „Ich möchte bei Rechnungen die Bestellnummer meines Kunden eintragen. Große Firmen bezahlen sonst nicht.“</li>
  </ul>"""),
    ],
    faq=[
        ('Ist das der richtige Ort für Fehler?', 'Nein. Funktioniert etwas nicht, melde dich beim Support. Die Wunschliste ist nur für neue Ideen da.'),
        ('Wird jede Idee umgesetzt?', 'Nein. Aber je mehr Stimmen eine Idee hat und je besser sie beschrieben ist, desto größer sind die Chancen.'),
        ('Wann kommt meine Idee?', 'Schau, in welcher Spalte sie steht. „Planned“ heißt geplant, „In Dev“ heißt, es wird daran gearbeitet.'),
    ],
    weiter=[('einstellungen-ueberblick/', 'Überblick', 'Die Einstellungen im Überblick')],
))

ARTIKEL.append(dict(K, ordner='google-analytics', kurz='Google Analytics & Facebook-Tracking',
    seitentitel='Google Analytics und Facebook Conversions API mit condooOS verbinden',
    titel='<span>Google Analytics</span> und Facebook-Tracking verbinden',
    beschreibung='Messungs-ID eintragen, Seite neu veröffentlichen, fertig: So verbindest du Google Analytics und die Facebook Conversions API mit condooOS.',
    lead='Woher kommen deine Besucher, und welche Werbung bringt Kunden? Für einfache Zahlen genügt das eingebaute Tracking. Arbeitest du mit Google Analytics oder Facebook-Werbung, verbindest du beides hier.',
    pills=['⏱ ca. 6 Minuten', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        ('hinweis', '<b>Du brauchst das nur, wenn du diese Dienste schon nutzt.</b> Besucher, Klicks und Scrolltiefe zeigt dir condooOS auch ohne Google: <a href="../besucher-tracking/">Besucher und Klicks auswerten</a>.'),
        ('schritt', 1, 'Tracking öffnen', f'Öffne die {ui("Einstellungen")} und klicke oben auf {ui("Entwickler")}. Auf der Seite Integrationen wählst du den Reiter {ui("Tracking")}.'),
        ('bild', '01-tracking.jpg', 'Integrationen mit dem Reiter Tracking', P((927, 162, 91, 32), (489, 15, 94, 32))),
        ('html', """  <h2>So findest du deine Messungs-ID</h2>
  <ol>
    <li>Melde dich auf <b>analytics.google.com</b> an.</li>
    <li>Klicke unten links auf das Zahnrad für die <b>Verwaltung</b>.</li>
    <li>Öffne <b>Datenstreams</b> und klicke auf deine Website.</li>
    <li>Oben rechts steht die <b>Mess-ID</b>. Sie beginnt mit <b>G-</b>. Kopiere sie.</li>
  </ol>"""),
        ('schritt', 2, 'Google Analytics verbinden', f'Füge deine Messungs-ID ein. Sie beginnt mit G und einem Bindestrich. Klicke dann auf {ui("Verbinden")}.'),
        ('bild', '02-id.jpg', 'Messungs-ID für Google Analytics eintragen, Beispielwert', P((641, 439, 153, 40), (803, 439, 92, 40))),
        ('schritt', 3, 'Seiten neu veröffentlichen', f'Das ist der Schritt, den viele vergessen: Öffne deine Website und klicke auf {ui("Veröffentlichen")} › {ui("Website veröffentlichen")}. Erst danach wird gezählt. Das gilt auch für jeden Funnel.'),
        ('bild', '03-veroeffentlichen.jpg', 'Website im Editor neu veröffentlichen', P((1130, 40, 143, 28), (1146, 6, 127, 26))),
        ('hinweis', '<b>Google Analytics braucht die Zustimmung deiner Besucher.</b> Schalte deshalb den <a href="../cookie-hinweis/">Cookie-Hinweis</a> ein. Auf Seiten mit diesem Hinweis lädt condooOS Google Analytics erst, wenn jemand zugestimmt hat. Nimm Google Analytics auch in deine Datenschutzerklärung auf.'),
        ('html', """  <h2>Prüfen, ob es klappt</h2>
  <p>Öffne deine Website in einem zweiten Fenster und stimme dem Cookie-Hinweis zu. In Google Analytics klickst du auf <b>Berichte</b> und dann auf <b>Echtzeit</b>. Nach kurzer Zeit solltest du dich dort selbst sehen.</p>"""),
        ('schritt', 4, 'Facebook-Werbung verbinden', f'Schaltest du Werbung auf Facebook oder Instagram, klickst du bei „Facebook Conversions API“ auf {ui("CONNECT")}. Trage die Pixel-ID und den Zugriffstoken ein. Beides bekommst du im Events Manager von Meta. Dann {ui("Integration speichern")}.'),
        ('bild', '04-facebook.jpg', 'Facebook Conversions API mit Pixel-ID und Zugriffstoken', P((768, 203, 484, 40), (768, 304, 484, 40), (1016, 640, 232, 48))),
        ('html', """  <h2>Was macht die Conversions API?</h2>
  <p>Damit meldest du Facebook, dass aus einer Anzeige wirklich ein Kunde geworden ist. Facebook zeigt deine Werbung dann eher Menschen, die ähnlich sind. Gemeldet wird aus einer <a href="../automatisierung-erstellen/">Automatisierung</a>: Füge den Schritt „Facebook Conversions API“ zum Beispiel nach einer Zahlung ein.</p>
  <p>Auch dafür brauchst du die Zustimmung deiner Kunden, denn es werden Daten an Meta übertragen.</p>"""),
        ('hinweis', 'Der Zugriffstoken ist wie ein Passwort. Schicke ihn niemandem per E-Mail oder Chat.'),
    ],
    faq=[
        ('Google Analytics zeigt null Besucher.', 'Prüfe drei Dinge: Hast du die Seite neu veröffentlicht? Hast du dem Cookie-Hinweis zugestimmt? Hast du einen Werbeblocker im Browser? Der blockiert Google Analytics oft.'),
        ('Warum zeigen condooOS und Google verschiedene Zahlen?', 'Beide zählen unterschiedlich. Google sieht zum Beispiel nur Besucher, die zugestimmt haben.'),
        ('Wofür ist der Testereignis-Code?', 'Damit probierst du die Verbindung im Events Manager aus, ohne echte Ereignisse aufzuzeichnen. Du kannst ihn leer lassen.'),
    ],
    weiter=[('besucher-tracking/', 'Ohne Google', 'Besucher und Klicks auswerten'), ('cookie-hinweis/', 'Wichtig dazu', 'Cookie-Hinweis einschalten')],
))

ARTIKEL.append(dict(K, ordner='postfach-verbinden', kurz='Eigenes Postfach verbinden',
    seitentitel='Eigenes E-Mail-Postfach mit condooOS verbinden (SMTP, IMAP, Gmail)',
    titel='Dein eigenes <span>E-Mail-Postfach</span> verbinden',
    beschreibung='IONOS, Strato, GMX oder Gmail: So verbindest du dein vorhandenes Postfach per SMTP und IMAP mit condooOS.',
    lead='Du hast schon ein Postfach, zum Beispiel bei IONOS oder Strato, und möchtest darüber aus condooOS schreiben? Dann trägst du einmal die Zugangsdaten ein.',
    pills=['⏱ ca. 7 Minuten', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        ('html', """  <h2>Welcher Weg passt zu dir?</h2>
  <ul>
    <li><b>Eigene Domain über CRM-Mail (unsere Empfehlung):</b> am besten für Newsletter und automatische E-Mails. <a href="../email-domain-verbinden/">Zur Anleitung</a></li>
    <li><b>Vorhandenes Postfach (diese Anleitung):</b> gut für einzelne E-Mails an deine Kunden. Viele Anbieter erlauben nur eine begrenzte Zahl von E-Mails am Tag. Newsletter verschickst du damit besser nicht.</li>
  </ul>"""),
        ('schritt', 1, 'Kommunikation öffnen', f'Öffne die {ui("Einstellungen")}, klicke oben auf {ui("Entwickler")} und dann auf den Reiter {ui("Kommunikation")}. Nutzt du Gmail oder Google Workspace, klickst du bei Gmail auf {ui("Hinzufügen")} und meldest dich bei Google an. Dann bist du schon fertig.'),
        ('bild', '01-kommunikation.jpg', 'Reiter Kommunikation mit der Karte Gmail', P((404, 162, 133, 32), (780, 274, 116, 32))),
        ('schritt', 2, 'SMTP/IMAP auswählen', f'Für alle anderen Postfächer scrollst du nach unten zu {ui("Custom SMTP/IMAP")} und klickst auf {ui("CONNECT")}. SMTP verschickt deine E-Mails, IMAP holt neue ab.'),
        ('bild', '02-smtp-karte.jpg', 'Karte Custom SMTP/IMAP mit dem Knopf Connect', P((793, 457, 103, 32), (613, 433, 299, 169))),
        ('schritt', 3, 'E-Mails verschicken: SMTP', 'Trage den SMTP-Host deines Anbieters ein, dazu Port und Verschlüsselung. Der Benutzername ist meist deine ganze E-Mail-Adresse, das Passwort ist das von deinem Postfach. Darunter kommen deine E-Mail-Adresse und der Name, den deine Kunden sehen.'),
        ('bild', '03-smtp.jpg', 'Felder für den Versand über SMTP', P((768, 236, 473, 40), (768, 314, 473, 40), (768, 392, 473, 118), (768, 548, 473, 40))),
        ('schritt', 4, 'E-Mails empfangen: IMAP', f'Scrolle weiter nach unten und trage die IMAP-Daten ein. Benutzername und Passwort sind meistens dieselben wie oben. Klicke dann auf {ui("Integration speichern")}.'),
        ('bild', '04-imap.jpg', 'Felder für den Empfang über IMAP', P((768, 350, 473, 40), (768, 428, 473, 40), (768, 506, 473, 40), (1016, 640, 232, 48))),
        ('html', """  <h2>Die Daten der bekanntesten Anbieter</h2>
  <ul>
    <li><b>IONOS:</b> SMTP <code>smtp.ionos.de</code>, Port 587, TLS · IMAP <code>imap.ionos.de</code>, Port 993, SSL</li>
    <li><b>Strato:</b> SMTP <code>smtp.strato.de</code>, Port 465, SSL · IMAP <code>imap.strato.de</code>, Port 993, SSL</li>
    <li><b>GMX:</b> SMTP <code>mail.gmx.net</code>, Port 587, TLS · IMAP <code>imap.gmx.net</code>, Port 993, SSL. Schalte den Zugriff vorher in den GMX-Einstellungen unter „POP3/IMAP“ frei.</li>
  </ul>
  <p>Dein Anbieter ist nicht dabei? Suche auf seiner Hilfeseite nach „SMTP IMAP Einstellungen“. Als Faustregel gilt: Port 587 gehört zu TLS, die Ports 465 und 993 gehören zu SSL. Anbieter ändern ihre Angaben manchmal, schau also im Zweifel dort nach.</p>"""),
        ('hinweis', '<b>Hast du beim Postfach die Zwei-Faktor-Anmeldung eingeschaltet?</b> Dann funktioniert dein normales Passwort hier meist nicht. Erzeuge bei deinem Anbieter ein eigenes „App-Passwort“ und trage dieses ein.'),
        ('tipp', 'Schicke dir danach eine Test-E-Mail an eine zweite eigene Adresse und antworte darauf. So siehst du sofort, ob beide Richtungen klappen.'),
    ],
    faq=[
        ('Die Anmeldung klappt nicht.', 'Prüfe zuerst Port und Verschlüsselung, sie müssen zusammenpassen. Achte beim Kopieren des Passworts darauf, dass kein Leerzeichen dabei ist.'),
        ('Geht das auch mit Outlook oder Microsoft 365?', 'Microsoft hat die Anmeldung nur mit Passwort für IMAP abgeschaltet. Nimm dafür lieber die <a href="../email-domain-verbinden/">E-Mail-Domain</a>.'),
        ('Meine E-Mails landen im Spam.', 'Hilfe dazu findest du unter <a href="../email-kommt-nicht-an/">E-Mail kommt nicht an</a>.'),
        ('Kann ich mein altes Postfach weiter normal benutzen?', 'Ja. An deinem Postfach selbst ändert sich nichts.'),
    ],
    weiter=[('email-domain-verbinden/', 'Empfehlung', 'E-Mail-Domain verbinden'), ('kanaele-uebersicht/', 'Passt dazu', 'Alle Kanäle im Überblick')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
