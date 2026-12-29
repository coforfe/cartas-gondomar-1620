"""Prueba 4 · ¿Son dos los signos «A» en todo el tomo? Un travesaño = h; dos travesaños = de (visto en las cartas de Spínola y de Bucquoy).

Uso:  python3 -I analisis/prueba_dos_a.py . calibrar     veredicto de la glosa para cada «A», sin mirar la forma, y controles
      python3 -I analisis/prueba_dos_a.py . comprobar    cruza el veredicto sellado con la forma leída a ciegas por dos lectores

Veredicto de la glosa: se lee el trozo con una tabla v3 que no ha visto esa vista, poniendo en ese sitio nada (la h no se escribe en las glosas
normalizadas) o «de», y se compara cada lectura con la glosa (distancia de edición, con los extremos libres). Diferencia = coste con nada menos coste
con «de»: positiva, la glosa pide «de»; negativa o cero, no lo pide.
Controles: positivo, los 83 (= de) del mismo tomo, tratados como si no se conocieran; negativo, un signo inventado puesto entre dos signos al azar.
"""
import json
import random
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap
import alinear_pares_v3 as v3
import calibrar_signos_palabra as cal

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
RES = ROOT / "resultados"
SEED = 20280004
PLIEGUES = 5
FORMAS = "prueba4_dos_a_formas_lector{}.tsv"


def datos():
    """{archivo:tramo: (grupos, palabras de la glosa)}"""
    d = {a + ":" + t: x for a, tt in cal.pares(ROOT).items() for t, x in tt.items()}
    d.update({"pares_v3_nuevos.txt:" + t: x for t, x in ap.cargar(RES / "pares_v3_nuevos.txt").items()})
    d["agosto:177"] = cal.agosto(ROOT)
    return d


def coste(tx, gl):
    """Letras de tx que no casan con la glosa; la glosa puede sobrar por los dos extremos."""
    prev = [0] * (len(gl) + 1)
    for i, a in enumerate(tx, 1):
        act = [i]
        for j, b in enumerate(gl, 1):
            act.append(min(prev[j - 1] + (a != b), prev[j] + 1, act[j - 1] + 1))
        prev = act
    return min(prev)


def dif(G, i, P, k, ventana=14):
    """Coste con nada menos coste con «de» en el sitio i, con unos cuantos signos a cada lado."""
    a, b = max(0, i - ventana), i + ventana + 1
    iz, de = v3.leer(G[a:i], k).replace("·", ""), v3.leer(G[i + 1:b], k).replace("·", "")
    gl = "".join(v3.glosa(P))
    return coste(iz + de, gl) - coste(iz + "de" + de, gl)


def es_a(g):
    return g.replace("+", "").replace("^", "") == "A"


def pliegue(arg):
    n, dentro = arg
    d = datos()
    v3.guia(ROOT)
    t, _ = v3.entrenar(d, sorted(x for x in d if x not in dentro))
    k = v3.valores(t)
    k = {g: v for g, v in k.items() if not es_a(g)}
    rng = random.Random(SEED + n)
    out = []
    for tr in dentro:
        G, P = d[tr]
        G = ["·A" if es_a(g) else g for g in G]
        na = 0
        for i, g in enumerate(G):
            if g == "·A":
                na += 1
                out.append(("A", tr, na, dif(G, i, P, k), " ".join(G[max(0, i - 4):i]), " ".join(G[i + 1:i + 6])))
            elif g == "83":
                out.append(("83", tr, i, dif(G, i, P, k), "", ""))
        for _ in range(12):
            i = rng.randrange(1, len(G))
            H = G[:i] + ["·A"] + G[i:]
            out.append(("azar", tr, i, dif(H, i, P, k), "", ""))
    return out


