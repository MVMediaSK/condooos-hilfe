"""Bilder der Kategorien (Startseite + Banner) aus den Fotos von condoo.io zuschneiden.
Ergebnis: assets/kat/<id>.webp (Karte) und assets/kat/<id>-banner.webp. Aufruf: python3 werkzeug/kategoriebilder.py"""
import os
from PIL import Image, ImageOps
HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = os.path.join(os.path.dirname(HIER), 'condoo-io-website', 'assets')
# id: (Foto, Mitte x, Mitte y) – Mitte des Ausschnitts von 0 bis 1
B = {
 'start': ('funktionen/online', .56, .4), 'dashboard': ('funktionen/teams', .8, .5), 'posteingang': ('warum/support', .62, .5),
 'crm': ('funktionen/kunden', .5, .4), 'pipelines': ('ratgeber/facebook-planung', .5, .5), 'kalender': ('ratgeber/anfrage-praxis-morgen', .4, .4),
 'zahlungen': ('ratgeber/e-rechnung-ordnung', .5, .4), 'marketing': ('funktionen/marketing', .45, .5), 'webseiten': ('kiw/baukasten', .5, .35),
 'formulare': ('ratgeber/domain-hilfe', .5, .4), 'automation': ('funktionen/automation', .75, .5), 'praxis': ('fuer-wen/szene-dienstleister', .7, .5),
 'ki': ('megamenu/ki-agenten', .5, .45), 'konto': ('ratgeber/vorschaubild-werkstatt', .5, .4),
 'wl-marke': ('fuer-wen/werbung', .5, .45), 'wl-tarife': ('fuer-wen/szene-agenturen', .6, .5), 'wl-rollen': ('whitelabel/hero', .7, .4), 'wl-kunden': ('reseller/agentur', .4, .35),
}
os.makedirs(os.path.join(HIER, 'assets', 'kat'), exist_ok=True)
for id, (f, x, y) in B.items():
    im = Image.open(os.path.join(Q, f + '.webp')).convert('RGB')
    for name, g in ((id, (760, 428)), (id + '-banner', (1000, 460))):
        ImageOps.fit(im, g, centering=(x, y)).save(os.path.join(HIER, 'assets', 'kat', name + '.webp'), quality=78, method=6)
print(len(B), 'Kategorien')
