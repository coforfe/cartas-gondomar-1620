"""Recortes de cada «A» del tomo para la prueba 4: pequeños, barajados y sin contexto, para dos lectores a ciegas.
Uso: python3 -I analisis/recortes_dos_a.py . [carpeta de salida para las hojas]
Escribe resultados/prueba4_dos_a_recortes.tsv (id, tramo, orden, clase) y prueba4_dos_a_sitios.tsv (vista y centro del recorte)."""
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

R = Path(sys.argv[1])
SAL = Path(sys.argv[2]) if len(sys.argv) > 2 else None
P = {  # tramo: vista y centros (x, y) en la foto original, en el orden del texto
 "pares_v1.txt:73a": (73, [(3265, 1365), (3557, 1755), (2997, 2000), (2490, 2140)]),
 "pares_v1.txt:231a": (231, [(765, 681), (1150, 856)]), "pares_v1.txt:231b": (231, [(1090, 934)]),
 "pares_v1.txt:219a": (219, [(3055, 2052), (3310, 2137), (2510, 2222)]),
 "pares_v2_nuevos.txt:216a": (216, [(1630, 266), (1100, 726), (1745, 928), (1475, 1121)]),
 "pares_v2_nuevos.txt:216b": (216, [(1815, 1958), (900, 2141), (1220, 2231), (1115, 2316)]),
 "pares_v2_nuevos.txt:228a": (228, [(3265, 1731), (2865, 1904)]), "pares_v2_nuevos.txt:228b": (228, [(2975, 2414)]),
 "pares_v2_nuevos.txt:229a": (229, [(1045, 212), (830, 307)]),
 "pares_v2_nuevos.txt:169a": (169, [(862, 231), (1305, 211), (1745, 450), (1430, 1151), (965, 1648), (1222, 1826), (525, 1948), (1110, 2236), (1030, 2411)]),
 "pares_v3_nuevos.txt:188a": (188, [(3152, 1582), (3540, 1577)]), "pares_v3_nuevos.txt:83a": (83, [(2945, 1285), (3275, 2060)]),
 "pares_v3_nuevos.txt:215a": (215, [(2375, 1366), (3055, 1541), (2710, 1821)]), "pares_v3_nuevos.txt:132a": (132, [(2455, 1495), (2645, 1920), (3280, 1890)]),
 "pares_v3_nuevos.txt:108a": (108, [(3290, 1465), (2960, 2050), (3225, 2045), (2940, 2470)]),
 "pares_v3_nuevos.txt:233a": (233, [(1100, 1097), (1348, 1092), (1405, 1607)]), "pares_v3_nuevos.txt:241a": (241, [(1395, 2103)]),
 "pares_v3_nuevos.txt:230b": (230, [(2740, 2012), (2855, 2177)]), "pares_v3_nuevos.txt:203a": (203, [(2765, 1648)]),
 "pares_v3_nuevos.txt:203b": (203, [(3305, 1816), (3512, 1906)]),
 "apartadas_v1.txt:171a": (171, [(1045, 1026), (1220, 1191), (970, 1291), (1435, 1276), (665, 1591), (830, 1671), (1540, 1936)]),
 "apartadas_v1.txt:213b": (213, [(2695, 1701), (3395, 1976)]), "apartadas_v1.txt:240a": (240, [(2675, 1438)]),
 "apartadas_v2.txt:126a": (126, [(1575, 1920), (642, 2117)]), "apartadas_v2.txt:126c": (126, [(2650, 2145), (3560, 2145), (2940, 2340), (3355, 2340)]),
 "apartadas_v2.txt:142a": (142, [(3095, 1895)]),
 "agosto:177": (177, [(3055, 581), (2720, 1066), (3435, 1046), (3632, 1447), (2380, 1582), (2440, 2281), (2270, 2481), (3170, 2471), (2268, 2571)]),
}
P178 = [(338, 422), (1760, 387), (1810, 682)]            # siguen al trozo 177, órdenes 10 a 12
S = {"152a": (152, [(3375, 1950), (2865, 2122), (2710, 2217)])}
C = {  # controles: forma ya conocida, de los consensos de las cartas de Spínola y de Bucquoy
 "155a": (155, [(755, 398, 2), (1740, 381, 2), (1860, 480, 1), (740, 731, 1), (1023, 821, 2), (1760, 986, 1), (1625, 1322, 1)]), "155b": (155, [(1280, 2165, 1)]),
 "163a": (163, [(2801, 207, 2)]), "163b": (163, [(2935, 1393, 2)]), "159a": (159, [(3495, 916, 2), (3090, 1171, 2)]),
 "159b": (159, [(2778, 1886, 2), (3030, 1981, 2)]), "160a": (160, [(1605, 288, 1)]), "161a": (161, [(1315, 817, 2)]),
}
T = [(v, x, y, t, i, "A") for t, (v, c) in P.items() for i, (x, y) in enumerate(c, 1)]
T += [(178, x, y, "agosto:177", i, "A") for i, (x, y) in enumerate(P178, 10)]
T += [(v, x, y, t, i, "S") for t, (v, c) in S.items() for i, (x, y) in enumerate(c, 1)]
T += [(v, x, y, t, i, f"C{f}") for t, (v, c) in C.items() for i, (x, y, f) in enumerate(c, 1)]
orden = sorted(T)
random.Random(20280004).shuffle(orden)
ids = [f"r{n:03d}" for n in range(1, len(orden) + 1)]
(R / "resultados/prueba4_dos_a_recortes.tsv").write_text("# id\ttramo\torden\tclase\n" + "".join(f"{i}\t{t[3]}\t{t[4]}\t{t[5]}\n" for i, t in zip(ids, orden)), encoding="utf-8")
(R / "resultados/prueba4_dos_a_sitios.tsv").write_text("# id\tvista\tx\ty\n" + "".join(f"{i}\t{t[0]}\t{t[1]}\t{t[2]}\n" for i, t in zip(ids, orden)), encoding="utf-8")
print(len(T), {c: sum(t[5] == c for t in T) for c in sorted({t[5] for t in T})})
if SAL:
    SAL.mkdir(parents=True, exist_ok=True)
    ims, F = {}, ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 24)
    CX, CY, K = 75, 62, 2.8
    w, h = int(2 * CX * K), int(2 * CY * K)
    for n in range(0, len(orden), 9):
        o = Image.new("RGB", (3 * (w + 10), 3 * (h + 40)), "white")
        d = ImageDraw.Draw(o)
        for j, (i, t) in enumerate(list(zip(ids, orden))[n:n + 9]):
            if t[0] not in ims:
                ims[t[0]] = Image.open(R / f"datos/derivados/vistas/vista_{t[0]:03d}.jpeg").convert("RGB")
            c = ims[t[0]].crop((t[1] - CX, t[2] - CY, t[1] + CX, t[2] + CY)).resize((w, h), Image.LANCZOS)
            x, y = j % 3 * (w + 10), j // 3 * (h + 40)
            o.paste(c, (x, y + 32))
            d.text((x + 6, y + 3), i, fill="black", font=F)
        o.save(SAL / f"hoja_{n // 9 + 1:02d}.png")
