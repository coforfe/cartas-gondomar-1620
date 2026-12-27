"""Hojas de contacto del tomo MSS/18421: 3x3 vistas por hoja, rotuladas «vista N».

Sirven para localizar a ojo las hojas con cifra. Lee el PDF original de
`datos/raw/` sin modificarlo y escribe en `datos/derivados/hojas_contacto/`
(fuera de git). Uso: python3 -I analisis/hojas_contacto.py .
"""
import io
import sys
from pathlib import Path

import fitz  # PyMuPDF
from PIL import Image, ImageDraw

raiz = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
pdf = raiz / "datos/raw/bne_mss18421_tomo.pdf"
salida = raiz / "datos/derivados/hojas_contacto"
salida.mkdir(parents=True, exist_ok=True)

ANCHO, ALTO, ROTULO = 640, 480, 20
doc = fitz.open(pdf)
n = doc.page_count
for inicio in range(0, n, 9):
    hoja = Image.new("RGB", (3 * ANCHO, 3 * (ALTO + ROTULO)), "white")
    dib = ImageDraw.Draw(hoja)
    for k, i in enumerate(range(inicio, min(inicio + 9, n))):
        img = Image.open(io.BytesIO(doc[i].get_pixmap(dpi=40).tobytes("png"))).convert("RGB")
        img.thumbnail((ANCHO, ALTO))
        x, y = (k % 3) * ANCHO, (k // 3) * (ALTO + ROTULO)
        hoja.paste(img, (x, y + ROTULO))
        dib.text((x + 5, y + 4), f"vista {i + 1}", fill="red")
    hoja.save(salida / f"hoja_{inicio + 1:03d}.jpg", quality=85)
print(f"{n} vistas -> {len(range(0, n, 9))} hojas en {salida}")
