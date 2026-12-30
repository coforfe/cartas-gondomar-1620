"""Tabla v5 de la cifra general de 1620. Es edición, no prueba. Igual que la v4 (tabla_gondomar_v4.py, que no se toca), con dos cambios:

1. Entran seis trozos más con traducción de la época (resultados/sueltos_v5_nuevos.txt: vistas 46, 54, 70, 125, 126 y 233).
2. Valores vistos en ellos con traducción (NUEVOS5). Entre paréntesis, los que en la v4 faltaban, eran conjetura o solo daba el artículo.

Uso:  python3 -I analisis/tabla_gondomar_v5.py .
→ resultados/tabla_gondomar_v5.tsv, resultados/medida_v5_cartas.txt (palabras letra por letra en las cartas sin traducción, con la v4 y con la v5)
"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap
import alinear_pares_v3 as v3
import alinear_pares_v4 as v4
import tabla_gondomar_v4 as t4

ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
NUEVOS5 = {
    "sel": ("empresa", "«esta empresa» = 72 gan sel, con traducción (vista 125). Era la conjetura de la carta del 21 de julio"),
    "PHI": ("dios", "«se esperan de Dios», con traducción (vista 126). Era inferido en la carta de Bucquoy"),
    "Va": ("ciudad", "«la ciudad de Ulma» y «las ciudades libres» = Va 72, con traducción (vista 125)"),
    "ho": ("batalla", "«de una batalla», con traducción (vista 126). Una sola vez"),
    "10_": ("esfuerzo", "«con sus esfuerços» = 10_ q_, con traducción (vista 233). Una sola vez"),
    "56_": ("gasto", "«de los gastos» = 56_ TRI, con traducción (vista 126). Una sola vez"),
    "134^": ("necesidad", "«auiendo necesidad», con traducción (vista 126). Una sola vez"),
    "436": ("usi", "V.S.I.: «por lo que V.S.I. escriuió», con traducción (vista 46). Una sola vez"),
    "21": ("i", "«uiene» = 29 21 16 es, con traducción (vista 54); «uiendo» = 28 21 14 t 85 en la vista 53"),
    "n": ("b", "«libres», «sobre», con traducción (vistas 125 y 126); escrita como n, quizá la misma letra que «m»"),
    "12_7": ("aa", "un 7 pequeño debajo dobla la letra: «la Austria», «ordena al», con traducción (vistas 125 y 126)"),
    "zen=": ("qui", "«aquí» = 10 zen=, con traducción (vista 54)"),
    "410=": ("socorre", "«socorrer» = 410= q, con traducción (vista 125). La marca cambia el final"),
    "410": ("socorro", "por 410= en la vista 125; lo da el artículo"),
    "407": ("suceso", "«buenos sucesos», «al suceso», con traducción (vista 126); lo da el artículo"),
    "33_": ("fuerza", "«estas fuerças» = 33_ TRI, con traducción (vista 126); lo da el artículo"),
    "cos": ("dilacion", "«por la dilación», con traducción (vista 125); lo da el artículo"),
    "po": ("conuiniente", "«le parece conuiniente», con traducción (vista 125); lo da el artículo"),
    "me": ("bueno", "«buenos sucesos» = me TRI, con traducción (vista 126); lo da el artículo"),
    "79_": ("inglaterra", "«el de Inglaterra», con traducción (vistas 45 y 233); lo da el artículo"),
    "D": ("h", "«se haga», «de hazer», con traducción (vistas 54 y 70), y «hecho», «hizo», «holgado» en los pares antiguos; lo da el artículo"),
    "78^x": ("", "marca de fin"),
    "80": ("z", "ç o z: «hizo» (vista 46) y «hazer» (54 y 108), con traducción; la v4 la leía c"),
    "ge=": ("alli", "«y que por allí entra» = cor ge= 14, con traducción (vista 126); ge es «allá» y la marca cambia el final"),
    "79": ("bo", "«Bohemia» = 79 A 14 95 12; la h es de la «A»"),
    "424t": ("trat", "«tratando» = 424t 82 …; igual que en la v4"),
}
L256 = ["iestar tan cerca el tiempo de los effectos de ello es mui necesario sauer si esta", "todauia en el mismo proposito"]
MARCAS = t4.MARCAS + ("78^x", "88^x", "99^x")


def datos5():
    d = v4.datos(ROOT)
    d.update({"sueltos:" + t: ([g for g in G if g not in (",", "(", ")", "[tachado]")], P) for t, (G, P) in ap.cargar(RES / "sueltos_v5_nuevos.txt").items()})
    return d


if __name__ == "__main__":
    t4.p4.ROOT, t4.p4.RES = ROOT, RES
    v3.guia(ROOT)
    d4, d5 = v4.datos(ROOT), datos5()
    k4 = v4.valores(v4.entrenar(d4, sorted(d4)), d4, sorted(d4))
    t = v4.entrenar(d5, sorted(d5))
    k5 = v4.valores(t, d5, sorted(d5))
    N = {g: x for g, x in t4.NUEVOS.items() if g not in NUEVOS5}
    CAR = {"M": ("Bedmar, 21 de julio", t4.carta("sin_glosa_v3.txt", True), {"todo": t4.MED.replace("difficultara la mucho", "difficultara la empresa mucho").replace("sera de arto para", "sera de arto [22_] para")}),
           "S": ("Spínola, 22 de julio", t4.carta("sin_glosa_155_163_consenso.txt"), {t: x.replace("sacon", "sazon") for t, x in t4.lec("leer_carta_spinola_1620.py").items()}),
           "B": ("Bucquoy, 8 de julio", t4.carta("sin_glosa_159_161_consenso.txt"), {t: x.replace("tardanca", "tardanza") for t, x in t4.lec("leer_carta_bucquoy_1620.py").items()}),
           "D": ("Bedmar, 22 de diciembre (vista 256)", t4.carta("sin_glosa_256_consenso.txt", True), {"todo": f"{L256[0]} [as so] {L256[1]}"})}
    usos = Counter(g for _, C, _ in CAR.values() for G in C.values() for g in G)
    cu = Counter()
    with (RES / "tabla_gondomar_v5.tsv").open("w", encoding="utf-8") as f:
        f.write("signo\ttipo\tvalor\torigen\tusos en los pares\tvotos\totros\tusos en las cartas sin traducción\tnota\n")
        for g in sorted(set(t) | set(N) | set(NUEVOS5), key=lambda g: (-sum(t.get(g, {}).values()), -usos[g], g)):
            c = t.get(g, Counter())
            nn = Counter()
            for s, m in c.items():
                if s:
                    nn[s.lstrip("#").replace(" ", "")] += m
            s, orig = k5[g][:2] if g in k5 else ("", "")
            nota = ""
            if g in NUEVOS5:
                s, nota = NUEVOS5[g]
                o = "pares, hojas de la v5"
            elif g in N:
                s, donde, nota = N[g]
                o = {"G": "pares"}.get(donde, "pares y cartas sin traducción" if "G" in donde else "cartas sin traducción")
            elif g == "A":
                s, o, nota = "h", "pares", "un travesaño; la h no cuenta al alinear (a_es_h_v1.txt)"
            elif orig == "+":
                o, nota = "pares, regla de la cruz", "forma en -a"
            else:
                o = "pares" if "P" in orig and s else "artículo" if s or "A" in orig else ""
                s = s if "P" in orig and s else "(artículo)" if s else "(nulo)"
            cu[o] += 1
            f.write("\t".join([g, "palabra" if v3.es_palabra(g) or len(s) > 4 and s[0] != "(" else "sílaba o letra", s, o or "sin valor", str(sum(c.values())), str(nn[s]),
                               ", ".join([f"{x}:{m}" for x, m in nn.most_common() if x != s][:8]), str(usos[g] or ""), nota]) + "\n")

    def lee(k, nuevos):
        return lambda g: "" if g in MARCAS else nuevos[g] if g in nuevos else v4.valor(t4.SINV3.get(g, g) if g in t4.NUEVOS else g, k)
    f4 = lee(k4, {g: x[0] for g, x in t4.NUEVOS.items()})
    f5 = lee(k5, {**{g: x[0] for g, x in N.items()}, **{g: x[0] for g, x in NUEVOS5.items()}})
    lin = ["Palabras que salen letra por letra, en orden, en las cartas sin traducción de la época. No es una prueba: las lecturas se hicieron mirando la clave.",
           "Usa también los valores que solo da el artículo de Rodríguez Gómez. [22_] y [as so]: sin leer; cuentan como palabra que no sale. En «sazón» y «tardança», 80 es ç o z.", "", "carta\tpalabras\tv4\tv5\tno salen con la v5"]
    tot = [0, 0, 0]
    for nom, C, L in CAR.values():
        P = [w for x in L.values() for w in x.replace("[as so]", "[as_so]").split()]
        n4, n5, no = 0, 0, []
        for x, texto in L.items():
            pal = texto.replace("[as so]", "[as_so]").split()
            tx = "".join(f5(g) for g in C[x])
            n4 += t4.exactas("".join(f4(g) for g in C[x]), pal)
            n5 += t4.exactas(tx, pal)
            no += [w for i, w in enumerate(pal) if t4.exactas(tx, pal[:i] + pal[i + 1:]) == t4.exactas(tx, pal)]
        lin.append(f"{nom}\t{len(P)}\t{n4}\t{n5}\t{', '.join(no)}")
        tot = [a + b for a, b in zip(tot, (len(P), n4, n5))]
    lin.append("\t".join(["todas"] + [str(x) for x in tot]))
    lin += ["", "vista 256, signo a signo: " + " ".join(f"{g}={f5(g) or '∅'}" for g in CAR["D"][1]["todo"])]
    lin += ["", f"signos de la tabla v5: {sum(cu.values())}: " + ", ".join(f"{a or 'sin valor'} {b}" for a, b in cu.most_common())]
    v = {g: k4[g][0] for g in k4}
    lin += ["", "signos corrientes cuyo valor cambia de la v4 a la v5 al entrenar con los trozos nuevos: " +
            (", ".join(f"{g}: {v[g] or '∅'} → {k5[g][0] or '∅'}" for g in sorted(k5) if g in v and v[g] != k5[g][0] and g not in NUEVOS5 and g not in N) or "ninguno")]
    (RES / "medida_v5_cartas.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    print("\n".join(lin))
