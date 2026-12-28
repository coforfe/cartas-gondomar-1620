"""Tabla v2: la T4 (tabla_gondomar_v1.tsv) más la carta de Bedmar del 5 de agosto de 1620 (cifra de las vistas 177-178 y su
traducción de la época, vistas 178-179), como un par más. Petición de Cyphersolver (issue 4580, 2026-12-28). Es edición, no prueba:
la vista 152 se deja fuera y no tiene descifrado con que cotejarla.

Uso:  python3 -I analisis/tabla_gondomar_v2.py .
Escribe resultados/tabla_gondomar_v2.tsv (mismo formato que la v1), resultados/tabla_v1_v2_cambios.tsv (grupos cuyo valor o
respaldo cambia) y resultados/lectura_152_v2.txt (salida literal de la vista 152 con la tabla v2, grupo a grupo).
La v1 no se toca.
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
G = []
sg = (RES / "sin_glosa_v1.txt").read_text(encoding="utf-8").splitlines()
for ln in sg:
    if ln.startswith("C 177a ") or ln.startswith("C 178a "):
        G += [ap.grupo(x) for x in ln.split()[2:]]
P = ap.norm(" ".join(ln.split(" ", 2)[2] for ln in (RES / "traduccion_177_178.txt").read_text(encoding="utf-8").splitlines()
                     if ln.startswith("G ")))
d["agosto:177"] = (G, P)
tabla, _ = ap.entrenar(d, sorted(d), decir=lambda *a: None)


def fila(c):
    n = sum(c.values())
    nn = [(s, k) for s, k in c.most_common() if s]
    nulo = c.get("", 0) / n
    if not nn:
        return "(nulo)", n, 0.0, nulo, ""
    s, k = nn[0]
    otros = ", ".join(f"{x.lstrip('#').replace(' ', '')}:{y:g}" for x, y in nn[1:4])
    return s.lstrip("#").replace(" ", ""), n, k / n, nulo, otros


with (RES / "tabla_gondomar_v2.tsv").open("w", encoding="utf-8") as f:
    f.write("grupo\tvalor\tusos\trespaldo\tnulo\totros\n")
    for g in sorted(tabla, key=lambda g: (-sum(tabla[g].values()), g)):
        s, n, r, z, o = fila(tabla[g])
        f.write(f"{g}\t{s}\t{n:g}\t{r:.2f}\t{z:.2f}\t{o}\n")

v1 = {}
for ln in (RES / "tabla_gondomar_v1.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    g, s, n, r, *_ = ln.split("\t")
    v1[g] = (s, int(float(n)), float(r))
cambios = ["grupo\tvalor_v1\tusos_v1\trespaldo_v1\tvalor_v2\tusos_v2\trespaldo_v2"]
for g in sorted(tabla, key=lambda g: (-sum(tabla[g].values()), g)):
    s, n, r, _, _ = fila(tabla[g])
    a = v1.get(g, ("(nuevo)", 0, 0.0))
    if a[0] != s or abs(a[2] - r) >= 0.10:
        cambios.append(f"{g}\t{a[0]}\t{a[1]}\t{a[2]:.2f}\t{s}\t{n:g}\t{r:.2f}")
(RES / "tabla_v1_v2_cambios.tsv").write_text("\n".join(cambios) + "\n", encoding="utf-8")

firmes1 = sum(1 for s, n, r in v1.values() if n >= 3 and r >= 0.5)
firmes2 = sum(1 for g in tabla if fila(tabla[g])[1] >= 3 and fila(tabla[g])[2] >= 0.5)
lin = [f"lectura de la vista 152 con la tabla v2 ({sum(len(v[0]) for v in d.values())} grupos de entrenamiento) · edición",
       "Clave: [x?] = grupo visto menos de 3 veces o con respaldo < 0,5; · = grupo nunca visto en los pares.",
       f"grupos firmes (3 usos o más, respaldo 0,5 o más): v1 {firmes1}, v2 {firmes2}"]
corr, marc = [], []
for ln in sg:
    if ln.startswith("C 152a "):
        fm = []
        for g in map(ap.grupo, ln.split()[2:]):
            if g not in tabla:
                fm.append(f"{g}=·")
                corr.append("·")
                continue
            s, n, r, _, _ = fila(tabla[g])
            s = "" if s == "(nulo)" else s
            corr.append(s)
            fm.append(f"{g}={s}" if n >= 3 and r >= 0.5 else f"{g}=[{s}?]")
        marc.append("  ".join(fm))
lin += ["", "grupo a grupo:"] + marc + ["", "corrida:", "".join(corr)]
(RES / "lectura_152_v2.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
print("\ncambios:", len(cambios) - 1)
print("\n".join(cambios[:60]))
