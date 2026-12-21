/* condooOS Hilfe-Center: Kategorien + Artikel-Liste.
   Neuer Artikel = ein Eintrag in ARTIKEL (Ordnername als url). Startseite, Suche und Kategorien aktualisieren sich dann von selbst. */
window.HILFE_KATEGORIEN = [
  { id:'start',        name:'Erste Schritte',            text:'Einloggen, Oberfläche kennenlernen, Konto einrichten', icon:'rocket' },
  { id:'crm',          name:'CRM & Kontakte',            text:'Kontakte anlegen, Tags, Smart-Listen, Import',          icon:'users' },
  { id:'posteingang',  name:'Posteingang & Nachrichten', text:'E-Mails, Chats und Nachrichten an einem Ort',          icon:'inbox' },
  { id:'pipelines',    name:'Pipelines & Deals',         text:'Verkaufschancen und Aufgaben im Blick',                icon:'columns' },
  { id:'kalender',     name:'Kalender & Termine',        text:'Buchungsseiten, Termine, Erinnerungen',                icon:'calendar' },
  { id:'zahlungen',    name:'Zahlungen & Rechnungen',    text:'Rechnungen, Zahlungslinks, Abos',                      icon:'wallet' },
  { id:'marketing',    name:'Marketing',                 text:'Tracking-Links, QR-Codes, Kampagnen',                  icon:'megaphone' },
  { id:'webseiten',    name:'Webseiten & Sitebuilder',   text:'Seiten bauen und im Editor bearbeiten',                icon:'globe' },
  { id:'formulare',    name:'Formulare',                 text:'Formulare erstellen und Einträge auswerten',           icon:'form' },
  { id:'automation',   name:'Automatisierungen',         text:'Abläufe, die von selbst laufen',                       icon:'bolt' },
  { id:'ki',           name:'KI-Agenten',                text:'Chat- und Sprach-Agenten einrichten',                  icon:'bot' },
  { id:'konto',        name:'Konto & Einstellungen',     text:'Team, Rechte, Domains, Datenschutz',                   icon:'gear' }
];
window.HILFE_ARTIKEL = [
  { url:'kontakt-anlegen/', titel:'Einen neuen Kontakt anlegen', kat:'crm', reihe:1, dauer:'1 Min.', video:true,
    text:'So trägst du eine Person oder Firma in dein condooOS-CRM ein.',
    stichworte:'kontakt neu anlegen hinzufügen erstellen person firma kunde lead crm telefonnummer e-mail' },

  /* Marketing */
  { url:'tracking-links/', titel:'Tracking-Links: sehen, was wirkt', kat:'marketing', reihe:1, dauer:'4 Min.', video:false,
    text:'Kurzlinks erstellen, die jeden Klick zählen – und auswerten, welche Aktion wirkt.',
    stichworte:'tracking link kurzlink klicks zählen utm quelle medium kampagne statistik auswertung flyer qr code csv abmelden' },

  /* Posteingang */
  { url:'gespeicherte-antworten/', titel:'Gespeicherte Antworten anlegen', kat:'posteingang', reihe:3, dauer:'3 Min.', video:false,
    text:'Textbausteine für häufige Fragen anlegen und per Kürzel einfügen.',
    stichworte:'gespeicherte antworten textbausteine vorlagen snippets kürzel schnellantwort platzhalter posteingang' },
  { url:'kanaele-verbinden/', titel:'Kanäle verbinden & Website-Chat einrichten', kat:'posteingang', reihe:2, dauer:'6 Min.', video:false,
    text:'E-Mail, SMS, WhatsApp & Co. verbinden und einen Live-Chat für die Website einrichten.',
    stichworte:'kanäle verbinden live chat website chat widget einbauen code whatsapp telegram sms e-mail slack begrüßung spam schutz' },
  { url:'posteingang-ueberblick/', titel:'Der Posteingang: alle Nachrichten an einem Ort', kat:'posteingang', reihe:1, dauer:'4 Min.', video:false,
    text:'Nachrichten aus allen Kanälen lesen, beantworten, filtern und ordnen.',
    stichworte:'posteingang inbox nachrichten unterhaltungen antworten neue nachricht planen filter ungelesen spam wichtig zurückstellen' },

  /* Konto & Einstellungen */
  { url:'integrationen/', titel:'Integrationen: andere Dienste anbinden', kat:'konto', reihe:3, dauer:'4 Min.', video:false,
    text:'Gmail, Bewertungsportale, Facebook-Leads, Tracking und HighLevel-Umzug verbinden.',
    stichworte:'integrationen verbinden gmail google smtp sendgrid mailgun slack facebook instagram lead ads bewertungen reviews trustpilot google analytics youtube sheets highlevel ghl import umzug' },
  { url:'domain-verbinden/', titel:'Eigene Domain verbinden', kat:'konto', reihe:2, dauer:'5 Min.', video:false,
    text:'Website, Funnel oder Portal unter deiner eigenen Adresse erreichbar machen.',
    stichworte:'domain verbinden eigene adresse dns cname alias aname www ssl https hostname subdomain website funnel portal' },
  { url:'einstellungen-ueberblick/', titel:'Die Einstellungen im Überblick', kat:'konto', reihe:1, dauer:'3 Min.', video:false,
    text:'Welche Einstellung steckt wo? Alle Bereiche auf einen Blick.',
    stichworte:'einstellungen settings überblick menü team rollen api schlüssel kontofelder telefon nummer abrechnung wallet sicherheit audit updates' },

  /* KI-Agenten */
  { url:'wissensdatenbank/', titel:'Wissensdatenbank füllen', kat:'ki', reihe:2, dauer:'4 Min.', video:false,
    text:'Deinen KI-Agenten Wissen geben: als Text, Website-URL oder Dokument.',
    stichworte:'wissensdatenbank knowledge base wissen faq öffnungszeiten text website url dokument hochladen agent assistent' },
  { url:'ki-agent-erstellen/', titel:'Deinen ersten KI-Agenten erstellen', kat:'ki', reihe:1, dauer:'8 Min.', video:false,
    text:'Agent aus Vorlage bauen, Anweisungen schreiben, Werkzeuge freigeben und im Test-Chat prüfen.',
    stichworte:'ki agent chatbot bot kundenservice vorlage prompt anweisungen kanäle werkzeuge tools testen sandbox stimme telefon offline aktiv assistent aria' },

  /* Automatisierungen */
  { url:'automatisierung-verlauf/', titel:'Automatisierung einschalten & Verlauf prüfen', kat:'automation', reihe:2, dauer:'3 Min.', video:false,
    text:'Automatisierung live schalten und im Ausführungsverlauf sehen, was passiert ist.',
    stichworte:'automatisierung workflow live einschalten aktivieren entwurf verlauf protokoll log ausführung fehler läuft nicht' },
  { url:'automatisierung-erstellen/', titel:'Deine erste Automatisierung', kat:'automation', reihe:1, dauer:'7 Min.', video:false,
    text:'Bei neuer Formular-Anfrage automatisch Tag setzen und das Team benachrichtigen.',
    stichworte:'automatisierung workflow erstellen auslöser trigger aktion formular gesendet tag benachrichtigung team neue anfrage glocke bedingung warten ki' },

  /* Webseiten & Sitebuilder */
  { url:'funnel-erstellen/', titel:'Einen Funnel erstellen', kat:'webseiten', reihe:3, dauer:'6 Min.', video:false,
    text:'Landingpage, Formular und Danke-Seite als Funnel verbinden – mit eigener Domain.',
    stichworte:'funnel trichter landingpage danke seite split test bedingung flow domain cname dns verkaufsseite' },
  { url:'webseite-bearbeiten/', titel:'Seiten, Einstellungen & Veröffentlichen', kat:'webseiten', reihe:2, dauer:'5 Min.', video:false,
    text:'Weitere Seiten anlegen, Google-Beschreibung festlegen und die Website online stellen.',
    stichworte:'website seite hinzufügen unterseite seo google beschreibung titel favicon domain weiterleitung redirect veröffentlichen online live sprache' },
  { url:'webseite-erstellen/', titel:'Deine erste Website bauen', kat:'webseiten', reihe:1, dauer:'8 Min.', video:false,
    text:'Neue Website anlegen, aus fertigen Bereichen zusammensetzen, Texte und Links ändern.',
    stichworte:'website webseite homepage erstellen baukasten sitebuilder builder bereiche vorlage text ändern knopf link schaltfläche ki klonen speichern' },

  /* Formulare */
  { url:'formular-eintraege/', titel:'Formular-Einsendungen ansehen', kat:'formulare', reihe:2, dauer:'2 Min.', video:false,
    text:'Sehen, wer dein Formular ausgefüllt hat, und jede Einsendung im Detail öffnen.',
    stichworte:'formular einsendungen submissions einträge antworten anfragen ausgefüllt herunterladen teilweise vollständig' },
  { url:'formular-erstellen/', titel:'Ein Formular erstellen', kat:'formulare', reihe:1, dauer:'6 Min.', video:false,
    text:'Formular aus einer Vorlage bauen, Felder anpassen, Datenschutz-Einwilligung und Einbau.',
    stichworte:'formular erstellen anlegen vorlage kontaktformular rückruf feld pflichtfeld einwilligung datenschutz dsgvo checkbox einbetten qr code veröffentlichen' },

  /* Kalender & Termine */
  { url:'termin-eintragen/', titel:'Einen Termin selbst eintragen', kat:'kalender', reihe:2, dauer:'3 Min.', video:false,
    text:'Einen Termin für einen Kunden selbst eintragen und alle Buchungen im Kalender sehen.',
    stichworte:'termin eintragen buchung neue buchung anlegen telefon kunde uhrzeit kalenderansicht woche tag monat abgesagt' },
  { url:'buchungskalender-erstellen/', titel:'Einen Buchungskalender erstellen', kat:'kalender', reihe:1, dauer:'8 Min.', video:false,
    text:'Kalender mit Terminart, Zeiten und Formular anlegen, damit Kunden selbst buchen.',
    stichworte:'kalender buchungskalender terminbuchung online buchen terminart buchungsart booking type verfügbarkeit dauer puffer link einbetten veröffentlichen calendly' },

  /* Pipelines & Deals */
  { url:'deals-bearbeiten/', titel:'Deals verschieben und abschließen', kat:'pipelines', reihe:3, dauer:'3 Min.', video:false,
    text:'Deals in die nächste Phase ziehen, als gewonnen oder verloren markieren, Tabellenansicht.',
    stichworte:'deal deals verschieben ziehen drag drop phase stufe gewonnen verloren status abschließen tabelle kanban zeitleiste rückgängig' },
  { url:'deal-anlegen/', titel:'Einen Deal anlegen', kat:'pipelines', reihe:2, dauer:'3 Min.', video:false,
    text:'Eine Verkaufschance mit Wert anlegen und mit einem Kontakt verknüpfen.',
    stichworte:'deal anlegen neuer deal verkaufschance opportunity wert umsatz kontakt verknüpfen karte' },
  { url:'pipeline-anlegen/', titel:'Deine erste Pipeline anlegen', kat:'pipelines', reihe:1, dauer:'4 Min.', video:false,
    text:'Pipeline erstellen, Phasen umbenennen und die Währung auf Euro stellen.',
    stichworte:'pipeline anlegen erstellen vertrieb sales phasen stufen spalten umbenennen währung euro kanban board' },

  /* CRM & Kontakte */
  { url:'sammelaktionen/', titel:'Mehrere Kontakte auf einmal bearbeiten', kat:'crm', reihe:8, dauer:'3 Min.', video:false,
    text:'Mit den Massenaktionen Tags vergeben, Abläufe starten oder Kontakte löschen.',
    stichworte:'massenaktion sammelaktion mehrere kontakte alle auswählen markieren bulk tags vergeben löschen flow automation dialer liste' },
  { url:'kontakte-importieren/', titel:'Kontakte importieren', kat:'crm', reihe:7, dauer:'5 Min.', video:false,
    text:'Viele Kontakte auf einmal aus einer CSV-Datei (z. B. aus Excel) übernehmen.',
    stichworte:'import importieren csv excel datei hochladen liste übernehmen umzug highlevel ghl export dubletten duplikate zuordnen' },
  { url:'kontaktfelder-anlegen/', titel:'Eigene Kontaktfelder anlegen', kat:'crm', reihe:6, dauer:'4 Min.', video:false,
    text:'Eigene Felder wie Geburtstag, Branche oder Kundennummer anlegen und sortieren.',
    stichworte:'feld felder benutzerdefiniert eigene custom field geburtstag branche kundennummer feldtyp reihenfolge sortieren merge key platzhalter' },
  { url:'smart-listen/', titel:'Kontakte filtern & Smart-Listen', kat:'crm', reihe:5, dauer:'4 Min.', video:false,
    text:'Kontakte nach Stadt, Tag oder Feld filtern und als Smart-Liste speichern.',
    stichworte:'filter filtern smart liste smartliste intelligente liste segment zielgruppe suchen stadt bedingung gespeichert' },
  { url:'tags-vergeben/', titel:'Tags anlegen und vergeben', kat:'crm', reihe:4, dauer:'3 Min.', video:false,
    text:'Tags erstellen, gestalten und Kontakten zuweisen.',
    stichworte:'tag tags etikett label markieren kennzeichnen farbe ordner zuweisen entfernen heißer lead' },
  { url:'kontaktprofil/', titel:'Die Kontaktseite nutzen', kat:'crm', reihe:3, dauer:'4 Min.', video:false,
    text:'Daten ändern, Notizen schreiben und den Verlauf eines Kontakts sehen.',
    stichworte:'kontaktseite profil kontakt öffnen bearbeiten ändern notiz notizen aktivität verlauf historie speichern erwähnen telefonnummer adresse' },
  { url:'kontaktliste-anpassen/', titel:'Die Kontaktliste anpassen', kat:'crm', reihe:2, dauer:'3 Min.', video:false,
    text:'Spalten ein- und ausblenden, Reihenfolge ändern und Kontakte suchen.',
    stichworte:'kontaktliste liste spalten benutzerdefinierte spalten einblenden ausblenden anzeigen reihenfolge sortieren verschieben drag drop suchen' },

  /* Erste Schritte (reihe = Reihenfolge in der Kategorie; die letzten 6 Einträge erscheinen unter „Neue Anleitungen“) */
  { url:'team-einladen/', titel:'Team einladen & Rollen festlegen', kat:'start', reihe:7, dauer:'5 Min.', video:false,
    text:'Teammitglieder anlegen, Rollen vergeben und eigene Rechte festlegen.',
    stichworte:'team mitarbeiter mitglied benutzer user einladen hinzufügen rolle rollen rechte berechtigungen admin zugriff passwort kollegen' },
  { url:'arbeitszeiten-kalender/', titel:'Arbeitszeiten & Kalender verbinden', kat:'start', reihe:6, dauer:'5 Min.', video:false,
    text:'Festlegen, wann du buchbar bist, und Google- oder Microsoft-Kalender verbinden.',
    stichworte:'verfügbarkeit arbeitszeiten öffnungszeiten zeitzone kalender google outlook microsoft 365 icloud termine buchung sync synchronisieren urlaub sperrzeiten' },
  { url:'firmendaten-hinterlegen/', titel:'Firmendaten hinterlegen', kat:'start', reihe:5, dauer:'5 Min.', video:false,
    text:'Firmenname, Adresse, USt-ID, Währung und Zeitzone eintragen.',
    stichworte:'firma unternehmen firmendaten kontoeinstellungen mein konto adresse ust-id umsatzsteuer mehrwertsteuer steuer währung euro zeitzone sprache datumsformat impressum rechnung' },
  { url:'konto-absichern/', titel:'Dein Konto absichern', kat:'start', reihe:4, dauer:'5 Min.', video:false,
    text:'Passwort ändern, Backup-E-Mail hinterlegen und Zwei-Faktor-Anmeldung einschalten.',
    stichworte:'sicherheit passwort ändern vergessen zwei-faktor 2fa mfa authenticator google authenticator authy qr-code backup e-mail wiederherstellung login schutz' },
  { url:'profil-einrichten/', titel:'Dein Profil einrichten', kat:'start', reihe:3, dauer:'3 Min.', video:false,
    text:'Name, Profilbild, Telefonnummer, Sprache und Benachrichtigungen.',
    stichworte:'profil name foto profilbild bild avatar telefon telefonnummer sprache benachrichtigungen push mitteilungen glocke' },
  { url:'condooos-kennenlernen/', titel:'condooOS kennenlernen', kat:'start', reihe:2, dauer:'5 Min.', video:false,
    text:'Rundgang durch Menü, Suche, Hell/Dunkel und dein Benutzermenü.',
    stichworte:'rundgang einführung überblick start oberfläche menü navigation dashboard suche suchen shortcut dunkel dark mode hell ansicht' },
  { url:'erste-schritte/', titel:'Deine ersten 30 Minuten mit condooOS', kat:'start', reihe:1, dauer:'30 Min.', video:false,
    text:'Die Start-Checkliste: alles, was du am Anfang einrichten solltest.',
    stichworte:'checkliste start anfang einrichten onboarding neu loslegen erste schritte setup reihenfolge' }
];
