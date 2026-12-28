"""Clave combinada: el nomenclátor impreso de Rodríguez Gómez (Avisos 98, 2022) donde da valor, y nuestra tabla donde no.
Petición de Cyphersolver (issue 4580, 2026-12-28): «leer con la clave de fuentes externas».

Uso:  python3 -I analisis/clave_combinada.py . [v1|v2]   (versión de la transcripción sin glosa; por omisión v1)
      v1 lee sin_glosa_v1.txt y escribe clave_combinada_v1_ordenada.txt; v2, sin_glosa_v2.txt y clave_combinada_v2.txt (2026-12-28: tres
      signos «4» de la vista 152 son «4t», vistos de nuevo en la foto). Lo demás no cambia.
1. Cotejo con la traducción de la época de la carta del 5 de agosto (vistas 177-178): el artículo no ha visto esta carta y la
   tabla nuestra se entrena sin la vista 171 (otra copia de la carta), como en cotejar_traduccion_sin171.py. Se dan el recuperado
   y las palabras enteras con nuestra tabla sola y con la combinada, y 200 claves combinadas barajadas. No es prueba sellada.
2. Lectura de la vista 152 con la combinada y nuestra tabla v2 (todos los pares y la carta del 5 de agosto), grupo a grupo, con
   la procedencia de cada valor (A = artículo; T = nuestra tabla). Es edición: la 152 no tiene descifrado.
Reglas: se usan las entradas del artículo con notación clara (no las «dudosas»); h vale nada (la h se quita al normalizar); si el
artículo da dos valores a un signo, se toma el que coincide con nuestra tabla, o el primero; en el bloque 4 vale para N y N^;
los grupos con «+» (N+, N+^, zin+…) no se toman del artículo.
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap
import contar_palabras_lib as cp

ROOT = Path(sys.argv[1])
VER = sys.argv[2] if len(sys.argv) > 2 else "v1"
assert VER in ("v1", "v2")
# La v1 publicada (clave_combinada_v1.txt) se hizo recorriendo un set sin ordenar: su línea de las 200 claves barajadas no se puede
# repetir exactamente (el resto, sí). Desde el 2026-12-28 se recorre ordenado; la v1 repetida va a otro archivo para no pisarla.
SALIDA = "clave_combinada_v1_ordenada.txt" if VER == "v1" else f"clave_combinada_{VER}.txt"
RES = ROOT / "resultados"
SEED = 20319003


def n(s):
    return "".join(ap.norm(s.replace("ç", "c")))


art = {}
for ln in (ROOT / "datos/derivados/avisos98/nomenclator_rodriguez2022.tsv").read_text(encoding="utf-8").splitlines():
    if not ln or ln.startswith(("#", "bloque")):
        continue
    b, sa, sn, val, *nota = ln.split("\t")
    if nota and "dudosa" in nota[0]:
        continue
    v = "" if val == "h" else n(val)
    for g in ((sn, sn + "^") if b == "4" else (sn,)):
        art.setdefault(g, []).append(v)


def valor_t(tab, g):
    if g not in tab:
        return None
    nn = [s for s, _ in tab[g].most_common() if s]
    return nn[0].lstrip("#").replace(" ", "") if nn else ""


def clave(tab):
    k = {}
    for g in sorted(set(tab) | set(art)):
        t = valor_t(tab, g)
        if g in art:
            vs = art[g]
            k[g] = ("A", next((v for v in vs if t is not None and v == t), vs[0]))
        elif t is not None:
            k[g] = ("T", t)
    return k


def leer(G, k):
    return "".join(k[g][1] if g in k else "·" for g in G)


def entrenar(excluir171, con_agosto, G=None, P=None):
    d = {}
    for a in ("pares_v1.txt", "apartadas_v1.txt", "pares_v2_nuevos.txt", "apartadas_v2.txt"):
        for t, v in ap.cargar(RES / a).items():
            if not (excluir171 and a == "apartadas_v1.txt" and t.startswith("171")):
                d[a.split("_")[0] + ":" + t] = v
    if con_agosto:
        d["agosto:177"] = (G, P)
    tab, _ = ap.entrenar(d, sorted(d), decir=lambda *x: None)
    return tab


sg = (RES / f"sin_glosa_{VER}.txt").read_text(encoding="utf-8").splitlines()
G = [ap.grupo(x) for ln in sg if ln.startswith(("C 177a ", "C 178a ")) for x in ln.split()[2:]]
P = ap.norm(" ".join(ln.split(" ", 2)[2] for ln in (RES / "traduccion_177_178.txt").read_text(encoding="utf-8").splitlines()
                     if ln.startswith("G ")))

t4 = entrenar(True, False)
k4 = clave(t4)
sola = ap.descifrar_sin_nulos(G, t4)
comb = leer(G, k4)
r_s, r_c = ap.comparar(sola, P), ap.comparar(comb, P)
w_s, w_c = cp.enteras(sola, P), cp.enteras(comb, P)
rnd = random.Random(SEED)
ks, vs = list(k4), [k4[g] for g in k4]
bar = []
for _ in range(200):
    v = vs[:]
    rnd.shuffle(v)
    bar.append(ap.comparar(leer(G, dict(zip(ks, v))), P))
bar.sort()
n_art = sum(1 for g in G if g in art)
lin = ["clave combinada (artículo + nuestra tabla sin la vista 171) en la carta del 5 de agosto, frente a su traducción de la época",
       f"grupos {len(G)}; con valor del artículo {n_art} ({100 * n_art / len(G):.0f} %); palabras de la traducción {len(P)}",
       f"nuestra tabla sola (sin nulos): recuperado {r_s:.3f}; palabras enteras {w_s[0]} de {w_s[1]} ({100 * w_s[0] / w_s[1]:.0f} %)",
       f"clave combinada:              recuperado {r_c:.3f}; palabras enteras {w_c[0]} de {w_c[1]} ({100 * w_c[0] / w_c[1]:.0f} %)",
       f"200 claves combinadas barajadas: p95 {bar[190]:.3f}, p99 {bar[198]:.3f}, máx {bar[-1]:.3f}",
       "", "salida combinada:", comb, "", "traducción:", "".join(P)]

tv2 = entrenar(False, True, G, P)
kv2 = clave(tv2)
filas, corr = [], []
for ln in sg:
    if ln.startswith("C 152a "):
        f = []
        for g in map(ap.grupo, ln.split()[2:]):
            if g in kv2:
                o, v = kv2[g]
                c = tv2.get(g)
                firme = o == "A" or (c is not None and sum(c.values()) >= 3 and max(c.values()) / sum(c.values()) >= 0.5)
                f.append(f"{g}={v}{'' if firme else '?'}({o})")
                corr.append(v)
            else:
                f.append(f"{g}=·")
                corr.append("·")
        filas.append("  ".join(f))
lin += ["", "vista 152 con la clave combinada (artículo + tabla v2) · (A) artículo, (T) nuestra tabla, ? = dudoso, · = no visto"]
lin += filas + ["", "corrida:", "".join(corr)]
(RES / SALIDA).write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
