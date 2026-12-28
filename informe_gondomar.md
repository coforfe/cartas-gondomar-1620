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

- **Comprobado: la vista 222 es el descifrado de la carta cifrada del Rey a Bedmar (vistas 220-221).** Los trozos en claro de la cifrada están palabra por palabra en la copia. Lo que en la cifrada son números, en la copia es texto: «446.os.g» = Venecianos, «y.10.97.16.g.gen» = la muerte, «83.g.gan.g…22.gan.g» = de estas Flotas. El grupo 446 sale cuatro veces en la cifrada, y «Venecianos» otras cuatro en la copia; «z y 22 gan q» sale tres veces y «Flotas» tres (corregido al transcribir la carta entera: antes decía tres y tres). Una mano posterior anota a lápiz en la 222 «Traducción de la carta n.º 106», el número que lleva la 220.
- **Muy probable (inferido con anclas): la glosa al margen es el descifrado.**
  - En la vista 65, cinco grupos corresponden a «James Magdonel», uno por sílaba. Las comas de la cifra caen donde las de la glosa, y donde la glosa dice «mil y quinientos escudos» la cifra lleva «500».
  - En la vista 73, la glosa sigue la cifra renglón a renglón y continúa la frase en claro.
  - Falta ver que un mismo grupo valga siempre lo mismo.
- **Quizá un solo sistema (inferido).** La cifra con puntos (73, 220) y la cifra sin puntos (65) usan las mismas sílabas (zen, fen, gan, san, car) y el mismo signo «4t».
- Consecuencia: hay muchos pares de cifra y claro de la época. La tabla se puede sacar de una parte de ellos y probar en otra parte apartada y sellada antes.

## Prueba 1 · la tabla de las glosas ¿lee cartas que no se usaron? (preparada 2026-12-27, hecha 2026-12-28)

- Scripts: `analisis/particion_prueba1.py`, `analisis/alinear_pares.py`, `analisis/prueba_tabla_glosas.py`
- Semilla: 20310001
- Orden: `python3 -I analisis/prueba_tabla_glosas.py . calibrar`, después `... comprobar`
- Resultados: `resultados/particion_prueba1.tsv`, `resultados/pares_v1.txt`, `resultados/apartadas_v1.txt`,
  `resultados/prueba1_tabla_glosas_calibracion.txt`, `resultados/prueba1_tabla_glosas_resultado.txt`
- Predicción sellada: commit local c025912, antes de transcribir las vistas apartadas

**Idea.** Los secretarios de la época escribieron al margen el texto en claro. De esos pares cifra-claro se saca la tabla por
alineado (EM), y se mira si la misma tabla lee cartas que no se usaron para sacarla.

**Antes de mirar.**
- Apartadas por sorteo, antes de transcribir nada (commit 682c3eb): vistas 114, 171, 213, 240 y 248.
- Entrenamiento, en el orden del sorteo: 73, 220-221 (con la copia 222), 231, 234 y 219. La 168 no se usa: su glosa está desvaída y
  cortada por el cosido.
- Decisión tomada solo con el entrenamiento: «>» se lee como 7 (en la vista 73 sube lo recuperado del 38 % al 44 %).
- Calibración (comprobado):
  - dejando fuera cada tramo y leyéndolo con la tabla de los demás, se recupera el 49 % de las letras de la glosa;
  - con tablas barajadas, el percentil 99 es el 19 %;
  - control positivo (Quijote cifrado con una tabla del mismo tipo): 90 %.
- Predicción:
  - P1: en las apartadas, lo recuperado supera el percentil 99 de 200 tablas barajadas;
  - P2: llega al 39 %.
  - Lo refuta quedar en el percentil 95 de las barajadas o por debajo.

**Resultado (comprobado).** Se cumplen las dos predicciones.
- Transcripción de las apartadas: primero la cifra (commit 8415ea6), después la glosa (commit 0e39777). Para localizar los bloques se
  miró la vista reducida, y en la 114 un recorte dejó ver parte de la glosa antes de copiar el último renglón de cifra (anotado en el archivo).
- Recuperado agregado en las cinco vistas: **51 %**. Con 200 tablas barajadas, p95 19 % y p99 20 %; p = 0,005, el mínimo posible con
  200 barajados. P1 se cumple; P2 (39 %) también; no se refuta.

