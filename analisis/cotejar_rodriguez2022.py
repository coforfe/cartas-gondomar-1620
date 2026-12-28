"""Coteja nuestra tabla (resultados/tabla_gondomar_v1.tsv, sacada solo de nuestros pares) con el nomenclátor de la «cifra general»
de 1620 que publicó José Luis Rodríguez Gómez en Avisos 28, n.º 98 (2022). Petición de Cyphersolver (issue 4580, 2026-12-28).

Uso:  python3 -I analisis/cotejar_rodriguez2022.py .
Lee datos/derivados/avisos98/nomenclator_rodriguez2022.tsv (copia a mano del artículo; no va a git). Escribe el detalle, entrada
por entrada, en datos/derivados/avisos98/cotejo_detalle.tsv (tampoco va a git, porque reproduce la tabla del artículo) y solo el
recuento en resultados/cotejo_rodriguez2022.txt.
Reglas:
- Se comparan valores normalizados como las glosas (alinear_pares.norm), y c, z y ç se tratan igual.
- Bloque 4 (números de tres cifras): se juntan nuestros grupos N y N^ (el artículo dice que el rasgo encima no distingue nada);
  las formas con «+» (N+, N+^) se cuentan aparte, porque «+» parece marcar plural o derivado.
- «coincide»: mismo valor. «parcial»: en palabras, un valor contiene al otro (3 letras o más), p. ej. emp / emperador.
  «h muda»: el artículo da h y nuestra tabla lo lee sobre todo como nulo (la h inicial se quita al normalizar las glosas).
  En los bloques 5 y 6 (palabras escritas con dos cifras o con letras) basta con 2 letras, porque nuestro alineador solo deja
  valer palabra entera a los números de tres cifras y a esos grupos les da trozos (ti = co de «como»). También es «parcial» si
  comparten las 5 primeras letras (socorre / socorro).
  Si el artículo da dos valores al mismo signo (70 = c y z; 77 = e y be; 178 = infante y reyno), vale cualquiera de los dos.
  «difiere»: otro valor. «no la tenemos»: el grupo no sale en nuestros pares. «notación dudosa»: no está claro qué signo nuestro
  es el del artículo; no entra en el recuento.
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap

ROOT = Path(sys.argv[1])
DER = ROOT / "datos/derivados/avisos98"


def n(s):
    return "".join(ap.norm(s.replace("ç", "c"))).replace("z", "c")


nuestra = {}
for ln in (ROOT / "resultados/tabla_gondomar_v1.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    g, v, us, r, nu, otros = (ln.split("\t") + [""])[:6]
    nuestra[g] = (v, int(float(us)), float(r), float(nu))

todos = defaultdict(set)
for ln in (DER / "nomenclator_rodriguez2022.tsv").read_text(encoding="utf-8").splitlines():
    if ln and not ln.startswith(("#", "bloque")):
        x = ln.split("\t")
        todos[x[2]].add(n(x[3]))

filas, cuenta = [], defaultdict(Counter)
for ln in (DER / "nomenclator_rodriguez2022.tsv").read_text(encoding="utf-8").splitlines():
    if not ln or ln.startswith(("#", "bloque")):
        continue
    b, sa, sn, val, *nota = ln.split("\t")
    nota = nota[0] if nota else ""
    if b == "4":
        cands = [g for g in (sn, sn + "^") if g in nuestra]
    else:
        cands = [sn] if sn in nuestra else []
    mas = [g for g in (sn + "+", sn + "+^") if g in nuestra] if b == "4" else []
    if "dudosa" in nota:
        cat = "notación dudosa"
    elif not cands:
        cat = "no la tenemos"
    else:
        va = n(val)
        alt = todos[sn]
        vs = [(g, n(nuestra[g][0]) if nuestra[g][0] != "(nulo)" else "") for g in cands]
        if val == "h" and any(nuestra[g][3] >= 0.5 for g in cands):
            cat = "h muda"
        elif any(v in alt for _, v in vs):
            cat = "coincide"
        elif b in "456" and any(len(v) >= (2 if b in "56" else 3) and (v in va or va in v) or v[:5] == va[:5] and len(va) >= 5
                                for _, v in vs):
            cat = "parcial"
        else:
            cat = "difiere"
    cuenta[b][cat] += 1
    ours = "; ".join(f"{g}={nuestra[g][0]} ({nuestra[g][1]} usos, respaldo {nuestra[g][2]:.2f})" for g in cands + mas)
    filas.append(f"{b}\t{sa}\t{sn}\t{val}\t{cat}\t{ours}\t{nota}")

(DER / "cotejo_detalle.tsv").write_text("bloque\tsigno_articulo\tsigno_nuestro\tvalor_articulo\tcategoria\tnuestra_tabla\tnota\n"
                                        + "\n".join(filas) + "\n", encoding="utf-8")

# grupos firmes nuestros (3 usos o más, respaldo 0,5 o más) que el artículo no recoge
art = set()
for ln in (DER / "nomenclator_rodriguez2022.tsv").read_text(encoding="utf-8").splitlines():
    if ln and not ln.startswith(("#", "bloque")):
        b, sa, sn, *_ = ln.split("\t")
        art |= {sn, sn + "^"} if b == "4" else {sn}
solo = sorted((g for g, (v, us, r, nu) in nuestra.items() if us >= 3 and r >= 0.5 and g not in art and v != "(nulo)"),
              key=lambda g: -nuestra[g][1])

cats = ["coincide", "parcial", "h muda", "difiere", "no la tenemos", "notación dudosa"]
nombres = {"1": "alfabeto", "2": "silabario (dos letras)", "3": "silabario (tres letras)", "4": "diccionario, números de tres cifras",
           "5": "diccionario, números subrayados", "6": "diccionario, letras"}
lin = ["cotejo con el nomenclátor de Rodríguez Gómez (Avisos 98, 2022) · nuestra tabla: tabla_gondomar_v1.tsv (solo nuestros pares)",
       "bloque\t" + "\t".join(cats) + "\ttotal"]
tot = Counter()
for b in sorted(cuenta):
    tot += cuenta[b]
    lin.append(f"{b} {nombres[b]}\t" + "\t".join(str(cuenta[b][c]) for c in cats) + f"\t{sum(cuenta[b].values())}")
lin.append("total\t" + "\t".join(str(tot[c]) for c in cats) + f"\t{sum(tot.values())}")
comp = tot["coincide"] + tot["parcial"] + tot["h muda"] + tot["difiere"]
lin.append(f"de las {comp} entradas que tenemos y se pueden comparar: coinciden {tot['coincide'] + tot['h muda']}, "
           f"parciales {tot['parcial']}, difieren {tot['difiere']}")
lin.append(f"grupos firmes de nuestra tabla (3 usos o más, respaldo 0,5 o más) que el artículo no recoge: {len(solo)}")
lin.append("  " + ", ".join(f"{g}={nuestra[g][0]}" for g in solo))
(ROOT / "resultados/cotejo_rodriguez2022.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
print("\n--- difieren (detalle local) ---")
print("\n".join(f for f in filas if "\tdifiere\t" in f))
