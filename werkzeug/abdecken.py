"""Private Daten in Screenshots abdecken: Fläche mit Hintergrundfarbe füllen und Ersatztext schreiben.
Aufruf: python3 abdecken.py bild.jpg x0 y0 x1 y1 "Ersatztext" [textgroesse] [farbe]"""
import sys
from PIL import Image, ImageDraw, ImageFont
p, x0, y0, x1, y1 = sys.argv[1], *map(int, sys.argv[2:6])
txt = sys.argv[6] if len(sys.argv) > 6 else ''
size = int(sys.argv[7]) if len(sys.argv) > 7 else 12
col = sys.argv[8] if len(sys.argv) > 8 else '#1f2937'
im = Image.open(p).convert('RGB'); d = ImageDraw.Draw(im)
bg = im.getpixel((x0 - 3, y0 - 3))  # Farbe knapp links oberhalb
d.rectangle([x0, y0, x1, y1], fill=bg)
if txt:
    f = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', size)
    h = f.getbbox(txt)[3]
    d.text((x0 + 1, y0 + (y1 - y0 - h) // 2), txt, font=f, fill=col)
im.save(p, quality=92); print('abgedeckt', p)
