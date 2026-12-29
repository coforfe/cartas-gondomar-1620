"""Figura docs/img/carta_spinola_1620.jpg: (1) el último renglón de la vista 155 y el primero de la 163, que se siguen aunque hay ocho hojas
en medio; (2) los dos renglones cifrados de la carta en italiano; (3) los dos signos «A» (un travesaño, «h»; dos, «de»).
Uso: python3 -I analisis/figura_carta_spinola.py ."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

R = Path(sys.argv[1])
V = {v: Image.open(R / f"datos/derivados/vistas/vista_{v}.jpeg").convert("RGB") for v in (155, 163)}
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


rotulo("Vista 155, último renglón (f. 151v)")
renglon(155, (690, 2400, 1960, 2520), "[di]ce que asistirá al Emperador")
rotulo("Vista 163, primeros renglones (f. 160r): la misma frase, ocho hojas después")
renglon(163, (2380, 160, 3650, 290), "en lo de Bohemia. Vere-")
renglon(163, (2380, 255, 3650, 385), "mos lo que será. Y")
rotulo("Vista 155, página derecha: la misma clave dentro de una carta en italiano")
renglon(155, (2370, 1075, 3700, 1185), "mentre · non se[n]za mio gran")
renglon(155, (2370, 1165, 3700, 1290), "dispiacere, · la varietà et mutatione")
rotulo("Dos signos que copiábamos como uno: un travesaño, «h»; dos travesaños, «de»")
C = [(155, 1860, 480, "h (hazemos)"), (155, 1747, 987, "h (hiziese)"), (155, 1013, 827, "de (de concierto)"), (163, 2801, 207, "de (de Bohemia)"),
     (163, 2937, 1393, "de (de Babiera)")]
for i, (v, x, yy, t) in enumerate(C):
    c = V[v].crop((x - 62, yy - 52, x + 62, yy + 52)).resize((262, 220), Image.LANCZOS)
    o.paste(c, (24 + i * 276, y))
    d.text((30 + i * 276, y + 226), t, fill=(150, 30, 20), font=NO)
y += 275
o.crop((0, 0, W, y)).save(R / "docs/img/carta_spinola_1620.jpg", quality=88)
print(W, y)
