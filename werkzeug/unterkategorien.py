"""Unterkategorien der Hilfe – aufgebaut wie die Reiter im condooOS-Menü.
Einzige Stelle für die Zuordnung. Neuer Artikel = Ordnername unten bei der passenden Unterkategorie eintragen, dann
  python3 werkzeug/unterkategorien.py
schreibt sub:'…' in assets/artikel.js und die Brotkrumen auf allen Artikelseiten neu.
Unterkategorien ohne Artikel werden auf der Startseite nicht angezeigt und erscheinen von selbst."""
import html, os, re, sys, unicodedata

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JS = os.path.join(WURZEL, 'assets/artikel.js')

UNTER = {
    'posteingang': {
        'Posteingang': 'posteingang-ueberblick unterhaltungen-ordnen antworten-mit-ki team-chat',
        'Kanäle': 'kanaele-uebersicht kanaele-verbinden kanal-bearbeiten email-signatur email-kommt-nicht-an sms-kanal whatsapp-kanal telegram-kanal slack-kanal',
        'Telefon': 'telefonnummer-kaufen nummer-mitnehmen web-telefon power-dialer',
        'Gespeicherte Antworten': 'gespeicherte-antworten',
        'Opt-in-Listen': 'opt-in-listen double-opt-in-einrichten',
        'Ticketing': 'ticket-ueberblick ticket-board ticket-anlegen tickets-bearbeiten ticket-tags-felder tickets-filtern support-formular tickets-kundenportal',
    },
    'crm': {
        'Kontakte': 'kontakt-anlegen visitenkarte-scannen kontaktliste-anpassen kontaktprofil kontakte-importieren sammelaktionen kontakt-loeschen',
        'Kontakttypen': 'kontakttypen',
        'Kontaktfelder': 'kontaktfelder-anlegen',
        'Tags': 'tags-vergeben',
        'Smart-Listen': 'smart-listen',
        'Schnellaktionen': '',
    },
    'pipelines': {
        'Pipelines': 'pipeline-anlegen pipeline-einstellungen pipeline-ansichten pipelines-importieren routen-planen aufgaben-board',
        'Deals': 'deal-anlegen deals-bearbeiten',
        'Pipeline-Felder': 'pipeline-felder',
        'Pipeline-Typen': 'pipeline-typen',
        'Tags': 'pipeline-tags',
        'Schnellaktionen': 'schnellaktionen-pipeline',
    },
    'kalender': {
        'Kalender': 'buchungskalender-erstellen gruppentermine termin-bezahlen termin-freigeben kalender-einbinden kalender-gestalten buchungsregeln termin-erinnerungen',
        'Buchungen': 'termin-eintragen buchungen-verwalten',
        'Besprechungsräume': 'besprechungsraeume besprechung-durchfuehren',
    },
    'zahlungen': {
        'Produkte': 'produkt-anlegen produkte-verwalten',
        'Produktarten': 'produktarten-felder',
        'Produktfelder': 'produktfelder',
        'Gutscheine': 'gutscheine',
        'Rechnungen': 'rechnungsnummern rechnung-erstellen rechnung-senden rechnungsdesign',
        'Angebote': 'angebot-erstellen angebot-senden',
        'Transaktionen': 'zahlungen-ueberblick',
        'Abonnements': 'abonnements',
        'Zahlungsanbieter': 'zahlungsanbieter-verbinden',
    },
    'marketing': {
        'Broadcasts': 'newsletter-versenden newsletter-mit-ki email-design-mit-ki broadcast-versenden broadcast-empfaenger nachrichten-vorlagen nachricht-planen',
        'Kampagnen': 'kampagnen',
        'Social-Planer': 'social-planer',
        'Affiliates': 'affiliate-programm affiliate-links affiliate-auszahlungen',
        'Bewertungen': 'bewertungen-sammeln',
        'Tracking-Links': 'tracking-links',
        'Aufnahmen': 'bildschirm-aufnehmen',
        'QR-Codes': 'qr-code-erstellen',
        'Medien': 'mediathek bilder-mit-ki',
    },
    'webseiten': {
        'Webseiten': 'webseite-erstellen webseite-bearbeiten website-mit-ki schriften-farben website-handy popup-erstellen '
                     'cookie-hinweis formular-einbauen bilder-austauschen menue-unterseiten globaler-header globale-fusszeile seite-google seitenvorlage '
                     'fassung-zurueckholen blog-starten webseiten-ordnen elemente-unsichtbar',
        'Funnels': 'funnel-erstellen funnel-mit-ki funnel-seiten-bearbeiten funnel-seite-mit-ki funnel-bestellseite '
                   'split-test funnel-bedingung funnel-simulator funnel-veroeffentlichen',
        'Webinare': 'webinar-erstellen webinar-live-raum webinar-anmeldeseite webinar-angebot webinar-teilnehmer webinar-automatisch',
        'Mitgliedschaften': 'mitgliederbereich',
        'Kurse': 'kurs-erstellen kurs-lektion-gestalten kurs-quiz kurs-freigabe kurs-zertifikat kurs-fortschritt',
        'Communitys': 'community-erstellen community-premium community-rollen',
        'Tracking': 'besucher-tracking',
        'Portal': 'kundenportal',
    },
    'formulare': {
        'Formulare': 'formular-erstellen formular-mit-ki formular-gestalten newsletter-anmeldung checkout-formular kundenumfrage formular-eintraege formulare-verwalten',
        'Gespeicherte Formularfelder': 'formularfelder-speichern',
        'Signaturen': 'dokumente-unterschreiben',
    },
    'automation': {
        'Automatisierungen': 'automatisierung-erstellen automatisierung-verlauf automatisierung-ki ki-workflow automatisierung-logik '
                             'automatisierung-testen automatisierung-laeuft-nicht automatisierungen-verwalten',
        'Flow Maps': 'flow-maps',
    },
    'praxis': {
        'Anfragen & neue Kontakte': 'anfrage-komplett anfrage-melden anfrage-zuweisen anfrage-wird-deal anfrage-wird-ticket ki-schreibt-an '
                                    'freebie-verschicken kunde-oder-neu kunden-begruessen kontakte-bewerten doppelte-kontakte',
        'Nachrichten & Nachfassen': 'email-sequenz-14-tage sms-automatisch sms-antwort nachfassen nachfassen-stoppen '
                                    'anruf-verpasst platzhalter',
        'Termine': 'whatsapp-automatisch termin-abgesagt termin-verpasst bewertung-bitten',
        'Verkauf & Zahlungen': 'danke-nach-zahlung zahlungserinnerung warenkorb-erinnerung angebot-nachfassen '
                               'angebot-wird-rechnung deal-faellig',
        'Kurse & Kundenservice': 'kurszugang-nach-kauf kurszugang-entziehen community-begruessen ticket-geloest',
        'Team & Aufgaben': 'wiederkehrende-aufgaben',
        'Andere Programme': 'webhook-empfangen daten-senden google-sheets slack-nachricht',
    },
    'ki': {
        'KI-Agenten': 'ki-agent-erstellen ki-agent-werkzeuge ki-agent-erreichbarkeit ki-agent-stimme',
        'KI-Agent im Einsatz': 'ki-agent-anweisungen ki-agent-kundenfragen ki-agent-termine ki-agent-interessenten ki-agent-uebergabe ki-agent-verbessern',
        'KI-Assistent': 'ki-assistent',
        'Wissensdatenbanken': 'wissensdatenbank',
    },
    'konto': {
        'Überblick': 'einstellungen-ueberblick',
        'Benutzer & Zugriff': 'mitarbeiter-verwalten rollen-rechte',
        'Entwickler': 'integrationen postfach-verbinden google-analytics api-schluessel ki-programme-verbinden umzug-highlevel',
        'Mein Konto': 'domain-verbinden',
        'Daten & Inhalte': 'kontofelder kontakt-punkte kontaktabgleich schnellaktionen-kontakt blueprints',
        'Telefonsystem': 'telefonmenue anrufverlauf telefon-schnellaktionen',
        'Abrechnung & Sicherheit': 'kosten-erklaert abo-rechnungen karte-hinterlegen wallet-aufladen automatisch-aufladen ausgaben-ansehen zwei-faktor-pflicht audit-protokolle',
        'Updates': 'wunschliste',
    },
}
# Anleitungen, die zusätzlich in einer zweiten Kategorie erscheinen (Zahl = Platz in der Reihenfolge).
# In Suche und Gesamtzahl zählt jede Anleitung trotzdem nur einmal.
AUCH_IN = {
    'konto': {
        'Benutzer & Zugriff': 'team-einladen:1.2',
        'Entwickler': 'zahlungsanbieter-verbinden:3.21 google-sheets:3.22 slack-kanal:3.23 webhook-empfangen:3.42',
        'Mein Konto': 'firmendaten-hinterlegen:1.9 email-domain-verbinden:2.1',
        'Daten & Inhalte': 'kontakte-bewerten:3.453 doppelte-kontakte:3.455 schnellaktionen-pipeline:3.465',
        'Telefonsystem': 'telefonnummer-kaufen:3.6 nummer-mitnehmen:3.61 web-telefon:3.62 power-dialer:3.63 anruf-verpasst:3.68',
        'Abrechnung & Sicherheit': 'konto-absichern:8',
    },
    'posteingang': {'Telefon': 'telefonmenue:64 anrufverlauf:65 telefon-schnellaktionen:66'},
    'crm': {'Kontakte': 'kontaktabgleich:80 kontakt-punkte:81', 'Schnellaktionen': 'schnellaktionen-kontakt:90'},
}
ZWEIT = {}
for _k, _u in AUCH_IN.items():
    for _s, _l in _u.items():
        for _x in _l.split():
            _o, _r = _x.split(':')
            ZWEIT.setdefault(_o, []).append(f"{_k}:['{_s}', {_r}]")
