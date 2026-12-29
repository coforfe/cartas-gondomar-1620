"""Figura docs/img/dos_signos_a_1620.jpg: los tres sitios con glosa donde la «A» lleva dos travesaños (de) y cinco «A» de un travesaño (h).
Uso: python3 -I analisis/figura_dos_a.py ."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

R = Path(sys.argv[1])
FU = "/System/Library/Fonts/Supplemental/Georgia"
IT, NO = ImageFont.truetype(FU + " Italic.ttf", 32), ImageFont.truetype(FU + ".ttf", 25)
ROJO, GRIS = (150, 30, 20), (70, 70, 70)
V = {v: Image.open(R / f"datos/derivados/vistas/vista_{v:03d}.jpeg").convert("RGB") for v in (73, 169, 171, 213, 219, 231)}
W = 1330
o = Image.new("RGB", (W, 2000), "white")
d = ImageDraw.Draw(o)
y = 14


def rotulo(t):
    global y
    d.text((24, y), t, fill=GRIS, font=NO)
    y += 40


def renglon(v, caja, t, marca):
    """marca: x del centro y y del centro de la «A», en la foto."""
    global y
    c = V[v].crop(caja)
    o.paste(c, (24, y))
    x, z = 24 + marca[0] - caja[0], y + marca[1] - caja[1]
    d.ellipse((x - 58, z - 48, x + 58, z + 48), outline=ROJO, width=3)
    y += c.height + 4
    d.text((40, y), t, fill=ROJO, font=IT)
    y += 52


rotulo("Dos travesaños, «de»: los tres sitios con descifrado de la época al margen")
renglon(169, (560, 1105, 1810, 1235), "[p]romesas del Palatino, o de algún [ministro suyo]", (1430, 1155))
renglon(169, (1120, 410, 1815, 545), "pliegos de cartas del [Conde Palatino]", (1745, 455))
renglon(231, (590, 795, 1870, 905), "la composición del Monferrato", (1150, 853))
y += 8
rotulo("Un travesaño, «h»")
C = [(219, 3055, 2052, "hasta"), (171, 1045, 1026, "hasta"), (73, 2490, 2140, "hazer"), (169, 1305, 211, "harto"), (213, 2695, 1701, "haze")]
for i, (v, x, yy, t) in enumerate(C):
    c = V[v].crop((x - 66, yy - 52, x + 62, yy + 52)).resize((246, 200), Image.LANCZOS)
    o.paste(c, (24 + i * 258, y))
    d.text((30 + i * 258, y + 206), t, fill=ROJO, font=IT)
y += 262
o.crop((0, 0, W, y)).save(R / "docs/img/dos_signos_a_1620.jpg", quality=88)
print(W, y)
