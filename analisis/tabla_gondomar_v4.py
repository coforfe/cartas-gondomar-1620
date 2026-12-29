"""Tabla v4 de la cifra general de 1620. Es edición, no prueba.

Uso:  python3 -I analisis/tabla_gondomar_v4.py .
Entrena con todos los pares corregidos (alinear_pares_v4.py) y añade los signos leídos por el sentido en las tres cartas sin glosa (Bedmar, 21 de
julio; Spínola, 22 de julio; Bucquoy, 8 de julio). Escribe:
  resultados/tabla_gondomar_v4.tsv    signo, tipo, valor, origen, usos y votos en los pares, otros valores, usos en las tres cartas y nota. Donde el valor
                                      solo está en el nomenclátor impreso de Rodríguez Gómez se dice «(artículo)» y no se copia.
  resultados/medida_v4_cartas.txt     palabras que salen letra por letra en esas tres cartas con la v3 y con la v4; en «sin lo suyo» no se usan los signos
                                      cuyo valor se sacó solo de esa misma carta.
"""
import ast
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares_v3 as v3
import alinear_pares_v4 as v4
import prueba_dos_a as p4

ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
# signo: (valor, dónde se vio [G = glosa; M = Bedmar, 21 de julio; S = Spínola; B = Bucquoy], nota)
NUEVOS = {
    "A=": ("de", "GSB", "dos travesaños; con glosa, 3 de 3 (vistas 169 y 231)"),
    "y_": ("ll", "SB", "«llegar», «allí», «hallamos», «allá»; «villa»"),
    "θ": ("d", "S", "«novedad», «podría»"),
    "28_": ("uu", "S", "«huuiese». Una sola vez"),
    "18^s": ("18", "S", "el número: «a los 18 de agosto». Una sola vez (inferido)"),
    "no": ("castigo", "GB", "«castigar» = no+ R, con glosa en la vista 231"),
    "no+": ("castiga", "G", "«castigar» = no+ R, con glosa en la vista 231; regla de la cruz"),
    "101_+": ("iusta", "G", "«iniustas», «aiustarlo», con glosa; regla de la cruz"),
    "191^+": ("remedia", "G", "«remediar» = 191^+ R, con glosa; regla de la cruz"),
    "tre": ("duque de saboia", "G", "«con el Duque de Saboya, y creo» (vista 231) y «al Duque de Saboya, por tener» (vista 230)"),
    "tri": ("duque de mantua", "G", "«al Duque de Mantua, que se trate», con glosa en la vista 231"),
    "130^": ("nuestro", "GB", "«nuestras» = 130^+ q_, con glosa en la vista 83"),
    "130^+": ("nuestra", "GB", "con glosa en la vista 83 («nras»)"),
    "178^t": ("reino", "GB", "«Reyno» = 178^, con glosa en la vista 220; no se sabe qué indica la marca pegada"),
    "PHI": ("dios", "B", "«plegue a … que no sea» (inferido)"),
    "TRI=+": ("ella", "GM", "«en ellas», con glosa en la vista 109"),
    "TRI=": ("ello", "GM", "«en ello», con glosa en la vista 121"),
    "TRI'": ("de", "GM", "en 20 de los usos copiados como v+"),
    "AST": ("era", "GM", "«quisiera», «será», «veras», con glosa en la vista 121"),
    "137^≡": ("nueuo", "M", "137 = nueva; el signo pegado cambia el final"),
    "zu+": ("catolica", "M", "zu = católico; regla de la cruz"),
    "401": ("magestad", "GMB", "«su Magestad»"),
    "go": ("aleman", "GM", "«Alemania» = go 18 13, con glosa en las vistas 83, 108 y 121"),
    "8": ("q", "GM", "«quiere» = 8 27 18 14 sen, con glosa en la vista 213"),
}
MARCAS = ("77^x", "79^x", "96^x", "76^", "76^++", "76^+++", "9^x", "91^+++", "fan^x", "TRI^x", "[rasgo]", "[tachado]", "SIG")
SINV3 = {"A=": "A", "y_": "y", "θ": "v+", "28_": "28", "18^s": "18", "178^t": "178^", "TRI=+": "v+", "TRI=": "v+", "TRI'": "v+", "137^≡": "137^", "zu+": "zu"}
MED = """us aura entendido como el duque de bauiera a echo una forma de tregua o paz con los ereges de alemania que llaman de la union que
sera de arto para la entrada que auia de azer el nueuo exercito de su magestad porque quedando desembarazados de las fuerzas del de
bauiera que son todas las de la liga catolica acudiran a resistir a las de su magestad con que se difficultara la mucho mas de lo que
se pensaua i asi se ua mirando en ello desde luego con mucha atencion para resoluer lo que mas conuenga"""


def limpio(x):
    x = x if x == "TRI'" else x.strip("<>").replace("<", "").replace(">", "").replace("?", "")
    return {"124^+": "124+^"}.get(x, x)


