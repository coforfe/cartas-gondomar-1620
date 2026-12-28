"""Lee con la tabla de todos los pares (T4) los bloques cifrados sin glosa de la época. Es edición, no prueba: no hay con qué cotejar.

Uso:  python3 -I analisis/leer_sin_glosa.py . resultados/sin_glosa_v1.txt
T4 = pares_v1 + apartadas_v1 + pares_v2_nuevos + apartadas_v2 (todo ya gastado en las pruebas 1 y 2), con alinear_pares.py tal cual,
leída sin nulos (descifrar_sin_nulos), que es como pasó la prueba 2. Para cada grupo se da su valor y qué parte de sus usos en los
pares lo respalda; los grupos vistos menos de 3 veces o con respaldo bajo se marcan como dudosos.
"""
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap

ROOT, ENTRADA = Path(sys.argv[1]), Path(sys.argv[2])
RES = ROOT / "resultados"
d = {}
for a in ("pares_v1.txt", "apartadas_v1.txt", "pares_v2_nuevos.txt", "apartadas_v2.txt"):
    for t, v in ap.cargar(RES / a).items():
        d[a.split("_")[0] + ":" + t] = v
tabla, _ = ap.entrenar(d, sorted(d), decir=lambda *a: None)

C = defaultdict(list)
for ln in (ROOT / ENTRADA).read_text(encoding="utf-8").splitlines():
    if ln.startswith("C "):
        _, t, *g = ln.split()
        C[t].append([ap.grupo(x) for x in g])


def valor(g):
    if g not in tabla:
        return "·", 0, 0.0
    c = tabla[g]
    n = sum(c.values())
    nn = [(s, k) for s, k in c.most_common() if s]
    if not nn:
        return "", n, 1.0
    s, k = nn[0]
    return s.lstrip("#").replace(" ", ""), n, k / n


lin = [f"lectura sin glosa · tabla T4 ({sum(len(v[0]) for v in d.values())} grupos de entrenamiento) · {ENTRADA.name}",
       "Clave: [x?] = grupo visto menos de 3 veces o con respaldo < 0,5; · = grupo nunca visto en los pares."]
for t in sorted(C):
    tot = dud = nov = 0
    lin.append(f"\n{t}")
    for fila in C[t]:
        corrida, marcada = [], []
        for g in fila:
            s, n, r = valor(g)
            tot += 1
            if s == "·":
                nov += 1
                marcada.append("·")
            elif n < 3 or r < 0.5:
                dud += 1
                marcada.append(f"[{s}?]")
            else:
                marcada.append(s)
            corrida.append(s)
        lin.append("  " + " ".join(fila))
        lin.append("  → " + "".join(corrida))
        lin.append("  → " + " ".join(marcada))
    lin.append(f"  grupos {tot}; nunca vistos {nov}; dudosos {dud}; firmes {tot - nov - dud} ({(tot - nov - dud) / tot:.0%})")
out = RES / ("lectura_" + ENTRADA.stem + ".txt")
out.write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
