"""E-Mail mit eigener Domain (CRM-Mail). Neu bauen: python3 werkzeug/email_domain.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTIKEL = [dict(kat_id='start', kat_name='Erste Schritte',
    ordner='email-domain-verbinden', kurz='E-Mail-Domain verbinden',
    seitentitel='E-Mails mit eigener Domain aus condooOS verschicken',
    titel='E-Mails mit <span>eigener Domain</span> verschicken',
    beschreibung='So verbindest du deine Domain mit condooOS: DNS-Einträge setzen, prüfen und eine eigene Absenderadresse anlegen.',
    lead='Newsletter, Bestätigungen und Antworten sollen von deiner eigenen Adresse kommen, z.&nbsp;B. hallo@mail.deine-firma.de? Dafür verbindest du einmal deine Domain und legst einen Absender an.',
    pills=['⏱ ca. 10 Minuten + Wartezeit', 'Bereich: Einstellungen', 'Für Admins'],
    inhalt=[
        ('html', '<p>Du brauchst dafür den Zugang zu deinem Domain-Anbieter. Das ist die Firma, bei der du deine Internetadresse gekauft hast.</p>\n  <p>Du fragst dich, wozu das gut ist? <a href="../eigene-mail-adresse/">Warum eine eigene Mail-Adresse?</a></p>'),
        ('schritt', 1, 'Domain hinzufügen', 'Gehe zu <span class="ui">Einstellungen</span> › <span class="ui">Entwickler</span> › <span class="ui">Integrationen</span> und öffne den Reiter <span class="ui">Kommunikation</span>. Klicke bei <b>CRM-Mail</b> auf <span class="ui">Domain hinzufügen</span>.'),
        ('bild', '01-domain-hinzufuegen.jpg', 'Reiter Kommunikation mit dem Knopf Domain hinzufügen', P((290, 290, 155, 33), (246, 161, 136, 34))),
        ('schritt', 2, 'Subdomain eintragen', 'Trage eine Subdomain ein, z.&nbsp;B. <code>mail.deine-firma.de</code>, und klicke auf <span class="ui">Hinzufügen</span>. Das Einrichten kann bis zu einer Minute dauern.'),
        ('bild', '02-domainname.jpg', 'Domainname eingetragen', P((114, 376, 230, 36), (351, 377, 94, 36))),
        ('hinweis', 'Nimm wirklich eine <b>Subdomain</b>, also mit einem Wort und Punkt davor. Einer der Einträge (MX) legt fest, wo E-Mails ankommen. Auf deiner Hauptdomain könnte dein bisheriges Postfach sonst keine E-Mails mehr empfangen.'),
        ('schritt', 3, 'DNS-Einträge übertragen', 'condooOS zeigt dir jetzt eine Liste mit <b>DNS-Einträgen</b>. Lege jede Zeile bei deinem Domain-Anbieter in den DNS-Einstellungen an: Typ, Host, Wert, Priorität und TTL. Klickst du auf ein Feld, wird der Inhalt kopiert. Scrolle nach unten, damit du keine Zeile vergisst.'),
        ('bild', '03-dns.jpg', 'Liste der DNS-Einträge', P((409, 268, 836, 331))),
        ('tipp', 'Übernimm die Werte genau so, wie sie dort stehen. Viele Anbieter hängen deine Domain beim Host selbst an. Trage dann nur den Teil ein, den condooOS anzeigt.'),
        ('schritt', 4, 'Einträge prüfen', 'Klicke oben auf <span class="ui">DNS-Prüfung aktualisieren</span>. Haben alle Zeilen einen <b>grünen Haken</b>, ist deine Domain bereit. Oft dauert das nur Minuten, manchmal bis zu 24 Stunden.'),
        ('bild', '04-pruefen.jpg', 'DNS-Prüfung mit grünen Haken', P((1051, 153, 194, 32), (415, 330, 30, 126))),
        ('schritt', 5, 'E-Mail-Kanal anlegen', 'Jetzt fehlt noch die Absenderadresse. Öffne <span class="ui">Posteingang</span> › <span class="ui">Kanäle</span>, klicke rechts oben auf <span class="ui">Verbinden</span> und dann auf <span class="ui">Email</span>.'),
        ('bild', '05-kanal.jpg', 'Kanal verbinden mit der Kachel Email', P((764, 153, 111, 111))),
        ('schritt', 6, 'Absender festlegen', 'Gib dem Kanal einen Namen und wähle unter <b>Domäne</b> deine Domain aus. Trage dann den <b>Absendernamen</b> ein und bei <b>E-Mail-Präfix</b> den Teil vor dem @, z.&nbsp;B. <code>hallo</code>. Wenn du magst, ergänze eine Signatur. Klicke auf <span class="ui">Neuer Kanal</span>.'),
        ('bild', '06-absender.jpg', 'Absendername und E-Mail-Adresse', P((768, 332, 473, 44), (768, 202, 473, 43), (1016, 640, 232, 48))),
        ('schritt', 7, 'Fertig', 'Deine Adresse steht jetzt in der Liste der Kanäle. Du kannst sie z.&nbsp;B. für Broadcasts und Automationen nutzen. Antworten deiner Kunden landen direkt in deinem <b>Posteingang</b>.'),
        ('bild', '07-fertig.jpg', 'Der neue E-Mail-Kanal in der Liste', P((98, 237, 1150, 50))),
    ],
    faq=[
        ('Ein Eintrag wird nicht grün. Was tun?', 'Warte zuerst etwas und prüfe dann noch einmal. Bleibt er rot oder gelb, vergleiche Host und Wert genau. Oft steht die Domain doppelt im Host oder beim langen Schlüssel (DKIM) fehlt ein Stück.'),
        ('Bei mir steht „New key waiting for DNS“.', 'Das kann passieren, wenn die Domain früher schon einmal angelegt war. Lege den angezeigten TXT-Eintrag bei deinem Domain-Anbieter an und klicke danach auf <b>Verify &amp; activate</b>.'),
        ('Kann ich mehrere Adressen anlegen?', 'Ja. Lege einfach für jede Adresse einen eigenen Kanal an, z.&nbsp;B. <code>hallo</code> und <code>rechnung</code>. Die Domain musst du nur einmal verbinden.'),
        ('Meine ersten E-Mails landen im Spam. Was kann ich tun?', 'Das kommt bei neuen Domains vor, weil die E-Mail-Anbieter dich noch nicht kennen. Prüfe zuerst, ob alle DNS-Einträge grün sind. Schreib dann am Anfang nur an Menschen, die dich kennen, und bitte sie, auf <b>Kein Spam</b> zu klicken und kurz zu antworten. Verwende normale Texte und einen klaren Betreff, nicht nur „Test“. In Gmail kannst du über die drei Punkte und <b>Original anzeigen</b> nachsehen: Bei SPF, DKIM und DMARC sollte <b>PASS</b> stehen.'),
        ('Darf ich gleich an alle Kontakte schreiben?', 'Fang lieber klein an und steigere die Menge nach und nach. Eine neue Adresse, die sofort sehr viele E-Mails verschickt, landet leichter im Spam.'),
        ('Ich habe keinen Zugang zu den DNS-Einstellungen.', 'Schick die Liste an die Person, die deine Website oder Domain betreut. Alternativ kannst du unter <b>Kommunikation</b> dein Gmail-Konto verbinden.'),
    ],
    weiter=[('kanaele-verbinden/', 'Passt dazu', 'Weitere Kanäle verbinden'), ('newsletter-versenden/', 'Nächster Schritt', 'Newsletter versenden')],
)]

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
