"""Cuántas palabras de la carta del 21 de julio de 1620 salen enteras de la clave, y cuáles no.

Uso:  python3 -I analisis/contar_carta_152_153.py .
Lee resultados/lectura_152_153_v4.txt (la salida corrida de la tabla v3) y la compara con la lectura propuesta, palabra a palabra, con la
misma función que las otras cuentas (contar_palabras_lib.enteras). Las palabras de los dos signos abiertos van como «?».
Escribe resultados/palabras_152_153_v4.txt."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from contar_palabras_lib import enteras

RES = Path(sys.argv[1]) / "resultados"
L = """us aura entendido como el duque de bauiera a echo una forma de tregua o paz con los ereges de alemania que llaman de la union que
sera de arto ? para la entrada que auia de azer el nueuo exercito de su magestad porque quedando desembarazados de las fuerzas del de
bauiera que son todas las de la liga catolica acudiran a resistir a las de su magestad con que se difficultara la ? mucho mas de lo que
se pensaua i asi se ua mirando en ello desde luego con mucha atencion para resoluer lo que mas conuenga""".split()
T, S = ((RES / "lectura_152_153_v4.txt").read_text(encoding="utf-8").split(m)[1].split("\n")[0]
        for m in ("\ncorrida:\n", "(sin los leídos aparte):\n"))
salen = [w for w in L if w != "?"]
n = enteras(T, salen)[0]
no = [w for i, w in enumerate(salen) if enteras(T, salen[:i] + salen[i + 1:])[0] == n]
m = enteras(S, salen)[0]
lin = [f"carta del 21 de julio de 1620 (vistas 152-153): {len(L)} palabras cifradas",
       f"salen enteras de la clave: {n} ({100 * n / len(L):.1f} %)",
       f"solo con la tabla, sin los signos leídos aparte: {m} ({100 * m / len(L):.1f} %)",
       f"sin leer: {L.count('?')} (22 subrayado, sel)",
       f"leídas, pero con alguna letra corregida: {len(salen) - n}", "corrida: " + T]
(RES / "palabras_152_153_v4.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin)); print("no enteras:", no)
