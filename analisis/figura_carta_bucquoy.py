"""Figura docs/img/carta_bucquoy_1620.jpg: (1) tres renglones de la vista 161, la villa de Krems y el paso del Danubio; (2) los tres renglones del
pie de la vista 160, los traidores; (3) palabras de la lista que cambian con una cruz detrás.
Uso: python3 -I analisis/figura_carta_bucquoy.py ."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

R = Path(sys.argv[1])
V = {v: Image.open(R / f"datos/derivados/vistas/vista_{v}.jpeg").convert("RGB") for v in (159, 160, 161)}
FU = "/System/Library/Fonts/Supplemental/Georgia"
IT, NO = ImageFont.truetype(FU + " Italic.ttf", 34), ImageFont.truetype(FU + ".ttf", 26)
W = 1420
o = Image.new("RGB", (W, 2200), "white")
d = ImageDraw.Draw(o)
y = 14


def rotulo(t):
    global y
    d.text((24, y), t, fill=(70, 70, 70), font=NO)
    y += 42


def renglon(v, caja, t):
    global y
    c = V[v].crop(caja)
    o.paste(c, (24, y))
    y += c.height + 4
    d.text((40, y), t, fill=(150, 30, 20), font=IT)
    y += 58


rotulo("Vista 161, primeros renglones en cifra: lo que preocupa a Bucquoy")
renglon(161, (610, 785, 1890, 905), "la villa de Crems")
renglon(161, (610, 878, 1890, 990), "(que es nuestro paso del Danu-")
renglon(161, (610, 965, 1890, 1070), "vio). [Su] Magestad Cesaria quiere")
rotulo("Vista 160, al pie: «en fin no faltan…»")
renglon(160, (600, 2085, 1880, 2195), "deste hombre; en fin no faltan · por acá")
renglon(160, (600, 2180, 1880, 2295), "traidores, pero el castigo que")
rotulo("Una cruz detrás cambia la palabra")
C = [(159, 3063, 1088, "67 + · echa"), (160, 962, 415, "za + · camina"), (160, 1188, 550, "130 + · nuestra")]
for i, (v, x, yy, t) in enumerate(C):
    c = V[v].crop((x - 110, yy - 62, x + 110, yy + 62)).resize((440, 248), Image.LANCZOS)
    o.paste(c, (24 + i * 460, y))
    d.text((40 + i * 460, y + 254), t, fill=(150, 30, 20), font=IT)
y += 310
o.crop((0, 0, W, y)).save(R / "docs/img/carta_bucquoy_1620.jpg", quality=88)
print(W, y)
