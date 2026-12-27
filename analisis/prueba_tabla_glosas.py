"""Prueba 1: ¿la tabla sacada de los pares cifra-descifrado de la época lee las vistas apartadas?

Uso:  python3 -I analisis/prueba_tabla_glosas.py . calibrar | comprobar

Datos:
- entrenamiento: todos los tramos de resultados/pares_v1.txt (vistas 73, 220-221, 231, 234, 219; la 168 no se pudo leer);
- apartadas: vistas 114, 171, 213, 240 y 248 (resultados/particion_prueba1.tsv, en git antes de transcribir nada).
  Su cifra y su glosa van en resultados/apartadas_v1.txt, que se transcribe DESPUÉS de sellar la predicción:
  primero la cifra (recortes sin el margen de la glosa), después la glosa.
Medida: «recuperado» = parte de las letras de la glosa que salen, en orden y en trozos de 2+ letras, en el texto que da la
tabla (analisis/alinear_pares.comparar). Se agrega por tramos, pesando por letras de glosa.
Control negativo: 200 tablas con los mismos valores barajados entre grupos.
Control positivo: pasajes del Quijote (primera parte) cifrados con una tabla inventada como la real (mismos valores,
homófonos y nulos), sacada la tabla de las glosas de entrenamiento cifradas igual, y leídos con ella.
«calibrar» usa solo los pares de entrenamiento y el Quijote; escribe la predicción con la regla fijada aquí.
"""
import json
import random
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap

SEED = 20310001
N_BARAJADAS = 200
ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
PRE = "prueba1_tabla_glosas"
FASE = sys.argv[2]
rng = random.Random(SEED)
callar = lambda *a: None


def letras(p):
    return len("".join(p))


def agregado(pares):
    """pares: [(recuperado, letras)] -> media pesada."""
    tot = sum(n for _, n in pares)
    return sum(r * n for r, n in pares) / max(1, tot)


def barajadas(tabla, tramos, n, semilla):
    """Para cada barajado k: recuperado agregado de los tramos [(grupos, palabras)] con la tabla barajada."""
    r = random.Random(semilla)
    claves, vals = list(tabla), [tabla[g] for g in tabla]
    out = []
    for _ in range(n):
        v = vals[:]
        r.shuffle(v)
        t = dict(zip(claves, v))
        out.append(agregado([(ap.comparar(ap.descifrar(G, t), P), letras(P)) for G, P in tramos]))
    return out


def pct(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * len(xs)))]


def cifrar(palabras, inversa, p_nulo, nulos, r):
    """Cifra con la tabla inventada: palabra entera si hay grupo de palabra; si no, trozos (los más largos primero)."""
    out = []
    for w in palabras:
        if "#" + w in inversa:
            out.append(r.choice(inversa["#" + w]))
        else:
            i = 0
            while i < len(w):
                for L in (4, 3, 2, 1):
                    if w[i:i + L] in inversa:
                        out.append(r.choice(inversa[w[i:i + L]]))
                        i += L
                        break
                else:
                    i += 1           # letra sin grupo: se pierde, como haría un secretario con prisa
        if r.random() < p_nulo:
            out.append(r.choice(nulos))
    return out


