"""Comprueba que la lectura comentada sale de la clave, cada bloque frente a la salida literal con que se leyó.

Uso:  python3 -I analisis/cotejo_lectura_gondomar_v2.py . lectura_sin_glosa.md [v1|v2|v3]
      (salida de la clave combinada con que se coteja la 152: v1 por omisión; v2 desde el 2026-12-28, con tres «4t» corregidos;
      v3 desde el 2026-12-29: la salida de la tabla v3, resultados/lectura_152_153_v4.txt, con la vista 153)
Igual que cotejo_lectura_gondomar.py, pero la vista 152 se compara con la salida de la clave combinada
(resultados/clave_combinada_v1.txt, apartado «corrida:») y no con la de la tabla de las pruebas 1 y 2. Las vistas 177-178 siguen
con resultados/lectura_sin_glosa_v1.txt. De las citas («> …») se quita lo que va entre corchetes y «…».
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alinear_pares as ap

ROOT = Path(sys.argv[1])
lect = (ROOT / sys.argv[2]).read_text(encoding="utf-8")

corrida, t, prim = {}, None, False
for ln in (ROOT / "resultados/lectura_sin_glosa_v1.txt").read_text(encoding="utf-8").splitlines():
    if re.fullmatch(r"\d+[a-z]", ln.strip()) and not ln.startswith(" "):
        t = ln.strip()
        corrida[t] = ""
    elif ln.startswith("  → ") and t:
        if not prim:
            corrida[t] += ln[4:].replace("·", "")
        prim = not prim
VER = sys.argv[3] if len(sys.argv) > 3 else "v1"
assert VER in ("v1", "v2", "v3")
FUENTE = "lectura_152_153_v4.txt" if VER == "v3" else f"clave_combinada_{VER}.txt"
combinada = (ROOT / "resultados" / FUENTE).read_text(encoding="utf-8").split("\ncorrida:\n")[1].split()[0].replace("·", "")

SALIDA = {"177": ("177a+178a, tabla de las pruebas 1 y 2", corrida["177a"] + corrida["178a"]),
          "152": ("152, " + ("tabla v3" if VER == "v3" else "clave combinada"), combinada)}
for sec in re.split(r"\n## ", lect)[1:]:
    clave = next((k for k in SALIDA if re.search(rf"(vistas?|views?) {k}\b", sec.split("\n")[0].lower())), None)
    if not clave:
        continue
    citas = " ".join(l[1:].strip() for l in sec.splitlines() if l.startswith(">"))
    pal = ap.norm(re.sub(r"\[[^\]]*\]", " ", citas).replace("…", " "))
    nombre, texto = SALIDA[clave]
    print(f"{nombre}: {len(''.join(pal))} letras sin corchetes; en la salida literal {ap.comparar(texto, pal):.1%}")