| Tramo | Grupos | Recuperado | Grupos conocidos |
|:---:|:---:|:---:|:---:|
| 114a | 80 | 58 % | 95 % |
| 171a | 353 | 51 % | 90 % |
| 171b | 234 | 46 % | 90 % |
| 213a | 80 | 56 % | 93 % |
| 213b | 132 | 47 % | 89 % |
| 240a | 54 | 73 % | 98 % |
| 240b | 72 | 51 % | 85 % |
| 248a | 52 | 42 % | 88 % |

- La tabla da trozos legibles de texto que no se usó para sacarla, por ejemplo en la 171a «que hasta entonces no auia … tomado …
  sobre lo que se auria de», y en la 240a «… el misterio de quererlo …».
- En la 213b la tabla sigue dando texto después de donde acaba la glosa («… del palatino que estan notoria»): la glosa de la época
  parece quedarse corta ahí (inferido; NO VERIFICADO).

**Límite.** La medida cuenta letras de la glosa que salen en orden; la tabla sola no da todavía una lectura limpia (la mitad de las
letras, con huecos y valores equivocados). Lo que muestra es que la tabla sacada de unas cartas
sirve para otras del mismo tomo, y refuerza que las glosas son el descifrado (inferido); para leer las cifras sin glosa hará falta una tabla más completa, con más pares de entrenamiento. Las cartas de Bedmar se leen peor que la del
Rey (vista 231b: 23 %), y puede haber más de una tabla en el tomo (inferido).

## Prueba 2 · ¿la tabla ampliada, leída sin nulos, lee mejor? (preparada y hecha 2026-12-28)

- Scripts: `analisis/particion_prueba2.py`, `analisis/alinear_pares.py`, `analisis/prueba_tabla_ampliada.py`
- Semilla: 20310002
- Orden: `python3 -I analisis/prueba_tabla_ampliada.py . calibrar`, después `... comprobar`
- Resultados: `resultados/particion_prueba2.tsv`, `resultados/pares_v2_nuevos.txt`, `resultados/apartadas_v2.txt`,
  `resultados/prueba2_tabla_ampliada_calibracion.txt`, `resultados/prueba2_tabla_ampliada_resultado.txt`
- Predicción sellada: commit local 8486dec, antes de mirar las vistas apartadas

**Antes de mirar.**
- Apartadas por sorteo, antes de mirarlas (commit f57bc8d): vistas 85, 126, 127, 142 y 143.
- Pares nuevos: vistas 216, 228, 229 y 169, unos 1100 grupos. Con los de la prueba 1, el entrenamiento pasa de 1146 a unos 3300 grupos.
  La mano de la cifra cambia en la 216-229, pero la tabla vieja ya las lee al 55-64 %: es el mismo sistema (inferido).
- Calibración, con los pares nuevos como texto no visto (comprobado):
  - doblar los pares no mejora nada si la tabla se lee como en la prueba 1 (55,1 % → 54,9 %);
  - el tope estaba en la lectura: los grupos frecuentes valen unas veces una letra y otras nada («4t» = l o nulo, «q_» = s o nulo),
    y se leían como nulos. Leyendo cada grupo con su valor no nulo más frecuente: 59 % con la tabla vieja y 64 % con la ampliada.
    Las tablas barajadas, leídas igual, no pasan del 20 %.
- Predicción: P1, la tabla ampliada leída sin nulos supera el p99 de 200 barajadas; P2, recupera al menos 5 puntos más que la tabla
  de la prueba 1 leída como entonces (en la calibración, 8,7). Lo refuta no ganar nada.

**Resultado (comprobado).** Se cumplen las dos predicciones.
- Transcripción: primero la cifra de las cinco vistas (commit b68d190), después la glosa (commit 1c1b274). En la 126 no se copió el
  bloque grande con glosa entre renglones, desvaída; en la 126 y la 142 se vieron de refilón palabras sueltas de la glosa al recortar la
  cifra (anotado en el archivo).
- Recuperado agregado: tabla de la prueba 1, **48 %**; tabla ampliada leída sin nulos, **65 %** (+17 puntos; hacían falta 5).
  Barajadas: p99 24 %; p = 0,005.

