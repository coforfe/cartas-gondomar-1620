"""Figura docs/img/carta_onate_1620.jpg: la misma frase en cifra (vista 125) y en la hoja suelta con la traducción de la época (vista 127); un renglón de la
vista 126, y el trozo de la vista 256, que no tiene traducción.
Uso: python3 -I analisis/figura_carta_onate.py ."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

R = Path(sys.argv[1])
FU = "/System/Library/Fonts/Supplemental/Georgia"
IT, NO = ImageFont.truetype(FU + " Italic.ttf", 32), ImageFont.truetype(FU + ".ttf", 26)
W = 1640
o = Image.new("RGB", (W, 2400), "white")
d = ImageDraw.Draw(o)
y = 14


def rotulo(t):
    global y
    d.text((24, y), t, fill=(70, 70, 70), font=NO)
    y += 42


def renglon(v, caja, t, ancho=1590):
    """caja en la escala de una página de 1400 de alto."""
    global y
    a = Image.open(R / f"datos/derivados/vistas/vista_{v}.png").convert("L")
    k = a.height / 1400
    c = ImageOps.autocontrast(a.crop([int(x * k) for x in caja]), cutoff=1).convert("RGB")
    c = c.resize((ancho, round(c.height * ancho / c.width)), Image.LANCZOS)
    o.paste(c, (24, y))
    y += c.height + 4
    if t:
        d.text((40, y), t, fill=(150, 30, 20), font=IT)
        y += 54


rotulo("Vista 125: la carta en cifra (copia del conde de Oñate, 10 de junio de 1620)")
renglon(125, (1040, 1145, 1825, 1192), "[res]peto a [Su] Magestad por la dilación que podría tener esta empresa, y por[que]")
rotulo("Vista 127: la traducción de la época, en una hoja suelta")
renglon(127, (1105, 402, 1828, 492), "", 1500)
y += 16
rotulo("Vista 126: sigue la carta en cifra")
renglon(126, (150, 543, 938, 600), "[co]n lo qual y con el exército de [Su] Magestad se esperan de Dios buenos sucesos, y has[ta]")
rotulo("Vista 256: el trozo que sigue sin traducción (Bedmar, 22 de diciembre de 1620)")
renglon(256, (1130, 880, 1740, 937), "yest-")
renglon(256, (1130, 935, 1740, 980), "ar tan cerca el tiempo de los efectos de ello, es")
renglon(256, (1130, 980, 1740, 1032), "mui necesario sauer si está [· ·] todauía en el")
o.crop((0, 0, W, y)).save(R / "docs/img/carta_onate_1620.jpg", quality=86)
print(W, y)
