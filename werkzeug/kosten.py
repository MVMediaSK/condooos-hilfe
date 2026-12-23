"""Kosten erklärt: Grundgebühr + Verbrauch + Preisliste (Video = Projekt 43).
Die Preise kommen direkt aus der Gebührenseite condoo-io-website/gebuehren/index.html (einzige Quelle).
Preise geändert? Dort zuerst ändern, dann hier: python3 werkzeug/kosten.py"""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUELLE = os.path.join(os.path.dirname(WURZEL), 'condoo-io-website/gebuehren/index.html')
STAND = 'Dezember 2026'
# Verständlichere Namen als auf der Gebührenseite (Schlüssel = data-p)
NAMEN = {'storage': 'Speicherplatz', 'band': 'Datenübertragung', 'wa-grund': 'WhatsApp über WhatsApp Web, Grundgebühr', 'wa': 'WhatsApp-Unterhaltung', 'and-grund': 'Android-SMS, Grundgebühr'}


def preise():
    s = open(QUELLE, encoding='utf-8').read(); P = {}; aus = ''
    rein = lambda x: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x)).strip()
    tabellen = re.findall(r'<div class="fee-table gb-t".*?<h3>(.*?)</h3>.*?<tbody>(.*?)</tbody>', s, re.S)
    assert len(tabellen) == 4, len(tabellen)
    for name, tb in tabellen:
        aus += f'  <h3 class="pt">{name}</h3>\n  <table class="preise"><thead><tr><th>Leistung</th><th>Einheit</th><th>Preis</th></tr></thead><tbody>\n'
        for tr in re.findall(r'<tr.*?</tr>', tb, re.S):
            if 'fee-g' in tr:
                t = re.sub(r'<span class="fee-land">(.*?)</span>', r' (\1)', tr)
                aus += f'    <tr class="gr"><th colspan="3">{rein(t)}</th></tr>\n'; continue
            k = re.search(r'data-p="([^"]+)"', tr); k = k.group(1) if k else ''
            tr = re.sub(r'<a class="fee-st".*?</a>', '', tr, flags=re.S)
            tr = re.sub(r'<span class="fee-soon">.*?</span>', ' (kommt bald)', tr)
            td = [re.sub(r'<small.*?</small>|<span class="fee-(?:sub|hin)[^>]*>.*?</span>', lambda m: ' – ' + rein(m.group(0)), x, flags=re.S) for x in re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)]
            assert len(td) == 3, tr
            n, e, p = map(rein, td); P[k] = p
            n = n.replace('KI-Chat – Chat-Agent für Deine Besucher', 'KI-Chat für deine Website-Besucher').replace('KI-Assistent – Nur im Whitelabel-Plan', 'KI-Assistent (nur im Whitelabel-Plan)').replace('KI Voice – zzgl. Gesprächskosten', 'KI-Telefonstimme (KI Voice), zzgl. Gesprächskosten').replace('KI Transkription – (wird lokal transkribiert, ohne externen Dienst)', 'KI-Transkription').replace('KI Text', 'KI-Texte')
            aus += f'    <tr><td>{NAMEN.get(k, n)}</td><td>{e}</td><td class="p">{p}</td></tr>\n'
        aus += '  </tbody></table>\n'
    return P, aus


P, LISTE = preise()
z = lambda k: float(P[k].replace('$', '').replace(',', '.'))
# Texte unten rechnen mit diesen Werten. Bricht hier etwas ab: Beispiele im Text anpassen.
assert (z('mail'), z('sms-aus'), z('storage')) == (0.0012, 0.099, 0.05), 'Preise geändert: Rechenbeispiele prüfen'
CSS = '''  <style>
  .preise{width:100%;border-collapse:collapse;font-size:16px;margin:0 0 8px;background:var(--card);border:1px solid var(--line);border-radius:12px;border-spacing:0;overflow:hidden}
  .preise th,.preise td{text-align:left;padding:10px 14px;border-bottom:1px solid var(--line);vertical-align:top}
  .preise thead th{font-size:14px;color:var(--muted);font-weight:500}
  .preise tr:last-child td{border-bottom:0}
  .preise .gr th{background:var(--soft);font-weight:600;font-size:15px}
  .preise td:nth-child(2){color:var(--muted)}
  .preise td:last-child,.preise thead th:last-child{text-align:right;white-space:nowrap;font-weight:600}
  .preise .sum td{background:var(--soft);font-weight:700;color:var(--text)}
  .pt{font-size:22px;font-weight:600;margin:32px 0 12px}
  @media (max-width:640px){.preise{font-size:15px}.preise th,.preise td{padding:9px 9px}.bsp th:nth-child(2),.bsp td:nth-child(2){display:none}}
  </style>'''