def calibrar():
    d = datos()
    vistas = sorted({x.split(":")[1].rstrip("abc") if not x.startswith("agosto") else "177" for x in d})
    grupo = {v: i % PLIEGUES for i, v in enumerate(vistas)}
    grupo["171"] = grupo["177"]                             # la vista 171 es otra copia de la carta de 177-178
    pl = [[] for _ in range(PLIEGUES)]
    for x in sorted(d):
        pl[grupo["177" if x.startswith("agosto") else x.split(":")[1].rstrip("abc")]].append(x)
    with ProcessPoolExecutor(PLIEGUES) as ex:
        filas = [f for r in ex.map(pliegue, enumerate(pl)) for f in r]
    lin = ["Prueba 4, calibración: qué pide la glosa en el sitio de cada «A» (diferencia > 0: pide «de»), sin mirar la forma del signo", ""]
    for c in ("83", "azar", "A"):
        v = [f[3] for f in filas if f[0] == c]
        lin.append(f"{c}: {len(v)} sitios; > 0: {sum(x > 0 for x in v)} ({100 * sum(x > 0 for x in v) / len(v):.1f} %); reparto {dict(sorted(Counter(v).items()))}")
    lin += ["", "tramo\torden\tdiferencia\tantes\tdespués"]
    lin += [f"{f[1]}\t{f[2]}\t{f[3]}\t{f[4]}\t{f[5]}" for f in filas if f[0] == "A"]
    (RES / "prueba4_dos_a_calibracion.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    print("\n".join(lin))


def tsv(f):
    return [ln.split("\t") for ln in (RES / f).read_text(encoding="utf-8").splitlines() if ln and not ln.startswith("#")]


def comprobar():
    """Recortes: resultados/prueba4_dos_a_recortes.tsv (id, tramo, orden, clase): clase A (con glosa), C1 y C2 (controles: forma ya conocida), S (sin glosa).
    Formas: un archivo por lector (id, forma), con forma 1, 2 o ?. Vale la forma en que coinciden los dos; si no, «?»."""
    pre = json.loads((RES / "prueba4_dos_a_prediccion.json").read_text(encoding="utf-8"))
    de = {tuple(x) for x in pre["sitios_de"]}
    dif_ = {(f[0], int(f[1])): int(f[2]) for f in tsv("prueba4_dos_a_calibracion.txt") if len(f) == 5 and f[1].isdigit()}
    l1, l2 = (dict(tsv(FORMAS.format(n))) for n in (1, 2))
    rec = [(i, t, int(o), c) for i, t, o, c in tsv("prueba4_dos_a_recortes.tsv")]
    forma = {i: l1.get(i, "?") if l1.get(i) == l2.get(i) else "?" for i, *_ in rec}
    lin = ["Prueba 4, resultado: la forma de cada «A» (dos lectores a ciegas) frente a lo que pide la glosa", ""]
    ctl = [(forma[i], c[1]) for i, _, _, c in rec if c in ("C1", "C2")]
    ok_ctl = sum(a == b for a, b in ctl)
    A = [(i, t, o) for i, t, o, c in rec if c == "A"]
    assert {(t, o) for _, t, o in A} == set(dif_), "faltan o sobran recortes"
    du = [x for x in A if forma[x[0]] == "?"]
    dos = [x for x in A if forma[x[0]] == "2"]
    enp = [x for x in A if (x[1], x[2]) in de]
    a = sum(forma[x[0]] == "2" for x in enp)
    b = sum((x[1], x[2]) not in de for x in dos)
    rng = random.Random(SEED)
    f = [forma[x[0]] for x in A]
    real = sum(dif_[x[1], x[2]] for x in dos)
    az = sorted(sum(dif_[x[1], x[2]] for x, y in zip(A, rng.sample(f, len(f))) if y == "2") for _ in range(10000))
    p = sum(z >= real for z in az) / len(az)
    lin += [f"controles de forma conocida: {ok_ctl} de {len(ctl)} (hacen falta {pre['controles_minimo']})",
            f"acuerdo entre lectores en las «A» con glosa: {sum(l1.get(x[0]) == l2.get(x[0]) for x in A)} de {len(A)}; dudosas {len(du)} (máximo {pre['dudosas_maximo']})",
            f"sitios donde la glosa pide «de» con dos travesaños: {a} de {len(enp)} (hacen falta {len(de)})",
            f"dos travesaños donde la glosa no pide «de»: {b} (máximo {pre['dos_fuera_maximo']})",
            f"suma de diferencias en las de dos travesaños: {real}; formas barajadas 10000 veces: p = {p:.4f}", ""]
    ev = ok_ctl >= pre["controles_minimo"] and len(du) <= pre["dudosas_maximo"]
    lin += ["RESULTADO: " + ("no se puede evaluar" if not ev else "superada" if a == len(de) and b <= pre["dos_fuera_maximo"] else "no superada"), "",
            "id\ttramo\torden\tclase\tlector1\tlector2\tdiferencia"]
    lin += ["\t".join([i, t, str(o), c, l1.get(i, "-"), l2.get(i, "-"), str(dif_.get((t, o), ""))]) for i, t, o, c in rec]
    (RES / "prueba4_dos_a_resultado.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    print("\n".join(lin))


if __name__ == "__main__":
    {"calibrar": calibrar, "comprobar": comprobar}[sys.argv[2]]()
