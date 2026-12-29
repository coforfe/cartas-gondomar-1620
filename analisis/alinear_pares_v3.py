"""Alineador v3 (2026-12-29): los signos-palabra pueden valer una palabra entera, con el nomenclátor impreso como guía.
Petición de Cyphersolver (issue 4580, 2026-12-29): volver a alinear los signos que valen palabras con el artículo delante.

Qué cambia respecto a alinear_pares.py (que no se toca; aquí se usa una copia suya con dos funciones cambiadas):
1. Pueden valer una palabra entera, además de los números de tres cifras, los números subrayados (16_, 36_…) y los grupos de letras
   que no son sílabas del artículo (mu, ti, gos…). Antes solo podían los de tres cifras, y a los demás se les daban trozos.
2. Guía: si José Luis Rodríguez Gómez (Avisos. Noticias de la Real Biblioteca 28, n.º 98, 2022, pp. 6-8) da valor al signo, ese valor
   empieza con ventaja (GUIA) y, en las palabras, algo menos sus derivados (mismo comienzo: socorro / socorre). Es una ventaja de
   salida, no una obligación: si nuestros pares dicen otra cosa, ganan los pares.
3. A y D, que en el artículo son la «h», empiezan valiendo nada (la h inicial se quita al normalizar las glosas).
4. El signo «+» detrás de una palabra: derivado (casi siempre plural: otro / otras). Hereda la guía de su palabra.
Lectura: el valor de un signo es el más votado en los pares; el del artículo cuenta como VOTO_ART votos. Un signo que no está en los
pares se lee con el artículo; con «+», el valor del artículo en plural.

La tabla del artículo es de su autor: se lee de datos/derivados/avisos98/ (no va a git) y no se publica.
Uso como módulo: guia(), entrenar(), valores(), leer().
"""
import importlib.util
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import alinear_rapido  # noqa: E402

_s = importlib.util.spec_from_file_location("alinear_pares_copia_v3", AQUI / "alinear_pares.py")
ap = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ap)

GUIA = 0.6             # parte de la probabilidad inicial que se da al valor del artículo
VOTO_ART = 1.5         # votos del artículo al leer
_art = {}              # signo -> [valores del artículo, normalizados]; "" = h
_silabas = set()       # signos de letras que el artículo da como letra o sílaba (bloques 1-3)


def n(s):
    if s == "Vuestra Señoría":
        return "us"            # las glosas lo escriben «V.S.»
    return "".join(ap.norm(s.replace("ç", "c")))


def glosa(palabras):
    """«V.S.» sale de ap.norm como dos palabras, «u» y «s»: aquí es una sola, «us» (435 = Vuestra Señoría)."""
    out = []
    for w in palabras:
        if w == "s" and out and out[-1] == "u":
            out[-1] = "us"
        else:
            out.append(w)
    return out


def guia(raiz):
    """Lee el nomenclátor impreso (copia local). Devuelve {signo: [valores]}."""
    _art.clear()
    _silabas.clear()
    for ln in (Path(raiz) / "datos/derivados/avisos98/nomenclator_rodriguez2022.tsv").read_text(encoding="utf-8").splitlines():
        if not ln or ln.startswith(("#", "bloque")):
            continue
        b, _, sn, val, *nota = ln.split("\t")
        if nota and "dudosa" in nota[0]:
            continue
        v = "" if val == "h" else n(val)
        for g in ((sn, sn + "^") if b == "4" else (sn,)):
            _art.setdefault(g, []).append(v)
        if b in "123":
            _silabas.add(sn)
    return _art


def es_palabra(g):
    """¿Puede el signo valer una palabra entera?"""
    if re.fullmatch(r"\d{3}\D*", g) or re.fullmatch(r"\d\d_\+?\^?", g):
        return True
    return bool(re.fullmatch(r"[a-z]{2,4}\+?", g)) and g.rstrip("+") not in _silabas


def raiz_signo(g):
    """103+^ -> 103^; mu+ -> mu."""
    return g.replace("+", "")


def parecidas(x, w):
    """Derivado: mismo comienzo (5 letras, o la palabra corta entera si tiene 3 o 4)."""
    k = min(5, len(w), len(x))
    return k >= 3 and x[:k] == w[:k] and x != w


def _base(g, s):
    """Probabilidad inicial con guía."""
    vs = _art.get(g)
    derivado = False
    if vs is None and "+" in g:
        vs = _art.get(raiz_signo(g))
        derivado = True
    if s == "":
        return 0.9 if vs and "" in vs else ap.P_NULO
    pal = es_palabra(g)
    if s.startswith("#"):
        b = (0.6 if pal else 0.0) / 50
    else:
        b = (0.4 if pal else 1.0) * ap.forma(s) / 20
    if not vs:
        return b
    x = s.lstrip("#")
    if pal and not s.startswith("#"):
        ig = 0.0
    elif x in vs:
        ig = 0.3 if derivado else 0.8
    elif pal and any(parecidas(x, w) for w in vs):
        ig = 0.7 if derivado else 0.2
    else:
        ig = 0.0
    return (1 - GUIA) * b + GUIA * ig


ap.clase = lambda g: "P" if es_palabra(g) else "S"
ap.base = _base


def _prob(cuentas):
    """Como ap.prob, con el nulo inicial de cada signo (A y D = h)."""
    tot = {g: sum(c.values()) for g, c in cuentas.items()}

    def p(g, s):
        b = _base(g, s)
        k = tot.get(g, 0)
        if not k:
            return b
        if b == 0:
            return 0.0
        if s == "":
            m = 10 if b > 0.5 else 1
            return (cuentas[g].get("", 0) + b * m) / (k + m)
        return (cuentas[g].get(s, 0) + 10 * b) / (k + 10)
    return p


ap.prob = _prob


def entrenar(datos, tramos):
    return alinear_rapido.entrenar(ap, {t: (G, glosa(P)) for t, (G, P) in datos.items()}, tramos)


def valores(tabla):
    """{signo: (valor, procedencia, votos, usos)}; procedencia: P pares, A artículo, PA los dos."""
    k = {}
    for g in sorted(set(tabla) | set(_art)):
        c = tabla.get(g, {})
        usos = sum(c.values())
        v = defaultdict(float)
        for s, m in c.items():
            if s:
                v[s.lstrip("#").replace(" ", "")] += m
        vs = _art.get(g)
        if vs is None and "+" in g and raiz_signo(g) in _art and es_palabra(g):
            w = _art[raiz_signo(g)][0]
            vs = [w + ("s" if w[-1:] in "aeiou" else "es")] if w else None
        if vs:
            w = next((x for x in vs if x in v), vs[0])
            if w == "":
                k[g] = ("", "A", c.get("", 0), usos)
                continue
            v[w] += VOTO_ART
        if not v:
            k[g] = ("", "P", 0, usos)
            continue
        s = max(sorted(v), key=lambda x: v[x])
        enp = any(x.lstrip("#").replace(" ", "") == s for x in c if x)
        k[g] = (s, ("P" if enp else "") + ("A" if vs and s in vs else ""), v[s], usos)
    return k


def leer(grupos, k):
    return "".join(k[g][0] if g in k else "·" for g in grupos)


if __name__ == "__main__":
    sys.exit("módulo: usar desde otro programa")