ORT = {o: (k, s) for k, u in UNTER.items() for s, l in u.items() for o in l.split()}


def kurzform(s):
    s = s.lower()
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss')):
        s = s.replace(a, b)
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def kategorien():
    return dict(re.findall(r"\{ id:'([^']+)',\s*bereich:'[^']+',(?:\s*farbe:'[^']+',)?\s*name:'([^']+)'", open(JS, encoding='utf-8').read()))


def krumen(ordner, kat_id, kurz):
    """Brotkrumen: Hilfe-Center › Webseiten › Kurse › Online-Kurs erstellen"""
    kat, sub = ORT.get(ordner, (kat_id, None))
    e = lambda s: html.escape(s, quote=False)
    t = f'<a href="../">Hilfe-Center</a> › <a href="../#{kat}">{e(kategorien()[kat])}</a> › '
    if sub and sub != kategorien()[kat]:
        t += f'<a href="../#{kat}/{kurzform(sub)}">{e(sub)}</a> › '
    return t + kurz


def zurueck(ordner, kat_id, ort):
    """Knopf „Zurück zur Übersicht“, ort = 'oben' (über den Brotkrumen) oder 'unten' (am Ende des Artikels).
    Das Ziel ist die Unterkategorie. Kam man direkt von der Übersicht, springt hilfe.js an genau diese Stelle zurück."""
    kat, sub = ORT.get(ordner, (kat_id, None))
    ziel = f'../#{kat}' + (f'/{kurzform(sub)}' if sub and sub != kategorien()[kat] else '')
    return f'  <a class="zurueck {ort}" href="{ziel}">← Zurück zur Übersicht</a>\n'


