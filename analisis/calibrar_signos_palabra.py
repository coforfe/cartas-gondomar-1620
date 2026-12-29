"""Calibración del alineador v3 con los pares ya gastados (vistas de las pruebas 1 y 2 y carta del 5 de agosto). No es prueba.

Uso:  python3 -I analisis/calibrar_signos_palabra.py . [salida]
Cada archivo de pares se lee con una tabla que no lo ha visto (como contar_palabras.py); la carta del 5 de agosto, con la de los
cuatro archivos sin la vista 171. Tres claves:
  sola       nuestra tabla con el alineador de siempre (alinear_pares.py), sin nulos
  combinada  la de clave_combinada.py: artículo donde da valor, nuestra tabla donde no
  v3         alinear_pares_v3.py
Medidas: letras recuperadas (ap.comparar, ponderadas por letras) y palabras enteras (contar_palabras_lib).
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap
import alinear_pares_v3 as v3
import alinear_rapido
import contar_palabras_lib as cp

ARCH = ("pares_v1.txt", "apartadas_v1.txt", "pares_v2_nuevos.txt", "apartadas_v2.txt")


def pares(raiz):
    return {a: ap.cargar(Path(raiz) / "resultados" / a) for a in ARCH}


def agosto(raiz):
    R = Path(raiz) / "resultados"
    G = [ap.grupo(x) for ln in (R / "sin_glosa_v2.txt").read_text(encoding="utf-8").splitlines()
         if ln.startswith(("C 177a ", "C 178a ")) for x in ln.split()[2:]]
    P = ap.norm(" ".join(ln.split(" ", 2)[2] for ln in (R / "traduccion_177_178.txt").read_text(encoding="utf-8").splitlines()
                         if ln.startswith("G ")))
    return G, P


def combinada(tab, art):
    k = {}
    for g in sorted(set(tab) | set(art)):
        t = None
        if g in tab:
            nn = [s for s, _ in tab[g].most_common() if s]
            t = nn[0].lstrip("#").replace(" ", "") if nn else ""
        if g in art:
            k[g] = next((v for v in art[g] if t is not None and v == t), art[g][0])
        else:
            k[g] = t
    return k


def claves(d, art):
    """Las tres claves de un conjunto de pares, como funciones grupos -> texto."""
    t1, _ = alinear_rapido.entrenar(ap, d, sorted(d))
    t3, _ = v3.entrenar(d, sorted(d))
    kc = combinada(t1, art)
    k3 = v3.valores(t3)
    return {"sola": lambda G: ap.descifrar_sin_nulos(G, t1),
            "combinada": lambda G: "".join(kc.get(g, "·") for g in G),
            "v3": lambda G: v3.leer(G, k3)}, t3, k3


def medir(lee, items):
    """items: [(grupos, palabras)] -> letras recuperadas (0-1), palabras enteras, palabras."""
    rec = tot = e = m = 0
    for G, P in items:
        P = v3.glosa(P)
        L = sum(map(len, P))
        tx = lee(G)
        rec += ap.comparar(tx, P) * L
        tot += L
        a, b = cp.enteras(tx, P)
        e, m = e + a, m + b
    return rec / tot, e, m


def caso(arg):
    raiz, a, quita = arg
    art = v3.guia(raiz)
    datos = pares(raiz)
    d = {}
    for b in ARCH:
        if b == a:
            continue
        for t, x in datos[b].items():
            if not (quita and t.startswith(quita)):
                d[b + ":" + t] = x
    ks, _, _ = claves(d, art)
    items = [agosto(raiz)] if a == "agosto" else [datos[a][t] for t in sorted(datos[a])]
    return a, {nom: medir(lee, items) for nom, lee in ks.items()}, sum(len(w) for _, P in items for w in P)


if __name__ == "__main__":
    ROOT = sys.argv[1]
    casos = [(ROOT, a, None) for a in ARCH] + [(ROOT, "agosto", "171")]
    with ProcessPoolExecutor(5) as ex:
        res = list(ex.map(caso, casos))
    lin = ["calibración del alineador v3 con pares ya gastados · cada documento, con una tabla que no lo ha visto",
           "archivo\tclave\tletras\tenteras\tpalabras\tporcentaje"]
    suma = {}
    for a, r, L in res:
        for nom, (x, e, m) in r.items():
            lin.append(f"{a.replace('.txt', '')}\t{nom}\t{x:.3f}\t{e}\t{m}\t{100 * e / m:.0f}")
            if a != "agosto":
                s = suma.setdefault(nom, [0, 0, 0, 0])
                s[0] += x * L
                s[1] += L
                s[2] += e
                s[3] += m
    for nom, (x, L, e, m) in suma.items():
        lin.append(f"las 20 vistas con glosa\t{nom}\t{x / L:.3f}\t{e}\t{m}\t{100 * e / m:.0f}")
    print("\n".join(lin))
    if len(sys.argv) > 2:
        (Path(ROOT) / "resultados" / sys.argv[2]).write_text("\n".join(lin) + "\n", encoding="utf-8")
