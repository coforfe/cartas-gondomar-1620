"""Lectura de la copia de la carta del conde de Bucquoy a Spínola del 8 de julio de 1620 (vistas 159-161) con la tabla v3. Es edición, no prueba.

Uso:  python3 -I analisis/leer_carta_bucquoy_1620.py .
Entrena la tabla v3 igual que tabla_gondomar_v3.py (esta carta no entra: no tiene descifrado de la época), lee
resultados/sin_glosa_159_161_consenso.txt y escribe resultados/lectura_159_161_v1.txt: signo a signo con la procedencia, corrida, palabras que
salen enteras (con y sin los signos leídos aparte), acuerdo entre las dos copias y 1000 claves barajadas (semilla 20319159).
"""
import difflib
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap
import alinear_pares_v3 as v3
import calibrar_signos_palabra as cal
from contar_palabras_lib import enteras

ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
SEED = 20319159
VISTOS = {
    "A=": ("de", "dos travesaños; «A», con uno, es h. Regla vista en la carta de Spínola; aquí se cumple en las seis"),
    "y_": ("ll", "«y» es l. Visto en la carta de Spínola"),
    "67_+": ("echa", "67_ es «hecho»; con +, «hecha»: «tan mal hechas» = 67_+ q_, con glosa en la vista 171"),
    "za+": ("camina", "za es «camino»; con +, «camina»: «encaminando» = … za+ v 85, con glosa en la vista 143"),
    "no": ("castigo", "no+ es «castiga»: «castigar» = no+ R, con glosa en la vista 231"),
    "130^": ("nuestro", "130^+ es «nuestra» (vista 83, con glosa); «nuestro señor» = 130^ 413, vista 171 (su glosa no se lee bien)"),
    "130^+": ("nuestra", "«nuestras» = 130^+ q_, con glosa en la vista 83"),
    "142^": ("otro", "«otros» = 142^ q_"),
    "178^t": ("reino", "«aquel Reyno» = … zen y 178^, con glosa en la vista 220. No se sabe qué indica la marca pegada"),
    "PHI": ("dios", "por la frase: «plegue a … que no sea». No está en el artículo ni en nuestros pares (inferido)"),
    "77^x": ("", "marca de principio"),
    "79^x": ("", "marca de principio y de fin"),
    "96^x": ("", "marca de fin"),
    "76^": ("", "marca de principio"),
    "9^x": ("", "sin valor: en medio de «nun-ca» (inferido)"),
    "91^+++": ("", "sin valor: tras «sus» (inferido)"),
    "fan^x": ("", "sin valor (inferido)"),
    "TRI^x": ("", "sin valor: antes de «disinios» (inferido)"),
}
COMO = {"A=": "A", "y_": "y", "178^t": "178^"}       # sin mirar la marca, como se copiaban antes
LEC = {
    "159a": """que nunca acaua de componer i aiustar sus disinios otros no echan a esto su dilacion aunque magestad cesaria de palabra pero por
        persona mui confidente me manda este seguro que todo ira bien pero desto aun no ueo effecto""",
    "159b": """de esa parte de ungria i mientras los de aquel reino estan en su dieta si uiesen prosperar las armas de magestad cesarea pienso
        andarian con la brida en la mano i""",
    "160a": """los socorros que prometen tan a priesa aora se encaminarian con mas tardanca pero a todo damos lugar con la nuestra i plegue a dios
        que no sea con mucho interes i daño""",
    "160b": "por aca traidores pero el castigo que merecen",
    "161a": """la uilla de crems que es nuestro paso del danuuio magestad cesaria quiere que tenga el oio a uiena asta que las cosas tengan
        meior encaminamiento""",
}
art = v3.guia(ROOT)
d = {a + ":" + t: x for a, tt in cal.pares(ROOT).items() for t, x in tt.items()}
d["agosto:177"] = cal.agosto(ROOT)
d.update({"nuevos:" + t: x for t, x in ap.cargar(RES / "pares_v3_nuevos.txt").items()})
t3, _ = v3.entrenar(d, sorted(d))
k = v3.valores(t3)


def limpio(x):
    return x.replace("<", "").replace(">", "").replace("?", "")


def copia(f, letra=None):
    out = {}
    for ln in (RES / f).read_text(encoding="utf-8").splitlines():
        if ln.startswith("C "):
            _, t, *g = ln.split()
            out.setdefault(t, []).extend(x for x in g if x not in (",", "(", ")", "&", "(?", "()", ":", "SIG"))
    return out


def exactas(texto, palabras):
    """Cuántas palabras salen letra por letra en el texto corrido, en orden y sin solaparse, y cuáles no (programación dinámica)."""
    mej = [(0, ())]                                            # mej[c] = (final más temprano con c palabras puestas, índices puestos)
    for i, w in enumerate(palabras):
        for c in range(len(mej) - 1, -1, -1):
            p = texto.find(w, mej[c][0])
            if p >= 0:
                q = (p + len(w), mej[c][1] + (i,))
                if c + 1 == len(mej):
                    mej.append(q)
                elif q[0] < mej[c + 1][0]:
                    mej[c + 1] = q
    si = set(mej[-1][1])
    return len(si), [w for i, w in enumerate(palabras) if i not in si]


