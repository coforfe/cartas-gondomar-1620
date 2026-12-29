"""El mismo entrenamiento de alinear_pares.py (EM «blando» y mejor alineación), hecho con numpy: mismas cuentas, mucho más rápido.

Uso como módulo:  entrenar(ap, datos, tramos, prob=None, vueltas=None) -> (tabla, alineación)
`ap` es el módulo alinear_pares (o una copia con base/prob cambiados). Comprobación de que da lo mismo que el original:
  python3 -I analisis/alinear_rapido.py .        (compara las dos tablas con pares_v1.txt)
"""
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np


np.seterr(over="raise", invalid="raise", divide="raise")


def entrenar(ap, datos, tramos, prob=None, vueltas=None):
    prob = prob or ap.prob
    vueltas = vueltas or ap.VUELTAS
    ids, nombres = {}, []
    RET = {}
    for t in tramos:
        E, m = ap.reticulo(*datos[t])
        J, K, S = [], [], []
        for j, e in enumerate(E):
            for k, s in e:
                if s not in ids:
                    ids[s] = len(nombres)
                    nombres.append(s)
                J.append(j)
                K.append(k)
                S.append(ids[s])
        RET[t] = (np.array(J), np.array(K), np.array(S), m)
    signos = sorted({g for t in tramos for g in datos[t][0]})
    usados = {t: np.unique(RET[t][2]) for t in tramos}

    def tablas(p):
        P = {}
        donde = defaultdict(set)
        for t in tramos:
            for g in set(datos[t][0]):
                donde[g].add(t)
        for g in signos:
            v = np.zeros(len(nombres))
            for i in np.unique(np.concatenate([usados[t] for t in sorted(donde[g])])):
                v[i] = max(p(g, nombres[i]), 0.0)
            P[g] = v
        return P

    P = tablas(prob(defaultdict(Counter)))
    prev = None
    salto = ap.P_SALTO
    for _ in range(vueltas):
        ac = {g: np.zeros(len(nombres)) for g in signos}
        total = 0.0
        for t in tramos:
            G = datos[t][0]
            J, K, S, m = RET[t]
            W = {g: P[g][S] for g in set(G)}
            f = salto ** np.arange(m + 1)
            lf = (m - np.arange(m + 1.0)) * math.log(salto)
            F, lz = [f / f.sum()], math.log(f.sum())
            for g in G:
                x = np.bincount(K, F[-1][J] * W[g], minlength=m + 1)
                c = x.sum()
                F.append(x / c)
                lz += math.log(c)
            # el final, en logaritmos: en un tramo muy largo, salto ** m se iría a cero
            with np.errstate(divide="ignore"):
                lw = np.log(F[-1]) + lf
            k0 = int(np.argmax(lw))
            total += lz + lw[k0] + math.log(np.exp(lw - lw[k0]).sum())
            b = np.where(F[-1] > 0, np.exp(np.minimum(lf - lf[k0] - math.log(F[-1][k0]), 600.0)), 0.0)
            for i in range(len(G) - 1, -1, -1):
                w = W[G[i]]
                e = w * b[K]
                post = F[i][J] * e
                q = post.sum()
                post = post / q
                ac[G[i]] += np.bincount(S, np.where(post > 1e-4, post, 0.0), minlength=len(nombres))
                b = np.bincount(J, e, minlength=m + 1) / q
        nuevo = defaultdict(Counter)
        for g in signos:
            for i in np.nonzero(ac[g])[0]:
                nuevo[g][nombres[i]] = float(ac[g][i])
        P = tablas(prob(nuevo))
        if prev is not None and abs(total - prev) < 0.05:
            break
        prev = total
    al = {}
    tabla = defaultdict(Counter)
    for t in tramos:
        G = datos[t][0]
        J, K, S, m = RET[t]
        ls = math.log(salto)
        with np.errstate(divide="ignore"):
            L = {g: np.log(P[g][S]) for g in set(G)}
        v = np.arange(m + 1) * ls
        atras = []
        orden = np.arange(len(J))
        for g in G:
            x = v[J] + L[g]
            o = np.lexsort((orden, -x, K))
            kk = K[o]
            pri = np.concatenate(([True], kk[1:] != kk[:-1]))
            mejor = np.full(m + 1, -1)
            mejor[kk[pri]] = o[pri]
            nv = np.full(m + 1, -np.inf)
            nv[kk[pri]] = x[o[pri]]
            atras.append(mejor)
            v = nv
        k = int(np.argmax(v + (m - np.arange(m + 1)) * ls))
        out = []
        for mejor in reversed(atras):
            e = mejor[k]
            out.append(nombres[S[e]])
            k = int(J[e])
        al[t] = out[::-1]
        for g, s in zip(G, al[t]):
            tabla[g][s] += 1
    return tabla, al


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import time

    import alinear_pares as ap0
    d = ap0.cargar(Path(sys.argv[1]) / "resultados/pares_v1.txt")
    tr = sorted(d)[-6:]
    a = time.time()
    t1, al1 = ap0.entrenar(d, tr, decir=lambda *x: None)
    b = time.time()
    t2, al2 = entrenar(ap0, d, tr)
    c = time.time()
    ig = sum(x == y for t in tr for x, y in zip(al1[t], al2[t]))
    n = sum(len(al1[t]) for t in tr)
    print(f"original {b - a:.1f} s; rápido {c - b:.1f} s; alineaciones iguales {ig} de {n}")
