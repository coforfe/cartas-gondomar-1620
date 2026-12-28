"""Prueba 1: casa grupo a grupo la cifra con su descifrado de la época y saca la tabla (grupo -> valor).

Método: el de Milán (analisis/alinear_carta42_v4.py de CartaMilan1610): EM «blando» sobre todas las alineaciones posibles.
Cambios para esta cifra:
- cualquier grupo puede valer un trozo de palabra (1 a 4 letras con forma de sílaba) o nada (nulo, poco probable);
- solo los grupos de tres cifras pueden valer además una palabra entera;
- la glosa puede sobrar al principio o al final del tramo (empieza antes o acaba después que la cifra), con un coste por letra.
Lee resultados/pares_v1.txt (o el archivo que se le dé). Solo trabaja con transcripciones de 1620.

Uso como módulo: cargar(), entrenar(), descifrar(), comparar(). Como programa:
  python3 -I analisis/alinear_pares.py . <tramos separados por comas, o «todos»> [salida]
"""
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

P_NULO = 0.002
MAXPAL = 1
P_SALTO = 0.3          # probabilidad por letra de glosa que sobra al principio o al final
VUELTAS = 30
CONS = r"(?:qu|ch|ll|rr|[bcdfghklmnñpqrstxz])"
CL = r"(?:[bcfgp][lr]|[dt]r)"
FORMAS = [(re.compile(r), p) for r, p in [
    (r"[aeiou]", .12), (CONS, .10), (CONS + r"[aeiou]", .36), (CL + r"[aeiou]", .06), (CONS + r"[aeiou][aeiou]", .05),
    (CONS + r"[aeiou]" + CONS, .12), (r"[aeiou]" + CONS, .08), (CL + r"[aeiou]" + CONS, .03), (r"[aeiou][aeiou]", .02),
    (CONS + r"[aeiou]" + CONS + CONS, .02), (r"[aeiou]" + CONS + CONS, .02), (CONS + CONS, .02)]]


def forma(s):
    return next((p for r, p in FORMAS if r.fullmatch(s)), 0.0)


def grupo(x):
    """Quita la marca de duda y lee «>» como 7 (decidido el 2026-12-27 con la vista 73, solo con pares de entrenamiento)."""
    return x.replace("?", "").replace(">", "7")


