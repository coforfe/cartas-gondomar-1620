"""Palabras que salen enteras de la clave, documento por documento, antes de corregir nada (petición de Cyphersolver, issue 4580,
2026-12-28).

Uso:  python3 -I analisis/contar_palabras.py .
Cada documento se lee con una tabla que NO lo ha visto: la de los otros tres archivos de pares (pares_v1, apartadas_v1,
pares_v2_nuevos, apartadas_v2), y la carta del 5 de agosto (vistas 177-178) con la de los cuatro menos la vista 171, que es otra
copia de esa carta. Lectura sin nulos (como en la prueba 2), con alinear_pares.py sin tocar.
Una palabra del descifrado de la época cuenta como «entera» si todas sus letras caen, en orden, dentro de un mismo tramo igual de
2 o más letras entre la salida de la tabla y el descifrado (la misma comparación que la medida «recuperado», a nivel de palabra).
Los documentos son las vistas (la etiqueta del tramo sin la letra final). La vista 152 no tiene descifrado: no se cuenta.
"""
import difflib
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap

ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
ARCH = ("pares_v1.txt", "apartadas_v1.txt", "pares_v2_nuevos.txt", "apartadas_v2.txt")
datos = {a: ap.cargar(RES / a) for a in ARCH}


def tabla(excluir_archivo=None, excluir_tramo=""):
    d = {}
    for a in ARCH:
        if a == excluir_archivo:
            continue
        for t, v in datos[a].items():
            if not (excluir_tramo and t.startswith(excluir_tramo)):
                d[a.split("_")[0] + ":" + t] = v
    tab, _ = ap.entrenar(d, sorted(d), decir=lambda *x: None)
    return tab


def enteras(texto, palabras):
    g = "".join(palabras)
    pos = []
    for i, w in enumerate(palabras):
        pos += [i] * len(w)
    bloque = [None] * len(g)
    sm = difflib.SequenceMatcher(None, texto, g, autojunk=False)
    for k, b in enumerate(sm.get_matching_blocks()):
        if b.size >= 2:
            for j in range(b.b, b.b + b.size):
                bloque[j] = k
    ini = 0
    n = 0
    for w in palabras:
        bs = bloque[ini:ini + len(w)]
        n += bs[0] is not None and all(x == bs[0] for x in bs)
        ini += len(w)
    return n, len(palabras)


filas = []
for a in ARCH:
    tab = tabla(excluir_archivo=a)
    por_vista = defaultdict(lambda: ([], []))
    for t in sorted(datos[a]):
        G, P = datos[a][t]
        por_vista[t[:-1]][0].append(ap.descifrar_sin_nulos(G, tab))
        por_vista[t[:-1]][1].extend([P])
    for v in sorted(por_vista, key=int):
        n = tot = 0
        for txt, P in zip(*por_vista[v]):
            x, y = enteras(txt, P)
            n, tot = n + x, tot + y
        filas.append((v, a.replace(".txt", ""), n, tot))
    print(f"hecho {a}", flush=True)

tab = tabla(excluir_tramo="171")
G = []
for ln in (RES / "sin_glosa_v1.txt").read_text(encoding="utf-8").splitlines():
    if ln.startswith("C 177a ") or ln.startswith("C 178a "):
        G += [ap.grupo(x) for x in ln.split()[2:]]
P = ap.norm(" ".join(ln.split(" ", 2)[2] for ln in (RES / "traduccion_177_178.txt").read_text(encoding="utf-8").splitlines()
                     if ln.startswith("G ")))
x, y = enteras(ap.descifrar_sin_nulos(G, tab), P)
filas.append(("177-178", "carta del 5 de agosto (tabla sin la 171)", x, y))

lin = ["palabras enteras de la clave, por documento, antes de corregir · tabla que no ha visto el documento · lectura sin nulos",
       "vista\tarchivo\tenteras\tpalabras\tporcentaje"]
for v, a, n, tot in filas:
    lin.append(f"{v}\t{a}\t{n}\t{tot}\t{100 * n / max(1, tot):.0f}")
N = sum(f[2] for f in filas[:-1])
T = sum(f[3] for f in filas[:-1])
lin.append(f"total de las vistas con glosa\t\t{N}\t{T}\t{100 * N / T:.0f}")
(RES / "palabras_enteras_v1.tsv").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
