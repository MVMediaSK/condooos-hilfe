"""Kosten erklärt: Grundgebühr + Verbrauch + Preisliste (Video = Projekt 43).
Die Preise kommen von der Webseite https://condoo.io/gebuehren/ (einzige Quelle).
Läuft täglich von selbst bei GitHub (.github/workflows/preise.yml) und lädt Änderungen hoch.
Von Hand: python3 werkzeug/kosten.py   Test: PREIS_QUELLE=/pfad/datei.html python3 werkzeug/kosten.py"""
import datetime, math, os, re, sys, time, urllib.request
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUELLE = os.environ.get('PREIS_QUELLE') or 'https://condoo.io/gebuehren/'
SEITE = os.path.join(WURZEL, 'kosten-erklaert/index.html')
HEUTE = datetime.datetime.now(ZoneInfo('Europe/Berlin')).date()
MONATE = 'Januar Februar März April Mai Juni Juli August September Oktober November Dezember'.split()
# Verständlichere Namen als auf der Gebührenseite (Schlüssel = data-p)
NAMEN = {'storage': 'Speicherplatz', 'band': 'Datenübertragung', 'wa-grund': 'WhatsApp über WhatsApp Web, Grundgebühr', 'wa': 'WhatsApp-Unterhaltung', 'and-grund': 'Android-SMS, Grundgebühr'}


def laden():
    if not QUELLE.startswith('http'):
        return open(QUELLE, encoding='utf-8').read()
    for n in range(4):
        try:
            anfrage = urllib.request.Request(QUELLE + '?t=%d' % time.time(), headers={'User-Agent': 'Mozilla/5.0 (Preisabgleich Hilfe-Center)', 'Cache-Control': 'no-cache'})
            return urllib.request.urlopen(anfrage, timeout=30).read().decode('utf-8')
        except OSError as e:
            if n == 3: raise
            print('Webseite nicht erreichbar, neuer Versuch:', e); time.sleep(15)


def preise(s):
    P = {}; aus = ''
    rein = lambda x: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x)).strip()
    tabellen = re.findall(r'<div class="fee-table gb-t".*?<h3>(.*?)</h3>.*?<tbody>(.*?)</tbody>', s, re.S)
    assert len(tabellen) >= 4, len(tabellen)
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


ROH = laden()
P, LISTE = preise(ROH)
assert len(P) >= 20, 'Zu wenige Preise gefunden, Aufbau der Gebührenseite geändert?'


def z(k):
    """Preis als Zahl, z. B. z('mail') = 0.0012"""
    m = re.fullmatch(r'([\d.]*\d(?:,\d+)?) \$', P[k].replace('\xa0', ' '))
    assert m, 'Preis nicht lesbar: %s = %s' % (k, P[k])
    return float(m.group(1).replace('.', '').replace(',', '.'))


def zahl(muster):
    t = re.sub(r'<[^>]+>', '', ROH).replace('\xa0', ' ').replace('&nbsp;', ' ')
    m = re.search(muster, t); assert m, 'Nicht gefunden: ' + muster
    return float(m.group(1).replace('.', '').replace(',', '.'))


def de(x, n=2): return f'{x:,.{n}f}'.replace(',', ' ').replace('.', ',').replace(' ', '.')
def glatt(x): return de(x, 0 if x == int(x) else 2)


GRUND, GUTH, KURS = zahl(r'Complete \((\d[\d.,]*) € pro Monat'), zahl(r'Monatlich (\d[\d.,]*) € Nutzungsguthaben'), zahl(r'1 € = (\d+,\d+) \$')
G = glatt(GUTH)
MAILS = math.floor(GUTH * KURS / z('mail') / 100) * 100
POSTEN = [('2 Newsletter an je 1.000 Kontakte', 2000, 'mail'), ('20 SMS als Terminerinnerung', 20, 'sms-aus'), ('100 Nachrichten vom KI-Chat', 100, 'chat'), ('20 GB Speicherplatz', 20, 'storage')]
SUMME = sum(n * z(k) for _, n, k in POSTEN); EURO = SUMME / KURS
GEDECKT = ('In diesem Beispiel ist alles vom Guthaben gedeckt. Du zahlst <b>nichts extra</b>.' if EURO <= GUTH else
           f'Davon deckt dein Guthaben {G} €. Du zahlst in diesem Beispiel also nur <b>{de(EURO - GUTH)} € extra</b>.')
