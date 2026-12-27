# Correspondencia del conde de Gondomar, 1620 (BNE, MSS/18421)

## Idea general

Es un tomo de 259 hojas con cartas que recibió Gondomar, embajador en Londres, en 1620. Casi todas vienen de Bruselas, y muchas las firma el marqués de Bedmar. Lo hemos recorrido entero. **Hay cifra en 90 de las 265 vistas.** En unas 47 de ellas se ve texto en claro al margen o entre líneas de la cifra. Parece el descifrado que hizo la secretaría de Gondomar (inferido). Si lo es, la lectura de la época ya existe para buena parte del tomo, y el trabajo útil sería otro: sacar la tabla, comprobarla y leer los pasajes que no se glosaron.

## Cómo se ha hecho (2026-12-27)

- Se descargó el PDF del tomo entero con permiso, desde el visor de la BNE (`datos/PROCEDENCIA.md`).
- `python3 -I analisis/hojas_contacto.py .` hace 30 hojas de contacto, de 3 × 3 vistas cada una (`datos/derivados/hojas_contacto/`, fuera de git).
- Se miraron todas las hojas a ojo, a unos 640 px por vista.
- Resultado: `resultados/inventario_cifra_v1.tsv`, una fila por vista con cifra.

## Lo que hay

| Aspecto de la cifra | Vistas | Con texto al margen |
|:---|:---:|:---:|
| Números separados por puntos («71.83.cu.fen.12…») | 48 | 31 |
| Números mezclados con sílabas («93 fen 15 gan…») | 26 | 11 |
| Bloques que no se distinguen a este tamaño | 16 | 5 |
| **Total** | **90** | **47** |

- **Comprobado** (visto en las hojas de contacto):
  - las 90 vistas tienen líneas de números o signos en medio de texto en claro;
  - las vistas 47 y 135 repiten las tomas 46 y 134;
  - las vistas 1-21 no tienen cifra.
- **Inferido**, a confirmar a tamaño completo:
  - el texto al margen parece la glosa con el descifrado (comprobado después en un caso; ver abajo);
  - la variante «con puntos» va sobre todo en cartas de Bedmar;
  - las etiquetas de la tabla son provisionales: puede que los dos aspectos sean un solo sistema (ver abajo).
- **Pares de cifra y claro.** La vista 220-221 es una carta cifrada de Felipe III a Bedmar («De Madrid a 9 de Julio … Yo el Rey … Juan de Ciriza»). La vista 222 parece su copia en claro («Marqués de Bedmar, pariente, del mi Consejo…») (inferido). Las vistas 177-178 son una «Copia de carta del Marq. de Bedmar … a S. Mag.» casi entera en cifra.
- **NO VERIFICADO:** de quién es cada carta con cifra (solo algunas firmas se leen a este tamaño), y si alguna tabla coincide con `anover1610` o con la cifra privada de Spínola.

## Comprobación a tamaño completo (2026-12-27)

Detalle en `resultados/comprobacion_glosa_v1.txt`.

- **Comprobado: la vista 222 es el descifrado de la carta cifrada del Rey a Bedmar (vistas 220-221).** Los trozos en claro de la cifrada están palabra por palabra en la copia. Lo que en la cifrada son números, en la copia es texto: «446.os.g» = Venecianos, «y.10.97.16.g.gen» = la muerte, «83.g.gan.g…22.gan.g» = de estas Flotas. El grupo 446 sale tres veces en la cifrada, y «Venecianos» otras tres en la copia. La BNE anota a lápiz en la 222 «Traducción de la carta n.º 106», el número que lleva la 220.
- **Muy probable (inferido con anclas): la glosa al margen es el descifrado.**
  - En la vista 65, cinco grupos corresponden a «James Magdonel», uno por sílaba. Las comas de la cifra caen donde las de la glosa, y donde la glosa dice «mil y quinientos escudos» la cifra lleva «500».
  - En la vista 73, la glosa sigue la cifra renglón a renglón y continúa la frase en claro.
  - Falta ver que un mismo grupo valga siempre lo mismo.
- **Quizá un solo sistema (inferido).** La cifra con puntos (73, 220) y la cifra sin puntos (65) usan las mismas sílabas (zen, fen, gan, san, car) y el mismo signo «4t».
- Consecuencia: hay muchos pares de cifra y claro de la época. La tabla se puede sacar de una parte de ellos y probar en otra parte apartada y sellada antes.

## Estado en Cyphersolver

El tomo MSS/18421 no está en su catálogo (comprobado el 2026-12-27). No hemos encontrado ninguna lectura anterior de estas cartas.

## Siguiente paso posible (sin hacer)

1. Hecho: la glosa es el descifrado (ver «Comprobación a tamaño completo»).
2. Si lo es, sacar la tabla de cada sistema de una parte de los pares cifra-glosa. Antes se aparta y se sella otra parte, para la prueba de fuera de muestra.
3. Leer después los pasajes sin glosa con esa tabla.