def quijote(n, largo, r):
    txt = (ROOT / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
    a = txt.find("En un lugar de la Mancha")
    b = txt.find("SEGUNDA PARTE DEL INGENIOSO")
    ws = ap.norm(txt[a:b])
    out = []
    for _ in range(n):
        i = r.randrange(0, len(ws) - 200)
        p, j = [], i
        while letras(p) < largo:
            p.append(ws[j])
            j += 1
        out.append(p)
    return out


datos = ap.cargar(RES / "pares_v1.txt")
ENT = sorted(datos)

if FASE == "calibrar":
    lin = [f"prueba 1 · calibrar · semilla {SEED} · tramos de entrenamiento {len(ENT)} · grupos {sum(len(datos[t][0]) for t in ENT)}"]
    # 1) dejar uno fuera, con datos reales de entrenamiento
    loo, loo_bar = [], defaultdict(list)
    for k, t in enumerate(ENT):
        tab, _ = ap.entrenar(datos, [x for x in ENT if x != t], decir=callar)
        G, P = datos[t]
        r = ap.comparar(ap.descifrar(G, tab), P)
        bar = barajadas(tab, [(G, P)], N_BARAJADAS, SEED + k)
        loo.append((r, letras(P)))
        for i, b in enumerate(bar):
            loo_bar[i].append((b, letras(P)))
        lin.append(f"  fuera {t:5s}: recuperado {r:.3f}; barajadas p95 {pct(bar, .95):.3f}, máx {max(bar):.3f}")
        print(lin[-1], flush=True)
    loo_ag = agregado(loo)
    loo_bar_ag = [agregado(v) for v in loo_bar.values()]
    lin.append(f"dejar uno fuera, agregado: {loo_ag:.3f}; barajadas p95 {pct(loo_bar_ag, .95):.3f}, p99 {pct(loo_bar_ag, .99):.3f}")
    # 2) control positivo: tabla inventada como la real
    tab, _ = ap.entrenar(datos, ENT, decir=callar)
    top = {g: c.most_common(1)[0][0] for g, c in tab.items()}
    inv = defaultdict(list)
    for g, v in sorted(top.items()):
        if v:
            inv[v.replace(" ", "")].append(g)
    nulos = sorted(g for g, v in top.items() if not v) or ["D"]
    tot = sum(sum(c.values()) for c in tab.values())
    p_nulo = sum(c.get("", 0) for c in tab.values()) / tot
    sint = {f"s{t}": (cifrar(datos[t][1], inv, p_nulo, nulos, rng), datos[t][1]) for t in ENT}
    tab_s, _ = ap.entrenar(sint, sorted(sint), decir=callar)
    pas = quijote(5, 300, rng)
    prueba_s = [(cifrar(p, inv, p_nulo, nulos, rng), p) for p in pas]
    pos = agregado([(ap.comparar(ap.descifrar(G, tab_s), P), letras(P)) for G, P in prueba_s])
    pos_bar = barajadas(tab_s, prueba_s, N_BARAJADAS, SEED + 999)
    lin.append(f"control positivo (Quijote, tabla inventada como la real; nulos {p_nulo:.3f}): recuperado {pos:.3f}; "
               f"barajadas p95 {pct(pos_bar, .95):.3f}, p99 {pct(pos_bar, .99):.3f}")
    print("\n".join(lin[-2:]), flush=True)
    (RES / f"{PRE}_calibracion.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    pred = {
        "prueba": 1, "semilla": SEED, "fecha": "2026-12-27",
        "entrenamiento": ENT, "apartadas": [114, 171, 213, 240, 248],
        "medida": "recuperado agregado (letras de la glosa que salen en orden, en trozos de 2+ letras, en la lectura con la tabla), pesado por letras",
        "calibracion": {"dejar_uno_fuera": round(loo_ag, 3), "dejar_uno_fuera_barajadas_p99": round(pct(loo_bar_ag, .99), 3),
                        "control_positivo": round(pos, 3), "control_positivo_barajadas_p99": round(pct(pos_bar, .99), 3)},
        "P1": "en las apartadas, el recuperado agregado supera el percentil 99 de 200 tablas barajadas (p < 0,01)",
        "P2": f"en las apartadas, el recuperado agregado llega a {round(loo_ag - 0.10, 3)} (dejar uno fuera menos 0,10)",
        "refuta": "recuperado agregado por debajo o igual al percentil 95 de las barajadas: la tabla no lee texto nuevo",
        "nota": "la tabla se saca de todo el entrenamiento con analisis/alinear_pares.py tal como está al sellar",
    }
    if not (RES / f"{PRE}_prediccion.json").exists():
        (RES / f"{PRE}_prediccion.json").write_text(json.dumps(pred, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (RES / f"{PRE}_al_registrar.py.txt").write_text(Path(__file__).read_text(encoding="utf-8") + "\n\n# ---- alinear_pares.py ----\n"
                                                      + (Path(__file__).parent / "alinear_pares.py").read_text(encoding="utf-8"), encoding="utf-8")

elif FASE == "comprobar":
    pred = json.loads((RES / f"{PRE}_prediccion.json").read_text(encoding="utf-8"))
    apa = ap.cargar(RES / "apartadas_v1.txt")
    tab, _ = ap.entrenar(datos, ENT, decir=callar)
    tramos = [apa[t] for t in sorted(apa)]
    lin = [f"prueba 1 · comprobar · semilla {SEED} · tramos apartados {len(apa)}"]
    pares = []
    for t in sorted(apa):
        G, P = apa[t]
        txt = ap.descifrar(G, tab)
        r = ap.comparar(txt, P)
        cub = sum(g in tab for g in G) / len(G)
        pares.append((r, letras(P)))
        lin += [f"  {t}: recuperado {r:.3f}; grupos conocidos {cub:.2f}", f"    lectura: {txt}", f"    glosa:   {''.join(P)}"]
    ag = agregado(pares)
    bar = barajadas(tab, tramos, N_BARAJADAS, SEED + 2000)
    p = (1 + sum(b >= ag for b in bar)) / (1 + len(bar))
    umbral = float(re.search(r"llega a ([\d.]+)", pred["P2"]).group(1))
    lin += [f"agregado {ag:.3f}; barajadas p95 {pct(bar, .95):.3f}, p99 {pct(bar, .99):.3f}; p = {p:.4f}",
            f"P1 (supera el p99 de las barajadas): {'se cumple' if ag > pct(bar, .99) else 'no se cumple'}",
            f"P2 (llega a {umbral}): {'se cumple' if ag >= umbral else 'no se cumple'}",
            f"refuta (≤ p95 de las barajadas): {'sí' if ag <= pct(bar, .95) else 'no'}"]
    print("\n".join(lin))
    (RES / f"{PRE}_resultado.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
