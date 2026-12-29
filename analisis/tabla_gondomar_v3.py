"""Tabla v3 y lectura de la carta de Bedmar del 21 de julio de 1620 (vistas 152-153). Es edición, no prueba.

Uso:  python3 -I analisis/tabla_gondomar_v3.py .
Entrena alinear_pares_v3.py con todos los pares (los de las pruebas 1 y 2, la carta del 5 de agosto y los once de la prueba 3, ya
comprobada) y escribe:
  resultados/tabla_gondomar_v3.tsv        cada signo que sale en nuestros pares, con el valor que le dan los pares. Si el valor solo
                                          viene del nomenclátor impreso de Rodríguez Gómez, se dice «(artículo)» y no se copia.
  resultados/lectura_152_153_v4.txt       la carta, signo a signo, con la procedencia de cada valor, y corrida.
La carta no entra en el entrenamiento: no tiene descifrado de la época.

Signos leídos aparte (VISTOS), con su motivo: el alineador los tenía mezclados con otros por la forma de copiarlos.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap
import alinear_pares_v3 as v3
import calibrar_signos_palabra as cal

ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
VISTOS = {
    "TRI=+": ("ella", "vista 121: «vellaco» = 28 · TRI=+ · 91; vista 109: «en ellas» = 14 v · TRI=+ · q_"),
    "TRI=": ("ello", "vista 121: «en ello» = 14 v · TRI="),
    "TRI'": ("de", "vale «de» en 20 de los usos copiados como v+"),
    "AST": ("era", "vista 121: «quisiera» = zin= fin · AST; «será» = q_ · AST; «veras» = 28 · AST · q_"),
    "137^≡": ("nueuo", "137 = nueva; el signo «≡» pegado cambia la terminación"),
    "zu+": ("catolica", "zu = católico(s) en las vistas 92, 169, 209 y 234; «+» = derivado. Aquí, tras «la liga»"),
    "401": ("sumagestad", "la glosa dice «su Magestad» y el programa separa las dos palabras; en la carta va sin «su» delante"),
    "go": ("aleman", "go · 18 · 13 = «Alemania» en las vistas 83, 108 y 121: «go» es «aleman» y «18 13», «ia»"),
    "8": ("q", "«quiere» = 8 27 18 14 sen (vista 213)"),
    "[tachado]": ("", "tachado por quien escribió"),
}
COMO = {"TRI=+": "v+", "TRI=": "v+", "TRI'": "v+", "137^≡": "137^", "zu+": "zu", "[tachado]": ""}   # como se copiaban antes
ABIERTOS = ("22_", "sel")

art = v3.guia(ROOT)
d = {a + ":" + t: x for a, tt in cal.pares(ROOT).items() for t, x in tt.items()}
d["agosto:177"] = cal.agosto(ROOT)
nuevos = ap.cargar(RES / "pares_v3_nuevos.txt")
d.update({"nuevos:" + t: x for t, x in nuevos.items()})
t3, _ = v3.entrenar(d, sorted(d))
k = v3.valores(t3)
with (RES / "tabla_gondomar_v3.tsv").open("w", encoding="utf-8") as f:
    f.write("signo\ttipo\tvalor\tusos\tvotos\totros\n")
    for g in sorted(t3, key=lambda g: (-sum(t3[g].values()), g)):
        c = t3[g]
        usos = sum(c.values())
        nn = [(s.lstrip("#").replace(" ", ""), m) for s, m in c.most_common() if s]
        s, orig = k[g][0], k[g][1]
        votos = sum(m for x, m in nn if x == s)
        val = s if "P" in orig and s else ("(nulo)" if not s else "(artículo)")
        otros = ", ".join([f"{x}:{m}" for x, m in nn if x != s][:8])
        f.write(f"{g}\t{'palabra' if v3.es_palabra(g) else 'sílaba o letra'}\t{val}\t{usos}\t{votos}\t{otros}\n")

lin = [f"carta de Bedmar a Gondomar, Bruselas, 21 de julio de 1620 (vistas 152-153) · tabla v3 ({sum(len(x[0]) for x in d.values())} "
       "signos de entrenamiento) · edición",
       "(P) nuestros pares; (A) nomenclátor de Rodríguez Gómez; (PA) los dos; (V) leído aparte, con su motivo; · = sin leer", ""]
corr, solo, n, cu = [], [], 0, {"P": 0, "A": 0, "PA": 0, "V": 0, "·": 0}
for ln in (RES / "sin_glosa_v3.txt").read_text(encoding="utf-8").splitlines():
    if not ln.startswith("C "):
        continue
    fila = []
    for x in ln.split()[2:]:
        g = "TRI'" if x == "TRI'" else x.strip("<>").replace("?", "")
        g = {"124^+": "124+^"}.get(g, g)
        n += 1
        if g in ABIERTOS:
            s, o = "·", "·"
        elif g in VISTOS:
            s, o = VISTOS[g][0], "V"
        elif g in k:
            s, o = k[g][0], k[g][1]
        else:
            s, o = "·", "·"
        cu[o] += 1
        corr.append(s)
        solo.append(k[COMO.get(g, g)][0] if g not in ABIERTOS and COMO.get(g, g) in k else "·")
        fila.append(f"{x}={s or '∅'}({o})")
    lin.append("  ".join(fila))
lin += ["", f"signos {n}: " + ", ".join(f"{a} {b}" for a, b in cu.items()), "", "corrida:", "".join(corr), "", "corrida solo con la tabla (sin los leídos aparte):", "".join(solo), "", "leídos aparte:"]
lin += [f"  {g} = {s or 'nada'} · {m}" for g, (s, m) in VISTOS.items()]
(RES / "lectura_152_153_v4.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
