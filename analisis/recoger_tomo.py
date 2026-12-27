"""Recoge en datos/raw el PDF del tomo MSS/18421 recién descargado del visor de la BNE y lo comprueba.
Uso: python3 -I analisis/recoger_tomo.py .   (espera hasta 40 min a un PDF nuevo y estable en ~/Downloads)"""
import sys, time, hashlib, shutil
from pathlib import Path
import pymupdf
R = Path(sys.argv[1]).resolve()
dst = R / "datos/raw/bne_mss18421_tomo.pdf"
assert not dst.exists(), "ya existe: no se sobrescribe"
t0 = time.time(); fin = t0 + 2400; c = []
while time.time() < fin:
    c = sorted(p for p in Path.home().glob("Downloads/*.pdf") if p.stat().st_mtime > t0 - 5)
    if c:
        s = [a.stat().st_size for a in c]; time.sleep(5)
        if s == [a.stat().st_size for a in c]: break
    time.sleep(2)
assert len(c) == 1, f"hay {len(c)} archivos: {c}"
h = hashlib.sha256(c[0].read_bytes()).hexdigest()
shutil.copy2(c[0], dst); assert hashlib.sha256(dst.read_bytes()).hexdigest() == h
nombre = c[0].name; c[0].unlink()  # la copia de Descargas la acaba de crear esta misma descarga
d = pymupdf.open(dst)
print("original:", nombre); print("bytes:", dst.stat().st_size, "páginas:", len(d), "hora:", time.strftime("%H:%M"), "sha256:", h)
