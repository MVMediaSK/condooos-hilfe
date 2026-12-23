"""E-Mail-Signatur.
Neu bauen: python3 werkzeug/email_signatur.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from vorlage import bauen
from praxis import P
from praxis_komplett import kasten

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ui = lambda t: f'<span class="ui">{t}</span>'
pills = lambda m, b: [f'⏱ ca. {m} Minuten', f'Bereich: {b}', 'Für alle Nutzer']
ARTIKEL = []

ARTIKEL.append(dict(kat_id='posteingang', kat_name='Posteingang',
    ordner='email-signatur', kurz='E-Mail-Signatur einrichten',
    seitentitel='E-Mail-Signatur einrichten – condooOS',
    titel='E-Mail-<span>Signatur</span> einrichten',
    beschreibung='Name, Telefon und ein Link zur Terminbuchung unter jeder E-Mail: So legst du deine Signatur in condooOS einmal an und nutzt sie beim Schreiben.',
    lead='Deine Signatur ist die Visitenkarte unter jeder E-Mail. Du legst sie einmal an und musst Name und Telefonnummer nie wieder von Hand tippen. Mit einem Link zur Terminbuchung bringt sie dir sogar neue Termine.',
    pills=pills(5, 'Posteingang'),
    inhalt=[
        ('html', '  <p><b>Gut zu wissen:</b> Die Signatur gehört zum E-Mail-Kanal, nicht zu einer Person. Alle, die über diesen Kanal schreiben, nutzen dieselbe. Nimm deshalb am besten den Namen deiner Firma oder deines Teams.</p>'),
        ('schritt', 1, 'E-Mail-Kanal öffnen', f'Klicke auf {ui("Posteingang")} und oben auf {ui("Kanäle")}. In der Zeile deines E-Mail-Kanals klickst du rechts auf das <b>Regler-Symbol</b>.'),
        ('bild', '01-kanal.jpg', 'Liste der Kanäle mit dem Regler-Symbol beim E-Mail-Kanal', P((1170, 244, 36, 36), (384, 240, 215, 44))),
        ('schritt', 2, 'Einfache Textfassung schreiben', f'Scrolle zu <b>E-Mail-Signatur</b>. Unter {ui("Nur Text")} schreibst du die schlichte Fassung. Sie erscheint in E-Mail-Programmen, die keine Gestaltung anzeigen. Die Vorlage unten kannst du kopieren.'),
        ('bild', '02-text.jpg', 'Signatur als reiner Text', P((766, 160, 478, 106), (1103, 126, 80, 26))),
        kasten('Viele Grüße\nIhr Team der [Firmenname]\n\nTelefon: [Nummer]\n[Website]\n[Straße, PLZ und Ort]'),
        ('schritt', 3, 'Gestaltete Fassung anlegen', f'Klicke daneben auf {ui("HTML")}. Keine Sorge, du musst nicht programmieren. Unter {ui("Design")} schreibst du wie in einem Textprogramm: Schrift, Farbe, <b>fett</b>. Über das Bild-Symbol setzt du dein Logo ein.'),
        ('bild', '03-gestaltet.jpg', 'Editor für die gestaltete Signatur', P((1183, 126, 57, 26), (768, 206, 473, 122))),
        ('schritt', 4, 'Link zur Terminbuchung einbauen', 'Schreibe zum Beispiel „Jetzt Termin buchen“ und markiere die Worte. Klicke auf das <b>Ketten-Symbol</b>, füge den Link zu deinem Kalender ein und klicke auf <b>Save</b>. Den Link findest du so: <a href="../kalender-einbinden/">Kalender teilen</a>.'),
        ('bild', '04-link.jpg', 'Link zur Terminbuchung in der Signatur', P((1091, 286, 33, 33), (741, 440, 284, 38))),
        ('schritt', 5, 'Speichern', f'Schau noch einmal drüber und klicke auf {ui("Änderungen speichern")}. Beide Fassungen werden zusammen gespeichert.'),
        ('bild', '05-speichern.jpg', 'Fertige Signatur mit Link', P((1012, 636, 240, 56), (784, 348, 226, 86))),
        ('schritt', 6, 'Beim Schreiben ein- oder ausschalten', f'Öffne im {ui("Posteingang")} eine Unterhaltung und wähle deinen E-Mail-Kanal. Rechts über dem Betreff steht der Haken {ui("Signatur")}. Ist er gesetzt, kommt deine Signatur unter die E-Mail. Brauchst du sie einmal nicht, nimm ihn heraus.'),
        ('bild', '06-schreiben.jpg', 'Haken Signatur beim Schreiben einer E-Mail', P((974, 424, 94, 31),)),
        ('hinweis', '<b>Schick dir zuerst selbst eine E-Mail.</b> Im Schreibfeld siehst du die Signatur nicht. Prüfe sie deshalb einmal am Computer und am Handy: Stimmen Telefonnummer und Link? Ist das Logo nicht zu groß?'),
        ('tipp', 'Weniger ist mehr. Name, Telefon, Website und ein Link reichen. Viele Bilder und bunte Symbole wirken schnell wie Werbung.'),
    ],
    faq=[
        ('Kann jeder im Team eine eigene Signatur haben?', 'Die Signatur gilt für den ganzen Kanal. Brauchst du verschiedene, zum Beispiel für Verkauf und Support, legst du für jeden Bereich einen eigenen E-Mail-Kanal mit eigener Adresse an.'),
        ('Ich habe schon eine fertige Signatur als Code. Geht das?', 'Ja. Klicke unter <b>HTML</b> auf <b>HTML-Code</b> und füge den Code ein. Mit <b>Vorschau anzeigen</b> siehst du gleich, wie er aussieht. Bearbeite ihn danach nur noch dort und nicht unter Design, sonst kann die Aufteilung verloren gehen.'),
        ('Was muss in eine geschäftliche Signatur?', 'Für viele Firmen sind Angaben wie Firmenname, Rechtsform, Sitz und Registernummer in geschäftlichen E-Mails Pflicht. Was für dich gilt, sagt dir deine Kammer oder dein Steuerberater.'),
        ('Ich habe noch keinen E-Mail-Kanal. Was nun?', 'Richte ihn zuerst ein: <a href="../email-domain-verbinden/">E-Mails mit eigener Domain verschicken</a>.'),
    ],
    weiter=[('kanal-bearbeiten/', 'Passt dazu', 'Kanäle anpassen und ordnen'), ('gespeicherte-antworten/', 'Auch hilfreich', 'Gespeicherte Antworten anlegen')],
))

if __name__ == '__main__':
    for a in ARTIKEL:
        bauen(a, WURZEL)
