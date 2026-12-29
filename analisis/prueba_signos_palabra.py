"""Prueba 3: ¿lee mejor la clave del alineador v3 (signos-palabra con palabra entera y el artículo como guía) en vistas nuevas?

Uso:  python3 -I analisis/prueba_signos_palabra.py . calibrar     (solo pares gastados; escribe la calibración)
      python3 -I analisis/prueba_signos_palabra.py . registrar    (cierra las claves y escribe la predicción, antes de mirar nada)
      python3 -I analisis/prueba_signos_palabra.py . comprobar    (con resultados/pares_v3_nuevos.txt, ya transcrito)

Vistas apartadas: las once de reserva del sorteo de la prueba 2 (semilla 20310002) que nadie ha transcrito, en su orden. Se quita una
vista solo si su glosa no se puede leer entera, y eso se decide por su aspecto, sin leer la cifra con ninguna clave.
Claves, todas entrenadas con las 20 vistas gastadas y la carta del 5 de agosto:
  sola       alinear_pares.py (tabla v2)        combinada  artículo donde da valor, tabla v2 donde no (clave_combinada.py)
  v3         alinear_pares_v3.py
Medidas: letras recuperadas y palabras enteras (como en la calibración), y aciertos de los signos-palabra: de los usos de un signo-
palabra cuyo valor tiene 3 letras o más, cuántos tienen su palabra (o un derivado suyo) en la glosa de su tramo; control, 200 repartos
al azar de los mismos valores entre los signos-palabra.
Las claves llevan valores del artículo de Rodríguez Gómez: se guardan en datos/derivados/ (no va a git) y se sella su huella.
"""
import hashlib
import json
import random
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap
import alinear_pares_v3 as v3
import alinear_rapido
import calibrar_signos_palabra as cal

SEED = 20310003
APARTADAS = [188, 83, 215, 132, 108, 225, 233, 241, 209, 230, 203]
ROOT = Path(sys.argv[1])
RES = ROOT / "resultados"
CLAVES = ROOT / "datos/derivados/avisos98/claves_prueba3.json"


def hacer_claves(d):
    art = v3.guia(ROOT)
    t1, _ = alinear_rapido.entrenar(ap, d, sorted(d))
    t3, _ = v3.entrenar(d, sorted(d))
    sola = {}
    for g in sorted(t1):
        nn = [s for s, _ in t1[g].most_common() if s]
        sola[g] = nn[0].lstrip("#").replace(" ", "") if nn else ""
    k3 = v3.valores(t3)
    return {"sola": sola, "combinada": cal.combinada(t1, art), "v3": {g: k3[g][0] for g in k3},
            "v3_origen": {g: k3[g][1] for g in k3}}


def leer(G, k):
    return "".join(k.get(g, "·") for g in G)


def aciertos(items, k, valores=None):
    a = u = 0
    for G, P in items:
        P = set(v3.glosa(P))
        for g in G:
            if v3.es_palabra(g) and g in k and len(k[g]) >= 3:
                w = (valores or k)[g]
                u += 1
                a += w in P or any(v3.parecidas(x, w) for x in sorted(P))
    return a, u


def barajar(k, rnd):
    gs = [g for g in sorted(k) if v3.es_palabra(g) and len(k[g]) >= 3]
    vs = [k[g] for g in gs]
    rnd.shuffle(vs)
    return dict(zip(gs, vs))


def informe(items, claves):
    out = {}
    for nom in ("sola", "combinada", "v3"):
        k = claves[nom]
        r, e, m = cal.medir(lambda G: leer(G, k), items)
        a, u = aciertos(items, k)
        rnd = random.Random(SEED)
        b = sorted(x / max(1, y) for x, y in (aciertos(items, k, barajar(k, rnd)) for _ in range(200)))
        out[nom] = dict(letras=round(r, 3), enteras=e, palabras=m, parte=round(e / m, 3), signos_palabra=u, aciertos=a,
                        parte_aciertos=round(a / max(1, u), 3), azar_p99=round(b[198], 3))
    return out


def pliegue(a):
    datos = cal.pares(ROOT)
    d = {b + ":" + t: x for b in cal.ARCH if b != a for t, x in datos[b].items()}
    d["agosto:177"] = cal.agosto(ROOT)
    if a == "apartadas_v1.txt":
        del d["agosto:177"]            # la vista 171 es otra copia de esa carta
    return a, informe([datos[a][t] for t in sorted(datos[a])], hacer_claves(d))


def escribir(nombre, lin):
    (RES / nombre).write_text("\n".join(lin) + "\n", encoding="utf-8")
    print("\n".join(lin))


def filas(tit, r):
    return [f"{tit}\t{n}\t{x['letras']:.3f}\t{x['enteras']}/{x['palabras']}\t{x['parte']:.3f}\t{x['aciertos']}/{x['signos_palabra']}"
            f"\t{x['parte_aciertos']:.3f}\t{x['azar_p99']:.3f}" for n, x in r.items()]