def carta(f, una=False):
    """{tramo: signos}; con una=True, todo junto (la lectura del 21 de julio está escrita seguida)."""
    out = {}
    for ln in (RES / f).read_text(encoding="utf-8").splitlines():
        if ln.startswith("C "):
            _, t, *g = ln.split()
            out.setdefault("todo" if una else t, []).extend(limpio(x) for x in g if x not in (",", "(", ")", "&", "(?", "()", ":", "SIG"))
    return out


def lec(prog):
    for n in ast.parse((ROOT / "analisis" / prog).read_text(encoding="utf-8")).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "LEC":
            return {t: x for t, x in ast.literal_eval(n.value).items() if t != "155c"}       # 155c: dos renglones en italiano de otra carta


def exactas(texto, palabras):
    """Cuántas palabras salen letra por letra en el texto corrido, en orden y sin solaparse (como en leer_carta_bucquoy_1620.py)."""
    mej = [0]
    for w in palabras:
        for c in range(len(mej) - 1, -1, -1):
            p = texto.find(w, mej[c])
            if p >= 0:
                if c + 1 == len(mej):
                    mej.append(p + len(w))
                elif p + len(w) < mej[c + 1]:
                    mej[c + 1] = p + len(w)
    return len(mej) - 1


if __name__ == "__main__":
    p4.ROOT, p4.RES = ROOT, RES
    art = v3.guia(ROOT)
    d = v4.datos(ROOT)
    t = v4.entrenar(d, sorted(d))
    k = v4.valores(t, d, sorted(d))
    k3 = v3.valores(v3.entrenar(p4.datos(), sorted(d))[0])
    CAR = {"M": ("Bedmar, 21 de julio", carta("sin_glosa_v3.txt", True), {"todo": MED}), "S": ("Spínola, 22 de julio", carta("sin_glosa_155_163_consenso.txt"), lec("leer_carta_spinola_1620.py")),
           "B": ("Bucquoy, 8 de julio", carta("sin_glosa_159_161_consenso.txt"), lec("leer_carta_bucquoy_1620.py"))}
    usos_c = Counter(g for _, C, _ in CAR.values() for G in C.values() for g in G)
    with (RES / "tabla_gondomar_v4.tsv").open("w", encoding="utf-8") as f:
        f.write("signo\ttipo\tvalor\torigen\tusos en los pares\tvotos\totros\tusos en las cartas sin glosa\tnota\n")
        cu = Counter()
        for g in sorted(set(t) | set(NUEVOS), key=lambda g: (-sum(t.get(g, {}).values()), -usos_c[g], g)):
            c = t.get(g, Counter())
            nn = [(s.lstrip("#").replace(" ", ""), m) for s, m in c.most_common() if s]
            s, orig = k[g][:2] if g in k else ("", "")
            nota = ""
            if g in NUEVOS:
                s, donde, nota = NUEVOS[g]
                o = {"G": "pares"}.get(donde, "pares y cartas sin glosa" if "G" in donde else "cartas sin glosa")
            elif g == "A":
                s, o, nota = "h", "pares", "un travesaño; la h no cuenta al alinear (a_es_h_v1.txt)"
            elif orig == "+":
                o, nota = "pares, regla de la cruz", "forma en -a"
            else:
                o = "pares" if "P" in orig and s else "artículo" if s or "A" in orig else ""
                s = s if "P" in orig and s else "(artículo)" if s else "(nulo)"
            cu[o] += 1
            otros = ", ".join([f"{x}:{m}" for x, m in nn if x != s][:8])
            f.write("\t".join([g, "palabra" if v3.es_palabra(g) or len(s) > 4 and s[0] != "(" else "sílaba o letra", s, o or "sin valor", str(sum(c.values())),
                               str(sum(m for x, m in nn if x == s)), otros, str(usos_c[g] or ""), nota]) + "\n")
    lin = ["Palabras que salen letra por letra, en orden, en las tres cartas sin glosa. No es una prueba: las lecturas se hicieron mirando la clave.", "",
           "carta\tpalabras\tv3 sola\tv4 sin lo suyo\tv4 entera"]
    tot = [0] * 4
    for q, (nom, C, L) in CAR.items():
        def cuenta(f):
            return sum(exactas("".join("" if g in MARCAS else f(g) for g in C[t]), x.split()) for t, x in L.items())

        def con(usa):
            return lambda g: NUEVOS[g][0] if g in NUEVOS and usa(NUEVOS[g][1]) else v4.valor(SINV3.get(g, g) if g in NUEVOS else g, k)
        fila = [sum(len(x.split()) for x in L.values()), cuenta(lambda g: k3[SINV3.get(g, g)][0] if SINV3.get(g, g) in k3 else ""),
                cuenta(con(lambda x: set(x) - {q})), cuenta(con(lambda x: True))]
        tot = [a + b for a, b in zip(tot, fila)]
        lin.append("\t".join([nom] + [str(x) for x in fila]))
    lin.append("\t".join(["las tres"] + [str(x) for x in tot]))
    lin += ["", f"signos de la tabla v4: {sum(cu.values())}: " + ", ".join(f"{a or 'sin valor'} {b}" for a, b in cu.most_common())]
    (RES / "medida_v4_cartas.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    print("\n".join(lin))
