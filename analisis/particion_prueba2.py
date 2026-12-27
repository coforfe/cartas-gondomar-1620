"""Prueba 2, paso 0: ¿una tabla con más pares lee mejor? Qué vistas se apartan esta vez.

Candidatas: las vistas de reserva de la prueba 1 (resultados/particion_prueba1.tsv, «tabla_si_hace_falta») que no se han usado
(se quitan 231, 234, 168 y 219). Se sortean con semilla fija y se guarda en git ANTES de mirar ninguna a tamaño completo.
- Apartadas: las 5 primeras del sorteo.
- Tabla: todos los pares de la prueba 1 (entrenamiento y apartadas, ya gastadas) y después las del sorteo en su orden.
Uso: python3 -I analisis/particion_prueba2.py .
"""
import csv
import random
import sys
from pathlib import Path

SEED = 20310002
R = Path(sys.argv[1])
filas = [l for l in open(R / "resultados/particion_prueba1.tsv", encoding="utf-8") if not l.startswith("#")]
filas = list(csv.DictReader(filas, delimiter="\t"))
cand = sorted(int(f["vista"]) for f in filas if f["papel"] == "tabla_si_hace_falta")
cand = [v for v in cand if v not in (231, 234, 168, 219)]
orden = cand[:]
random.Random(SEED).shuffle(orden)
apartadas, reserva = sorted(orden[:5]), orden[5:]
with open(R / "resultados/particion_prueba2.tsv", "w", encoding="utf-8") as f:
    f.write(f"# semilla {SEED}; {len(cand)} candidatas\nvista\tpapel\torden\n")
    for i, v in enumerate(reserva, 1):
        f.write(f"{v}\ttabla_nueva\t{i}\n")
    for v in apartadas:
        f.write(f"{v}\tapartada\t-\n")
print("apartadas:", apartadas)
print("tabla nueva, en orden:", reserva)
