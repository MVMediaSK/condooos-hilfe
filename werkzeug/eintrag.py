"""Neuen Praxis-Artikel in assets/artikel.js eintragen (vor dem Bereich White Label).
python3 werkzeug/eintrag.py ordner "Titel" reihe "7 Min." "Text" "stichworte" """
import sys, os
p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets/artikel.js')
o, t, r, d, x, w = sys.argv[1:]
s = open(p).read()
if f"url:'{o}/'" in s: sys.exit('schon da')
e = f"  {{ url:'{o}/', titel:'{t}', kat:'praxis', reihe:{r}, dauer:'{d}', video:false,\n    text:'{x}',\n    stichworte:'{w}' }},\n\n"
assert s.count('  /* White Label */') == 1
open(p, 'w').write(s.replace('  /* White Label */', e + '  /* White Label */'))
print('eingetragen')
