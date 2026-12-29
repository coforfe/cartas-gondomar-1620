"""¿Lee mejor la tabla v4 que la v3? Cada vista con glosa se lee con tablas que no la han visto (cinco repartos). No es una prueba sellada: las
reglas de la v4 se vieron en estos mismos pares, así que la medida solo dice que no estropean nada y cuánto añaden.

Uso:  python3 -I analisis/medir_v3_v4.py .        → resultados/medida_v3_v4.txt
"""
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares_v3 as v3
import alinear_pares_v4 as v4
import calibrar_signos_palabra as cal
import prueba_dos_a as p4

ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
NOM = ["v3", "v4, solo pares corregidos y A= aparte", "v4, más la regla de la cruz", "v4, más el plural", "v4 completa (más el desempate)"]


def pliegue(arg):
    quien, dentro = arg
    p4.ROOT, p4.RES = ROOT, RES
    v3.guia(ROOT)
    d4 = v4.datos(ROOT)
    fuera = sorted(x for x in d4 if x not in dentro)
    if quien == "v3":
        k = v3.valores(v3.entrenar(p4.datos(), fuera)[0])
        ks = {NOM[0]: lambda g: k["A" if g == "A=" else g][0] if ("A" if g == "A=" else g) in k else "·"}
    else:
        t = v4.entrenar(d4, fuera)
        kk = [v4.valores(t, d4, fuera, cruz=c, plural=p, empate=e) for c, p, e in ((0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1))]
        ks = {NOM[1]: lambda g: kk[0][g][0] if g in kk[0] else "·", NOM[2]: lambda g: v4.valor(g, kk[1]), NOM[3]: lambda g: v4.valor(g, kk[2]),
              NOM[4]: lambda g: v4.valor(g, kk[3])}
    out = []
    for nom, f in ks.items():
        for t in dentro:
            rec, e, m = cal.medir(lambda G: "".join(f(g) for g in G), [d4[t]])
            out.append((nom, t, rec * sum(map(len, v3.glosa(d4[t][1]))), sum(map(len, v3.glosa(d4[t][1]))), e, m))
    return out


if __name__ == "__main__":
    d = v4.datos(ROOT)
    base = lambda x: "177" if x.startswith("agosto") else x.split(":")[1].rstrip("abc")
    gr = {v: i % 5 for i, v in enumerate(sorted({base(x) for x in d}))}
    gr["171"] = gr["177"]
    pl = [[] for _ in range(5)]
    for x in sorted(d):
        pl[gr[base(x)]].append(x)
    with ProcessPoolExecutor(10) as ex:
        filas = [f for r in ex.map(pliegue, [(q, p) for q in ("v3", "v4") for p in pl]) for f in r]
    lin = ["Lectura de cada vista con glosa con tablas que no la han visto. Letras recuperadas y palabras enteras (mismas cuentas que en la prueba 3).", ""]
    T = {}
    for nom in NOM:
        L, l, e, m = (sum(f[i] for f in filas if f[0] == nom) for i in (2, 3, 4, 5))
        T[nom] = {f[1]: f[4] for f in filas if f[0] == nom}
        lin.append(f"{nom}: letras {100 * L / l:.1f} %; palabras enteras {e} de {m} ({100 * e / m:.1f} %)")
    a, b = T[NOM[0]], T[NOM[4]]
    c = Counter((b[t] > a[t]) - (b[t] < a[t]) for t in a)
    lin += ["", f"tramos en que la v4 saca más palabras que la v3: {c[1]}; menos: {c[-1]}; igual: {c[0]}", "", "tramo\tv3\tv4\tpalabras"]
    lin += [f"{t}\t{a[t]}\t{b[t]}\t{next(f[5] for f in filas if f[1] == t)}" for t in sorted(a)]
    (RES / "medida_v3_v4.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    print("\n".join(lin))
