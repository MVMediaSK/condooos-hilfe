"""Bereich „White Label“ – Kategorie „Kundenkonten & Guthaben“.
Neu bauen: python3 werkzeug/wlkunden.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = dict(kat_id='wl-kunden', kat_name='Kundenkonten &amp; Guthaben')
P = lambda x, y, w, h: [round(x/12.8, 1), round(y/7.19, 1), round(w/12.8, 1), round(h/7.19, 1)]
ACC = '<span class="ui">Einstellungen</span> › <span class="ui">Benutzer &amp; Zugriff</span> › <span class="ui">Accounts</span>'
PILLS = lambda m: [f'⏱ ca. {m} Minuten', 'Bereich: Einstellungen', 'Für White-Label-Partner']
ARTIKEL = []

ARTIKEL.append(dict(K,
    ordner='white-label-kundenkonto-anlegen', kurz='Kundenkonto anlegen',
    seitentitel='Kundenkonto in condooOS anlegen: Unterkonto mit Tarif und Zugang erstellen',
    titel='Ein neues <span>Kundenkonto anlegen</span>',
    beschreibung='So legst du für einen Kunden ein eigenes Konto an, weist ihm einen Tarif zu und erstellst seinen Zugang.',
    lead='Jeder deiner Kunden bekommt ein eigenes, abgetrenntes Konto. Du legst es in wenigen Minuten an. Vorher solltest du mindestens einen Tarif erstellt haben.',
    pills=PILLS(4),
    inhalt=[
        ('schritt', 1, 'Konten öffnen', f'Gehe zu {ACC}. Hier siehst du alle Kundenkonten mit Tarif, Status und Server. Klicke oben rechts auf <span class="ui">+Neues Konto</span>.'),
        ('bild', '01-konten.jpg', 'Seite Konten mit dem Knopf Neues Konto', [P(1140,69,117,33)]),
        ('schritt', 2, 'Kontoname und Tarif', 'Trage bei <b>Kontoname</b> den Firmennamen deines Kunden ein. Wähle darunter bei <b>Zugewiesener Plan</b> den Tarif aus.'),
        ('bild', '02-tarif.jpg', 'Auswahl des Tarifs für das neue Konto', [P(880,244,356,124)]),
        ('hinweis', 'Prüfe vorher, dass im Tarif der Server <b>EU1</b> eingestellt ist. Das Konto wird auf dem Server angelegt, der im Tarif steht.'),
        ('schritt', 3, 'Beispieldaten (freiwillig)', 'Mit dem Schalter <b>Sample data</b> startet das Konto mit Beispielkontakten, Tags und einer fertigen Pipeline. Das hilft Kunden, die das System erst kennenlernen. Du kannst die Beispiele später wieder entfernen.'),
        ('bild', '03-beispieldaten.jpg', 'Schalter Sample data für Beispieldaten', [P(880,290,356,66)]),
        ('schritt', 4, 'Zugang für deinen Kunden', 'Trage im Feld <b>Administrator-Benutzer</b> Vorname, Nachname und E-Mail deines Kunden ein und vergib ein Passwort. Gibt es die Person schon im System, stelle den Schalter auf <b>Bestehend</b> und wähle sie aus.'),
        ('bild', '04-admin.jpg', 'Name und E-Mail des Administrators', [P(880,186,356,115)]),
        ('schritt', 5, 'Willkommens-E-Mail und Rolle', 'Die Zugangsdaten werden <b>automatisch per E-Mail</b> verschickt. Bei <b>Welcome email from</b> wählst du, von welcher Adresse. Die <b>Rolle</b> steht schon auf Account Admin. Hast du eine eigene Rolle für Endkunden, wähle sie hier.'),
        ('bild', '05-rolle.jpg', 'Absender der Willkommens-E-Mail und Rolle', [P(880,435,356,149)]),
        ('tipp', 'Verbinde vorher deinen eigenen E-Mail-Absender. Dann kommt schon die erste E-Mail unter deiner Marke an.'),
        ('schritt', 6, 'Konto erstellen', 'Prüfe noch einmal die E-Mail-Adresse und klicke auf <span class="ui">Erstellen</span>. Der Knopf wird erst aktiv, wenn alle Pflichtfelder ausgefüllt sind. Danach erscheint das Konto in der Liste.'),
        ('bild', '06-erstellen.jpg', 'E-Mail-Adresse prüfen und auf Erstellen klicken', [P(880,248,356,52), P(1068,655,187,39)]),
    ],
    faq=[
        ('Bekommt mein Kunde sofort eine E-Mail?', 'Ja, die Zugangsdaten gehen automatisch an die eingetragene Adresse. Lege das Konto deshalb erst an, wenn dein Kunde starten soll.'),
        ('Der Knopf „Erstellen“ ist blass. Warum?', 'Es fehlt noch eine Angabe. Meist ist es das Passwort oder die Wiederholung des Passworts.'),
        ('Kann ich den Tarif später ändern?', 'Ja, jederzeit. Wie das geht, zeigt dir die nächste Anleitung.'),
        ('Sieht mein Kunde die Daten anderer Kunden?', 'Nein. Jedes Konto ist für sich abgetrennt.'),
    ],
    weiter=[('white-label-kunde-tarif-wechseln/', 'Nächster Schritt', 'Tarif eines Kunden wechseln'), ('white-label-kundenkonto-verwalten/', 'Danach', 'Kundenkonto verwalten und pausieren')],
))

ARTIKEL.append(dict(K,
    ordner='white-label-kunde-tarif-wechseln', kurz='Tarif eines Kunden wechseln',
    seitentitel='Kundentarif in condooOS wechseln: Upgrade, Abrechnung und Guthaben',
    titel='Den <span>Tarif eines Kunden</span> wechseln',
    beschreibung='So wechselst du den Tarif eines Kundenkontos, entscheidest über die Abrechnung und passt einzelne Funktionen an.',
    lead='Dein Kunde möchte mehr Funktionen oder ein kleineres Paket? Der Tarif-Assistent führt dich in vier Schritten durch den Wechsel. Erst ganz am Ende wird etwas geändert.',
    pills=PILLS(5),
    inhalt=[
        ('schritt', 1, 'Konto bearbeiten', f'Gehe zu {ACC} und klicke beim Kunden auf den <b>Stift</b>. Klicke dann auf <span class="ui">Tarif ändern</span>.'),
        ('bild', '01-aendern.jpg', 'Knopf Tarif ändern im Fenster Konto bearbeiten', [P(867,149,394,33)]),
        ('schritt', 2, 'Neuen Tarif wählen', 'Oben steht der aktuelle Tarif. Wähle darunter den neuen aus und klicke auf <span class="ui">Weiter: Abrechnungsoptionen</span>.'),
        ('bild', '02-tarif.jpg', 'Auswahl des neuen Tarifs', [P(880,267,356,124)]),
        ('schritt', 3, 'Abrechnung festlegen', 'Hier entscheidest du, was dein Kunde bezahlt:<br><b>Abrechnungsdatum beibehalten:</b> Der neue Preis gilt ab der nächsten Abbuchung.<br><b>Sofort belasten:</b> Der volle neue Preis wird gleich fällig.<br><b>Anteilig belasten:</b> Nur der Unterschied für die restliche Zeit wird berechnet.<br><b>Keine Kosten:</b> Der Wechsel selbst kostet nichts.'),
        ('bild', '03-abrechnung.jpg', 'Vier Möglichkeiten für die Abrechnung', [P(880,209,356,298)]),
        ('tipp', 'Bei einem Wechsel in einen größeren Tarif ist <b>Anteilig belasten</b> für viele Kunden am fairsten. Sprich es vorher kurz mit deinem Kunden ab.'),
        ('schritt', 4, 'Guthaben festlegen', 'Als Nächstes geht es um das Wallet. Soll dein Kunde sein Guthaben behalten oder das Startguthaben des neuen Tarifs bekommen? Die erste Auswahl lässt alles, wie es ist.'),
        ('bild', '04-guthaben.jpg', 'Vier Möglichkeiten für das Guthaben', [P(880,220,356,350)]),
        ('schritt', 5, 'Prüfen und anwenden', 'In der Zusammenfassung siehst du den alten und den neuen Tarif, die Abrechnung und das Guthaben. Stimmt alles, klicke auf <span class="ui">Änderung anwenden</span>. Erst jetzt wird gewechselt.'),
        ('bild', '05-anwenden.jpg', 'Zusammenfassung mit dem Knopf Änderung anwenden', [P(880,188,356,213), P(1068,416,168,26)]),
        ('schritt', 6, 'Einzelne Funktionen für einen Kunden anpassen', 'Möchtest du nur für <b>diesen einen Kunden</b> etwas ändern? Klicke in der Kontenliste auf das <b>Würfel-Symbol</b>. Unter <b>Tarifpositionen</b> schaltest du einzelne Funktionen ein oder aus, ohne den Tarif für alle anderen zu verändern.'),
        ('bild', '06-positionen.jpg', 'Tarifpositionen eines einzelnen Kundenkontos', [P(543,300,48,320)]),
    ],
    faq=[
        ('Kann mein Kunde seinen Tarif selbst wechseln?', 'Den Tarif weist du als Partner unter „Accounts“ zu. Sag deinen Kunden, dass sie sich für einen Wechsel bei dir melden sollen.'),
        ('Verliert mein Kunde beim Wechsel Daten?', 'Der Wechsel ändert, welche Funktionen und Preise gelten. Prüfe vor einem kleineren Tarif, ob dein Kunde eine Funktion noch braucht, die darin fehlt.'),
        ('Warum soll ich denselben Tarif noch einmal anwenden?', 'So bekommt das Konto den neuesten Stand deines Tarifs, z.&nbsp;B. wenn du dort neue Funktionen freigeschaltet hast.'),
    ],
    weiter=[('white-label-kundenkonto-verwalten/', 'Nächster Schritt', 'Kundenkonto verwalten und pausieren'), ('white-label-tarif-oder-rolle/', 'Auch hilfreich', 'Tarif oder Rolle? So hängt es zusammen')],
))

ARTIKEL.append(dict(K,
    ordner='white-label-kundenkonto-verwalten', kurz='Kundenkonto verwalten und pausieren',
    seitentitel='Kundenkonto in condooOS verwalten: anmelden als, pausieren, sperren, löschen',
    titel='Kundenkonto <span>verwalten und pausieren</span>',
    beschreibung='So hilfst du Kunden direkt in ihrem Konto, pausierst oder sperrst ein Konto und löschst es, wenn es nicht mehr gebraucht wird.',
    lead='Hier findest du alles, was nach dem Anlegen wichtig wird: im Konto deines Kunden helfen, ein Konto vorübergehend anhalten oder ganz beenden.',
    pills=PILLS(4),
    inhalt=[
        ('schritt', 1, 'Die Symbole in der Kontenliste', f'Gehe zu {ACC}. Rechts neben jedem Konto findest du sechs Symbole. Von links nach rechts: <b>bearbeiten</b>, <b>Team &amp; Rollen</b>, <b>Tarifpositionen</b>, <b>Wallet</b>, <b>als Konto anmelden</b> und <b>löschen</b>.'),
        ('bild', '01-symbole.jpg', 'Sechs Symbole rechts neben dem Kundenkonto', [P(1080,211,168,28)]),
        ('schritt', 2, 'Deinem Kunden im Konto helfen', 'Klicke auf das Symbol mit dem <b>Pfeil</b>, um dich als Konto anzumelden. Du siehst dann alles so wie dein Kunde. Das ist ideal, wenn er eine Frage hat oder du etwas für ihn einrichten sollst.'),
        ('bild', '02-anmelden.jpg', 'Symbol Als Konto anmelden', [P(1194,211,27,28)]),
        ('hinweis', 'Sprich es vorher mit deinem Kunden ab. In seinem Konto liegen persönliche Daten seiner Kontakte.'),
        ('schritt', 3, 'Zugriff für dein Team', 'Klicke auf den <b>Stift</b>. Ist <b>Teamzugriff automatisch übernehmen</b> eingeschaltet, bekommen neue Personen in deinem Team von allein Zugriff auf dieses Kundenkonto. Schalte es aus, wenn du das nicht möchtest.'),
        ('bild', '03-teamzugriff.jpg', 'Schalter Teamzugriff automatisch übernehmen', [P(867,201,394,94)]),
        ('schritt', 4, 'Konto pausieren oder sperren', 'Unter <b>Kontostatus</b> wählst du, was mit dem Konto passiert:<br><b>Aktiv:</b> Alles läuft normal.<br><b>Testversion:</b> Dein Kunde ist noch in der Testphase.<br><b>Pausiert:</b> Alle werden abgemeldet, und Automatisierungen halten an.<br><b>Deaktiviert (gesperrt):</b> Zusätzlich gehen auch öffentliche Seiten und Formulare offline.<br>Klicke danach auf <span class="ui">Änderungen speichern</span>.'),
        ('bild', '04-status.jpg', 'Auswahl des Kontostatus', [P(867,331,394,149)]),
        ('tipp', 'Bezahlt ein Kunde nicht, pausiere das Konto zuerst. Seine Webseiten bleiben so noch erreichbar, und ihr habt Zeit, alles zu klären.'),
        ('schritt', 5, 'Konto löschen', 'Möchte ein Kunde endgültig aufhören, klicke in der Liste auf den <b>Papierkorb</b>. Das Konto ist dann nicht mehr erreichbar. Nach <b>30 Tagen</b> wird es endgültig gelöscht.'),
        ('bild', '05-loeschen.jpg', 'Papierkorb-Symbol zum Löschen des Kontos', [P(1222,211,27,28)]),
        ('hinweis', 'Bitte deinen Kunden, seine Daten <b>vor</b> dem Löschen zu exportieren.'),
    ],
    faq=[
        ('Was ist der Unterschied zwischen „Pausiert“ und „Deaktiviert“?', 'Bei beiden kann sich niemand mehr anmelden, und Automatisierungen stehen still. Bei „Deaktiviert“ sind zusätzlich die Webseiten und Formulare nicht mehr erreichbar.'),
        ('Kann ich ein pausiertes Konto wieder einschalten?', 'Ja. Stelle den Kontostatus wieder auf „Aktiv“ und speichere.'),
        ('Wie finde ich ein Konto schnell wieder?', 'Nutze das Suchfeld oder filtere oben nach dem Status, z.&nbsp;B. nach allen pausierten Konten.'),
    ],
    weiter=[('white-label-wallet/', 'Nächster Schritt', 'Guthaben aufladen und verwalten'), ('white-label-rolle-zuweisen/', 'Auch hilfreich', 'Rollen an Personen vergeben')],
))

ARTIKEL.append(dict(K,
    ordner='white-label-wallet', kurz='Wallet: Guthaben aufladen und verwalten',
    seitentitel='Wallet in condooOS: Guthaben aufladen, automatisch aufladen, Kundenguthaben',
    titel='Wallet: <span>Guthaben aufladen</span> und verwalten',
    beschreibung='So lädst du dein Guthaben auf, richtest die automatische Aufladung ein und verwaltest das Guthaben deiner Kunden.',
    lead='Aus dem Wallet wird alles bezahlt, was nach Verbrauch kostet, z.&nbsp;B. E-Mails, Telefonate oder KI. Du hast ein eigenes Wallet, und jeder deiner Kunden hat auch eins.',
    pills=PILLS(5),
    inhalt=[
        ('schritt', 1, 'Dein Wallet öffnen', 'Klicke auf <span class="ui">Einstellungen</span>, dann oben auf <span class="ui">Abrechnung &amp; Sicherheit</span> › <span class="ui">Wallet</span>. Links siehst du dein verfügbares Guthaben.'),
        ('bild', '01-guthaben.jpg', 'Aktuelles Guthaben im Wallet', [P(229,201,498,254)]),
        ('schritt', 2, 'Zahlungsmethode hinterlegen', 'Klicke rechts auf <span class="ui">Methode hinzufügen</span> und folge den Schritten. Eine gespeicherte Zahlungsmethode brauchst du für die automatische Aufladung.'),
        ('bild', '02-methode.jpg', 'Knopf Methode hinzufügen', [P(1058,214,173,32)]),
        ('schritt', 3, 'Automatisch aufladen lassen', 'Trage ein <b>Mindestguthaben</b> und einen <b>Aufladebetrag</b> ein. In unserem Beispiel gilt: Fällt das Guthaben unter 10 Euro, werden 50 Euro aufgeladen. Schalte rechts den Schalter ein und klicke oben auf <span class="ui">Änderungen speichern</span>.'),
        ('bild', '03-automatisch.jpg', 'Mindestguthaben 10 Euro und Aufladebetrag 50 Euro', [P(240,574,985,88), P(1203,487,29,20)]),
        ('tipp', 'Die automatische Aufladung ist sehr zu empfehlen. Ist das Guthaben leer, können z.&nbsp;B. E-Mails oder Anrufe stehen bleiben.'),
        ('schritt', 4, 'Einmal aufladen', 'Scrolle zu <b>Einmalige Einzahlung</b>, trage den Betrag ein und klicke auf <span class="ui">Jetzt einzahlen</span>. Über den Knopf darunter kannst du auch mit einer anderen Karte oder per Bank bezahlen. Zahlungen per Bank werden erst später gutgeschrieben.'),
        ('bild', '04-einmal.jpg', 'Bereich Einmalige Einzahlung', [P(229,280,1015,192)]),
        ('schritt', 5, 'Ausgaben ansehen', 'Klicke oben auf den Reiter <span class="ui">Ausgaben</span>. Hier siehst du für jeden Tag, wie viel verbraucht wurde. Welche Nutzung was kostet, steht daneben unter <b>Nutzungstarife</b>.'),
        ('bild', '05-ausgaben.jpg', 'Reiter Ausgaben mit den täglichen Kosten', [P(367,127,134,26)]),
        ('schritt', 6, 'Guthaben eines Kunden verwalten', f'Gehe zu {ACC} und klicke beim Kunden auf das <b>Geldbörsen-Symbol</b>. Unter <b>Guthabenkredit</b> kannst du ihm Guthaben schenken. Es wird zuerst verbraucht. Klicke dann auf <span class="ui">Wallet speichern</span>.'),
        ('bild', '06-kunde.jpg', 'Wallet eines Kundenkontos mit Guthabenkredit', [P(1038,331,223,50)]),
    ],
    faq=[
        ('Wohin geht das Geld, wenn mein Kunde auflädt?', 'An dich als Partner, über deinen verbundenen Zahlungsanbieter. Verbinde ihn deshalb, bevor dein erster Kunde startet.'),
        ('Was ist der Unterschied zwischen „Bezahltes Guthaben“ und „Guthabenkredit“?', 'Bezahltes Guthaben hat dein Kunde selbst aufgeladen. Guthabenkredit hat er geschenkt bekommen, z.&nbsp;B. als Startguthaben.'),
        ('Warum ist „Jetzt einzahlen“ blass?', 'Es ist noch keine Zahlungsmethode gespeichert oder ausgewählt.'),
        ('Wie verdiene ich am Verbrauch meiner Kunden?', 'Über Aufschläge im Tarif. Wie das geht, zeigt dir die Anleitung „Aufschläge auf Nutzungskosten“.'),
    ],
    weiter=[('white-label-tarif-aufschlaege/', 'Passend dazu', 'Aufschläge auf Nutzungskosten'), ('white-label-ankuendigungen/', 'Auch hilfreich', 'Ankündigungen an deine Kunden')],
))

ARTIKEL.append(dict(K,
    ordner='white-label-ankuendigungen', kurz='Ankündigungen an deine Kunden',
    seitentitel='Ankündigungen in condooOS: Nachricht an alle Kundenkonten anzeigen',
    titel='<span>Ankündigungen</span> an deine Kunden',
    beschreibung='So zeigst du allen oder einzelnen Kunden eine Nachricht direkt im System an, z.B. bei Wartung oder neuen Funktionen.',
    lead='Neue Funktion, geplante Wartung oder ein Angebot? Mit einer Ankündigung erreichst du deine Kunden genau dort, wo sie arbeiten: direkt im System.',
    pills=PILLS(3),
    inhalt=[
        ('schritt', 1, 'Ankündigungen öffnen', 'Gehe zu <span class="ui">Einstellungen</span> › <span class="ui">Benutzer &amp; Zugriff</span> › <span class="ui">Ankündigungen</span> und klicke oben rechts auf <span class="ui">Neue Rundsendung</span>.'),
        ('bild', '01-oeffnen.jpg', 'Seite Ankündigungen mit dem Knopf Neue Rundsendung', [P(1089,69,168,33)]),
        ('schritt', 2, 'Empfänger wählen', 'Setze bei jedem Kunden einen Haken, der die Nachricht sehen soll. Mit <span class="ui">Alle auswählen</span> erreichst du alle auf einmal.'),
        ('bild', '02-empfaenger.jpg', 'Ausgewähltes Kundenkonto als Empfänger', [P(867,139,394,95)]),
        ('hinweis', 'Die Empfänger lassen sich nach dem Senden <b>nicht mehr ändern</b>.'),
        ('schritt', 3, 'Art der Anzeige wählen', '<b>Nur oberes Banner:</b> ein Balken ganz oben im System.<br><b>Nur Sidebar-Benachrichtigung:</b> ein Hinweis in der Seitenleiste.<br><b>Beides:</b> für alles, was wirklich wichtig ist.'),
        ('bild', '03-typ.jpg', 'Auswahl zwischen Banner, Seitenleiste und beidem', [P(867,270,394,123)]),
        ('schritt', 4, 'Titel und Text schreiben', 'Schreibe einen kurzen Titel und ein bis zwei einfache Sätze. Sag am besten gleich, was passiert und wann. Darunter kannst du <b>Farbe</b> und <b>Symbol</b> anpassen.'),
        ('bild', '04-text.jpg', 'Titel und Inhalt der Ankündigung', [P(867,320,394,140)]),
        ('schritt', 5, 'Ablaufdatum setzen und senden', 'Unter <b>Läuft ab am</b> bestimmst du, wann die Nachricht von allein verschwindet. Klicke dann auf <span class="ui">Send Broadcast</span>. Deine Kunden sehen die Ankündigung danach in ihrem Konto.'),
        ('bild', '05-senden.jpg', 'Ablaufdatum und Knopf Send Broadcast', [P(867,564,394,33), P(1068,655,187,39)]),
        ('tipp', 'Setze bei Wartungen immer ein Ablaufdatum. Sonst steht der Hinweis noch da, wenn längst alles wieder läuft.'),
    ],
    faq=[
        ('Wie nehme ich eine Ankündigung zurück?', 'Schalte sie in der Liste auf nicht aktiv. Dann wird sie nicht mehr angezeigt, und du behältst sie trotzdem. Löschen ist endgültig.'),
        ('Bekommen meine Kunden auch eine E-Mail?', 'Nein, die Ankündigung erscheint im System. Für E-Mails nutzt du eine eigene Kampagne.'),
        ('Ich kann nicht senden. Warum?', 'Du brauchst mindestens ein Kundenkonto. Außerdem müssen Empfänger, Titel und Inhalt ausgefüllt sein.'),
    ],
    weiter=[('white-label-kundenkonto-verwalten/', 'Passend dazu', 'Kundenkonto verwalten und pausieren'), ('white-label-menue-links/', 'Auch hilfreich', 'Eigene Links im Menü')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