BEISPIEL = '''  <table class="preise bsp"><thead><tr><th>Dein Monat</th><th>Rechnung</th><th>Verbrauch</th></tr></thead><tbody>
    <tr><td>2 Newsletter an je 1.000 Kontakte</td><td>2.000 × 0,0012 $</td><td>2,40 $</td></tr>
    <tr><td>20 SMS als Terminerinnerung</td><td>20 × 0,099 $</td><td>1,98 $</td></tr>
    <tr><td>100 Nachrichten vom KI-Chat</td><td>100 × 0,015 $</td><td>1,50 $</td></tr>
    <tr><td>20 GB Speicherplatz</td><td>20 × 0,05 $</td><td>1,00 $</td></tr>
    <tr class="sum"><td>Zusammen</td><td></td><td>6,88 $ ≈ 6,43 €</td></tr>
  </tbody></table>'''

ARTIKEL = dict(kat_id='konto', kat_name='Einstellungen',
    ordner='kosten-erklaert', kurz='Kosten einfach erklärt', video='kosten-erklaert.mp4',
    seitentitel='Warum zahle ich für E-Mails extra? Kosten und Preise in condooOS',
    titel='Warum zahle ich <span>für E-Mails extra?</span>',
    beschreibung='Grundgebühr und Verbrauch in condooOS einfach erklärt: was schon drin ist, was nach Verbrauch kostet, wie weit 10 € Guthaben reichen und alle Preise auf einen Blick.',
    lead='Die kurze Antwort: Fast alles ist schon drin. Deine Grundgebühr ist wie ein Auto mit Vollausstattung, Service und Wartung inklusive. Nur den Sprit zahlst du nach Strecke, und die erste Tankfüllung geht jeden Monat auf uns.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Wallet & Abrechnung', 'Für alle Nutzer', 'Mit Preisliste'],
    inhalt=[
        ('html', CSS),
        ('tipp', 'Du suchst nur die Preise? <a href="#preisliste">Direkt zur Preisliste</a>.'),
        ('h2', 'So funktioniert’s: wie bei einem Auto'),
        ('schritt', 1, 'Die Grundgebühr ist dein Auto', 'Es steht fahrbereit vor deiner Tür, und zwar mit Vollausstattung: Websites, Kontakte, Kalender, Automationen, Kurse und alles andere. Du musst kein teureres Modell nehmen, um eine Funktion freizuschalten.'),
        ('bild', '01-alles-eingebaut.jpg', 'Auto mit Vollausstattung: Websites, Kontakte, Kalender, Automationen und Kurse sind eingebaut', []),
        ('schritt', 2, 'Service und Wartung sind dabei', 'Bei einem Auto kommen Werkstatt und Inspektion noch obendrauf. Hier nicht: Um Server, Updates und Support kümmern wir uns. Das steckt alles in deiner Grundgebühr.'),
        ('bild', '02-service.jpg', 'Auto auf der Hebebühne: Server, Updates und Support sind schon dabei', []),
        ('schritt', 3, 'Nur den Sprit zahlst du nach Strecke', 'Eine verschickte E-Mail, eine SMS, eine Gesprächsminute oder eine KI-Antwort verursacht jedes Mal echte Kosten, zum Beispiel für Versand, Telefonnetz oder Rechenleistung. Deshalb zahlst du sie nach Verbrauch: Fährst du wenig, tankst du wenig.'),
        ('bild', '03-verbrauch.jpg', 'E-Mail, SMS, Telefonat und KI-Chat werden nach Verbrauch berechnet', []),
        ('schritt', 4, 'Die erste Tankfüllung geht auf uns', 'Im Complete-Plan sind <b>jeden Monat 10 € Guthaben</b> schon dabei. Dein Verbrauch wird zuerst davon abgezogen. Erst wenn du mehr brauchst, tankst du nach.'),
        ('bild', '04-tankfuellung.jpg', 'Volle Tankanzeige: 10 Euro Guthaben jeden Monat im Complete-Plan', []),
        ('h2', 'Warum ist nicht einfach alles pauschal?'),
        ('html', '  <p>Weil das unfair wäre. Eine Pauschale müsste auch die Kosten von allen abdecken, die sehr viel verschicken. Die Grundgebühr wäre dann für alle höher, und wer nur ab und zu eine E-Mail schreibt, würde für die Vielfahrer mitbezahlen.</p>\n  <p>So zahlt jeder nur seinen eigenen Sprit. Und wenn dein Verbrauch steigt, hat das meist einen schönen Grund: Du erreichst mehr Menschen.</p>'),
        ('bild', '05-fair.jpg', 'Vergleich: Bei einer Pauschale zahlt Lena für Tom mit, nach Verbrauch zahlt jeder nur seinen eigenen', []),
        ('h2', 'Was ist drin, was kostet extra?'),
        ('html', '''  <p><b>In der Grundgebühr (Complete, 97 € im Monat zzgl. USt.) ist drin:</b></p>
  <ul>
    <li>alle Funktionen, ohne späteren Paketwechsel</li>
    <li>unbegrenzt viele Kontakte</li>
    <li>2 vollwertige Accounts, jeder mit bis zu 10 Mitarbeiterzugängen</li>
    <li>Server, Updates und Support</li>
    <li>jeden Monat 10 € Guthaben für deinen Verbrauch</li>
  </ul>
  <p><b>Nach Verbrauch zahlst du zum Beispiel:</b> E-Mails, SMS, Telefonate, KI, Speicherplatz und Datenübertragung.</p>
  <p><b>Eine eigene Monatsgebühr haben nur Extras, die du selbst dazubuchst:</b> zum Beispiel eine Telefonnummer, die WhatsApp-Anbindung, Android-SMS oder eine eigene IP-Adresse. Brauchst du sie nicht, zahlst du dafür auch nichts.</p>'''),
        ('h2', 'Wie weit komme ich mit 10 €?'),
        ('html', '  <p>1.000 E-Mails kosten 1,20 $. Verschickst du nur E-Mails, reichen 10 € für <b>rund 8.900 E-Mails im Monat</b>. Und so könnte ein ganz normaler Monat aussehen:</p>\n' + BEISPIEL + '\n  <p>In diesem Beispiel ist alles vom Guthaben gedeckt. Du zahlst <b>nichts extra</b>.</p>'),
        ('bild', '06-reichweite.jpg', '8.900 E-Mails mit 10 Euro Guthaben, jeden Monat', []),
        ('html', '  <p><small>Beispielrechnung, netto, umgerechnet mit 1 € = 1,07 $. Es gilt der Kurs am Tag der Nutzung.</small></p>'),
        ('html', '\n  <h2 id="preisliste" style="scroll-margin-top:90px">Preisliste: Was kostet was?</h2>\n  <p>Stand: %s. Alle Preise in US-Dollar und zzgl. USt. Abgezogen wird in Euro, zum Kurs des Tages. SMS, MMS und Telefon gelten für Deutschland, in anderen Ländern kann es abweichen.</p>\n' % STAND + LISTE +
            '  <p><small>„Preis folgt“ heißt nicht kostenlos. Die WhatsApp-Anbindung läuft über WhatsApp Web und ist nicht für Massenversand gedacht. Änderungen vorbehalten.</small></p>\n  <p>Die immer aktuelle Liste mit Rechner findest du auf <a href="https://condoo.io/gebuehren/">condoo.io/gebuehren</a>.</p>'),
    ],
    faq=[
        ('Muss ich jeden Monat extra bezahlen?', 'Nein. Solange dein Verbrauch im enthaltenen Guthaben bleibt, zahlst du nur deine Grundgebühr.'),
        ('Kann es teuer werden, ohne dass ich es merke?', 'Der Verbrauch wird von deinem Guthaben im Wallet abgezogen. Nachgeladen wird nur, wenn du selbst auflädst oder die <a href="../automatisch-aufladen/">automatische Aufladung</a> einschaltest. Unter <a href="../ausgaben-ansehen/">Ausgaben</a> siehst du für jeden Tag, was du verbraucht hast.'),
        ('Was passiert, wenn mein Guthaben leer ist?', 'Dann können zum Beispiel E-Mails oder Anrufe stehen bleiben, bis du <a href="../wallet-aufladen/">wieder auflädst</a>. Mit der automatischen Aufladung passiert das nicht so leicht.'),
        ('Kann ich das Guthaben in den nächsten Monat mitnehmen?', 'Das Monatsguthaben von uns nicht. Was davon übrig ist, verfällt, sobald sich dein Plan verlängert. Dafür gibt es dann wieder neues.'),
        ('Kosten mehr Kontakte oder Mitarbeiter extra?', 'Kontakte nicht, sie sind unbegrenzt. Mitarbeiterzugänge sind bis zu 10 pro Account ohne Aufpreis dabei.'),
        ('Warum stehen die Preise in Dollar?', 'Die Nutzungskosten werden in US-Dollar berechnet. Dein Wallet läuft trotzdem in Euro, umgerechnet wird automatisch zum Kurs des Tages.'),
        ('Gilt das auch für mich, wenn ich einen anderen Plan habe?', 'Das Prinzip ist gleich, aber Grundgebühr und Guthaben können anders sein. Nutzt du die Software unter der Marke eines anderen Anbieters, gelten dessen Preise. Deine eigenen Preise stehen immer im Wallet unter <a href="../ausgaben-ansehen/">Nutzungstarife</a>.'),
    ],
    weiter=[('ausgaben-ansehen/', 'Nächster Schritt', 'Ausgaben und Preise ansehen'), ('wallet-aufladen/', 'Passt dazu', 'Dein Wallet aufladen'), ('automatisch-aufladen/', 'Passt dazu', 'Wallet automatisch aufladen')],
)

if __name__ == '__main__':
    bauen(ARTIKEL, WURZEL)