| Tramo | Grupos | Tabla de la prueba 1 | Tabla ampliada, sin nulos |
|:---:|:---:|:---:|:---:|
| 85a | 125 | 52 % | 73 % |
| 126a | 46 | 51 % | 79 % |
| 126b | 22 | 34 % | 66 % |
| 126c | 98 | 63 % | 89 % |
| 127a | 45 | 22 % | 29 % |
| 142a | 95 | 59 % | 73 % |
| 143a | 140 | 49 % | 66 % |

- La lectura sale ya casi corrida en texto que no se usó para sacar la tabla. Por ejemplo, en la 126c: «lo qual me confirma la
  sospecha que [h]e tenido de que la corona de [·] no [h]olgara de [u]er destruido al palatino»; en la 142a: «es cosa de temer que se
  ira [de]clarando poco a poco [h]asta [lle]gar a donde otros tales i particularmente uenecianos con el duque de saboia».
- La 127a lee mal (29 %) porque su glosa no le corresponde entera: la cifra de la 126c, al final, da ya el comienzo de esa glosa
  («i si para facilitar … contra los calbinistas i asegurar la posesi[on]»). La glosa de la época va desplazada respecto a la cifra
  entre una hoja y otra (comprobado en este caso).

**Límite.** La medida sigue siendo lo recuperado de la glosa; aún hay huecos y valores equivocados («francia» sale «uno», «exercito»
sale «aenca»). Los grupos de palabra entera vistos pocas veces son los que más fallan.

**Nota histórica (comprobado en la glosa de la vista 216, octubre de 1620).** El remitente dice que allí se ha descifrado un despacho
del conde de Oñate, que «es de creer que se mudara esta cifra en breue», y que alguien, por habilidad, «todas las cifras pondra en claro».
Las cartas posteriores podrían usar otra tabla (inferido; NO VERIFICADO).

## Estado en Cyphersolver

El tomo MSS/18421 no está en su catálogo (comprobado el 2026-12-27). No hemos encontrado ninguna lectura anterior de estas cartas.

## Siguiente paso posible (sin hacer)

1. Hecho: la glosa es el descifrado (ver «Comprobación a tamaño completo»).
2. Si lo es, sacar la tabla de cada sistema de una parte de los pares cifra-glosa. Antes se aparta y se sella otra parte, para la prueba de fuera de muestra.
3. Leer después los pasajes sin glosa con esa tabla.

## Lectura de los bloques sin glosa (2026-12-28; edición, no prueba)

- Se leyó con la tabla completa (todos los pares, 3876 grupos; sin nulos) la cifra sin glosa de las vistas 152 y 177-178. Cifra en
  `resultados/sin_glosa_v1.txt` (commit 36685c4); salida en `resultados/lectura_sin_glosa_v1.txt`; lectura comentada en
  `lectura_sin_glosa.md`.
- El inventario se equivocaba: las vistas 74, 88, 121 y 232 sí tienen glosa al margen.
- **Cotejo con una traducción de la época (comprobado).** La 177-178 es la copia de una carta de Bedmar al Rey del 5 de agosto de
  1620. La misma carta está en claro en la 178 (página derecha) y la 179, con la nota a lápiz «84 traduc…». Se copió después de leer
  la cifra (commit babec2c), sin cambiar la tabla. No es una prueba sellada.
- **Corrección (mismo día).** La tabla completa recuperaba el 74,5 % de la traducción, pero la vista 171 (entrenamiento) lleva la
  segunda mitad de esta carta con la misma cifra (418 grupos en tramos iguales de 4 o más). Con la tabla sin la 171
  (`analisis/cotejar_traduccion_sin171.py`): **70,2 %**; barajadas p99 18,7 %; p = 0,005. La 152 no se parece a ningún par.
- La lectura comentada casa con la salida literal: 96,1 % de sus letras sin corchetes en 177-178, 99,3 % en la 152.
- Tema: los enviados de Jacobo I piden a los Archiduques que el ejército no entre en el Palatinado. Bedmar contesta y nota que
  llaman a Federico «el yerno del Rey».
- La 152 no tiene traducción; su lectura es más dudosa.
