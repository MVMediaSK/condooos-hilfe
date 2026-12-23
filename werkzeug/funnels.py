"""Kategorie „Sites“, Bereich Funnels: ein durchgehendes Beispiel (Atem-Grundkurs), von Hand und mit KI.
Neu bauen: python3 werkzeug/funnels.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P, code

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='webseiten', kat_name='Sites')
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m: [f'⏱ ca. {m} Minuten', 'Bereich: Webseiten › Funnels', 'Für alle Nutzer']
AUF = f'Klicke links auf {ui("Webseiten")} und oben auf {ui("Funnels")}. '
ABLAUF = AUF + 'Öffne beim Funnel den Ablauf mit dem <b>Verzweigungs-Symbol</b>. '
SPEICHERN = (1060, 6, 36, 36)
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='funnel-mit-ki', kurz='Funnel mit KI erstellen',
    seitentitel='Funnel mit KI erstellen – condooOS',
    titel='Einen Funnel <span>mit KI</span> erstellen',
    beschreibung='So baut dir die KI in condooOS einen ganzen Funnel: Auftrag schreiben, Ergebnis prüfen, Schritte ergänzen lassen und Fehler finden.',
    lead='Von Hand setzt du jeden Schritt einzeln und verbindest ihn. Die KI macht das in einem Rutsch: Du beschreibst deinen Funnel in ein paar Sätzen, und nach kurzer Zeit steht der ganze Ablauf da.',
    pills=pills(6),
    inhalt=[
        ('html', '''  <h2>Von Hand oder mit KI?</h2>
  <ul>
    <li><b>Von Hand</b> verstehst du am besten, wie ein Funnel aufgebaut ist. Das zeigt dir <a href="../funnel-erstellen/">Einen Funnel erstellen</a>.</li>
    <li><b>Mit KI</b> sparst du dir das Anlegen und Verbinden. Du prüfst nur noch, ob alles passt.</li>
  </ul>
  <p>Unser Beispiel: ein Online-Kurs „Atem-Grundkurs“ mit zwei Angebotsseiten, einer Bestellseite und einer Danke-Seite.</p>'''),
        ('schritt', 1, 'Neuen Funnel anlegen', AUF + f'Dann rechts oben auf {ui("Neuer Funnel")}.'),
        ('bild', '01-liste.jpg', 'Funnel-Liste mit dem Knopf Neuer Funnel', P((1115, 80, 134, 40), (440, 15, 77, 32))),
        ('schritt', 2, 'KI starten', f'Auf der leeren Arbeitsfläche klickst du auf {ui("Mit KI erstellen")}.'),
        ('bild', '02-leer.jpg', 'Leere Arbeitsfläche mit dem Knopf Mit KI erstellen', P((417, 473, 446, 40))),
        ('schritt', 3, 'Auftrag schreiben', 'Rechts öffnet sich der KI-Bereich. Schreib auf, worum es geht und welche Seiten in welcher Reihenfolge kommen. Bitte auch um deutsche Namen. Schick den Auftrag mit dem Pfeil ab.'),
        ('bild', '03-auftrag.jpg', 'Auftrag an die KI', P((1229, 648, 30, 30), (874, 531, 394, 155))),
        code('Baue einen Verkaufs-Funnel für unseren Online-Kurs Atem-Grundkurs.\nStart, dann ein Split-Test mit zwei Angebotsseiten,\ndanach eine Bestellseite und zum Schluss eine Danke-Seite.\nAlle Namen auf Deutsch.'),
        ('schritt', 4, 'Ergebnis ansehen', f'Der Ablauf steht auf der Arbeitsfläche, alle Schritte sind verbunden. Rechts siehst du, was die KI angelegt hat. Gefällt dir das Ergebnis gar nicht, nimmst du es mit {ui("Revert")} zurück.'),
        ('bild', '04-ergebnis.jpg', 'Fertiger Ablauf und Liste der angelegten Schritte', P((890, 208, 260, 275), (893, 166, 52, 26))),
        ('schritt', 5, 'Namen geben und speichern', f'Gib dem Funnel oben über den Stift einen Namen. Klicke dann auf {ui("Änderungen speichern")}. Erst jetzt ist der Funnel gesichert.'),
        ('bild', '05-speichern.jpg', 'Funnel mit Namen und dem Knopf Änderungen speichern', P((1076, 8, 188, 40), (331, 13, 28, 28))),
        ('schritt', 6, 'Funnel prüfen lassen', 'Die KI hilft dir auch später. Öffne sie oben über das Sternchen-Symbol und frag zum Beispiel: „Erkläre mir diesen Funnel auf Deutsch. Was fehlt noch, bevor ich ihn veröffentliche? Ändere nichts.“ Du bekommst eine Liste mit offenen Punkten.'),
        ('bild', '06-erklaeren.jpg', 'Antwort der KI mit einer Einschätzung zum Funnel', P((715, 10, 36, 36), (877, 171, 338, 329))),
        ('schritt', 7, 'Etwas ändern lassen', f'Setze zuerst den Haken bei {ui("Review changes before applying")}. Dann zeigt dir die KI jede Änderung, bevor sie etwas anfasst. Schreib deinen Wunsch, zum Beispiel eine Seite „Zusatzangebot“ nach der Bestellung. Mit {ui("Apply")} übernimmst du den Vorschlag, mit {ui("Discard")} verwirfst du ihn.'),
        ('bild', '07-vorschlag.jpg', 'Drei vorgeschlagene Änderungen mit Apply und Discard', P((1211, 437, 44, 23), (884, 541, 203, 16), (873, 424, 395, 105))),
        ('schritt', 8, 'Rückmeldung lesen', f'Lies die Antwort immer bis zum Ende. Hier wurden zwei Seiten noch nicht verbunden, und die KI sagt das auch. Klicke auf {ui("Fix these")}. Der Auftrag steht dann im Feld, du schickst ihn nur noch ab und klickst wieder auf {ui("Apply")}.'),
        ('bild', '08-reparieren.jpg', 'Hinweis der KI auf zwei Seiten ohne Verbindung', P((893, 441, 67, 29), (877, 290, 338, 187))),
        ('schritt', 9, 'Kontrollieren und speichern', f'Das Zusatzangebot steht jetzt zwischen Bestellseite und Danke-Seite, die Linie geht durch. Passt alles, klickst du auf {ui("Änderungen speichern")}.'),
        ('bild', '09-fertig.jpg', 'Funnel mit eingefügter Seite Zusatzangebot', P((1015, 309, 110, 158), (1115, 8, 165, 40))),
        ('hinweis', 'Die KI legt hier den <b>Ablauf</b> an. Die Seiten selbst sind danach noch leer. Wie du sie füllst, zeigen dir <a href="../funnel-seiten-bearbeiten/">Funnel-Seiten bearbeiten</a> und <a href="../funnel-seite-mit-ki/">Funnel-Seite mit KI gestalten</a>.'),
        ('tipp', 'Folge jeder Linie einmal mit dem Finger vom Start bis zum Ende. Bleibst du irgendwo hängen, fehlt eine Verbindung.'),
    ],
    faq=[
        ('Kann die KI meinen bestehenden Funnel kaputt machen?', 'Mit dem Haken bei <b>Review changes before applying</b> passiert nichts ohne dein Okay. Außerdem ist erst gespeichert, was du selbst speicherst. Lädst du die Seite vorher neu, ist alles wie vorher.'),
        ('Die KI antwortet auf Englisch.', 'Der Knopf <b>Explain this funnel</b> stellt die Frage auf Englisch. Schreib deine Frage lieber selbst und bitte um eine Antwort auf Deutsch.'),
        ('Was soll in den Auftrag?', 'Drei Dinge: Was verkaufst du? Welche Seiten braucht es, in welcher Reihenfolge? In welcher Sprache sollen die Namen sein?'),
    ],
    weiter=[('funnel-seiten-bearbeiten/', 'Nächster Schritt', 'Funnel-Seiten bearbeiten'), ('split-test/', 'Passt dazu', 'Split-Test einrichten')],
))

ARTIKEL.append(dict(K,
    ordner='funnel-seiten-bearbeiten', kurz='Funnel-Seiten bearbeiten',
    seitentitel='Seiten eines Funnels bearbeiten und gestalten – condooOS',
    titel='Die <span>Seiten</span> deines Funnels bearbeiten',
    beschreibung='So öffnest du in condooOS die Seiten eines Funnels, füllst sie mit Inhalt, verlinkst den Knopf zur nächsten Seite und wechselst zwischen den Seiten.',
    lead='Der Ablauf steht, aber die Seiten sind noch leer. Hier zeigen wir dir, wie du von der Übersicht in eine Seite kommst, sie gestaltest und den Knopf richtig verlinkst.',
    pills=pills(7),
    inhalt=[
        ('html', '''  <h2>Zwei Ebenen, die zusammengehören</h2>
  <ul>
    <li><b>Der Ablauf</b> bestimmt, welche Seiten es gibt und in welcher Reihenfolge sie kommen.</li>
    <li><b>Der Baukasten</b> bestimmt, was auf einer Seite steht. Es ist derselbe Baukasten wie bei <a href="../webseite-erstellen/">Websites</a>.</li>
  </ul>'''),
        ('schritt', 1, 'Seite öffnen', ABLAUF + f'Auf jeder Seite steht oben rechts {ui("Bearbeiten")}. Klicke darauf. Damit öffnet sich genau diese Seite im Baukasten.'),
        ('bild', '01-bearbeiten.jpg', 'Ablauf mit dem Link Bearbeiten an der Angebotsseite A', P((744, 224, 48, 20), (685, 222, 110, 150))),
        ('hinweis', 'Fragt condooOS nach ungespeicherten Änderungen, obwohl du gerade gespeichert hast? Dann klicke ruhig auf <b>Bestätigen</b>. Hast du noch nicht gespeichert, brich ab und speichere zuerst.'),
        ('schritt', 2, 'Einen fertigen Bereich einfügen', f'Klicke links auf das Symbol für die Bereiche. Wähle bei <b>Typ</b> zum Beispiel „Heroes“ für den großen Einstieg und bei <b>Nische</b> deine Branche. Such dir einen Entwurf aus und klicke auf {ui("Bereich hinzufügen")}.'),
        ('bild', '02-bereich.jpg', 'Bereiche mit Filter für Typ und Nische', P((77, 489, 216, 32), (68, 217, 147, 30), (4, 170, 36, 36))),
        ('schritt', 3, 'Texte ändern', 'Klicke doppelt in einen Text, markiere ihn mit der Maus und schreibe deinen eigenen hinein. Die Vorlagen sind englisch, gehe deshalb alle Texte einmal durch.'),
        ('bild', '03-text.jpg', 'Geänderte Überschrift Ruhiger atmen in vier Wochen', P((111, 199, 442, 134))),
        ('schritt', 4, 'Knopf zur nächsten Seite verlinken', f'Das ist der wichtigste Schritt. Klicke den Knopf an und öffne rechts {ui("Eigenschaften")}. Wähle bei <b>Link</b> „Link zur Seite“ und darunter die nächste Seite, hier die Bestellseite.'),
        ('bild', '04-knopf.jpg', 'Knopf mit dem Link zur Bestellseite', P((1126, 123, 123, 82), (110, 365, 181, 50), (1142, 73, 113, 32))),
        ('schritt', 5, 'Speichern', 'Klicke oben auf das Disketten-Symbol. Warte, bis <b>Gespeichert</b> erscheint.'),
        ('bild', '05-speichern.jpg', 'Meldung Gespeichert', P((900, 24, 356, 53))),
        ('schritt', 6, 'Zur nächsten Seite wechseln', 'Du musst dafür nicht zurück zum Ablauf. Klicke links auf das Symbol für die Seiten. Dort stehen alle Seiten deines Funnels, ein Klick öffnet sie.'),
        ('bild', '06-seiten.jpg', 'Liste aller Seiten im Funnel', P((66, 196, 238, 42), (4, 94, 36, 36), (66, 152, 238, 174))),
        ('schritt', 7, 'Zurück zum Funnel', 'Der Pfeil oben links bringt dich zur Liste deiner Funnels. Mit dem Verzweigungs-Symbol öffnest du wieder den Ablauf.'),
        ('bild', '07-zurueck.jpg', 'Funnel-Liste mit dem Verzweigungs-Symbol', P((1136, 306, 32, 32))),
        ('html', '''  <h2>Was gehört auf welche Seite?</h2>
  <ul>
    <li><b>Angebotsseite:</b> ein klares Versprechen, drei Vorteile, der Preis und ein Knopf. Kein Menü, das ablenkt.</li>
    <li><b>Bestellseite:</b> kurz sagen, was man bekommt, und das <a href="../funnel-bestellseite/">Bestellformular</a>.</li>
    <li><b>Danke-Seite:</b> „Danke, hat geklappt“ und was als Nächstes passiert.</li>
  </ul>'''),
        ('tipp', 'Schau dir jede Seite auch in der Handy-Ansicht an. Die Symbole dafür sind oben in der Mitte.'),
    ],
    faq=[
        ('Verbindet die Linie im Ablauf auch den Knopf auf der Seite?', 'Verlass dich nicht darauf. Prüfe bei jedem Knopf, ob rechts unter <b>Eigenschaften</b> die richtige Seite steht.'),
        ('Wohin führt der Knopf, wenn das Feld für die Seite leer ist?', 'Ins Leere. Der Besucher landet auf einer Fehlerseite. Wähle deshalb immer eine Seite aus.'),
        ('Geht das auch schneller?', 'Ja, die KI kann dir eine ganze Seite bauen. Wie das geht, steht unter <a href="../funnel-seite-mit-ki/">Funnel-Seite mit KI gestalten</a>.'),
    ],
    weiter=[('funnel-seite-mit-ki/', 'Dasselbe mit KI', 'Funnel-Seite mit KI gestalten'), ('funnel-bestellseite/', 'Nächster Schritt', 'Bestellformular in den Funnel einbauen')],
))

ARTIKEL.append(dict(K,
    ordner='funnel-seite-mit-ki', kurz='Funnel-Seite mit KI gestalten',
    seitentitel='Eine Funnel-Seite mit KI gestalten – condooOS',
    titel='Eine Funnel-Seite <span>mit KI</span> gestalten',
    beschreibung='So baut dir die KI in condooOS eine fertige Angebotsseite: Auftrag mit Vorlage, Ergebnis prüfen, Knöpfe verlinken und Menü entfernen.',
    lead='Von Hand setzt du Bereich für Bereich zusammen. Die KI baut dir die ganze Seite in etwa einer Minute. Danach prüfst du drei Dinge, und die zeigen wir dir hier genau.',
    pills=pills(7),
    inhalt=[
        ('schritt', 1, 'KI im Baukasten öffnen', f'Öffne die Seite wie gewohnt über {ui("Bearbeiten")} im Ablauf. Klicke links auf das Sternchen-Symbol und dann auf {ui("Etwas Neues erstellen")}.'),
        ('bild', '01-chat.jpg', 'KI-Bereich im Baukasten mit Etwas Neues erstellen', P((78, 398, 214, 80), (4, 436, 36, 36))),
        ('schritt', 2, 'Auftrag schreiben', 'Je genauer dein Auftrag, desto weniger musst du später ändern. Nenne die Seite beim Namen und schreib dazu, dass die anderen Seiten unverändert bleiben sollen. Unsere Vorlage kannst du kopieren und anpassen.'),
        ('bild', '02-auftrag.jpg', 'Auftrag für die Angebotsseite', P((66, 565, 238, 134), (265, 659, 30, 30))),
        code('Gestalte nur die Seite „Angebotsseite B“, alle anderen Seiten\nbleiben unverändert.\nAngebot: Online-Kurs Atem-Grundkurs, vier Wochen, 97 Euro.\nFür Einsteiger mit wenig Zeit.\nAbschnitte: Begrüßung mit Knopf, drei Vorteile,\nAblauf in vier Wochen, Preis mit Knopf.\nBeide Knöpfe führen zur Bestellseite.\nStil: ruhig und hell, Salbeigrün. Alles auf Deutsch, Anrede Du.\nOhne Menü und ohne Fußzeile. Keine Kundenstimmen erfinden.'),
        ('schritt', 3, 'Kurz warten', 'Die KI arbeitet jetzt. Das dauert ungefähr eine Minute. Lass die Seite so lange offen.'),
        ('bild', '03-arbeitet.jpg', 'KI baut die Seite', P((358, 105, 877, 528))),
        ('schritt', 4, 'Ergebnis ansehen', 'Die Seite steht. Lies jetzt alle Texte einmal durch. Stimmen Preis, Dauer und Namen? Steht dort etwas, das du gar nicht anbietest? Dann ändere es, wie auf jeder anderen Seite auch.'),
        ('bild', '04-ergebnis.jpg', 'Fertige Angebotsseite der KI', P((358, 105, 877, 528))),
        ('schritt', 5, 'Prüfung 1: Führen die Knöpfe zum Ziel?', f'Klicke jeden Knopf an und schau rechts unter {ui("Eigenschaften")}. In unserem Beispiel war das Feld für die Seite <b>leer</b>. So ein Knopf führt ins Leere, und keiner kann kaufen. Wähle hier die Bestellseite aus.'),
        ('bild', '05-link.jpg', 'Knopf mit leerem Feld für die Seite', P((1126, 167, 123, 38), (1142, 73, 113, 32))),
        ('schritt', 6, 'Prüfung 2: Gibt es ein Menü, das du nicht willst?', 'Die KI legt manchmal trotzdem eine Kopfzeile und eine Fußzeile an, und zwar für <b>alle</b> Seiten im Funnel. Du entfernst sie zuerst an der Quelle: Klicke links auf die Bausteine und scrolle ganz nach unten zu <b>Global Sections</b>. Fahre mit der Maus über den Eintrag und klicke auf den Mülleimer. Mach das auch mit der Fußzeile.'),
        ('bild', '06-global.jpg', 'Globale Kopfzeile mit Mülleimer in den Bausteinen', P((265, 577, 22, 22), (67, 572, 226, 126), (4, 56, 36, 36))),
        ('schritt', 7, 'Menü von der Seite nehmen', 'Klicke danach auf der Seite in die Kopfzeile. Wähle ganz unten in der Leiste <b>Header</b> und klicke auf den Mülleimer am blauen Rahmen. Bei der Fußzeile heißt der Eintrag <b>Footer</b>.'),
        ('bild', '07-kopf.jpg', 'Markierte Kopfzeile mit Mülleimer', P((933, 179, 22, 24), (370, 695, 50, 21))),
        ('schritt', 8, 'Prüfung 3: Sind die anderen Seiten noch in Ordnung?', 'Speichere mit dem Disketten-Symbol. Öffne dann links in der Seitenliste nacheinander alle anderen Seiten und schau, ob dort noch alles stimmt.'),
        ('bild', '08-fertig.jpg', 'Fertige Seite ohne Menü und die Seitenliste', P((66, 152, 238, 174), (900, 24, 356, 53))),
        ('hinweis', 'Wichtig ist die Reihenfolge: erst unter <b>Global Sections</b> löschen, dann auf der Seite. Andersherum trägt condooOS das Menü nach dem Speichern wieder ein.'),
        ('html', '''  <h2>Deine Checkliste nach jeder KI-Seite</h2>
  <ul>
    <li>Preis, Dauer und Leistungen stimmen</li>
    <li>Jeder Knopf hat ein Ziel</li>
    <li>Die Bilder passen zu deinem Angebot</li>
    <li>In der Fußzeile steht das richtige Jahr</li>
    <li>Es gibt keine erfundenen Bewertungen oder Zahlen</li>
    <li>Die anderen Seiten sind unverändert</li>
  </ul>'''),
    ],
    faq=[
        ('Darf ich Kundenstimmen der KI stehen lassen?', 'Nein. Erfundene Bewertungen sind verboten und kosten Vertrauen. Schreib in den Auftrag „Keine Kundenstimmen erfinden“ und setze nur echte ein.'),
        ('Das Bild passt nicht.', 'Tausche es aus. Wie das geht, steht unter <a href="../bilder-austauschen/">Bilder austauschen</a>.'),
        ('Kann ich danach weiter mit der KI sprechen?', 'Ja. Schreib einfach, was anders werden soll, zum Beispiel „Mach den Text über dem Knopf kürzer“. Prüfe danach noch einmal die Knöpfe.'),
        ('Lohnt sich die KI überhaupt, wenn ich so viel prüfen muss?', 'Ja. Eine ganze Seite von Hand dauert deutlich länger als die Kontrolle. Text, Aufbau und Farben hast du nach einer Minute.'),
    ],
    weiter=[('funnel-bestellseite/', 'Nächster Schritt', 'Bestellformular in den Funnel einbauen'), ('funnel-seiten-bearbeiten/', 'Ohne KI', 'Funnel-Seiten von Hand bearbeiten')],
))

ARTIKEL.append(dict(K,
    ordner='funnel-bestellseite', kurz='Bestellformular im Funnel',
    seitentitel='Bestellformular in einen Funnel einbauen – condooOS',
    titel='<span>Bestellformular</span> in den Funnel einbauen',
    beschreibung='So kommt in condooOS dein Bestellformular auf die Bestellseite im Funnel – und das bedeutet die Meldung 404 im Baukasten.',
    lead='Auf der Bestellseite wird gekauft. Dafür baust du dein fertiges Bestellformular ein. Das sind nur ein paar Klicks, und bei der Meldung „404“ musst du nicht erschrecken.',
    pills=pills(4),
    inhalt=[
        ('html', '''  <h2>Bevor du startest</h2>
  <p>Du brauchst ein fertiges Bestellformular mit deinem Produkt und Preis. Wie du es anlegst, steht unter <a href="../checkout-formular/">Bestellformular erstellen</a>.</p>'''),
        ('schritt', 1, 'Bestellseite öffnen', 'Öffne im Baukasten links die Seitenliste und klicke auf deine Bestellseite. Sie ist zuerst leer.'),
        ('bild', '01-seite.jpg', 'Seitenliste mit der Bestellseite', P((66, 240, 238, 42), (4, 94, 36, 36))),
        ('schritt', 2, 'Baustein Formular wählen', 'Klicke links auf das Symbol für die Bausteine und scrolle bis zu <b>Formular</b>. Klicke darauf.'),
        ('bild', '02-baustein.jpg', 'Baustein Formular in der linken Leiste', P((71, 371, 106, 66), (4, 56, 36, 36))),
        ('schritt', 3, 'Dein Bestellformular auswählen', 'Rechts stehen alle deine Formulare. Klicke auf dein Bestellformular, es wird sofort eingesetzt.'),
        ('bild', '03-auswahl.jpg', 'Auswahl der Formulare', P((820, 321, 440, 48), (804, 153, 452, 48))),
        ('schritt', 4, 'Steht dort 404?', 'Dann ist alles richtig eingebaut, aber dein Formular ist noch nicht veröffentlicht. Öffne es unter <b>Formulare</b> und klicke dort auf <b>Veröffentlichen</b>. Speichere vorher diese Seite mit dem Disketten-Symbol.'),
        ('bild', '04-formular.jpg', 'Eingebautes Formular mit der Anzeige 404', P(SPEICHERN, (358, 105, 599, 528))),
        ('schritt', 5, 'In der Übersicht prüfen', f'Öffne im Ablauf oben die {ui("Übersicht")}. In der Spalte <b>Formular</b> muss neben deiner Bestellseite der Name des Formulars stehen.'),
        ('bild', '05-uebersicht.jpg', 'Übersicht mit dem Formular bei der Bestellseite', P((693, 502, 116, 24), (288, 486, 949, 56))),
        ('hinweis', 'Im Ablauf hat jede Seite auch ein eigenes Feld <b>Formular</b>. Klicke dafür auf die Bestellseite und scrolle rechts nach unten. Dort muss dasselbe Formular stehen wie auf der Seite.'),
        ('tipp', 'Schreib über das Formular noch einmal in einem Satz, was der Kunde bekommt. Darunter hilft ein kurzer Hinweis, wann es losgeht.'),
    ],
    faq=[
        ('Muss ich das Formular vor dem Funnel veröffentlichen?', 'Ja. Sonst sehen deine Besucher auf der Bestellseite statt des Formulars nur „404“.'),
        ('Wo ändere ich Preis und Produkt?', 'Im Formular selbst, nicht im Funnel. Deine Änderung erscheint auf der Seite, sobald du das Formular neu veröffentlichst.'),
        ('Geht das auch mit einem normalen Kontaktformular?', 'Ja, genauso. Für eine Anmeldung oder Beratung nimmst du statt des Bestellformulars einfach dein <a href="../formular-erstellen/">Kontaktformular</a>.'),
    ],
    weiter=[('funnel-veroeffentlichen/', 'Nächster Schritt', 'Funnel veröffentlichen'), ('checkout-formular/', 'Grundlage', 'Bestellformular erstellen')],
))

ARTIKEL.append(dict(K,
    ordner='split-test', kurz='Split-Test einrichten',
    seitentitel='Split-Test im Funnel: Welche Seite verkauft besser? – condooOS',
    titel='<span>Split-Test</span>: Welche Seite ist besser?',
    beschreibung='Split-Test in condooOS einfach erklärt: Besucher auf zwei Seiten verteilen, Gewichtung einstellen, Zahlen lesen und den Gewinner automatisch wählen lassen.',
    lead='Welche Überschrift verkauft besser? Raten musst du das nicht. Bei einem Split-Test sieht ein Teil deiner Besucher Seite A, der andere Seite B. Die Zahlen sagen dir, welche mehr bringt.',
    pills=pills(8),
    inhalt=[
        ('html', '''  <h2>So funktioniert ein Split-Test</h2>
  <p>Stell dir zwei Schaufenster vor. Durch die eine Tür schickst du die erste Hälfte der Leute, durch die andere die zweite. Am Abend zählst du, wo mehr gekauft wurde.</p>
  <p>Ein Beispiel mit Zahlen:</p>
  <ul>
    <li><b>Angebotsseite A:</b> 1.000 Besucher, 100 klicken weiter. Das sind <b>10 %</b>.</li>
    <li><b>Angebotsseite B:</b> 1.000 Besucher, 150 klicken weiter. Das sind <b>15 %</b>.</li>
  </ul>
  <p>Seite B gewinnt. Bei gleich vielen Besuchern bringt sie dir die Hälfte mehr Interessenten, ohne dass du einen Cent mehr für Werbung ausgibst.</p>'''),
        ('schritt', 1, 'Split-Test in den Ablauf setzen', ABLAUF + f'Links bei den Komponenten findest du {ui("Split-Test")}. Er gehört <b>vor</b> die Seiten, die du vergleichen willst. Klicke ihn an, dann öffnen sich rechts die Einstellungen.'),
        ('bild', '01-flow.jpg', 'Funnel mit einem Split-Test zwischen Start und zwei Angebotsseiten', P((505, 353, 90, 70), (16, 269, 247, 58))),
        ('schritt', 2, 'Varianten und Gewichtung', f'Jede Variante hat einen Namen und eine <b>Gewichtung</b>. Sie sagt, wie viel Prozent der Besucher dorthin kommen. Mit 50 und 50 teilst du gleichmäßig, das ist für den Anfang am besten. Zusammen müssen es 100 sein. Klicke auf {ui("Speichern")}.'),
        ('bild', '02-varianten.jpg', 'Varianten A und B mit je 50 Prozent', P((1166, 388, 63, 32), (942, 373, 212, 32), (1166, 548, 63, 32), (1095, 664, 170, 40))),
        ('schritt', 3, 'Mit den Seiten verbinden', 'Der Split-Test hat rechts für jede Variante einen eigenen Punkt. Ziehe von Punkt A eine Linie zur ersten Seite und von Punkt B zur zweiten. Danach führen beide Seiten wieder zur selben Bestellseite.'),
        ('bild', '03-verbinden.jpg', 'Zwei Ausgänge des Split-Tests führen zu zwei Seiten', P((588, 374, 50, 48), (685, 222, 110, 332))),
        ('schritt', 4, 'Nur eine Sache ändern', 'Beide Seiten sollten fast gleich sein. Ändere nur einen Punkt, zum Beispiel die Überschrift. Sind Text, Bild und Preis anders, weißt du am Ende nicht, woran es lag.'),
        ('bild', '04-seite.jpg', 'Überschrift der Angebotsseite A', P((374, 196, 302, 96))),
        ('schritt', 5, 'Gewinner automatisch wählen', f'Weiter unten in den Einstellungen gibt es den Schalter {ui("Declare a winner automatically")}. Ist er an, entscheidet condooOS selbst: Waren genug Besucher da, bekommt die bessere Seite alle Besucher und die andere keine mehr. Nach dem Einschalten musst du den Funnel neu veröffentlichen.'),
        ('bild', '05-gewinner.jpg', 'Schalter für den automatischen Gewinner', P((1196, 504, 32, 19), (925, 488, 320, 135))),
        ('schritt', 6, 'Zahlen vergleichen', f'Ist der Funnel online, stelle oben auf {ui("Live")}. Auf jeder Seite siehst du jetzt echte Besucher und bei <b>Konv.</b>, wie viel Prozent weitergegangen sind. Oben links wählst du den Zeitraum.'),
        ('bild', '06-live.jpg', 'Live-Ansicht mit Besuchern und Konversion', P((705, 15, 50, 25), (685, 274, 110, 24), (685, 449, 110, 24), (359, 10, 328, 35))),
        ('html', '''  <h2>Von Hand oder automatisch?</h2>
  <ul>
    <li><b>Automatisch</b> passt, wenn du viele Besucher hast und dich nicht darum kümmern möchtest.</li>
    <li><b>Von Hand</b> passt, wenn du selbst entscheiden willst. Hast du einen Sieger, klickst du bei dieser Variante auf <b>100 % hierher senden</b>, speicherst und veröffentlichst neu.</li>
  </ul>
  <h2>Was lohnt sich zu testen?</h2>
  <ul>
    <li>die Überschrift</li>
    <li>der Text auf dem Knopf, zum Beispiel „Jetzt Platz sichern“ oder „Kurs starten“</li>
    <li>das Bild ganz oben</li>
    <li>eine kurze gegen eine lange Seite</li>
  </ul>'''),
        ('hinweis', 'Entscheide nicht zu früh. Nach 20 Besuchern ist das Ergebnis Zufall. Warte lieber, bis auf jeder Seite ein paar Hundert Menschen waren, und lass den Test mindestens eine ganze Woche laufen.'),
    ],
    faq=[
        ('Kann ich mehr als zwei Seiten testen?', 'Ja, mit <b>Variante hinzufügen</b>. Denk daran: Je mehr Varianten, desto mehr Besucher brauchst du für ein klares Ergebnis. Die Gewichtung muss zusammen wieder 100 ergeben.'),
        ('Wann nehme ich keine 50 zu 50?', 'Wenn eine Seite schon gut läuft und du eine neue vorsichtig ausprobieren möchtest. Dann gib der alten zum Beispiel 80 und der neuen 20 Prozent.'),
        ('Was ist der Unterschied zur Bedingung?', 'Der Split-Test verteilt Besucher <b>zufällig</b>, um etwas herauszufinden. Die <a href="../funnel-bedingung/">Bedingung</a> schickt sie <b>gezielt</b> auf eine Seite, zum Beispiel alle von Instagram.'),
        ('Beide Seiten sind gleich gut. Was nun?', 'Dann war der Unterschied nicht wichtig für deine Besucher. Behalte eine Seite und teste etwas Größeres.'),
    ],
    weiter=[('funnel-simulator/', 'Passt dazu', 'Funnel-Simulator: Zahlen vorher durchrechnen'), ('funnel-bedingung/', 'Auch interessant', 'Besucher gezielt leiten')],
))

ARTIKEL.append(dict(K,
    ordner='funnel-bedingung', kurz='Bedingung im Funnel',
    seitentitel='Bedingung im Funnel: Besucher gezielt auf Seiten leiten – condooOS',
    titel='Besucher <span>gezielt leiten</span> mit Bedingungen',
    beschreibung='Bedingungen im condooOS-Funnel einfach erklärt: Regeln anlegen, Besucher nach Herkunft, Gerät oder Tag auf die passende Seite schicken.',
    lead='Wer von Instagram kommt, soll eine andere Seite sehen als jemand aus deinem Newsletter? Dafür gibt es die Bedingung. Sie ist wie ein Wegweiser: Sie prüft etwas und schickt den Besucher auf den passenden Weg.',
    pills=pills(8),
    inhalt=[
        ('html', '''  <h2>So denkt eine Bedingung</h2>
  <p>Sie funktioniert wie ein Satz mit „Wenn“ und „sonst“:</p>
  <p><b>Wenn</b> der Besucher von Instagram kommt, <b>dann</b> zeig ihm die Instagram-Seite. <b>Sonst</b> zeig ihm die normale Seite.</p>
  <p>Genau das bauen wir jetzt.</p>'''),
        ('schritt', 1, 'Bedingung hinzufügen', ABLAUF + f'Klicke links auf {ui("Bedingung")}. Rechts öffnen sich die Einstellungen mit einem ersten Zweig.'),
        ('bild', '01-neu.jpg', 'Komponente Bedingung und ihre Einstellungen', P((16, 343, 247, 58), (925, 309, 320, 298))),
        ('schritt', 2, 'Namen geben', 'Benenne oben die Bedingung, am besten als Frage: „Woher kommt der Besucher?“ Darunter bekommt der <b>Zweig</b> einen Namen. Ein Zweig ist ein möglicher Weg, hier „Von Instagram“.'),
        ('bild', '02-zweig.jpg', 'Zweig mit dem Namen Von Instagram', P((942, 348, 187, 32), (928, 79, 250, 26))),
        ('schritt', 3, 'Regel festlegen', 'Eine Regel hat vier Teile: <b>Was</b> wird geprüft (URL-Parameter), <b>welcher</b> genau (utm_source), <b>wie</b> wird verglichen (eq heißt „ist gleich“) und <b>womit</b> (instagram). Zusammen heißt das: Steht im Link utm_source=instagram, passt die Regel.'),
        ('bild', '03-regel.jpg', 'Regel mit URL-Parameter utm_source gleich instagram', P((955, 417, 240, 40), (955, 465, 126, 28), (1089, 465, 126, 40), (955, 513, 126, 28))),
        ('schritt', 4, 'Weitere Zweige', f'Mit {ui("Zweig hinzufügen")} ergänzt du mehr Wege, zum Beispiel für Facebook. condooOS geht sie von oben nach unten durch. Der <b>erste</b> Zweig, der passt, gewinnt. Passt keiner, geht es über <b>Andernfalls</b> weiter. Klicke auf {ui("Speichern")}.'),
        ('bild', '04-weitere.jpg', 'Zweig hinzufügen und Erklärung zur Reihenfolge', P((925, 460, 320, 40), (925, 516, 320, 108), (1095, 664, 170, 40))),
        ('schritt', 5, 'Mit den Seiten verbinden', 'Die Bedingung hat jetzt rechts mehrere Punkte: einen für jeden Zweig und unten <b>Otherwise</b>, das heißt „Andernfalls“. Ziehe von jedem Punkt eine Linie zur passenden Seite. Lass keinen Punkt frei.'),
        ('bild', '05-ausgaenge.jpg', 'Bedingung mit zwei Ausgängen', P((888, 386, 70, 50), (805, 369, 90, 65))),
        ('html', '''  <h2>So sieht dein Link für Instagram aus</h2>
  <p>Damit die Regel greift, hängst du an deinen Link ein Fragezeichen und die Angabe an. Diesen Link setzt du dann in dein Instagram-Profil:</p>'''),
        code('https://deine-adresse.de/angebot?utm_source=instagram'),
        ('html', '''  <h2>Was du alles prüfen kannst</h2>
  <ul>
    <li><b>URL-Parameter:</b> eine Angabe im Link, wie in unserem Beispiel</li>
    <li><b>Referrer:</b> die Seite, von der jemand kommt</li>
    <li><b>Seitenpfad:</b> die Seite, die gerade aufgerufen wird</li>
    <li><b>Gerät:</b> Handy oder Computer</li>
    <li><b>Sprache:</b> die Sprache im Browser</li>
    <li><b>Besucher:</b> neu oder schon einmal da gewesen</li>
    <li><b>Kontakt-Tag:</b> trägt der Kontakt ein bestimmtes Tag?</li>
    <li><b>Kontaktfeld:</b> was steht in einem Feld, zum Beispiel beim Ort?</li>
    <li><b>Besitzt Produkt:</b> hat jemand schon gekauft?</li>
    <li><b>Zufällig %:</b> ein fester Anteil der Besucher</li>
  </ul>
  <h2>Die Vergleiche auf Deutsch</h2>
  <ul>
    <li><b>eq</b> ist gleich, <b>neq</b> ist nicht gleich</li>
    <li><b>contains</b> enthält, <b>not_contains</b> enthält nicht</li>
    <li><b>starts_with</b> beginnt mit, <b>ends_with</b> endet mit</li>
    <li><b>exists</b> ist vorhanden, <b>not_exists</b> ist nicht vorhanden</li>
    <li><b>in</b> ist einer von mehreren Werten, <b>not_in</b> ist keiner davon</li>
  </ul>
  <h2>Mehrere Regeln in einem Zweig</h2>
  <p>Bei <b>Übereinstimmung</b> wählst du, wie streng es sein soll. <b>Alle Regeln</b> bedeutet: Alles muss stimmen, zum Beispiel „von Instagram“ <b>und</b> „am Handy“. <b>Beliebige Regel</b> bedeutet: Eine davon reicht.</p>'''),
        ('hinweis', 'Regeln zu Kontakten, also Tag, Kontaktfeld oder Produkt, greifen erst, <b>nachdem</b> jemand das Formular des Schritts abgeschickt hat. Vorher weiß condooOS nicht, wer da ist. Setze solche Bedingungen deshalb hinter die Seite mit dem Formular.'),
    ],
    faq=[
        ('Alle landen auf „Andernfalls“. Warum?', 'Meist ist ein kleiner Schreibfehler schuld. „Instagram“ im Link und „instagram“ in der Regel sind nicht dasselbe. Nimm am besten überall Kleinbuchstaben.'),
        ('Was passiert mit einem Zweig ohne Regel?', 'Er trifft nie zu. Lösche ihn oder gib ihm eine Regel.'),
        ('Bedingung oder Split-Test?', 'Die Bedingung leitet gezielt. Der <a href="../split-test/">Split-Test</a> verteilt zufällig, damit du zwei Seiten vergleichen kannst.'),
        ('Brauche ich das am Anfang?', 'Nein. Ein einfacher Funnel mit Angebot, Bestellung und Danke-Seite reicht zum Start. Bedingungen lohnen sich, wenn Besucher aus verschiedenen Quellen kommen.'),
    ],
    weiter=[('split-test/', 'Passt dazu', 'Split-Test einrichten'), ('tracking-links/', 'Auch interessant', 'Tracking-Links nutzen')],
))

ARTIKEL.append(dict(K,
    ordner='funnel-simulator', kurz='Funnel-Simulator',
    seitentitel='Funnel-Simulator: Umsatz und Gewinn vorher berechnen – condooOS',
    titel='<span>Funnel-Simulator</span>: Lohnt sich das?',
    beschreibung='So rechnest du in condooOS vor dem Start durch, was dein Funnel bringt: Besucher, Werbekosten, Konversion und Preis eintragen, Umsatz und Gewinn ablesen.',
    lead='Bevor du Geld für Werbung ausgibst, kannst du alles durchspielen: Wie viele Besucher brauchst du? Was darf ein Klick kosten? Bleibt am Ende etwas übrig? Der Simulator rechnet es dir aus.',
    pills=pills(8),
    inhalt=[
        ('html', '''  <h2>Drei Wörter vorab</h2>
  <ul>
    <li><b>Konversion</b> (Konv.) ist der Anteil der Besucher, die weitergehen. Klicken 10 von 100, sind das 10 %.</li>
    <li><b>CPC</b> sind die Kosten pro Klick, also was dich ein Besucher über Werbung kostet.</li>
    <li><b>ROAS</b> sagt, wie viel Umsatz ein Euro Werbung bringt. 4,55x heißt: Aus einem Euro werden 4,55 Euro Umsatz.</li>
  </ul>'''),
        ('schritt', 1, 'Besucher und Werbekosten', ABLAUF + f'Oben muss {ui("Plan")} eingestellt sein. Klicke auf den <b>Start</b>. Trage ein, wie viele Besucher du erwartest, was ein Klick kostet und über welchen Zeitraum. In unserem Beispiel: 2000 Besucher, 0,80 pro Klick, ein Monat. Dann speichern.'),
        ('bild', '01-start.jpg', 'Simulationswerte am Funnel-Start', P((942, 263, 297, 36), (942, 381, 141, 36), (1099, 366, 140, 36), (414, 15, 51, 25))),
        ('schritt', 2, 'Konversion je Seite', 'Klicke nacheinander jede Seite an und trage bei <b>Konv.-Rate %</b> ein, wie viel Prozent weitergehen. Wir nehmen 10 für Angebotsseite A und 15 für Angebotsseite B.'),
        ('bild', '02-rate.jpg', 'Konversionsrate der Angebotsseite A', P((942, 312, 286, 36))),
        ('schritt', 3, 'Preis eintragen', f'Klicke auf die Bestellseite. Trage auch hier die Konversion ein, im Beispiel 30. Klicke dann auf {ui("Angebot hinzufügen")}, gib Namen und Preis ein und speichere. Verkaufst du ein Abo, schaltest du <b>Wiederkehrend</b> ein.'),
        ('bild', '03-angebot.jpg', 'Angebot Atem-Grundkurs mit dem Preis 97', P((955, 566, 260, 32), (1095, 382, 133, 24), (942, 312, 286, 36))),
        ('schritt', 4, 'Ergebnis ansehen', 'Klicke oben auf das Kreisdiagramm. Ganz oben stehen Umsatz und Gewinn, darunter Kosten und ROAS. Änderst du einen Wert, rechnet condooOS sofort neu.'),
        ('bild', '04-ergebnis.jpg', 'Simulator mit Umsatz, Gewinn, Kosten und ROAS', P((486, 8, 40, 40), (926, 160, 320, 82), (926, 274, 210, 58))),
        ('schritt', 5, 'Monat für Monat', 'Weiter unten siehst du Umsatz und Kosten für jeden Monat. Das ist vor allem bei Abos spannend, denn dort wächst der Umsatz mit der Zeit.'),
        ('bild', '05-monate.jpg', 'Monatliche Aufschlüsselung', P((920, 467, 325, 67))),
        ('schritt', 6, 'Speichern', f'Klicke auf {ui("Änderungen speichern")}. Im Ablauf steht jetzt auf jeder Seite, wie viele Besucher ankommen und wie viele weitergehen.'),
        ('bild', '06-gespeichert.jpg', 'Funnel mit Planzahlen auf jeder Seite', P((900, 24, 356, 53), (905, 304, 110, 167))),
        ('html', '''  <h2>Die Rechnung zum Mitdenken</h2>
  <ul>
    <li>2.000 Besucher werden auf zwei Seiten verteilt, also je 1.000.</li>
    <li>Seite A: 10 % von 1.000 sind <b>100</b>. Seite B: 15 % von 1.000 sind <b>150</b>.</li>
    <li>Auf der Bestellseite kommen also <b>250</b> Menschen an.</li>
    <li>30 % davon kaufen, das sind <b>75</b> Bestellungen.</li>
    <li>75 mal 97 Euro sind <b>7.275 Euro Umsatz</b>.</li>
    <li>2.000 Klicks zu je 0,80 Euro kosten <b>1.600 Euro</b>.</li>
    <li>Übrig bleiben <b>5.675 Euro</b>, bevor deine anderen Kosten und Steuern abgehen.</li>
  </ul>
  <h2>So nutzt du das</h2>
  <p>Spiel mit den Zahlen. Was passiert, wenn der Klick 2 Euro kostet? Was, wenn nur 10 % kaufen statt 30? Trage auch einmal schlechte Werte ein. Bleibt selbst dann noch etwas übrig, kannst du beruhigt starten.</p>'''),
        ('hinweis', 'Der Simulator schätzt, er verspricht nichts. Die Werte im Beispiel sind frei gewählt. Trage lieber vorsichtige Zahlen ein und ersetze sie später durch deine echten.'),
    ],
    faq=[
        ('Welche Konversion soll ich eintragen, wenn ich noch keine Zahlen habe?', 'Fang vorsichtig an, zum Beispiel mit 5 % auf der Angebotsseite und 10 % auf der Bestellseite. Sobald dein Funnel läuft, nimmst du die echten Werte aus der Live-Ansicht.'),
        ('Warum steht dort ein Dollarzeichen?', 'Das ist nur die Anzeige im Simulator. Trage deine Beträge einfach in Euro ein, die Rechnung bleibt dieselbe.'),
        ('Ändert der Simulator etwas an meinem Funnel?', 'Nein. Es sind reine Planwerte. Deine Besucher sehen davon nichts, und deine echten Preise stehen im Bestellformular.'),
        ('Wo sehe ich echte Zahlen?', 'Stelle oben von <b>Plan</b> auf <b>Live</b> um. Mehr dazu steht unter <a href="../funnel-veroeffentlichen/">Funnel veröffentlichen</a>.'),
    ],
    weiter=[('funnel-veroeffentlichen/', 'Nächster Schritt', 'Funnel veröffentlichen'), ('split-test/', 'Passt dazu', 'Split-Test einrichten')],
))

ARTIKEL.append(dict(K,
    ordner='funnel-veroeffentlichen', kurz='Funnel veröffentlichen',
    seitentitel='Funnel veröffentlichen: Domain, Weiterleitungen, Live-Zahlen – condooOS',
    titel='Funnel <span>veröffentlichen</span> und Zahlen lesen',
    beschreibung='So bringst du deinen condooOS-Funnel online: Logo und eigene Domain, Weiterleitungen für alte Links, Veröffentlichen und echte Zahlen ansehen.',
    lead='Dein Funnel ist fertig? Dann fehlen nur noch ein paar Einstellungen, bevor er online geht. Danach siehst du, wie viele Menschen kommen und wo sie abspringen.',
    pills=pills(7),
    inhalt=[
        ('schritt', 1, 'Übersicht öffnen', f'Klicke im Ablauf oben auf {ui("Übersicht")}. Hier stehen alle Seiten mit Pfad, Formular und Status. Fehlt bei der Bestellseite das Formular, baue es zuerst ein.'),
        ('bild', '01-uebersicht.jpg', 'Übersicht mit allen Seiten des Funnels', P((288, 330, 949, 269))),
        ('schritt', 2, 'Logo einstellen', f'Gehe mit {ui("Flow bearbeiten")} zurück zum Ablauf und klicke oben auf das Zahnrad. Bei {ui("Logo auswählen")} hinterlegst du dein Logo.'),
        ('bild', '02-logo.jpg', 'Funnel-Einstellungen mit Logo', P((893, 250, 104, 32))),
        ('schritt', 3, 'Eigene Domain verbinden', f'Trage deine Adresse ein, zum Beispiel kurs.deine-firma.de. Darunter steht der Eintrag, den du bei deinem Domain-Anbieter anlegst. Klicke danach auf {ui("Domain speichern und prüfen")}. Das ist freiwillig, wirkt aber viel vertrauenswürdiger.'),
        ('bild', '03-domain.jpg', 'Domain und CNAME-Eintrag', P((764, 190, 481, 48), (790, 463, 429, 87), (790, 567, 429, 32))),
        ('schritt', 4, 'Alte Links weiterleiten', f'Ganz unten bei <b>Redirects</b> leitest du alte Adressen um. Links kommt der alte Pfad hin, rechts der neue. Klicke auf {ui("Add")} und dann auf {ui("Einstellungen speichern")}. Brauchst du nur, wenn du eine Seite umbenannt hast.'),
        ('bild', '04-weiterleitung.jpg', 'Weiterleitung von einem alten Pfad', P((1182, 493, 63, 40), (764, 493, 169, 40), (941, 493, 169, 40), (1015, 648, 233, 40))),
        ('schritt', 5, 'Veröffentlichen', f'Klicke in der Übersicht auf {ui("Veröffentlichen")}. Ab jetzt ist dein Funnel unter seiner Adresse erreichbar.'),
        ('bild', '05-live-schalten.jpg', 'Knopf Veröffentlichen in der Übersicht', P((444, 152, 146, 40), (409, 118, 760, 17))),
        ('schritt', 6, 'Echte Zahlen ansehen', f'Stelle im Ablauf oben auf {ui("Live")}. Du siehst Besucher, Aufrufe, Klicks, Konversionen und Umsatz. Auf jeder Seite steht außerdem, wie viele Menschen weitergehen.'),
        ('bild', '06-zahlen.jpg', 'Live-Ansicht mit Besuchern, Klicks und Umsatz', P((705, 15, 50, 25), (16, 62, 524, 20), (359, 10, 328, 35))),
        ('html', '''  <h2>Checkliste vor dem Start</h2>
  <ul>
    <li>Jeder Knopf führt auf die richtige Seite</li>
    <li>Das Bestellformular ist veröffentlicht und dein Zahlungskonto verbunden</li>
    <li>Impressum, Datenschutz und AGB sind verlinkt</li>
    <li>Alle Seiten sehen auch auf dem Handy gut aus</li>
    <li>Du hast den Funnel einmal selbst von vorn bis hinten durchgespielt</li>
  </ul>
  <h2>So liest du die Zahlen</h2>
  <p>Such die Seite mit der niedrigsten Konversion. Dort verlierst du die meisten Menschen, dort lohnt sich eine Verbesserung am meisten.</p>
  <ul>
    <li><b>Viele Besucher, kaum Klicks auf der Angebotsseite:</b> Überschrift, Bild oder Angebot überzeugen noch nicht. Probiere einen <a href="../split-test/">Split-Test</a>.</li>
    <li><b>Viele kommen zur Bestellseite, wenige kaufen:</b> Prüfe Preis, Zahlungsarten und ob das Formular zu lang ist.</li>
  </ul>
  <h2>301 oder 302?</h2>
  <p>Bei einer Weiterleitung nimmst du fast immer <b>301</b>. Das heißt „für immer umgezogen“, auch Google merkt sich das. <b>302</b> ist nur für eine kurze Zeit gedacht, zum Beispiel während einer Aktion.</p>'''),
        ('hinweis', 'Änderst du später etwas, siehst zuerst nur du das. Erst mit einem neuen Klick auf <b>Veröffentlichen</b> bekommen es auch deine Besucher zu sehen.'),
    ],
    faq=[
        ('Wie lange dauert es, bis meine Domain funktioniert?', 'Meist nur ein paar Minuten, im Einzelfall bis zu 48 Stunden. Klicke später einfach noch einmal auf <b>Domain speichern und prüfen</b>.'),
        ('Kann ich ohne eigene Domain starten?', 'Ja. Der Funnel hat von Anfang an eine Adresse, sie steht oben in der Übersicht. Eine eigene Domain kannst du später ergänzen.'),
        ('Was ist die 404-Seite in der Übersicht?', 'Sie erscheint, wenn jemand eine Adresse aufruft, die es nicht gibt. Schreib dort einen netten Satz hin und setze einen Knopf zu deinem Angebot.'),
        ('Was bedeutet „PWA (Mobile App)“ in den Einstellungen?', 'Damit können Besucher deine Seite wie eine App auf dem Handy ablegen. Für einen normalen Verkaufs-Funnel brauchst du das nicht.'),
    ],
    weiter=[('split-test/', 'Danach', 'Split-Test einrichten'), ('domain-verbinden/', 'Ausführlich', 'Eigene Domain verbinden')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
