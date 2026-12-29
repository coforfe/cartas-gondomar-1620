"""Lectura de la carta de Spínola a Gondomar del 22 de julio de 1620 (vistas 154-155 y 163) con la tabla v3. Es edición, no prueba.

Uso:  python3 -I analisis/leer_carta_spinola_1620.py .
Entrena la tabla v3 igual que tabla_gondomar_v3.py (esta carta no entra: no tiene descifrado de la época), lee
resultados/sin_glosa_155_163_consenso.txt y escribe resultados/lectura_155_163_v1.txt: signo a signo con la procedencia, corrida, palabras que
salen enteras (con y sin los signos leídos aparte), acuerdo entre las dos copias y 1000 claves barajadas (semilla 20319155).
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
SEED = 20319155
VISTOS = {
    "A=": ("de", "dos travesaños; «A», con uno, es «h». «el duque A= Babiera», «en lo A= Bohemia», «país A= Treueres»"),
    "θ": ("d", "«novedad» = os 29 15 82 θ; «podría» = for θ sin 12. El artículo da el mismo valor"),
    "y_": ("ll", "«y» es l. «llegar», «allí», «hallamos», «allá»: las cuatro veces"),
    "28_": ("uu", "«28» es u. Una sola vez: D 28_ 18 16 fen = «huuiese»"),
    "18^s": ("18", "número que vale por sí mismo: «a los 18 de agosto». Una sola vez (inferido)"),
    "79^x": ("", "marca de principio y de fin de la cifra"),
    "96^x": ("", "marca de principio"),
    "76^++": ("", "marca de principio"),
    "76^+++": ("", "marca de principio"),
    "[rasgo]": ("", "rasgo curvo sin valor seguro; quizá cierre de frase"),
}
COMO = {"A=": "A", "θ": "v+", "y_": "y", "28_": "28", "18^s": "18"}       # sin mirar la marca, como se copiaban antes
LEC = {
    "155a": """confluencia pais de treures a los 18 de agosto que es el tiempo en que acemos cuenta podria llegar alli la gente de italia i quando
        nos allamos en estos terminos i de concierto con el duque de babiera que a la misma sacon que por aca se iciese la entrada en el
        palatinato uuiese el de romper con los protestantes por alla con el exercito que tiene""",
    "155b": "el cuidado en que nos a puesto esta nouedad en ocasion semeiante el duque de babiera dice que asistira al emperador",
    "163a": """en lo de boemia ueremos lo que sera i entretanto es cierto que el exercito de los protestantes que tenian contra el duque de
        babiera se iuntara todo aora al palatinato""",
    "163b": "el duque de babiera con su gente",
    "155c": "non senza mio gran dispiacere",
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
            out.setdefault(t, []).extend(x for x in g if x not in (",", "(", ")", "&", "(?", "()"))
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


con = copia("sin_glosa_155_163_consenso.txt")
lin = ["carta de Spínola a Gondomar, Bruselas, 22 de julio de 1620 (vistas 154-155 y 163), y dos renglones de la copia de la carta del archiduque "
       f"Leopoldo (155c) · tabla v3 ({sum(len(x[0]) for x in d.values())} signos de entrenamiento) · edición",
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
    if t != "155c":
        tot = [u + v for u, v in zip(tot, (len(P), a, b, ea, eb))]
lin.append(f"  carta de Spínola (sin 155c): {tot[0]} palabras; {tot[1]} ({100 * tot[1] / tot[0]:.1f} %) / {tot[2]} ({100 * tot[2] / tot[0]:.1f} %) "
           f"[{tot[3]} / {tot[4]}]")

rnd = random.Random(SEED)
ks = sorted(k)
vs = [k[g][0] for g in ks]
az = []
for _ in range(1000):
    rnd.shuffle(vs)
    kb = dict(zip(ks, vs))
    az.append(sum(exactas("".join(kb.get(COMO.get(limpio(x), limpio(x)), "") for x in con[t]), LEC[t].split())[0] for t in LEC if t != "155c"))
az.sort()
lin.append(f"  1000 claves barajadas, misma cuenta: mediana {az[500]}, p99 {az[989]}, máximo {az[-1]} de {tot[0]}")

lin += ["", "acuerdo entre las dos copias (sin puntuación ni «?»; A y A=, v y v+ y θ, TRI y v^ y v- cuentan como el mismo signo, porque ningún lector "
        "los separó):"]
IG = {"A=": "A", "v+": "v", "V": "v", "TRI": "v^", "172^r": "172^"}
for v in ("155", "163"):
    if not (RES / f"sin_glosa_{v}_lector2.txt").exists():
        continue
    c1, c2 = copia(f"sin_glosa_{v}_lector1.txt"), copia(f"sin_glosa_{v}_lector2.txt")
    x1, x2 = ([IG.get(limpio(g), limpio(g)) for t in sorted(c) for g in c[t]] for c in (c1, c2))
    sm = difflib.SequenceMatcher(None, x1, x2, autojunk=False)
    ig = sum(b.size for b in sm.get_matching_blocks())
    dif = [f"{' '.join(x1[a:b]) or '∅'} / {' '.join(x2[c:e]) or '∅'}" for op, a, b, c, e in sm.get_opcodes() if op != "equal"]
    lin.append(f"  vista {v}: {ig} iguales de {max(len(x1), len(x2))}; distintos (lector 1 / lector 2): " + ("; ".join(dif) or "ninguno"))
lin += ["", "leídos aparte:"] + [f"  {g} = {s or 'nada'} · {m}" for g, (s, m) in VISTOS.items()]
(RES / "lectura_155_163_v1.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
