"""Kategorie „Automationen in der Praxis“ – kurze „Wie kann ich ...?“-Anleitungen.
Neu bauen: python3 werkzeug/praxis.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='praxis', kat_name='Automationen in der Praxis')
ARTIKEL = []

def code(t):
    return ('html', '  <pre style="background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:18px 20px;overflow-x:auto;font-size:14px;line-height:1.6;margin:18px 0">' + t + '</pre>')

ARTIKEL.append(dict(K,
    ordner='webhook-empfangen', kurz='Daten per Webhook empfangen',
    seitentitel='Eingehende Webhooks in condooOS – Daten aus anderen Tools empfangen',
    titel='Daten per <span>Webhook</span> empfangen',
    beschreibung='So empfängst du in condooOS Daten aus anderen Tools per Webhook: Adresse holen, Felder zuordnen, Kontakt automatisch anlegen und testen.',
    lead='Mit einem Webhook schickt ein anderes Tool deine Daten direkt an condooOS, zum Beispiel dein Shop, ein externes Formular oder Zapier und Make. condooOS legt daraus einen Kontakt an und startet deine Automatisierung.',
    pills=['⏱ ca. 7 Minuten', 'Bereich: Automatisierungen', 'Für Fortgeschrittene'],
    inhalt=[
        ('html', '  <p><b>So kannst du es dir vorstellen:</b> Der Webhook ist ein Briefkasten mit eigener Adresse. Das andere Tool wirft die Daten ein, condooOS leert ihn sofort und arbeitet damit weiter.</p>'),
        ('schritt', 1, 'Auslöser „Eingehender Webhook“ einfügen', 'Klicke links auf <span class="ui">Automatisierungen</span>, dann auf <span class="ui">Neue Automatisierung</span> und <span class="ui">Trigger auswählen</span>. Tippe „Webhook“ in die Suche und klicke auf <span class="ui">Eingehender Webhook</span>.'),
        ('bild', '01-ausloeser.jpg', 'Suche nach Webhook in der Liste der Auslöser', [[0.8, 27.3, 22.0, 4.6], [0.8, 12.0, 22.3, 4.1]]),
        ('schritt', 2, 'Kennung vergeben und Adresse kopieren', 'Trage rechts bei <b>Benutzerdefinierte Kennung (Slug)</b> einen kurzen Namen ein, nur Kleinbuchstaben und Bindestriche, z.&nbsp;B. <code>neue-anfrage</code>. Darunter steht jetzt deine fertige <b>Webhook-URL</b>. Mit dem Symbol daneben kopierst du sie.'),
        ('bild', '02-adresse.jpg', 'Kennung neue-anfrage und fertige Webhook-URL mit Kopieren-Symbol', [[73.3, 25.2, 24.3, 4.4], [73.3, 44.7, 24.3, 5.4]]),
        ('schritt', 3, 'Mit einem geheimen Schlüssel absichern', 'Klicke bei <b>Geheimer Schlüssel</b> auf <span class="ui">Generieren</span>. Danach muss das andere Tool diesen Schlüssel mitschicken. So kann niemand Fremdes Daten an deine Adresse senden. Kopiere dir den Schlüssel und gib ihn nicht weiter.'),
        ('bild', '03-schluessel.jpg', 'Geheimer Schlüssel mit dem Knopf Generieren', [[73.3, 51.6, 24.3, 4.7]]),
        ('schritt', 4, 'Felder zuordnen', 'Unter <b>Zuordnung eingehender Felder</b> klickst du auf das <b>Plus</b>. Links trägst du ein, wie das Feld im anderen Tool heißt, darunter wählst du das passende Feld in condooOS. Für jedes weitere Feld klickst du wieder auf das Plus. Ordne auf jeden Fall <b>E-Mail</b> oder <b>Telefon</b> zu: Daran erkennt condooOS, ob es den Kontakt schon gibt. Sonst legt es einen neuen an. Dann <span class="ui">Speichern</span>.'),
        ('bild', '04-zuordnung.jpg', 'Zugeordnete Felder nachname, email und telefon', [[73.5, 48.6, 23.9, 20.5], [73.5, 26.7, 23.9, 20.5], [73.5, 70.5, 23.9, 20.5]]),
        ('hinweis', 'Die Feldnamen müssen genau so geschrieben sein, wie das andere Tool sie sendet, auch bei Groß- und Kleinschreibung. Liegt ein Feld in einer Gruppe, schreibst du einen Punkt dazwischen, z.&nbsp;B. <code>customer.email</code>.'),
        ('schritt', 5, 'Festlegen, was danach passiert', 'Hänge jetzt deine Aktionen an, z.&nbsp;B. <span class="ui">Tag hinzufügen</span> und <span class="ui">Benachrichtigung senden</span>. Alle Daten aus dem Webhook kannst du in Texten verwenden, auch die nicht zugeordneten: Schreibe dafür <code>{{webhook.feldname}}</code>, z.&nbsp;B. <code>{{webhook.interesse}}</code>. Verbinde zum Schluss alle Schritte mit einer Linie.'),
        ('bild', '05-benachrichtigung.jpg', 'Benachrichtigung mit dem Platzhalter webhook.interesse', [[73.3, 57.2, 25.0, 6.7], [73.3, 44.0, 25.0, 4.4]]),
        ('schritt', 6, 'Live schalten', 'Klicke auf den Pfeil am Speichern-Knopf und dann auf <span class="ui">Save &amp; Publish Live</span>.'),
        ('bild', '06-live.jpg', 'Speichern-Menü mit Save und Publish Live', [[80.2, 10.6, 18.7, 4.5], [94.2, 0.8, 5.0, 4.0]]),
        ('hinweis', 'Solange die Automatisierung ein <b>Entwurf</b> ist, nimmt die Adresse nichts an. Das andere Tool bekommt dann den Fehler <b>404 – Webhook not found</b>.'),
        ('schritt', 7, 'Adresse im anderen Tool eintragen', 'Öffne im anderen Tool den Bereich „Webhooks“ und füge deine Webhook-URL ein. Als Methode wählst du <b>POST</b>, als Format <b>JSON</b>. Hast du einen geheimen Schlüssel, trägst du ihn als <b>Bearer-Token</b> im Header <code>Authorization</code> ein. Geht das im anderen Tool nicht, hänge ihn an die Adresse an: <code>?secret=DEIN-SCHLÜSSEL</code>. So sehen die Daten aus, die passend zu diesem Beispiel ankommen:'),
        code('{\n  "vorname": "Lena",\n  "nachname": "Sommer",\n  "email": "lena.sommer@example.com",\n  "telefon": "+4915100000000",\n  "interesse": "Atem-Grundkurs online"\n}'),
        ('schritt', 8, 'Verbindung testen', 'Öffne den Webhook-Schritt noch einmal. Es gibt zwei Möglichkeiten:<br>'
            '<b>60 s mithören</b> – condooOS wartet eine Minute auf echte Daten. Löse in dieser Zeit im anderen Tool einen Test aus. Dafür muss die Automatisierung live sein.<br>'
            '<b>Webhook testen</b> – condooOS schickt sich selbst einen Test. Das klappt auch im Entwurf. <b>HTTP 200</b> in Grün heißt: angekommen.'),
        ('bild', '08-testen.jpg', 'Test mit HTTP 200 und den letzten Webhook-Nutzlasten', [[73.3, 58.6, 24.3, 7.3], [73.3, 50.6, 24.3, 7.5]]),
        ('schritt', 9, 'Im Verlauf prüfen', 'Öffne in der Liste deiner Automatisierungen über das <b>Schriftrollen-Symbol</b> den Verlauf. Hier siehst du jeden Schritt. Achte auf die Zeile <b>SKIPPED</b>: Dieser Schritt wurde übersprungen, auch wenn daneben „Success“ steht.'),
        ('bild', '09-verlauf.jpg', 'Ausführungsverlauf mit übersprungenen Schritten', [[36.0, 65.1, 21.0, 2.2], [35.2, 51.2, 58.0, 16.7]]),
        ('tipp', 'Beim Knopf „Webhook testen“ ist kein Kontakt dabei. Schritte wie „Tag hinzufügen“ werden dann übersprungen. Das ist normal. Ob wirklich ein Kontakt entsteht, siehst du erst mit echten Daten aus dem anderen Tool.'),
    ],
    faq=[
        ('Ich bekomme den Fehler 404. Woran liegt das?', 'Meistens ist die Automatisierung noch ein Entwurf. Schalte sie live. Prüfe sonst, ob die Kennung am Ende der Adresse genau stimmt.'),
        ('Der Webhook kommt an, aber es entsteht kein Kontakt.', 'Dann fehlt die Zuordnung für E-Mail oder Telefon, oder der Feldname ist anders geschrieben. Vergleiche ihn mit den Daten unter <b>Letzte Webhook-Nutzlasten</b>.'),
        ('Funktioniert das auch mit Zapier und Make?', 'Ja, mit jedem Tool, das Daten per POST an eine Webadresse senden kann. In Zapier und Make gibt es dafür einen eigenen Webhook-Baustein.'),
        ('Kann ich mehrere Webhooks anlegen?', 'Ja. Lege für jeden Zweck eine eigene Automatisierung mit eigener Kennung an, dann behältst du den Überblick.'),
    ],
    weiter=[('automatisierung-verlauf/', 'Nächster Schritt', 'Automatisierung einschalten &amp; Verlauf prüfen'),
            ('automatisierung-logik/', 'Passend dazu', 'Bedingungen, Warten &amp; Logik')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
