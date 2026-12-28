"""Escribe la tabla de equivalencias (T4: todos los pares de cifra y glosa) en resultados/tabla_gondomar_v1.tsv.

Uso:  python3 -I analisis/tabla_gondomar.py .
Una fila por grupo: valor que se usa al leer (el no nulo más frecuente), veces que sale en los pares, parte de sus usos que respaldan
ese valor, parte de usos como nulo, y los otros valores vistos. Es la tabla con que se leyeron los bloques sin glosa.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap

ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
d = {}
for a in ("pares_v1.txt", "apartadas_v1.txt", "pares_v2_nuevos.txt", "apartadas_v2.txt"):
    for t, v in ap.cargar(RES / a).items():
        d[a.split("_")[0] + ":" + t] = v
tabla, _ = ap.entrenar(d, sorted(d), decir=lambda *a: None)

filas = []
for g in sorted(tabla, key=lambda g: (-sum(tabla[g].values()), g)):
    c = tabla[g]
    n = sum(c.values())
    nn = [(s, k) for s, k in c.most_common() if s]
    nulo = c.get("", 0) / n
    if not nn:
        filas.append((g, "(nulo)", n, 0.0, nulo, ""))
        continue
    s, k = nn[0]
    otros = ", ".join(f"{x.lstrip('#').replace(' ', '')}:{y:g}" for x, y in nn[1:4])
    filas.append((g, s.lstrip("#").replace(" ", ""), n, k / n, nulo, otros))
out = RES / "tabla_gondomar_v1.tsv"
with out.open("w", encoding="utf-8") as f:
    f.write("grupo\tvalor\tusos\trespaldo\tnulo\totros\n")
    for g, s, n, r, z, o in filas:
        f.write(f"{g}\t{s}\t{n:g}\t{r:.2f}\t{z:.2f}\t{o}\n")
print(len(filas), "grupos;", sum(1 for f in filas if f[2] >= 3 and f[3] >= 0.5), "firmes")
for f in filas[:40]:
    print(*f[:4], sep="\t")