# Diese Werte sind im Video bzw. in den Bildern zu sehen (Stand 23.12.2026)
IM_VIDEO = {'mail': .0012, 'sms-aus': .099, 'aus': .029, 'chat': .015, 'bild': .035, 'nr': 2.9, 'storage': .05, 'site1': .10}
GLEICH = lambda *k: all(k_ in P and re.search(r'\d', P[k_]) and z(k_) == IM_VIDEO[k_] for k_ in k)
MAILS_OK = MAILS == 8900 and KURS == 1.07 and GUTH == 10 and GLEICH('mail')
VIDEO_OK = MAILS_OK and GLEICH(*IM_VIDEO)
bild = lambda ok, *b: [('bild', *b, [])] if ok else []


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
BEISPIEL = ('  <table class="preise bsp"><thead><tr><th>Dein Monat</th><th>Rechnung</th><th>Verbrauch</th></tr></thead><tbody>\n'
    + ''.join(f'    <tr><td>{t}</td><td>{glatt(n)} × {P[k]}</td><td>{de(n * z(k))} $</td></tr>\n' for t, n, k in POSTEN)
    + f'    <tr class="sum"><td>Zusammen</td><td></td><td>{de(SUMME)} $ ≈ {de(EURO)} €</td></tr>\n  </tbody></table>')
VORBEHALT = 'Irrtümer und Änderungen vorbehalten. Maßgeblich sind die tagesaktuellen Preise auf <a href="https://condoo.io/gebuehren/">condoo.io/gebuehren</a>.'


