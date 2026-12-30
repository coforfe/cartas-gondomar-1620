"""¿Lee la tabla v4 los trozos cuya traducción apareció después, en otra página del tomo? Vistas 46, 54, 70, 125, 126 (arriba) y 233 (arriba).

La v4 se publicó (commit 3fe902f) sin haber visto ni estos signos ni sus traducciones. No es una prueba sellada: no se escribió antes un umbral.

Uso:  python3 -I analisis/leer_sueltos_v5.py .        → resultados/lectura_sueltos_v5.txt   (semilla 20320125)
"""
import csv
import difflib
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap
import alinear_pares_v3 as v3
import alinear_pares_v4 as v4
import calibrar_signos_palabra as cal

ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
SEED = 20320125
FUERA = (",", "(", ")", "[tachado]")


def tabla_v4(articulo):
    """La tabla publicada; con articulo=True, también los valores que solo da el nomenclátor de Rodríguez Gómez (no se publican)."""
    k = {f["signo"]: f["valor"] for f in csv.DictReader((RES / "tabla_gondomar_v4.tsv").open(encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
    art = v3.guia(ROOT)
    out = {}
    for g, s in k.items():
        out[g] = (art[g][0] if articulo and g in art and art[g] else "·") if s == "(artículo)" else "" if s == "(nulo)" or g == "A" else ap.norm(s) and "".join(ap.norm(s))
    if articulo:
        for g, s in art.items():
            out.setdefault(g, s[0])
    return out


def copia(f):
    out = {}
    for ln in (RES / f).read_text(encoding="utf-8").splitlines():
        if ln.startswith("C "):
            _, t, *g = ln.split()
            out.setdefault(t, []).extend(x for x in g if x not in FUERA)
    return out


if __name__ == "__main__":
    d = {t: ([g for g in G if g not in FUERA], P) for t, (G, P) in ap.cargar(RES / "sueltos_v5_nuevos.txt").items()}
    lin = ["Trozos con traducción en otra página. Tabla v4, publicada antes de copiarlos. Letras recuperadas y palabras enteras (cuentas de la prueba 3).", "",
           "tramo\tsignos\tpalabras\tletras, v4 publicada\tenteras\tletras, con el artículo\tenteras"]
    K = [tabla_v4(False), tabla_v4(True)]
    lee = lambda k: lambda G: "".join(k.get(g, "·") or "" for g in G)
    tot = []
    for t in list(d) + ["todos"]:
        it = list(d.values()) if t == "todos" else [d[t]]
        a, b = (cal.medir(lee(k), it) for k in K)
        lin.append(f"{t}\t{sum(len(G) for G, _ in it)}\t{a[2]}\t{100 * a[0]:.1f} %\t{a[1]} ({100 * a[1] / a[2]:.1f} %)\t{100 * b[0]:.1f} %\t{b[1]} ({100 * b[1] / b[2]:.1f} %)")
    rnd = random.Random(SEED)
    ks = sorted(K[0])
    vs = [K[0][g] for g in ks]
    az = []
    for _ in range(200):
        rnd.shuffle(vs)
        r = cal.medir(lee(dict(zip(ks, vs))), list(d.values()))
        az.append((r[1], r[0]))
    e, l = sorted(x[0] for x in az), sorted(x[1] for x in az)
    lin += ["", f"200 tablas con los valores barajados: palabras enteras, mediana {e[100]}, máximo {e[-1]}; letras, mediana {100 * l[100]:.1f} %, máximo {100 * l[-1]:.1f} %"]
    lin += ["", "lectura corrida con la tabla publicada (· = signo sin valor nuestro):"] + [f"  {t}: " + "".join(lee(K[0])([g]) for g in G) for t, (G, _) in d.items()]
    lin += ["", "signos que la tabla publicada no tiene: " + ", ".join(sorted({g for G, _ in d.values() for g in G if K[0].get(g, "·") == "·"}))]
    IG = {"TRI+": "TRI'", "TRI++": "TRI=", "[Q]": "PHI", "va": "Va", "zin:": "zin=", "zen:": "zen=", "ge:": "ge="}
    c1, c2 = copia("sueltos_v5_lector1.txt"), copia("sueltos_v5_lector2.txt")
    c1["256a"] = c1["256a"][:-2]                 # el último renglón no estaba en el recorte del lector 2
    ig = n = 0
    dif = []
    for t in c1:
        x = [g.replace("?", "") for g in c1[t]]
        y = " ".join(IG.get(g.replace("?", ""), g.replace("?", "")) for g in c2[t]).replace("410 HH", "410=").split()
        sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
        ig += sum(b.size for b in sm.get_matching_blocks())
        n += max(len(x), len(y))
        dif += [f"{t}: {' '.join(x[a:b]) or '∅'} / {' '.join(y[c:e]) or '∅'}" for op, a, b, c, e in sm.get_opcodes() if op != "equal"]
    lin += ["", f"acuerdo entre las dos copias (con la 256): {ig} iguales de {n}; distintos (lector 1 / lector 2): " + "; ".join(dif)]
    (RES / "lectura_sueltos_v5.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    print("\n".join(lin))
