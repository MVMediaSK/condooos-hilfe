"""Kategorie „Posteingang“, Teil 2: Unterhaltungen ordnen, KI-Hilfe, Opt-in-Listen.
Neu bauen: python3 werkzeug/posteingang2.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='posteingang', kat_name='Posteingang')
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m: [f'⏱ ca. {m} Minuten', 'Bereich: Posteingang', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='unterhaltungen-ordnen', kurz='Unterhaltungen ordnen und zuweisen',
    seitentitel='Unterhaltungen im condooOS-Posteingang ordnen, zuweisen und abschließen',
    titel='Unterhaltungen <span>ordnen und zuweisen</span>',
    beschreibung='So hältst du deinen Posteingang in condooOS aufgeräumt: Unterhaltungen zuweisen, Status setzen, zurückstellen, filtern und mehrere auf einmal bearbeiten.',
    lead='Viele Nachrichten, mehrere Kanäle, ein Team: Damit nichts liegen bleibt, bekommt jede Unterhaltung eine zuständige Person und einen Status.',
    pills=pills(4),
    inhalt=[
        ('schritt', 1, 'Jemanden zuweisen', f'Klicke links auf {ui("Posteingang")} und öffne eine Unterhaltung. Oben steht {ui("Unassigned")}, das heißt: noch niemand zuständig. Klicke darauf und wähle die Person aus deinem Team.'),
        ('bild', '01-zuweisen.jpg', 'Auswahl der zuständigen Person in der Unterhaltung', P((713, 64, 129, 40))),
        ('schritt', 2, 'Status setzen', 'Direkt daneben wählst du den Status: <b>Open</b> heißt offen, <b>Pending</b> wartet, <b>Needs human</b> braucht einen Menschen, <b>Solved</b> ist gelöst und <b>Closed</b> geschlossen.'),
        ('bild', '02-status.jpg', 'Statusmenü einer Unterhaltung', P((851, 64, 104, 40), (833, 114, 140, 167))),
        ('schritt', 3, 'Wichtig, später oder Spam', 'In der Liste hat jede Unterhaltung drei kleine Symbole: Der <b>Stern</b> markiert sie als wichtig, die <b>Uhr</b> stellt sie zurück, das <b>Schild</b> verschiebt sie zu Spam. Ein zweiter Klick nimmt das wieder zurück.'),
        ('bild', '03-zurueckstellen.jpg', 'Symbole Stern, Uhr und Schild an einer Unterhaltung', P((360, 251, 18, 17), (339, 251, 18, 17), (382, 251, 18, 17))),
        ('schritt', 4, 'Filtern', 'Über der Liste zeigst du nur bestimmte Unterhaltungen an: ungelesene, alle, wichtige, zurückgestellte oder Spam.'),
        ('bild', '04-filter.jpg', 'Filter Zurückgestellt über der Nachrichtenliste', P((301, 158, 52, 55), (133, 158, 270, 55))),
        ('schritt', 5, 'Mehrere auf einmal bearbeiten', 'Setze links bei mehreren Unterhaltungen einen Haken. Es erscheinen die <b>Massenaktionen</b>, zum Beispiel alle als gelesen oder als wichtig markieren.'),
        ('bild', '05-massenaktionen.jpg', 'Massenaktionen für ausgewählte Unterhaltungen', P((141, 242, 16, 16), (448, 289, 563, 206))),
        ('schritt', 6, 'Den Kontakt im Blick', 'Rechts siehst du, wer dir schreibt: E-Mail, Telefon, Adresse und Tags. Du kannst dort zum Beispiel gleich einen Tag setzen, ohne die Unterhaltung zu verlassen.'),
        ('bild', '06-kontakt.jpg', 'Kontaktbereich rechts neben der Unterhaltung', P((1053, 422, 190, 98))),
        ('hinweis', '<b>Löschen</b> in den Massenaktionen entfernt die ausgewählten Unterhaltungen. Setze sie im Zweifel lieber auf <b>Closed</b>.'),
        ('tipp', 'Macht euch eine einfache Regel: Wer eine Nachricht liest, weist sie sofort zu. Und wer antwortet, setzt den Status.'),
    ],
    faq=[
        ('Bekommt der Kunde mit, dass ich etwas ändere?', 'Nein. Zuweisung und Status sind nur für dein Team.'),
        ('Wann kommt eine zurückgestellte Unterhaltung wieder?', 'Eine Uhrzeit kannst du nicht einstellen. Sie bleibt unter <b>Zurückgestellt</b>, bis du wieder auf die Uhr klickst. Schau dort also regelmäßig nach.'),
        ('Wann nehme ich lieber ein Ticket?', 'Wenn die Lösung länger dauert oder mehrere Personen mitarbeiten. Mehr dazu unter <a href="../ticket-ueberblick/">So funktioniert Ticketing</a>.'),
    ],
    weiter=[('posteingang-ueberblick/', 'Vorher', 'Der Posteingang im Überblick'), ('antworten-mit-ki/', 'Danach', 'Mit KI antworten')],
))

ARTIKEL.append(dict(K,
    ordner='antworten-mit-ki', kurz='Mit KI antworten',
    seitentitel='Antworten im condooOS-Posteingang mit KI schreiben und zusammenfassen',
    titel='Im Posteingang <span>mit KI antworten</span>',
    beschreibung='So schreibt dir die KI in condooOS einen Antwortvorschlag, fasst lange Unterhaltungen zusammen und übersetzt Nachrichten. Gesendet wird erst, wenn du klickst.',
    lead='Der KI-Helfer im Posteingang liest die Unterhaltung und schlägt dir eine Antwort vor. Du prüfst sie, änderst, was du möchtest, und schickst sie selbst ab.',
    pills=pills(3),
    inhalt=[
        ('schritt', 1, 'AI assist öffnen', f'Öffne im {ui("Posteingang")} eine Unterhaltung. Über dem Antwortfeld findest du den Knopf {ui("AI assist")}. Klicke darauf.'),
        ('bild', '01-oeffnen.jpg', 'Knopf AI assist über dem Antwortfeld', P((934, 499, 89, 32))),
        ('schritt', 2, 'Sagen, was du brauchst', f'Unter {ui("Draft")} wählst du bei <b>Tone</b> den Ton und bei <b>Length</b> die Länge. Ins Feld darunter schreibst du in Stichworten, was in der Antwort stehen soll. Klicke dann auf den blauen Knopf.'),
        ('bild', '02-vorgaben.jpg', 'Vorgaben für den Antwortvorschlag', P((844, 361, 412, 64), (844, 292, 200, 36), (1056, 292, 200, 36), (844, 437, 412, 40))),
        ('schritt', 3, 'Vorschlag prüfen', f'Nach ein paar Sekunden steht der Vorschlag da. Lies ihn durch. Passt er, klicke auf {ui("Insert into reply")}.'),
        ('bild', '03-entwurf.jpg', 'Antwortvorschlag der KI', P((857, 588, 133, 31), (844, 489, 412, 143))),
        ('schritt', 4, 'Anpassen und senden', 'Der Text steht jetzt im Antwortfeld und ist noch nicht verschickt. Ändere, was dir nicht gefällt, und klicke dann auf den blauen Pfeil.'),
        ('bild', '04-einfuegen.jpg', 'Vorschlag im Antwortfeld, Pfeil zum Senden', P((988, 653, 40, 40), (432, 571, 547, 125))),
        ('schritt', 5, 'Lange Unterhaltungen zusammenfassen', f'Unter {ui("Summary")} fasst die KI die ganze Unterhaltung kurz zusammen. Praktisch, wenn du für jemanden aus dem Team übernimmst.'),
        ('bild', '05-zusammenfassung.jpg', 'Zusammenfassung einer Unterhaltung', P((844, 323, 412, 180), (845, 174, 410, 36))),
        ('hinweis', 'Prüfe jeden Vorschlag, vor allem Termine, Preise und Zusagen. Die KI weiß nur, was in der Unterhaltung und in deinen Stichworten steht.'),
        ('tipp', 'Schreib dein Stichwort so, wie du es einem Kollegen sagen würdest: „Termin ist bestätigt, bitte Matte mitbringen.“ Das reicht völlig.'),
    ],
    faq=[
        ('Verschickt die KI etwas von allein?', 'Nein. Gesendet wird erst, wenn du selbst auf den Pfeil klickst.'),
        ('Kann die KI auch übersetzen?', 'Ja. Unter <b>Translate</b> übersetzt sie eine eingegangene Nachricht. Das Original bleibt unverändert.'),
        ('Kostet das etwas?', 'Ja, KI-Funktionen verbrauchen ein wenig Guthaben. Mehr dazu unter <a href="../kosten-erklaert/">Kosten einfach erklärt</a>.'),
        ('Warum ist die Zusammenfassung auf Englisch?', 'Das kommt zurzeit auch bei deutschen Unterhaltungen vor. Der Antwortvorschlag richtet sich nach deinen Stichworten, schreibe sie also auf Deutsch.'),
    ],
    weiter=[('gespeicherte-antworten/', 'Passt dazu', 'Gespeicherte Antworten anlegen'), ('ki-agent-erstellen/', 'Mehr dazu', 'Einen KI-Agenten erstellen')],
))

ARTIKEL.append(dict(K,
    ordner='opt-in-listen', kurz='Opt-in-Listen verwalten',
    seitentitel='Opt-in-Listen in condooOS anlegen und verwalten',
    titel='<span>Opt-in-Listen</span> anlegen und verwalten',
    beschreibung='So verwaltest du in condooOS, wer welche Nachrichten bekommen darf: Opt-in-Listen anlegen, Standardliste wählen, Abmeldewörter festlegen und Einwilligungen exportieren.',
    lead='In einer Opt-in-Liste stehen alle Kontakte, die einer Art von Nachricht zugestimmt haben, zum Beispiel deinem Newsletter. So schreibst du nur denen, die das auch möchten.',
    pills=pills(3),
    inhalt=[
        ('schritt', 1, 'Neue Liste anlegen', f'Klicke links auf {ui("Posteingang")}, oben auf {ui("Opt-in-Listen")} und dann auf {ui("Neue Liste")}.'),
        ('bild', '01-uebersicht.jpg', 'Übersicht der Opt-in-Listen', P((1120, 80, 118, 40), (522, 15, 114, 32), (98, 552, 1139, 145))),
        ('schritt', 2, 'Namen und Kanal wählen', f'Gib Name und Beschreibung ein. Beides sehen deine Kontakte auf der Abmeldeseite, schreibe es also verständlich. Wähle den <b>Kanal</b>, zum Beispiel E-Mail oder WhatsApp. Klicke auf {ui("Liste erstellen")}.'),
        ('bild', '02-neu.jpg', 'Neue Opt-in-Liste Kursinfos', P((1016, 640, 232, 48), (764, 151, 481, 40), (764, 237, 481, 40), (764, 323, 233, 40))),
        ('schritt', 3, 'Standardlisten festlegen', 'In der Übersicht bestimmst du, welche Liste vorgeschlagen wird, wenn du aus dem <b>Posteingang</b> oder aus einem <b>Profil</b> heraus arbeitest.'),
        ('bild', '01-uebersicht.jpg', 'Standardlisten für Posteingang und Profil', P((114, 425, 548, 44), (674, 425, 547, 44))),
        ('schritt', 4, 'Abmeldewörter festlegen', f'Klicke auf {ui("Opt-out-Wörter/-Phrasen festlegen")} und trage Wörter wie <b>ABMELDEN</b> oder <b>STOP</b> ein. Antwortet jemand mit so einem Wort, meldet condooOS die Person automatisch von allen Nachrichten ab.'),
        ('bild', '03-abmeldewort.jpg', 'Abmeldewort eintragen', P((764, 185, 444, 40), (764, 241, 492, 40), (1016, 640, 232, 48))),
        ('schritt', 5, 'Einwilligungen exportieren', f'Mit {ui("Einwilligung exportieren")} lädst du herunter, wer wann zugestimmt hat. Das hilft dir, wenn jemand nach dem Nachweis fragt.'),
        ('bild', '01-uebersicht.jpg', 'Knopf Einwilligung exportieren', P((914, 80, 197, 40))),
        ('hinweis', 'Lass <b>Standard-Einschreibung</b> bei Werbelisten ausgeschaltet. Sonst kommt jeder neue Kontakt automatisch auf die Liste, auch ohne Zustimmung.'),
        ('tipp', 'Für Newsletter ist die doppelte Bestätigung der sichere Weg. Wie das geht, zeigt <a href="../double-opt-in-einrichten/">Double-Opt-in einrichten</a>.'),
    ],
    faq=[
        ('Wie viele Listen brauche ich?', 'Für den Anfang reicht eine für deinen Newsletter. Leg weitere an, wenn deine Kontakte wirklich auswählen sollen, zum Beispiel zwischen Kursinfos und Angeboten.'),
        ('Was bedeutet „Öffentliche Liste“?', 'Die Liste erscheint auf der Abmeldeseite. Deine Kontakte können sich dort gezielt nur von dieser Liste abmelden.'),
        ('Wie kommt jemand auf eine Liste?', 'Zum Beispiel über ein Formular, bei dem du die Liste auswählst, oder über eine Automatisierung.'),
    ],
    weiter=[('double-opt-in-einrichten/', 'Danach', 'Double-Opt-in einrichten'), ('newsletter-versenden/', 'Passt dazu', 'Einen Newsletter versenden')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
