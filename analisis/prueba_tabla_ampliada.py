"""Prueba 2: ¿una tabla sacada de más pares glosados lee mejor las vistas que no se usaron?

Uso:  python3 -I analisis/prueba_tabla_ampliada.py . calibrar | comprobar

Tablas (todas con analisis/alinear_pares.py tal como está al sellar):
- T1: solo resultados/pares_v1.txt (la tabla de la prueba 1);
- T3: pares_v1 + apartadas_v1 (las de la prueba 1, ya gastadas) + pares_v2_nuevos (vistas 216, 228, 229, 169).
Apartadas: vistas 85, 126, 127, 142 y 143 (resultados/particion_prueba2.tsv, en git antes de mirarlas). Su cifra y su glosa van en
resultados/apartadas_v2.txt, que se transcribe DESPUÉS de sellar: primero la cifra, después la glosa.
Medida: la de la prueba 1 («recuperado» agregado, pesado por letras de glosa).
Calibración, sin mirar las apartadas: con los pares nuevos como texto no visto, se compara T1 con T2 (pares_v1 + apartadas_v1), para
saber cuánto se gana al añadir unos 1000 grupos de entrenamiento; y se miden 200 tablas barajadas.
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap

SEED = 20310002
N_BARAJADAS = 200
ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
PRE = "prueba2_tabla_ampliada"
FASE = sys.argv[2]
callar = lambda *a: None


def letras(p):
    return len("".join(p))


def leer(tabla, tramos):
    pares = [(ap.comparar(ap.descifrar(G, tabla), P), letras(P)) for G, P in tramos]
    tot = sum(n for _, n in pares)
    return sum(r * n for r, n in pares) / tot


def barajadas(tabla, tramos, semilla):
    r = random.Random(semilla)
    claves, vals = list(tabla), [tabla[g] for g in tabla]
    out = []
    for _ in range(N_BARAJADAS):
        v = vals[:]
        r.shuffle(v)
        out.append(leer(dict(zip(claves, v)), tramos))
    return sorted(out)


def pct(xs, q):
    return xs[min(len(xs) - 1, int(q * len(xs)))]


def tabla(*archivos):
    d = {}
    for a in archivos:
        for t, v in ap.cargar(RES / a).items():
            d[a.split("_")[0] + ":" + t] = v
    tab, _ = ap.entrenar(d, sorted(d), decir=callar)
    return tab, sum(len(v[0]) for v in d.values())


if FASE == "calibrar":
    nuevos = [v for _, v in sorted(ap.cargar(RES / "pares_v2_nuevos.txt").items())]
    t1, n1 = tabla("pares_v1.txt")
    t2, n2 = tabla("pares_v1.txt", "apartadas_v1.txt")
    r1, r2 = leer(t1, nuevos), leer(t2, nuevos)
    bar = barajadas(t2, nuevos, SEED)
    lin = [f"prueba 2 · calibrar · semilla {SEED}",
           f"texto no visto: pares nuevos ({sum(len(g) for g, _ in nuevos)} grupos)",
           f"T1 ({n1} grupos de entrenamiento): recuperado {r1:.3f}",
           f"T2 ({n2} grupos de entrenamiento): recuperado {r2:.3f}; ganancia {r2 - r1:+.3f}",
           f"T2 barajada: p95 {pct(bar, .95):.3f}, p99 {pct(bar, .99):.3f}"]
    print("\n".join(lin), flush=True)
    (RES / f"{PRE}_calibracion.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
    pred = {
        "prueba": 2, "semilla": SEED, "fecha": "2026-12-28",
        "apartadas": [85, 126, 127, 142, 143],
        "tablas": {"T1": "pares_v1.txt", "T3": "pares_v1.txt + apartadas_v1.txt + pares_v2_nuevos.txt"},
        "medida": "recuperado agregado, como en la prueba 1",
        "calibracion": {"T1_en_nuevos": round(r1, 3), "T2_en_nuevos": round(r2, 3), "ganancia_T2_T1": round(r2 - r1, 3),
                        "barajadas_p99": round(pct(bar, .99), 3)},
        "P1": "en las apartadas, T3 supera el percentil 99 de 200 tablas T3 barajadas",
        "P2": "en las apartadas, T3 recupera al menos 0,03 más que T1 (la tabla ampliada lee mejor)",
        "refuta": "T3 no recupera más que T1 en las apartadas: añadir pares no mejora la tabla",
    }
    if not (RES / f"{PRE}_prediccion.json").exists():
        (RES / f"{PRE}_prediccion.json").write_text(json.dumps(pred, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (RES / f"{PRE}_al_registrar.py.txt").write_text(Path(__file__).read_text(encoding="utf-8") + "\n\n# ---- alinear_pares.py ----\n"
                                                      + (Path(__file__).parent / "alinear_pares.py").read_text(encoding="utf-8"), encoding="utf-8")

elif FASE == "comprobar":
    apa = [v for _, v in sorted(ap.cargar(RES / "apartadas_v2.txt").items())]
    nombres = sorted(ap.cargar(RES / "apartadas_v2.txt"))
    t1, _ = tabla("pares_v1.txt")
    t3, n3 = tabla("pares_v1.txt", "apartadas_v1.txt", "pares_v2_nuevos.txt")
    r1, r3 = leer(t1, apa), leer(t3, apa)
    bar = barajadas(t3, apa, SEED + 1)
    p = (1 + sum(b >= r3 for b in bar)) / (1 + len(bar))
    lin = [f"prueba 2 · comprobar · semilla {SEED} · T3 con {n3} grupos de entrenamiento"]
    for t, (G, P) in zip(nombres, apa):
        a, b = ap.descifrar(G, t1), ap.descifrar(G, t3)
        lin += [f"  {t}: T1 {ap.comparar(a, P):.3f}; T3 {ap.comparar(b, P):.3f}; grupos conocidos T3 {sum(g in t3 for g in G) / len(G):.2f}",
                f"    lectura T3: {b}", f"    glosa:      {''.join(P)}"]
    lin += [f"agregado: T1 {r1:.3f}; T3 {r3:.3f}; diferencia {r3 - r1:+.3f}",
            f"T3 barajada: p95 {pct(bar, .95):.3f}, p99 {pct(bar, .99):.3f}; p = {p:.4f}",
            f"P1 (T3 supera el p99 de las barajadas): {'se cumple' if r3 > pct(bar, .99) else 'no se cumple'}",
            f"P2 (T3 ≥ T1 + 0,03): {'se cumple' if r3 >= r1 + 0.03 else 'no se cumple'}",
            f"refuta (T3 ≤ T1): {'sí' if r3 <= r1 else 'no'}"]
    print("\n".join(lin))
    (RES / f"{PRE}_resultado.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
