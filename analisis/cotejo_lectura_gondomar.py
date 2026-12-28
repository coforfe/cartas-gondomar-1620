"""Comprueba que la lectura comentada sale de la tabla: qué parte de sus letras sin corchetes está, en orden, en la salida literal.

Uso:  python3 -I analisis/cotejo_lectura_gondomar.py . lectura_sin_glosa.md resultados/lectura_sin_glosa_v1.txt
Toma de la lectura las citas («> …») de cada apartado que nombra un tramo («vistas 177 y 178» → 177a y 178a; «vista 152» → 152a),
quita lo que va entre corchetes y «…», y mide con alinear_pares.comparar (bloques de 2 letras o más) frente a la salida corrida.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap

ROOT = Path(sys.argv[1])
lect = (ROOT / sys.argv[2]).read_text(encoding="utf-8")
sal = (ROOT / sys.argv[3]).read_text(encoding="utf-8").splitlines()

corrida, t, prim = {}, None, False
for ln in sal:
    if re.fullmatch(r"\d+[a-z]", ln.strip()) and not ln.startswith(" "):
        t = ln.strip()
        corrida[t] = ""
    elif ln.startswith("  → ") and t:
        if not prim:
            corrida[t] += ln[4:].replace("·", "")
        prim = not prim
TRAMOS = {"177": ["177a", "178a"], "152": ["152a"]}
out = []
for sec in re.split(r"\n## ", lect)[1:]:
    clave = next((k for k in TRAMOS if f"vista {k}" in sec.lower() or f"vistas {k}" in sec.lower()), None)
    if not clave:
        continue
    citas = " ".join(l[1:].strip() for l in sec.splitlines() if l.startswith(">"))
    limpio = re.sub(r"\[[^\]]*\]", " ", citas).replace("…", " ")
    pal = ap.norm(limpio)
    texto = "".join(corrida[x] for x in TRAMOS[clave])
    r = ap.comparar(texto, pal)
    out.append(f"{'+'.join(TRAMOS[clave])}: {len(''.join(pal))} letras sin corchetes; en la salida literal {r:.1%}")
print("\n".join(out))
