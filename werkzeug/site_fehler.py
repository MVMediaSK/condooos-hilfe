"""Kategorie „Sites“ – Hilfe bei Problemen im Seiten-Editor (Anleitungen mit Bildern, ohne Video).
Neu bauen: python3 werkzeug/site_fehler.py"""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='webseiten', kat_name='Sites')
ui = lambda t: f'<span class="ui">{t}</span>'
code = lambda t: ('html', '  <p><b>Zum Kopieren:</b></p>\n  <pre style="background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:18px 20px;white-space:pre-wrap;overflow-wrap:anywhere;font-size:14px;line-height:1.6;margin:18px 0">' + html.escape(t, quote=False) + '</pre>')
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='elemente-unsichtbar', kurz='Elemente sind unsichtbar',
    seitentitel='Elemente im Seiten-Editor sind transparent und nicht sichtbar – condooOS',
    titel='Elemente im Seiten-Editor sind <span>transparent und nicht sichtbar</span>',
    beschreibung='Deine Seite ist im condooOS-Editor fast leer, obwohl alle Blöcke da sind? So machst du durchsichtige Elemente mit ein paar Zeilen CSS wieder sichtbar.',
    lead='Du hast eine fertige Seite eingefügt, und im Editor ist sie fast leer. Fährst du mit der Maus darüber, erscheinen aber Rahmen. Keine Sorge: Es ist alles da, die Elemente sind nur durchsichtig. Mit ein paar Zeilen CSS siehst du sie wieder.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Sites', 'Für extern erstellte Seiten'],
    inhalt=[
        ('html', '''  <h2>Woran du das Problem erkennst</h2>
  <ul>
    <li>Die Seite wurde außerhalb von condooOS erstellt, zum Beispiel mit condooPage, Claude oder ChatGPT, und als Code eingefügt.</li>
    <li>Im Editor siehst du nur einen Teil, oft nur den Kopf der Seite. Darunter ist alles leer.</li>
    <li>Fährst du mit der Maus über die leere Fläche, erscheinen Rahmen um unsichtbare Blöcke.</li>
  </ul>'''),
        ('bild', '01-unsichtbar.jpg', 'Seite im Editor: Nur der Kopf ist zu sehen, darunter erscheint beim Drüberfahren ein leerer Rahmen', P((190, 212, 935, 90))),
        ('html', '''  <h2>Warum passiert das?</h2>
  <p>Viele Seiten blenden ihre Blöcke erst beim Scrollen sanft ein. Dafür sind zwei Teile nötig:</p>
  <ul>
    <li><b>Das CSS</b> macht die Blöcke am Anfang durchsichtig.</li>
    <li><b>Ein kleines JavaScript</b> macht sie sichtbar, sobald man zu ihnen scrollt.</li>
  </ul>
  <p>Im Editor läuft dieses JavaScript nicht. Deshalb bleiben die Blöcke dort durchsichtig. Die Lösung ist eine kleine CSS-Regel, die <b>nur im Editor</b> gilt und dort alles anzeigt. Auf deiner veröffentlichten Seite bleibt die Animation erhalten.</p>

  <h2>So machst du die Elemente sichtbar</h2>'''),
        ('schritt', 1, 'Code-Editor öffnen', f'Öffne deine Seite im Editor und klicke oben in der Leiste auf {ui("Code-Editor")}. Fahre mit der Maus über die Symbole, dann siehst du ihre Namen.'),
        ('bild', '02-code-editor.jpg', 'Symbol Code-Editor in der oberen Leiste', P((807, 5, 37, 37))),
        ('schritt', 2, 'Reiter CSS wählen', f'Klicke im Code-Editor auf den Reiter {ui("CSS")}. Lass alles stehen, was dort schon steht, und setze den Cursor ganz ans Ende.'),
        ('schritt', 3, 'Passenden Code einfügen', 'Welcher Code passt, hängt davon ab, womit die Seite erstellt wurde. Beide Fassungen stehen gleich darunter. Füge deine in einer neuen Zeile am Ende ein.'),
        ('bild', '03-css.jpg', 'Reiter CSS mit dem eingefügten Code am Ende und dem Knopf Änderungen übernehmen', P((36, 402, 420, 107), (370, 97, 43, 28), (1053, 37, 186, 32))),
        ('schritt', 4, 'Änderungen übernehmen', f'Klicke auf {ui("Änderungen übernehmen")}. Die Blöcke sind jetzt im Editor zu sehen, und du kannst sie bearbeiten. Klicke danach oben rechts auf das Speichern-Symbol.'),
        ('bild', '04-sichtbar.jpg', 'Dieselbe Seite im Editor, jetzt sind alle Blöcke zu sehen', P((190, 205, 935, 427), (1047, 5, 37, 37))),
        ('html', '''  <h2>Fassung A: Seite aus condooPage</h2>
  <p>Diesen Code kannst du ohne Änderung übernehmen:</p>'''),
        code('''/* Nur im Editor: animierte Blöcke immer anzeigen */
.cs .cs-anim[data-gjs-type]:not(.cs-anim-reihe),
.cs .cs-anim-reihe > [data-gjs-type] {
  opacity: 1 !important;
  transform: none !important;
  filter: none !important;
}'''),
        ('html', '''  <h2>Fassung B: Seite von Claude, ChatGPT oder einem anderen Programm</h2>
  <p>Hier heißen die animierten Blöcke auf jeder Seite anders. Du brauchst also zuerst ihren Namen, die sogenannte <b>Klasse</b>. So findest du ihn:</p>
  <ol>
    <li>Suche im Reiter <span class="ui">CSS</span> nach <code>opacity: 0</code> oder <code>opacity:0</code>.</li>
    <li>Schau, was direkt vor der geschweiften Klammer steht. Bei <code>.fade-in { opacity: 0; … }</code> ist der Name <code>.fade-in</code>. Andere häufige Namen sind <code>.reveal</code> oder <code>.animate</code>.</li>
    <li>Ersetze im folgenden Code <code>.fade-in</code> durch deinen Namen. Der Punkt davor gehört dazu.</li>
  </ol>'''),
        code('''/* Nur im Editor: animierte Blöcke immer anzeigen */
[data-gjs-type].fade-in {
  opacity: 1 !important;
  visibility: visible !important;
  transform: none !important;
  filter: none !important;
}'''),
        ('hinweis', 'Nicht jedes <code>opacity: 0</code> gehört zu einer Einblendung. Auch Menüs, die erst beim Klicken aufgehen, sind so versteckt. Trage nur die Klasse ein, die an den unsichtbaren Blöcken hängt.'),
        ('html', '''  <h2>Du findest den Namen nicht? Lass die KI suchen</h2>
  <p>Gib der KI, die deine Seite erstellt hat, diesen Auftrag. Hast du den Chat nicht mehr, kopiere den Code deiner Seite dazu.</p>'''),
        code('''Ich habe diese Seite in den Editor von condooOS eingefügt (er basiert auf GrapesJS). Dort läuft das JavaScript der Seite nicht. Deshalb bleiben alle Blöcke unsichtbar, die erst beim Scrollen eingeblendet werden.

Schreibe mir eine CSS-Regel, die ich ans Ende meines CSS setze:
- Sie gilt nur im Editor. Dort hat jedes Element das Attribut data-gjs-type.
- Sie zeigt alle Blöcke an, die am Anfang per CSS versteckt sind (opacity, visibility, transform, filter), jeweils mit !important.
- Menüs, Popups und andere Teile, die erst beim Klicken aufgehen, bleiben versteckt.
- Auf der veröffentlichten Seite bleibt die Animation unverändert.

Gib mir nur das fertige CSS.'''),
        ('tipp', 'Lässt du eine neue Seite von einer KI erstellen, schreibe gleich dazu: „Verzichte auf Einblend-Animationen beim Scrollen.“ Dann tritt das Problem gar nicht erst auf.'),
    ],
    faq=[
        ('Sehen meine Besucher die Seite auch leer?', 'Normalerweise nicht, denn auf der veröffentlichten Seite läuft das JavaScript. Öffne sie zur Sicherheit einmal im Browser und scrolle ganz nach unten. Fehlen dort auch Blöcke, wurde das JavaScript wahrscheinlich nicht mit eingefügt. Es gehört im Code-Editor in den Reiter <span class="ui">JS</span>.'),
        ('Geht dadurch meine Animation verloren?', 'Nein. Die Regel gilt nur für Elemente mit der Kennung <code>data-gjs-type</code>, und die gibt es nur im Editor. Beim Veröffentlichen fällt sie weg, und deine Blöcke blenden wie gewohnt ein.'),
        ('Ich habe den Code eingefügt, aber es ist immer noch alles leer.', 'Prüfe drei Dinge: Steht der Code ganz am Ende im Reiter <span class="ui">CSS</span>? Hast du auf <span class="ui">Änderungen übernehmen</span> geklickt? Und stimmt bei Fassung B der Name der Klasse genau, mit dem Punkt davor?'),
        ('Muss ich das auf jeder Seite machen?', 'Ja, auf jeder eingefügten Seite, bei der Blöcke unsichtbar sind. Überträgst du eine Seite später noch einmal neu, wird ihr CSS ersetzt. Dann fügst du den Code wieder ein.'),
        ('Betrifft das auch Seiten, die ich direkt in condooOS baue?', 'Nein, hier geht es um Seiten, die außerhalb erstellt und als Code eingefügt wurden.'),
    ],
    weiter=[('webseite-bearbeiten/', 'Nächster Schritt', 'Seiten, Einstellungen und Veröffentlichen'), ('website-handy/', 'Passt dazu', 'Website auf dem Handy prüfen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
