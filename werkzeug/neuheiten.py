"""Trägt in assets/artikel.js ein, wann ein Artikel (bzw. sein Video) zum ersten Mal online ging (neu:'2026-12-23T09:40Z').
Die Startseite zeigt danach unter „Neue Anleitungen“ die sechs neuesten, egal aus welchem Bereich.
Läuft automatisch in live.sh. Ein vorhandenes Datum bleibt stehen, auch wenn ein Video später neu gerendert wird."""
import os, re, subprocess
from datetime import datetime, timezone

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JS = os.path.join(WURZEL, 'assets/artikel.js')


def form(d):
    return d.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%MZ')


def erste_veroeffentlichung():
    aus = subprocess.run(['git', '-C', WURZEL, 'log', '--no-renames', '--diff-filter=A', '--format=@%ct', '--name-only', '--', '*.mp4'],
                         capture_output=True, text=True, check=True).stdout
    zeit, erg = None, {}
    for z in aus.splitlines():
        if z.startswith('@'):
            zeit = datetime.fromtimestamp(int(z[1:]), timezone.utc)
        elif z:
            erg[z.split('/')[0]] = zeit      # Protokoll läuft von neu nach alt: der älteste Eintrag bleibt
    return erg


def main():
    wann, jetzt, n = erste_veroeffentlichung(), datetime.now(timezone.utc), 0
    zeilen = open(JS, encoding='utf-8').read().split('\n')
    for i, z in enumerate(zeilen):
        m = re.match(r"\s*\{ url:'([^']+)/'", z)
        if m and 'video:true' in z and " neu:'" not in z:
            zeilen[i] = z.replace('video:true', "video:true, neu:'%s'" % form(wann.get(m.group(1), jetzt)), 1)
            n += 1
        elif m and " neu:'" not in z and re.search(r"dauer:'[^']*'", z):      # reine Text-Anleitung ohne Video
            zeilen[i] = re.sub(r"(dauer:'[^']*')", lambda x: x.group(1) + ", neu:'%s'" % form(jetzt), z, count=1)
            n += 1
    open(JS, 'w', encoding='utf-8').write('\n'.join(zeilen))
    print('neuheiten:', n, 'Datum eingetragen')


if __name__ == '__main__':
    main()
