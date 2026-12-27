"""Prueba 1, paso 0: qué vistas se usan para sacar la tabla y cuáles se apartan para comprobarla.

Se decide por sorteo con semilla fija y se guarda en git ANTES de transcribir ninguna glosa.
Candidatas: vistas con cifra «con puntos» y glosa al margen (inventario v1), sin las ya vistas a tamaño completo (73, 220).
- Apartadas: las 5 primeras del sorteo. Su glosa no se mira hasta tener la tabla cerrada y la predicción sellada.
- Tabla: 73 y 220-221 (con su copia en claro, 222), y después las del sorteo en su orden, las que hagan falta.
Uso: python3 -I analisis/particion_prueba1.py .
"""
import csv
import random
import sys
from pathlib import Path

SEED = 20310001
R = Path(sys.argv[1])
filas = list(csv.DictReader(open(R / "resultados/inventario_cifra_v1.tsv", encoding="utf-8"), delimiter="\t"))
cand = sorted(int(f["vista"]) for f in filas if f["que_se_ve"] == "numeros con puntos" and "con glosa" in (f["nota"] or ""))
cand = [v for v in cand if v not in (73, 220)]
orden = cand[:]
random.Random(SEED).shuffle(orden)
apartadas, reserva = sorted(orden[:5]), orden[5:]
with open(R / "resultados/particion_prueba1.tsv", "w", encoding="utf-8") as f:
    f.write(f"# semilla {SEED}; {len(cand)} candidatas\nvista\tpapel\torden\n")
    for v in (73, 220, 221):
        f.write(f"{v}\ttabla\t0\n")
    for i, v in enumerate(reserva, 1):
        f.write(f"{v}\ttabla_si_hace_falta\t{i}\n")
    for v in apartadas:
        f.write(f"{v}\tapartada\t-\n")
print("apartadas:", apartadas)
print("tabla, en orden:", [73, 220, 221] + reserva)
