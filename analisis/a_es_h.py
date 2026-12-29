"""¿Cae la «A» donde la glosa de la época tiene una «h»? Comprobación después de la prueba 4; no es una prueba sellada.

Uso:  python3 -I analisis/a_es_h.py .
Las glosas se comparan siempre sin la h inicial muda, y por eso la tabla v3 da «A» como nulo. Aquí se conserva la h. Cada vista se lee con una tabla v3
que no la ha visto; en el sitio de la «A» se pone nada o «h», y se compara con la glosa. Diferencia = coste con nada menos coste con «h»: positiva, la
glosa tiene ahí una «h». Control: una «h» puesta entre dos signos al azar. Escribe resultados/a_es_h_v1.txt.
"""
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares_v3 as v3
import calibrar_signos_palabra as cal
import prueba_dos_a as p4

ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
SEED = 20319004


def norm_h(s):
    """Como alinear_pares.norm, pero conserva la h inicial."""
    s = unicodedata.normalize("NFD", s.replace("ñ", "n~").replace("ç", "z"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").replace("n~", "ñ").lower()
    s = s.replace("v", "u").replace("y", "i").replace("j", "i").replace("ss", "s").replace("ph", "f")
    return re.sub(r"[^a-zñ ]", " ", s).split()


def glosas():
    G = defaultdict(list)
    for a in list(cal.ARCH) + ["pares_v3_nuevos.txt", "traduccion_177_178.txt"]:
        for ln in (RES / a).read_text(encoding="utf-8").splitlines():
            if ln.startswith("G "):
                _, t, x = ln.split(" ", 2)
                G["agosto:177" if a.startswith("trad") else a + ":" + t].append(x)
    return {t: "".join(v3.glosa(norm_h(" ".join(x)))) for t, x in G.items()}


def dif(G, i, gl, k, v=14):
    a, b = max(0, i - v), i + v + 1
    iz, de = v3.leer(G[a:i], k).replace("·", ""), v3.leer(G[i + 1:b], k).replace("·", "")
    return p4.coste(iz + de, gl) - p4.coste(iz + "h" + de, gl)


def pliegue(arg):
    n, dentro = arg
    d, gl = p4.datos(), glosas()
    v3.guia(ROOT)
    t, _ = v3.entrenar(d, sorted(x for x in d if x not in dentro))
    k = {g: v for g, v in v3.valores(t).items() if not p4.es_a(g)}
    rng, out = random.Random(SEED + n), []
    for tr in dentro:
        G = ["·A" if p4.es_a(g) else g for g in d[tr][0]]
        na = 0
        for i, g in enumerate(G):
            if g == "·A":
                na += 1
                out.append(("A", tr, na, dif(G, i, gl[tr], k)))
        for _ in range(12):
            i = rng.randrange(1, len(G))
            out.append(("azar", tr, i, dif(G[:i] + ["·A"] + G[i:], i, gl[tr], k)))
    return out


if __name__ == "__main__":
    p4.ROOT, p4.RES = ROOT, RES
    d = p4.datos()
    base = lambda x: "177" if x.startswith("agosto") else x.split(":")[1].rstrip("abc")
    vistas = sorted({base(x) for x in d})
    gr = {v: i % 5 for i, v in enumerate(vistas)}
    gr["171"] = gr["177"]
    pl = [[] for _ in range(5)]
    for x in sorted(d):
        pl[gr[base(x)]].append(x)
    with ProcessPoolExecutor(5) as ex:
        filas = [f for r in ex.map(pliegue, enumerate(pl)) for f in r]
    f1, f2 = (dict(p4.tsv(p4.FORMAS.format(n))) for n in (1, 2))
    forma = {(t, int(o)): f1[i] if f1[i] == f2[i] else "?" for i, t, o, c in p4.tsv("prueba4_dos_a_recortes.tsv") if c == "A"}
    lin = ["¿Tiene la glosa una «h» donde la cifra tiene una «A»? Diferencia > 0: sí. Vistas leídas con una tabla que no las ha visto.", ""]
    for nom, v in [(f"A, forma {f}", [x[3] for x in filas if x[0] == "A" and forma[x[1], x[2]] == f]) for f in "12?"] + [
            ("«h» puesta al azar", [x[3] for x in filas if x[0] == "azar"])]:
        if v:
            lin.append(f"{nom}: {len(v)} sitios; > 0: {sum(x > 0 for x in v)} ({100 * sum(x > 0 for x in v) / len(v):.1f} %); reparto {dict(sorted(Counter(v).items()))}")
    lin += ["", "tramo\torden\tforma\tdiferencia"] + [f"{t}\t{o}\t{forma[t, o]}\t{x}" for c, t, o, x in filas if c == "A"]
    (RES / "a_es_h_v1.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    print("\n".join(lin))
