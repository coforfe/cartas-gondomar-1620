"""Tabla v4 (2026-12-29): el alineador es el de la v3 (alinear_pares_v3.py, que no se toca); cambian los pares y la lectura de los signos-palabra.

Pares (las copias no se corrigen; los cambios se hacen aquí):
1. «A» se separa en «A» (un travesaño, h) y «A=» (dos, de), con la forma en que coinciden dos lectores a ciegas (prueba 4).
2. Vista 231: la glosa estaba mal repartida. Los tres últimos renglones de 231a son el principio de 231b («Yo he entendido…»).
3. Vista 216, primer renglón de 216b: la última «A» es una «H» (c): «declaración» = 83 H y 12 san 89 22 t; la glosa lo dice y la foto lo muestra.
Lectura de los signos-palabra (dos reglas vistas en los pares):
4. Cruz: un signo con «+» da la forma en -a de su palabra (otro / otra, castigo / castiga). La v3 suponía un plural.
5. Plural: si la mitad o más de las veces le sigue «q_» (= s), la -s del final es de «q_» y se le quita a la palabra (otros = 142^ q_).
Desempate:
6. Si el segundo valor de un signo tiene al menos la mitad de los votos del primero (y el signo sale tres veces o más), se leen con uno y con otro todos
   sus sitios y gana el que menos letras deja sin casar con la glosa. El alineador reparte mal cuando dos signos vecinos se disputan una letra: «es» = ne.
Uso como módulo: datos(), entrenar(), valores().
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap
import alinear_pares_v3 as v3
import calibrar_signos_palabra as cal
from prueba_dos_a import coste

CRUZ_NO = ("quir+", "ti+", "da+")          # no siguen la regla o están sin decidir (cruz_forma_en_a.py)


def crudos(raiz):
    """{archivo:tramo: ([renglones de grupos], texto de la glosa)}, sin corregir."""
    C, G = defaultdict(list), defaultdict(list)
    for a in list(cal.ARCH) + ["pares_v3_nuevos.txt"]:
        for ln in (Path(raiz) / "resultados" / a).read_text(encoding="utf-8").splitlines():
            if ln.startswith("C "):
                _, t, *g = ln.split()
                C[a + ":" + t].append([ap.grupo(x) for x in g])
            elif ln.startswith("G "):
                _, t, x = ln.split(" ", 2)
                G[a + ":" + t].append(x)
    return {t: (C[t], " ".join(G[t])) for t in C if t in G}


def formas(raiz):
    """{(tramo, orden): forma} de las «A» con glosa; solo si coinciden los dos lectores."""
    R = Path(raiz) / "resultados"
    f = [dict(ln.split("\t") for ln in (R / f"prueba4_dos_a_formas_lector{n}.tsv").read_text(encoding="utf-8").splitlines()) for n in (1, 2)]
    out = {}
    for ln in (R / "prueba4_dos_a_recortes.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.startswith("#"):
            i, t, o, c = ln.split("\t")
            if c in "AS":
                out[t, int(o)] = f[0][i] if f[0][i] == f[1][i] else "?"
    return out


def datos(raiz):
    """{archivo:tramo: (grupos, palabras de la glosa)}, con los tres cambios."""
    fo, d = formas(raiz), {}
    cr = crudos(raiz)
    G, P = cal.agosto(raiz)
    cr["agosto:177"] = ([G], None)
    for t, (ren, gl) in cr.items():
        n = 0
        for r in ren:
            for i, g in enumerate(r):
                if g.replace("+", "").replace("^", "") == "A":
                    n += 1
                    r[i] = "A=" if fo[t, n] == "2" else "A"            # «A+» y «A^» eran la misma «A» con una marca vecina
    a, b = "pares_v1.txt:231a", "pares_v1.txt:231b"
    ini = next(i for i, r in enumerate(cr[a][0]) if r[:3] == ["50", "24", "A"])
    cr[b] = (cr[a][0][ini:] + cr[b][0], cr[b][1])
    cr[a] = (cr[a][0][:ini], cr[a][1])
    r = cr["pares_v2_nuevos.txt:216b"][0][0]
    assert r[-2:] == ["83", "A"]
    r[-1] = "H"
    for t, (ren, gl) in cr.items():
        d[t] = ([g for r in ren for g in r], P if gl is None else ap.norm(gl))
    return d


def entrenar(d, tramos):
    return v3.entrenar(d, tramos)[0]


def desempatar(k, tabla, d, tramos, v=10):
    """Regla 6. Cambia k en el sitio; devuelve {signo: (gana, pierde, letras sin casar con uno y con otro)}."""
    dud = {}
    for g in sorted(tabla):
        c = Counter()
        for s, m in tabla[g].items():
            if s:
                c[s.lstrip("#").replace(" ", "")] += m
        a = c.most_common(2)
        if sum(tabla[g].values()) >= 3 and len(a) == 2 and a[1][1] * 2 >= a[0][1] and k[g][0] and "P" in k[g][1]:
            dud[g] = [k[g][0]] + [x for x, _ in sorted(a) if x != k[g][0]]
    out = {}
    for g, cand in dud.items():
        tot = [0] * len(cand)
        for t in tramos:
            G = d[t][0]
            if g not in G:
                continue
            gl = "".join(v3.glosa(d[t][1]))
            for i, x in enumerate(G):
                if x == g:
                    iz, de = ("".join(k[y][0] for y in H if y in k) for H in (G[max(0, i - v):i], G[i + 1:i + v + 1]))
                    for j, val in enumerate(cand):
                        tot[j] += coste(iz + val + de, gl)
        j = min(range(len(cand)), key=lambda j: tot[j])
        if j:
            out[g] = (cand[j], cand[0], tot[j], tot[0])
    for g, (gana, *_) in out.items():
        k[g] = (gana, "P", tabla[g].get(gana, 0) + tabla[g].get("#" + gana, 0), k[g][3])
    return out


def valores(tabla, d, tramos, cruz=True, plural=True, empate=True, dice=None):
    """Como v3.valores, con las reglas 4 y 5. {signo: (valor, procedencia, votos, usos)}; procedencia con «+» si la da la regla de la cruz."""
    k = dict(v3.valores(tabla))
    if empate:
        x = desempatar(k, tabla, d, tramos)
        if dice is not None:
            dice.update(x)
    sig = defaultdict(Counter)
    for t in tramos:
        G = d[t][0]
        for a, b in zip(G, G[1:] + ["|"]):
            sig[a][b == "q_"] += 1

    def singular(g, s):
        n = sig[g][True] + sig[g][False]
        return s[:-1] if plural and n and sig[g][True] * 2 >= n and s[-2:-1] in tuple("aeiou") and s.endswith("s") and len(s) > 3 else s
    for g in sorted(k):
        if v3.es_palabra(g):
            k[g] = (singular(g, k[g][0]),) + k[g][1:]
    if cruz:
        for g in sorted(k):
            if "+" in g and v3.es_palabra(g) and g not in CRUZ_NO:
                b = k.get(v3.raiz_signo(g), ("",))[0]
                b = b[:-1] if b.endswith("os") else b
                if len(b) > 2 and b.endswith("o"):
                    k[g] = (b[:-1] + "a", "+") + k[g][2:]
    return k


def valor(g, k):
    """Valor de un signo; un signo-palabra con cruz que no se ha visto se lee por la regla 4."""
    if g in k:
        return k[g][0]
    b = k.get(v3.raiz_signo(g), ("·",))[0] if "+" in g and v3.es_palabra(g) and g not in CRUZ_NO else "·"
    return b[:-1] + "a" if len(b) > 2 and b.endswith("o") else "·"


if __name__ == "__main__":
    sys.exit("módulo: usar desde otro programa")
