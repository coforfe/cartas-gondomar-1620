"""Cotejo v2, SIN la vista 171: la lectura de la cifra de 177-178 con la tabla T4 frente a la «traducción» de la época (vistas 178-179).

Uso:  python3 -I analisis/cotejar_traduccion_sin171.py .
Motivo (2026-12-28): la vista 171, usada para entrenar T4, es otra copia del mismo pasaje con la misma cifra (418 grupos en tramos
iguales de 4 o más). El cotejo v1 estaba inflado; aquí la tabla se entrena sin los tramos 171a y 171b.
No es una prueba sellada: la lectura ya se había visto (resultados/lectura_sin_glosa_v1.txt) antes de copiar la traducción, pero
la tabla T4 no se toca (mismos archivos y mismo programa que leer_sin_glosa.py) y la medida es la de las pruebas 1 y 2.
Control negativo: 200 tablas T4 barajadas, leídas igual. Semilla fija.
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap

SEED = 20319002
ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
d = {}
for a in ("pares_v1.txt", "apartadas_v1.txt", "pares_v2_nuevos.txt", "apartadas_v2.txt"):
    for t, v in ap.cargar(RES / a).items():
        if not (a == "apartadas_v1.txt" and t.startswith("171")):
            d[a.split("_")[0] + ":" + t] = v
tabla, _ = ap.entrenar(d, sorted(d), decir=lambda *a: None)

G = []
for ln in (RES / "sin_glosa_v1.txt").read_text(encoding="utf-8").splitlines():
    if ln.startswith("C 177a ") or ln.startswith("C 178a "):
        G += [ap.grupo(x) for x in ln.split()[2:]]
P = ap.norm(" ".join(ln.split(" ", 2)[2] for ln in (RES / "traduccion_177_178.txt").read_text(encoding="utf-8").splitlines()
                     if ln.startswith("G ")))

r_sn = ap.comparar(ap.descifrar_sin_nulos(G, tabla), P)
r_n = ap.comparar(ap.descifrar(G, tabla), P)
rnd = random.Random(SEED)
claves, vals = list(tabla), [tabla[g] for g in tabla]
bar = []
for _ in range(200):
    v = vals[:]
    rnd.shuffle(v)
    bar.append(ap.comparar(ap.descifrar_sin_nulos(G, dict(zip(claves, v))), P))
bar.sort()
p = (1 + sum(b >= r_sn for b in bar)) / (1 + len(bar))
lin = [f"cotejo 177-178 con la traducción, tabla sin la vista 171 · semilla {SEED}",
       f"grupos {len(G)}; letras de la traducción {len(''.join(P))}",
       f"recuperado, T4 sin nulos: {r_sn:.3f}",
       f"recuperado, T4 con nulos (como en la prueba 1): {r_n:.3f}",
       f"barajadas (sin nulos): mediana {bar[100]:.3f}, p95 {bar[190]:.3f}, p99 {bar[198]:.3f}, máx {bar[-1]:.3f}; p = {p:.4f}"]
(RES / "cotejo_traduccion_177_178_sin171.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
