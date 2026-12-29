"""La cruz detrás de un signo-palabra da la forma en -a: otro/otra, castigo/castiga. Exploración sobre los pares con glosa; no es una prueba sellada.

Uso:  python3 -I analisis/cruz_forma_en_a.py .
Para cada signo con cruz, busca en la glosa del mismo trozo la palabra esperada y escribe el contexto en resultados/cruz_forma_en_a_v1.txt.
La palabra esperada se propuso mirando estos mismos pares (véase informe_gondomar.md).
"""
import re
import sys
from pathlib import Path

RES = Path(sys.argv[1]) / "resultados"
# signos (con las variantes de copia), palabra sin cruz, palabra con cruz, lo que se busca en la glosa
R = [("142+ 142^+", "otro", "otra", "otras"), ("124+^ 124^+", "mucho", "mucha", "mucha"), ("130^+", "nuestro", "nuestra", "nras"),
     ("67_+", "hecho", "hecha", "hechas"), ("427+", "tanto", "tanta", "tanta"), ("gi+", "alguno", "alguna", "alguna"), ("me+", "bueno", "buena", "buena"),
     ("tor+", "dicho", "dicha", "dicha"), ("127+ 127+^", "mismo", "misma", "misma"), ("fo+", "aquello", "aquella", "aquella"),
     ("101_+", "justo", "justa", "[aniy]+[jui]usta"), ("152^+", "puerto", "puerta", "puertas"), ("70_+", "hijo", "hija", "hija"),
     ("no+", "castigo", "castiga", "castigar"), ("za+", "camino", "camina", "encaminando"), ("co+", "aviso", "avisa", "auisa"),
     ("191^+", "remedio", "remedia", "remediar"), ("136+^ 136+", "negocio", "negocia", "negociar"), ("424+", "trato", "trata", "tratando|trate"),
     ("fi+", "año", "aña(-dir)", "añad"), ("72_+", "imperio", "imperia(-l)", "imperial"), ("140+^", "oficio", "oficia(-les)", "officiales")]
# con cruz en los pares y sin encajar en la regla, o sin decidir
NO = [("quir+", "«en la misma conformidad»: la palabra entera, no una forma en -a"), ("ti+", "«se ha començado» = … ti+ 70 13 85: daría «comen», no «coma»"),
      ("da+", "da+ R, donde la glosa dice «gozar de la buena ocasion»; quizá «asir». Sin decidir")]
C, G = {}, {}
for f in ("pares_v1", "pares_v2_nuevos", "pares_v3_nuevos", "apartadas_v1", "apartadas_v2"):
    for ln in (RES / f"{f}.txt").read_text(encoding="utf-8").splitlines():
        if ln[:2] in ("C ", "G "):
            _, t, r = ln.split(" ", 2)
            (C if ln[0] == "C" else G).setdefault(t, []).append(r)
lin = ["La cruz detrás de un signo-palabra: forma en -a. Contexto en la cifra y en la glosa del mismo trozo (pares con glosa).", ""]
sg = tot = si = 0
for s, m, a, p in R:
    fila, ok = [], 0
    for t in sorted(C):
        x = " ".join(C[t]).split()
        g = " ".join(G.get(t, []))
        en = [g[max(0, q.start() - 16):q.end() + 14] for q in re.finditer(p, g, re.I)]
        for i, y in enumerate(x):
            if y.strip("<>?") in s.split():
                ok += bool(en)
                fila.append(f"    {t}: {' '.join(x[max(0, i - 2):i + 3])}  ·  {' // '.join(en[:2]) or 'no está en la glosa copiada'}")
    sg += bool(ok)
    tot += len(fila)
    si += ok
    lin += [f"{s}: {m} → {a} ({ok} de {len(fila)})"] + fila
lin += ["", "No encajan o están sin decidir:"] + [f"  {s}: {m}" for s, m in NO]
lin += ["", f"signos-palabra con cruz: {len(R) + len(NO)}; encajan {len(R)}, no encajan o sin decidir {len(NO)}"]
lin += [f"signos que encajan: {len(R)}; con la palabra en la glosa de su trozo: {sg}; veces: {si} de {tot}",
        "«En la glosa de su trozo» quiere decir que la palabra está en el mismo pasaje, no que se haya comprobado letra a letra el sitio."]
(RES / "cruz_forma_en_a_v1.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin))