def mit_knopf(t, ordner, kat_id):
    """Setzt beide Knöpfe in eine fertige Seite (vorhandene werden ersetzt)."""
    t = re.sub(r' *<a class="zurueck [^\n]*\n', '', t)
    t = re.sub(r' *<div class="crumbs">', lambda m: zurueck(ordner, kat_id, 'oben') + m.group(0), t, count=1)
    return t.replace('</main>', zurueck(ordner, kat_id, 'unten') + '</main>', 1)


def main():
    s = open(JS, encoding='utf-8').read()
    ohne = []

    def neu(m):
        o = m.group(1)
        kat, sub = ORT.get(o, (m.group(3), None))
        if not sub and kat in UNTER:
            ohne.append(o)
        return (f"url:'{o}/'{m.group(2)}kat:'{kat}'" + (f", sub:'{sub}'" if sub else '')
                + (f", auchin:{{{', '.join(ZWEIT[o])}}}" if o in ZWEIT else ''))
    s = re.sub(r"url:'([^'/]+)/'(.*?)kat:'([^']+)'(?:, sub:'[^']*')?(?:, auchin:\{[^}]*\})?", neu, s)
    liste = lambda k: ', '.join(f"'{x}'" for x in UNTER[k])
    s = re.sub(r"(\{ id:'([^']+)',[^\n]*?)(?:, unter:\[[^\]]*\])? \}(,?)\n",
               lambda m: m.group(1) + (f", unter:[{liste(m.group(2))}]" if m.group(2) in UNTER else '') + ' }' + m.group(3) + '\n', s)
    open(JS, 'w', encoding='utf-8').write(s)
    n = 0
    for o, kat in re.findall(r"url:'([^'/]+)/'.*?kat:'([^']+)'", s):
        p = os.path.join(WURZEL, o, 'index.html')
        t = open(p, encoding='utf-8').read()
        m = re.search(r'<div class="crumbs">(.*?)</div>', t)
        kurz = m.group(1).split(' › ')[-1]
        x = t.replace(m.group(0), f'<div class="crumbs">{krumen(o, kat, kurz)}</div>')
        x = mit_knopf(x, o, kat)
        if x != t:
            open(p, 'w', encoding='utf-8').write(x)
            n += 1
    print(n, 'Seiten angepasst; ohne Unterkategorie:', ohne or 'keine')


if __name__ == '__main__':
    main()
