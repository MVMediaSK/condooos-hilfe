"""Gemeinsame Seitenvorlage für Hilfe-Artikel (gleicher Aufbau wie kontakt-anlegen/).
Ein Artikel = dict mit ordner, titel (HTML, <span> = Verlaufstext), seitentitel, beschreibung, lead,
kat_id, kat_name, kurz (Brotkrumen), pills, video (Dateiname oder None), inhalt (Liste von Blöcken), faq."""
import html, os

KOPF = '''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{seitentitel} – condooOS Hilfe</title>
<link rel="icon" type="image/svg+xml" href="../assets/favicon.svg">
<meta name="description" content="{beschreibung}">
<meta name="color-scheme" content="light dark">
<link rel="stylesheet" href="../assets/hilfe.css?v=2">
<script src="../assets/hilfe.js"></script>
</head>
<body>
<header class="top"><div class="in">
  <a href="../"><img class="logo-light" src="../assets/condooos-logo.svg" alt="condooOS"><img class="logo-dark" src="../assets/condooos-logo-light.svg" alt="condooOS"></a>
  <a class="zurueck" href="../" aria-label="Zurück zur Übersicht"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg><span><i>Zurück zur </i>Übersicht</span></a>
  <button class="mode" type="button" aria-label="Hell oder dunkel umschalten" title="Hell / Dunkel">
    <svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
    <svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
  </button>
  <a class="btn" href="https://app.condoo.io">Zu condooOS</a>
</div></header>

<section class="hero"><div class="in">
  <div class="crumbs"><a href="../">Hilfe-Center</a> › <a href="../#{kat_id}">{kat_name}</a> › {kurz}</div>
  <h1>{titel}</h1>
  <p class="lead">{lead}</p>
  <div class="meta">{pills}</div>
</div></section>

<main class="wrap">
'''

FUSS = '''</main>

<footer><div class="in">
  <img class="logo-light" src="../assets/condooos-logo.svg" alt="condooOS"><img class="logo-dark" src="../assets/condooos-logo-light.svg" alt="condooOS">
  <span>War dieser Artikel hilfreich? Weitere Anleitungen findest du im <a href="../">condooOS Hilfe-Center</a>.</span>
</div></footer>
</body>
</html>
'''


def mark(m):
    l, t, w, h = m
    return f'    <span class="mark" style="left:{l}%;top:{t}%;width:{w}%;height:{h}%"></span>\n'


def block(b):
    art = b[0]
    if art == 'schritt':
        _, nr, h3, text = b
        return f'  <div class="step"><div class="num">{nr}</div><div>\n    <h3>{h3}</h3>\n    <p>{text}</p>\n  </div></div>\n'
    if art == 'bild':
        _, src, alt, marks = b
        return '  <figure>\n    <img src="bilder/%s" alt="%s" loading="lazy">\n%s  </figure>\n' % (
            src, html.escape(alt, quote=True), ''.join(mark(m) for m in marks))
    if art == 'tipp':
        return f'  <div class="tipp"><b>Tipp:</b> {b[1]}</div>\n'
    if art == 'hinweis':
        return f'  <div class="tipp hinweis"><b>Wichtig:</b> {b[1]}</div>\n'
    if art == 'h2':
        return f'\n  <h2>{b[1]}</h2>\n'
    if art == 'html':
        return b[1] + '\n'
    raise ValueError(art)


def weiter(links):
    if not links:
        return ''
    li = ''.join(f'    <a class="weiter-k" href="../{u}"><small>{k}</small><b>{t}</b></a>\n' for u, k, t in links)
    return f'\n  <h2>Wie geht es weiter?</h2>\n  <div class="weiter">\n{li}  </div>\n'


def bauen(a, wurzel):
    pills = ''.join(f'<span class="pill">{p}</span>' for p in a['pills'])
    out = KOPF.format(pills=pills, **{k: a[k] for k in (
        'seitentitel', 'beschreibung', 'kat_id', 'kat_name', 'kurz', 'titel', 'lead')})
    # Video automatisch einbinden, sobald <ordner>/<ordner>.mp4 existiert (Videoserie Projekt 40)
    if not a.get('video') and os.path.exists(os.path.join(wurzel, a['ordner'], a['ordner'] + '.mp4')):
        a['video'] = a['ordner'] + '.mp4'
    if a.get('video'):
        bild = next((b[1] for b in a['inhalt'] if b[0] == 'bild'), None)
        poster = f' poster="bilder/{bild}"' if bild and '/' not in bild else ''
        out += f'  <div class="video">\n    <video src="{a["video"]}" controls preload="metadata"{poster}></video>\n  </div>\n\n'
    out += ''.join(block(b) for b in a['inhalt'])
    if a.get('faq'):
        out += '\n  <h2>Häufige Fragen</h2>\n  <dl class="faq">\n'
        for f, antw in a['faq']:
            out += f'    <dt>{f}</dt>\n    <dd>{antw}</dd>\n'
        out += '  </dl>\n'
    out += weiter(a.get('weiter'))
    ziel = os.path.join(wurzel, a['ordner'], 'index.html')
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    with open(ziel, 'w', encoding='utf-8') as f:
        f.write(out + FUSS)
    print('geschrieben', a['ordner'])
