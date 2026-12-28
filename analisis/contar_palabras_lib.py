"""La función enteras() de contar_palabras.py, para usarla desde otros programas sin volver a entrenar."""
import difflib


def enteras(texto, palabras):
    g = "".join(palabras)
    pos = []
    for i, w in enumerate(palabras):
        pos += [i] * len(w)
    bloque = [None] * len(g)
    sm = difflib.SequenceMatcher(None, texto, g, autojunk=False)
    for k, b in enumerate(sm.get_matching_blocks()):
        if b.size >= 2:
            for j in range(b.b, b.b + b.size):
                bloque[j] = k
    ini = 0
    n = 0
    for w in palabras:
        bs = bloque[ini:ini + len(w)]
        n += bs[0] is not None and all(x == bs[0] for x in bs)
        ini += len(w)
    return n, len(palabras)