def norm(s):
    s = unicodedata.normalize("NFD", s.replace("ñ", "n~").replace("ç", "z"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").replace("n~", "ñ").lower()
    s = s.replace("v", "u").replace("y", "i").replace("j", "i").replace("ss", "s").replace("ph", "f")
    s = re.sub(r"(?<![a-zñ])h", "", s)          # h inicial muda (hereges = ereges); se mantiene «ch»
    return re.sub(r"[^a-zñ ]", " ", s).split()


def cargar(ruta):
    """Devuelve {tramo: (grupos, palabras de la glosa)}."""
    C, G = defaultdict(list), defaultdict(list)
    for ln in Path(ruta).read_text(encoding="utf-8").splitlines():
        if ln.startswith("C "):
            _, t, *g = ln.split()
            C[t] += [grupo(x) for x in g]
        elif ln.startswith("G "):
            _, t, txt = ln.split(" ", 2)
            G[t].append(txt)
    return {t: (C[t], norm(" ".join(G[t]))) for t in C if t in G}


def clase(g):
    return "P" if re.fullmatch(r"\d{3}\D*", g) else "S"


def reticulo(grupos, palabras):
    plano = "".join(palabras)
    lim = [0]
    for w in palabras:
        lim.append(lim[-1] + len(w))
    slim = set(lim)
    m = len(plano)
    E = []
    for j in range(m + 1):
        e = [(j, "")]
        if j in slim:
            i0 = lim.index(j)
            for n in range(1, MAXPAL + 1):
                if i0 + n < len(lim):
                    e.append((lim[i0 + n], "#" + " ".join(palabras[i0:i0 + n])))
        for k in range(j + 1, min(m, j + 4) + 1):
            if any(j < b < k for b in slim):
                break
            if forma(plano[j:k]):
                e.append((k, plano[j:k]))
        E.append(e)
    return E, m


def base(g, s):
    if s == "":
        return P_NULO
    if s.startswith("#"):
        n = s.count(" ") + 1
        return (1 - P_NULO) * (0.6 if clase(g) == "P" else 0.0) / 50
    return (1 - P_NULO) * (0.4 if clase(g) == "P" else 1.0) * forma(s) / 20


def prob(cuentas):
    tot = {g: sum(c.values()) for g, c in cuentas.items()}

    def p(g, s):
        b = base(g, s)
        n = tot.get(g, 0)
        if not n:
            return b
        if b == 0:
            return 0.0
        return (cuentas[g].get(s, 0) + 0.5 * b * 20) / (n + 0.5 * 20) if s else (cuentas[g].get("", 0) + P_NULO) / (n + 1)
    return p


def lse(a, b):
    if a == -math.inf:
        return b
    if b == -math.inf:
        return a
    return max(a, b) + math.log1p(math.exp(-abs(a - b)))


def _adelante(grupos, E, m, p):
    n = len(grupos)
    ls = math.log(P_SALTO)
    F = [dict() for _ in range(n + 1)]
    F[0] = {j: j * ls for j in range(m + 1)}          # la glosa puede empezar antes que la cifra
    W = []
    for i, g in enumerate(grupos):
        wi = []
        for j, fj in F[i].items():
            for k, s in E[j]:
                pr = p(g, s)
                if pr <= 0:
                    continue
                lw = math.log(pr)
                wi.append((j, k, s, lw))
                F[i + 1][k] = lse(F[i + 1].get(k, -math.inf), fj + lw)
        W.append(wi)
    return F, W


def entrenar(datos, tramos, vueltas=VUELTAS, decir=print):
    RET = {t: reticulo(*datos[t]) for t in tramos}
    cu = defaultdict(Counter)
    p = prob(cu)
    prev = None
    for it in range(vueltas):
        nuevo = defaultdict(Counter)
        total = 0.0
        for t in tramos:
            grupos = datos[t][0]
            E, m = RET[t]
            F, W = _adelante(grupos, E, m, p)
            n = len(grupos)
            ls = math.log(P_SALTO)
            fin = {k: (m - k) * ls for k in F[n]}         # o acabar después
            Z = -math.inf
            for k, v in F[n].items():
                Z = lse(Z, v + fin[k])
            total += Z
            B = [dict() for _ in range(n + 1)]
            B[n] = fin
            for i in range(n - 1, -1, -1):
                for j, k, s, lw in W[i]:
                    if k in B[i + 1]:
                        B[i][j] = lse(B[i].get(j, -math.inf), lw + B[i + 1][k])
            for i in range(n):
                g = grupos[i]
                for j, k, s, lw in W[i]:
                    if k in B[i + 1]:
                        post = math.exp(F[i][j] + lw + B[i + 1][k] - Z)
                        if post > 1e-4:
                            nuevo[g][s] += post
        cu, p = nuevo, prob(nuevo)
        if prev is not None and abs(total - prev) < 0.05:
            decir(f"vuelta {it}: converge ({total:.1f})")
            break
        if it % 5 == 0:
            decir(f"vuelta {it}: log-verosimilitud {total:.1f}")
        prev = total
    # mejor alineación de cada tramo y tabla final
    al = {}
    for t in tramos:
        grupos = datos[t][0]
        E, m = RET[t]
        ls = math.log(P_SALTO)
        V = [dict() for _ in range(len(grupos) + 1)]
        V[0] = {j: (j * ls, None) for j in range(m + 1)}
        for i, g in enumerate(grupos):
            for j, (vj, _) in V[i].items():
                for k, s in E[j]:
                    pr = p(g, s)
                    if pr <= 0:
                        continue
                    v = vj + math.log(pr)
                    if k not in V[i + 1] or v > V[i + 1][k][0]:
                        V[i + 1][k] = (v, (j, s))
        n = len(grupos)
        k = max(V[n], key=lambda k: V[n][k][0] + (m - k) * ls)
        out = []
        for i in range(n, 0, -1):
            _, (j, s) = V[i][k]
            out.append(s)
            k = j
        al[t] = out[::-1]
    tabla = defaultdict(Counter)
    for t, a in al.items():
        for g, s in zip(datos[t][0], a):
            tabla[g][s] += 1
    return tabla, al


def descifrar(grupos, tabla):
    """Cada grupo -> su valor más frecuente; grupo no visto -> «·». Devuelve texto sin espacios entre sílabas."""
    out = []
    for g in grupos:
        if g in tabla:
            s = tabla[g].most_common(1)[0][0]
            out.append(s.lstrip("#").replace(" ", "") if s else "")
        else:
            out.append("·")
    return "".join(out)


def descifrar_sin_nulos(grupos, tabla):
    """Como descifrar, pero un grupo que alguna vez vale algo nunca se lee como nulo: toma su valor no nulo más frecuente.
    Añadido el 2026-12-28 para la prueba 2 (calibrado solo con pares de entrenamiento); no cambia descifrar."""
    out = []
    for g in grupos:
        if g in tabla:
            nn = [s for s, _ in tabla[g].most_common() if s]
            s = nn[0] if nn else ""
            out.append(s.lstrip("#").replace(" ", ""))
        else:
            out.append("·")
    return "".join(out)


def comparar(texto, palabras):
    """Parte de las letras de la glosa que aparecen, en orden, en el texto descifrado (bloques de 2+ letras)."""
    import difflib
    g = "".join(palabras)
    sm = difflib.SequenceMatcher(None, texto, g, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks() if b.size >= 2) / max(1, len(g))


if __name__ == "__main__":
    R = Path(sys.argv[1])
    datos = cargar(R / "resultados/pares_v1.txt")
    tramos = sorted(datos) if sys.argv[2] == "todos" else sys.argv[2].split(",")
    tabla, al = entrenar(datos, tramos)
    rep = {g: c for g, c in tabla.items() if sum(c.values()) >= 2}
    acu = sum(c.most_common(1)[0][1] for c in rep.values())
    apa = sum(sum(c.values()) for c in rep.values())
    print(f"grupos {sum(len(datos[t][0]) for t in tramos)}; distintos {len(tabla)}; consistencia {acu}/{apa} = {acu / max(1, apa):.2f}")
    if len(sys.argv) > 3:
        with open(R / "resultados" / sys.argv[3], "w", encoding="utf-8") as f:
            for t in tramos:
                f.write(f"## {t}\n" + "  ".join(f"{g}={s or '∅'}" for g, s in zip(datos[t][0], al[t])) + "\n\n")
            f.write("## tabla (valor: veces)\n")
            for g in sorted(tabla, key=lambda g: (-sum(tabla[g].values()), g)):
                f.write(f"{g}\t" + ", ".join(f"{s or '∅'}:{v}" for s, v in tabla[g].most_common()) + "\n")