CAB = "documento\tclave\tletras\tpalabras enteras\tparte\tsignos-palabra acertados\tparte\tazar p99"

if __name__ == "__main__":
    fase = sys.argv[2]
    if fase == "calibrar":
        with ProcessPoolExecutor(4) as ex:
            R = list(ex.map(pliegue, cal.ARCH))
        lin = ["prueba 3 · calibración con pares gastados: cada archivo, con claves que no lo han visto", CAB]
        for a, r in R:
            lin += filas(a.replace(".txt", ""), r)
        escribir("prueba3_signos_palabra_calibracion.txt", lin)
    elif fase == "registrar":
        datos = cal.pares(ROOT)
        d = {b + ":" + t: x for b in cal.ARCH for t, x in datos[b].items()}
        d["agosto:177"] = cal.agosto(ROOT)
        CLAVES.write_text(json.dumps(hacer_claves(d), ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
        pred = {
            "prueba": 3, "semilla": SEED, "fecha": "2026-12-29", "apartadas": APARTADAS,
            "claves_sha256": hashlib.sha256(CLAVES.read_bytes()).hexdigest(),
            "P1": "palabras enteras: la clave v3 supera a la combinada en 5 puntos o más, en el conjunto de las vistas apartadas",
            "P2": "letras recuperadas: la clave v3 supera a la combinada en 0,02 o más",
            "P3": "signos-palabra de la clave v3: aciertan en la mitad de sus usos o más, y por encima del percentil 99 de 200 repartos al azar",
            "refuta": "la clave v3 no saca más palabras enteras que la combinada",
            "exclusion": "una vista se quita solo si su glosa no se puede leer entera, por su aspecto, y se dice cuál y por qué"}
        (RES / "prueba3_signos_palabra_prediccion.json").write_text(json.dumps(pred, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (RES / "prueba3_signos_palabra_al_registrar.py.txt").write_text(
            "\n".join(f"# ===== {f} =====\n" + (ROOT / "analisis" / f).read_text(encoding="utf-8")
                      for f in ("prueba_signos_palabra.py", "alinear_pares_v3.py", "alinear_rapido.py", "calibrar_signos_palabra.py")),
            encoding="utf-8")
        print(json.dumps(pred, ensure_ascii=False, indent=1))
    elif fase == "comprobar":
        pred = json.loads((RES / "prueba3_signos_palabra_prediccion.json").read_text(encoding="utf-8"))
        assert hashlib.sha256(CLAVES.read_bytes()).hexdigest() == pred["claves_sha256"], "las claves no son las selladas"
        v3.guia(ROOT)
        cl = json.loads(CLAVES.read_text(encoding="utf-8"))
        origen = cl.pop("v3_origen")
        nue = ap.cargar(RES / "pares_v3_nuevos.txt")
        lin = [f"prueba 3 · comprobar · {len(nue)} tramos, {sum(len(G) for G, _ in nue.values())} grupos", CAB]
        vistas = sorted({int("".join(c for c in t if c.isdigit())) for t in nue})
        for v in vistas:
            lin += filas(f"vista {v}", informe([nue[t] for t in sorted(nue) if t.startswith(str(v)) and not t[len(str(v))].isdigit()], cl))
        r = informe([nue[t] for t in sorted(nue)], cl)
        lin += filas("todas", r)
        a, c = r["v3"], r["combinada"]
        lin += [f"P1 (palabras enteras, v3 - combinada = {100 * (a['parte'] - c['parte']):+.1f} puntos; hacían falta +5): "
                + ("se cumple" if a["parte"] - c["parte"] >= 0.05 else "no se cumple"),
                f"P2 (letras, v3 - combinada = {a['letras'] - c['letras']:+.3f}; hacía falta +0,02): "
                + ("se cumple" if a["letras"] - c["letras"] >= 0.02 else "no se cumple"),
                f"P3 (signos-palabra, {a['parte_aciertos']:.3f}; hacía falta 0,5 y más que {a['azar_p99']:.3f}): "
                + ("se cumple" if a["parte_aciertos"] >= 0.5 and a["parte_aciertos"] > a["azar_p99"] else "no se cumple"),
                "refuta (v3 no saca más palabras enteras que la combinada): " + ("sí" if a["parte"] <= c["parte"] else "no"),
                "", "lecturas con la clave v3 (salida literal) y glosa:"]
        for t in sorted(nue):
            G, P = nue[t]
            lin += [f"  {t}: {leer(G, cl['v3'])}", f"  {' ' * len(t)}  {''.join(v3.glosa(P))}"]
        escribir("prueba3_signos_palabra_resultado.txt", lin)