con = copia("sin_glosa_159_161_consenso.txt")
lin = ["copia de la carta del conde de Bucquoy a Spínola, 8 de julio de 1620 (vistas 159-161) · "
       f"tabla v3 ({sum(len(x[0]) for x in d.values())} signos de entrenamiento) · edición",
       "(P) nuestros pares; (A) nomenclátor de Rodríguez Gómez; (PA) los dos; (V) leído aparte, con su motivo; · = sin leer"]
corr, solo, cu, n = {}, {}, {"P": 0, "A": 0, "PA": 0, "V": 0, "·": 0}, 0
for t, G in con.items():
    fila = []
    for x in G:
        g = limpio(x)
        n += 1
        s, o = (VISTOS[g][0], "V") if g in VISTOS else (k[g][:2] if g in k else ("·", "·"))
        cu[o] += 1
        corr.setdefault(t, []).append(s)
        h = COMO.get(g, g)
        solo.setdefault(t, []).append("" if g in VISTOS and g not in COMO else (k[h][0] if h in k else "·"))
        fila.append(f"{x}={s or '∅'}({o})")
    lin += ["", t + ":  " + "  ".join(fila)]
lin += ["", f"signos {n}: " + ", ".join(f"{a} {b}" for a, b in cu.items()), "", "corrida:"]
lin += [f"  {t}: " + "".join(c) for t, c in corr.items()]
lin += ["", "palabras que salen letra por letra de la clave, en orden (con los signos leídos aparte / solo con la tabla); entre corchetes, la "
        "cuenta de contar_palabras_lib.enteras, que es la usada en las otras cartas y se queda algo corta:"]
tot = [0, 0, 0, 0, 0]
for t, tx in LEC.items():
    P = tx.split()
    (a, no), (b, nob) = exactas("".join(corr[t]), P), exactas("".join(solo[t]), P)
    ea, eb = enteras("".join(corr[t]), P)[0], enteras("".join(solo[t]), P)[0]
    lin.append(f"  {t}: {len(P)} palabras; {a} / {b} [{ea} / {eb}]; no salen: {', '.join(no) or 'ninguna'} / {', '.join(nob) or 'ninguna'}")
    tot = [u + v for u, v in zip(tot, (len(P), a, b, ea, eb))]
lin.append(f"  en total: {tot[0]} palabras; {tot[1]} ({100 * tot[1] / tot[0]:.1f} %) / {tot[2]} ({100 * tot[2] / tot[0]:.1f} %) "
           f"[{tot[3]} / {tot[4]}]")

rnd = random.Random(SEED)
ks = sorted(k)
vs = [k[g][0] for g in ks]
az = []
for _ in range(1000):
    rnd.shuffle(vs)
    kb = dict(zip(ks, vs))
    az.append(sum(exactas("".join(kb.get(COMO.get(limpio(x), limpio(x)), "") for x in con[t]), LEC[t].split())[0] for t in LEC))
az.sort()
lin.append(f"  1000 claves barajadas, misma cuenta: mediana {az[500]}, p99 {az[989]}, máximo {az[-1]} de {tot[0]}")

lin += ["", "acuerdo entre las dos copias (sin puntuación ni «?»; la v cruzada, que el lector 2 escribe «v+», y la marca «^r» cuentan "
        "como iguales):"]
IG = {"v+": "v", "V": "v", "178^r+": "178^t"}
for v in ("159_161",):
    if not (RES / f"sin_glosa_{v}_lector2.txt").exists():
        continue
    c1, c2 = copia(f"sin_glosa_{v}_lector1.txt"), copia(f"sin_glosa_{v}_lector2.txt")
    x1, x2 = ([IG.get(limpio(g).replace("{", "").replace("}", ""), limpio(g).replace("^r", "^").strip("{}")) for t in sorted(c) for g in c[t]] for c in (c1, c2))
    sm = difflib.SequenceMatcher(None, x1, x2, autojunk=False)
    ig = sum(b.size for b in sm.get_matching_blocks())
    dif = [f"{' '.join(x1[a:b]) or '∅'} / {' '.join(x2[c:e]) or '∅'}" for op, a, b, c, e in sm.get_opcodes() if op != "equal"]
    lin.append(f"  vistas {v}: {ig} iguales de {max(len(x1), len(x2))}; distintos (lector 1 / lector 2): " + ("; ".join(dif) or "ninguno"))
lin += ["", "leídos aparte:"] + [f"  {g} = {s or 'nada'} · {m}" for g, (s, m) in VISTOS.items()]
(RES / "lectura_159_161_v1.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