def artikel(stand):
    datum = f'{stand.day}. {MONATE[stand.month - 1]} {stand.year}'
    return dict(kat_id='konto', kat_name='Einstellungen',
    ordner='kosten-erklaert', kurz='Kosten einfach erklärt', video='kosten-erklaert.mp4',
    seitentitel='Warum zahle ich für E-Mails extra? Kosten und Preise in condooOS',
    titel='Warum zahle ich <span>für E-Mails extra?</span>',
    beschreibung='Grundgebühr und Verbrauch in condooOS einfach erklärt: was schon drin ist, was nach Verbrauch kostet, wie weit ' + G + ' € Guthaben reichen und alle Preise auf einen Blick.',
    lead='Die kurze Antwort: Fast alles ist schon drin. Deine Grundgebühr ist wie ein Auto mit Vollausstattung, Service und Wartung inklusive. Nur den Sprit zahlst du nach Strecke, und die erste Tankfüllung geht jeden Monat auf uns.',
    pills=['⏱ ca. 5 Minuten', 'Bereich: Wallet & Abrechnung', 'Für alle Nutzer', 'Mit Preisliste'],
    inhalt=[
        ('html', CSS),
        *([] if VIDEO_OK else [('hinweis', 'Einige Preise haben sich seit der Aufnahme des Videos geändert. Es gilt die <a href="#preisliste">Preisliste</a> weiter unten.')]),
        ('tipp', 'Du suchst nur die Preise? <a href="#preisliste">Direkt zur Preisliste</a>.'),
        ('h2', 'So funktioniert’s: wie bei einem Auto'),
        ('schritt', 1, 'Die Grundgebühr ist dein Auto', 'Es steht fahrbereit vor deiner Tür, und zwar mit Vollausstattung: Websites, Kontakte, Kalender, Automationen, Kurse und alles andere. Du musst kein teureres Modell nehmen, um eine Funktion freizuschalten.'),
        ('bild', '01-alles-eingebaut.jpg', 'Auto mit Vollausstattung: Websites, Kontakte, Kalender, Automationen und Kurse sind eingebaut', []),
        ('schritt', 2, 'Service und Wartung sind dabei', 'Bei einem Auto kommen Werkstatt und Inspektion noch obendrauf. Hier nicht: Um Server, Updates und Support kümmern wir uns. Das steckt alles in deiner Grundgebühr.'),
        ('bild', '02-service.jpg', 'Auto auf der Hebebühne: Server, Updates und Support sind schon dabei', []),
        ('schritt', 3, 'Nur den Sprit zahlst du nach Strecke', 'Eine verschickte E-Mail, eine SMS, eine Gesprächsminute oder eine KI-Antwort verursacht jedes Mal echte Kosten, zum Beispiel für Versand, Telefonnetz oder Rechenleistung. Deshalb zahlst du sie nach Verbrauch: Fährst du wenig, tankst du wenig.'),
        *bild(GLEICH('mail', 'sms-aus', 'aus', 'chat'), '03-verbrauch.jpg', 'E-Mail, SMS, Telefonat und KI-Chat werden nach Verbrauch berechnet'),
        ('schritt', 4, 'Die erste Tankfüllung geht auf uns', f'Im Complete-Plan sind <b>jeden Monat {G} € Guthaben</b> schon dabei. Dein Verbrauch wird zuerst davon abgezogen. Erst wenn du mehr brauchst, tankst du nach.'),
        *bild(GUTH == 10, '04-tankfuellung.jpg', 'Volle Tankanzeige: 10 Euro Guthaben jeden Monat im Complete-Plan'),
        ('h2', 'Warum ist nicht einfach alles pauschal?'),
        ('html', '  <p>Weil das unfair wäre. Eine Pauschale müsste auch die Kosten von allen abdecken, die sehr viel verschicken. Die Grundgebühr wäre dann für alle höher, und wer nur ab und zu eine E-Mail schreibt, würde für die Vielfahrer mitbezahlen.</p>\n  <p>So zahlt jeder nur seinen eigenen Sprit. Und wenn dein Verbrauch steigt, hat das meist einen schönen Grund: Du erreichst mehr Menschen.</p>'),
        ('bild', '05-fair.jpg', 'Vergleich: Bei einer Pauschale zahlt Lena für Tom mit, nach Verbrauch zahlt jeder nur seinen eigenen', []),
        ('h2', 'Was ist drin, was kostet extra?'),
        ('html', f'''  <p><b>In der Grundgebühr (Complete, {glatt(GRUND)} € im Monat zzgl. USt.) ist drin:</b></p>
  <ul>
    <li>alle Funktionen, ohne späteren Paketwechsel</li>
    <li>unbegrenzt viele Kontakte</li>
    <li>2 vollwertige Accounts, jeder mit bis zu 10 Mitarbeiterzugängen</li>
    <li>Server, Updates und Support</li>
    <li>jeden Monat {G} € Guthaben für deinen Verbrauch</li>
  </ul>
  <p><b>Nach Verbrauch zahlst du zum Beispiel:</b> E-Mails, SMS, Telefonate, KI, Speicherplatz und Datenübertragung.</p>
  <p><b>Eine eigene Monatsgebühr haben nur Extras, die du selbst dazubuchst:</b> zum Beispiel eine Telefonnummer, die WhatsApp-Anbindung, Android-SMS oder eine eigene IP-Adresse. Brauchst du sie nicht, zahlst du dafür auch nichts.</p>'''),
        ('h2', f'Wie weit komme ich mit {G} €?'),
        ('html', f'  <p>1.000 E-Mails kosten {de(1000 * z("mail"))} $. Verschickst du nur E-Mails, reichen {G} € für <b>rund {glatt(MAILS)} E-Mails im Monat</b>. Und so könnte ein ganz normaler Monat aussehen:</p>\n' + BEISPIEL + '\n  <p>' + GEDECKT + '</p>'),
        *bild(MAILS_OK, '06-reichweite.jpg', '8.900 E-Mails mit 10 Euro Guthaben, jeden Monat'),
        ('html', f'  <p><small>Beispielrechnung, netto, umgerechnet mit 1 € = {de(KURS)} $. Es gilt der Kurs am Tag der Nutzung.</small></p>'),
        ('html', '\n  <h2 id="preisliste" style="scroll-margin-top:90px">Preisliste: Was kostet was?</h2>\n  <p>Stand: <span id="stand" data-stand="%s">%s</span>. Alle Preise in US-Dollar und zzgl. USt. Abgezogen wird in Euro, zum Kurs des Tages. SMS, MMS und Telefon gelten für Deutschland, in anderen Ländern kann es abweichen.</p>\n' % (stand.isoformat(), datum) + LISTE +
            '  <p><small>„Preis folgt“ heißt nicht kostenlos. Die WhatsApp-Anbindung läuft über WhatsApp Web und ist nicht für Massenversand gedacht. ' + VORBEHALT + '</small></p>\n  <p>Die Preisliste mit Rechner findest du auf <a href="https://condoo.io/gebuehren/">condoo.io/gebuehren</a>.</p>'),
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

def schreiben(stand):
    bauen(artikel(stand), WURZEL)
    return open(SEITE, encoding='utf-8').read()


def guthaben_ueberall():
    """„im Schnitt 10 €“ in den Wallet-Anleitungen (Seiten und ihre Bauskripte) mitziehen"""
    for o in ('ausgaben-ansehen/index.html', 'automatisch-aufladen/index.html', 'erste-schritte/index.html', 'karte-hinterlegen/index.html', 'wallet-aufladen/index.html', 'werkzeug/wallet.py', 'werkzeug/erste_schritte.py'):
        p = os.path.join(WURZEL, o)
        if not os.path.exists(p): continue
        alt = open(p, encoding='utf-8').read(); neu = re.sub(r'im Schnitt [\d.,]*\d €', f'im Schnitt {G} €', alt)
        if neu != alt: open(p, 'w', encoding='utf-8').write(neu); print('Guthaben angepasst:', o)


if __name__ == '__main__':
    alt = open(SEITE, encoding='utf-8').read() if os.path.exists(SEITE) else ''
    m = re.search(r'data-stand="([\d-]+)"', alt)
    stand = datetime.date.fromisoformat(m.group(1)) if m else HEUTE
    guthaben_ueberall()
    if schreiben(stand) != alt:
        schreiben(HEUTE); print('Preise oder Texte geändert, Stand', HEUTE)
    elif (HEUTE - stand).days >= 14:
        schreiben(HEUTE); print('Keine Änderung, Stand aufgefrischt', HEUTE)  # hält auch die GitHub-Automation wach
    else:
        print('Keine Änderung')
