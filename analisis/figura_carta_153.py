"""Figura docs/img/carta_153_final.jpg: los tres renglones de cifra de la vista 153, con su lectura debajo de cada uno, y la fecha y
la firma de la carta. Uso: python3 -I analisis/figura_carta_153.py ."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

R = Path(sys.argv[1])
im = Image.open(R / "datos/derivados/vistas/vista_153.jpeg").convert("RGB")
REN = [((690, 205, 1925, 305), "más de lo que se pensaua, y así se ua mi-"),
       ((690, 285, 1925, 385), "rando en ello desde luego con mucha atención pa-"),
       ((690, 380, 1925, 475), "ra resoluer lo que más conuenga")]
FIR = (640, 1735, 1925, 2330)
F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia Italic.ttf", 36)
W = 1300
H = sum(b[3] - b[1] + 62 for b, _ in REN) + (FIR[3] - FIR[1]) + 40
o = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(o)
y = 10
for b, t in REN:
    c = im.crop(b)
    o.paste(c, (30, y))
    y += c.height
    d.text((44, y + 6), t, fill=(150, 30, 20), font=F)
    y += 62
o.paste(im.crop(FIR), (10, y + 10))
o.save(R / "docs/img/carta_153_final.jpg", quality=88)
print(o.size)
