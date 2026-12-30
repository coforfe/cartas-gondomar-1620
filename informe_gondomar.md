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

## Prueba 3 · ¿leen mejor los signos-palabra alineados de nuevo? (preparada y hecha 2026-12-29)

- Scripts: `analisis/alinear_pares_v3.py`, `analisis/alinear_rapido.py`, `analisis/calibrar_signos_palabra.py`, `analisis/prueba_signos_palabra.py`
- Semilla: 20310003
- Orden: `python3 -I analisis/prueba_signos_palabra.py . calibrar`, después `... registrar` y `... comprobar`
- Resultados: `resultados/calibracion_signos_palabra.txt`, `resultados/pares_v3_nuevos.txt`,
  `resultados/prueba3_signos_palabra_calibracion.txt`, `resultados/prueba3_signos_palabra_resultado.txt`
- Predicción sellada: commit local da30514, antes de copiar las vistas apartadas; las copias, en el commit 01cd48b, antes de medir

**De dónde sale.** Cyphersolver (issue 4580, 29 de diciembre) señaló que los signos que valen palabras se podían alinear otra vez con el
artículo de Rodríguez Gómez delante.

**Antes de mirar.**
- Qué cambia en el alineador. Pueden valer una palabra entera, además de los números de tres cifras, los números subrayados y los grupos de
  letras que el artículo no da como sílaba. El valor del artículo empieza con ventaja, pero si nuestros pares dicen otra cosa ganan los
  pares. «A» y «D» empiezan valiendo nada (la h). «V.S.» cuenta como una palabra.
- Apartadas: las once vistas de reserva del sorteo de la prueba 2, que nadie había copiado: 188, 83, 215, 132, 108, 225, 233, 241, 209, 230 y 203.
- Calibración con pares ya gastados, cada archivo leído con claves que no lo han visto: 74 % de palabras enteras en las 20 vistas con glosa
  (63 % con la clave combinada de antes; 54 % con nuestra tabla sola) y 71 % en la carta del 5 de agosto (62 % y 57 %).
- Predicción: P1, 5 puntos más de palabras enteras que la clave combinada; P2, 0,02 más de letras; P3, los signos-palabra aciertan en la mitad de
  sus usos o más y por encima del azar. Lo refuta no sacar más palabras enteras que la combinada.
- Las claves cerradas llevan valores del artículo, que es de su autor: no se publican. Se selló su huella (SHA-256).

**Resultado (comprobado).** Se cumplen las tres predicciones. Once vistas, 15 tramos, 2002 signos; ninguna vista excluida.

| Clave | Letras | Palabras enteras | Signos-palabra acertados | Azar (p99) |
|:---:|:---:|:---:|:---:|:---:|
| Nuestra tabla sola (v2) | 0,773 | 577 de 838 (68,9 %) | 46 de 91 (51 %) | 21 % |
| Combinada (artículo y tabla v2) | 0,826 | 591 de 838 (70,5 %) | 82 de 127 (65 %) | 17 % |
| **v3** | **0,872** | **674 de 838 (80,4 %)** | **100 de 132 (76 %)** | 17 % |

- La v3 saca más palabras enteras que la combinada en las once vistas, una por una: de 73 % (vista 241) a 89 % (vista 132).
- En la vista 233 sale el signo 420 con su glosa: «la continuación de la tregua».

**Límite.**
- Tres lectores independientes, modelos de Claude, copiaron la cifra antes que la glosa. En las vistas reducidas del principio se leía ya parte de la
  glosa; lo dicen ellos mismos. No conocían ni las claves ni la predicción.
- Los lectores no escriben igual algunos signos (formas de la v, la x pequeña sobre el 88). No se unificó: un signo que la clave no conoce cuenta
  como no leído para las tres claves.
- La glosa de la 132 sigue en la 133, y la cifra de la 230 sigue en otra hoja: ahí faltan palabras para todas las claves.


## Prueba 4 · ¿son dos los signos «A» en todo el tomo? (preparada y hecha 2026-12-29)

- Scripts: `analisis/prueba_dos_a.py`, `analisis/recortes_dos_a.py`; después, `analisis/a_es_h.py`
- Semilla: 20280004
- Orden: `python3 -I analisis/prueba_dos_a.py . calibrar`, después `python3 -I analisis/recortes_dos_a.py . <carpeta>` y `... comprobar`
- Resultados: `resultados/prueba4_dos_a_calibracion.txt`, `..._recortes.tsv`, `..._sitios.tsv`, `..._formas_lector1.tsv`, `..._formas_lector2.tsv`,
  `..._resultado.txt`; `resultados/a_es_h_v1.txt`
- Predicción sellada: commit local d9bb356, antes de ampliar ninguna «A» de las cartas con glosa

**De dónde sale.** En las cartas de Spínola y de Bucquoy la «A» con un travesaño vale *h* y con dos, *de* (16 de 16). En las demás copias estaban mezcladas.

**Antes de mirar.**
- Son 84 «A» con glosa. Para cada una se mide si la glosa pide «de» en ese sitio, leyendo la vista con una tabla que no la ha visto. Solo lo pide con claridad
  en dos: las «A» tercera y cuarta de la vista 169.
- Control positivo: los 83 (= *de*), tratados como desconocidos, se reconocen en 213 de 238 sitios. Control negativo: un signo inventado, 13 de 576.
- Dos lectores que solo ven recortes barajados cuentan los travesaños: las 84, tres de la vista 152 (sin glosa) y 16 de forma ya conocida.
- Predicción: esas dos llevan dos travesaños, y como mucho 4 de las otras 82. No se evalúa si fallan más de 2 de los 16 controles o quedan más de 12 dudosas.

**Resultado (comprobado).** Superada.
- Los lectores coinciden en las 103. Controles, 16 de 16. Ninguna dudosa.
- Las dos de la vista 169 llevan dos travesaños. De las otras 82, una: la segunda de la vista 231. Con las formas barajadas 10000 veces, p = 0,0001.

**Visto después** (no estaba en la predicción).
- **La de la vista 231 también es *de*.** Nuestra copia repartió mal la glosa: los tres últimos renglones de 231a son el principio de 231b. El renglón dice «la
  composición del Monferrato con el Duque de Saboya». Con glosa, 3 de 3.
- **La «A» final del primer renglón de 216b es una «H»** (= c): «la declaración». Error de copia, visto en la foto y en la glosa.
- **La de un travesaño es *h*.** Comparando con la glosa sin quitarle la h, cae sobre una «h» en 59 de 81 sitios; una «h» puesta al azar, en 10 de 576. En los otros
  22, uno es la «H» y los demás son palabras con h que la glosa escribe sin ella o con g (*auer*, *aora*, *agora*, *alla*, *boemia*, *Aya*) o que tenían mal repartida
  la glosa (mirados uno a uno; inferido).

**Límite.** Solo entran las vistas copiadas, 40 de las 90 con cifra. Los dos lectores son modelos de Claude y pueden compartir errores. En la vista 231 el segundo travesaño cae sobre una mancha; es el más dudoso, y lo dijeron
los dos.

## La tabla v4 (2026-12-29; edición, no prueba)

- `analisis/alinear_pares_v4.py` y `analisis/tabla_gondomar_v4.py` → `resultados/tabla_gondomar_v4.tsv` y `resultados/medida_v4_cartas.txt`. Repetida, sale igual.
- **Pares corregidos:** las dos «A» separadas, la glosa de la vista 231 bien repartida y la «H» de la 216. Las copias no se tocan; los cambios están en el programa.
- **Tres reglas de lectura:** la cruz da la forma en *-a* (la v3 suponía un plural); la *-s* final es de «q_» cuando «q_» viene detrás; si dos valores empatan, gana el que
  mejor casa con la glosa sitio a sitio (*es* = *ne* en 31 de 32).
- **Signos añadidos** de las cartas sin glosa, con el origen en su columna.
- **Valores nuevos de la glosa:** *tre* = Duque de Saboya (vistas 230 y 231) y *tri* = Duque de Mantua (231). No están en el artículo.
- **Medida** (`analisis/medir_v3_v4.py` → `resultados/medida_v3_v4.txt`). Cada vista con glosa, leída con tablas que no la han visto: de 2129 a 2174 palabras enteras de 2843
  (74,9 % y 76,5 %) y de 85,1 % a 86,3 % de las letras. Mejora en 22 tramos, empeora en 1 y queda igual en 25. Separar las «A» no cambia la cuenta; la cruz da 24 palabras
  más, el plural 2 y el desempate 19. Las reglas se vieron en estos mismos pares: no es una prueba.
- **En las tres cartas sin glosa**, sin usar los signos sacados solo de la propia carta: 352 de 364 palabras; con la v3, 327; con todos, 357.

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

## Respuesta a Cyphersolver, issue 4580 (2026-12-28)

El 2026-12-28 Dbourdeau pidió cuatro cosas: cotejar la tabla con una clave impresa, corregirla con la carta del 5 de agosto, contar
palabras enteras por documento y dar una lectura con palabras separadas de la vista 152.

### 1. La clave impresa: es la misma cifra (comprobado)

- José Luis Rodríguez Gómez reconstruyó el nomenclátor de la «cifra general» de 1620 a partir de una carta del conde de Oñate al
  archiduque Alberto (Viena, 28-VI-1620; Real Biblioteca, II/2209, doc. 69): *Avisos. Noticias de la Real Biblioteca* 28, n.º 98
  (2022), pp. 6-8. La web de la revista frena la lectura automática; la persona usuaria bajó el PDF con su navegador
  (`datos/PROCEDENCIA.md`).
- Se copió a mano su nomenclátor (246 entradas, en seis bloques; no va a git) y se cotejó con nuestra tabla v1, que sale solo de
  nuestros pares (`analisis/cotejar_rodriguez2022.py`, recuento en `resultados/cotejo_rodriguez2022.txt`):

| Bloque del artículo | Coinciden | Parciales | Difieren | No los tenemos | Notación dudosa |
|:---|:---:|:---:|:---:|:---:|:---:|
| 1 · alfabeto | 32 | 0 | 10 | 4 | 4 |
| 2 · sílabas de dos letras | 24 | 0 | 3 | 0 | 1 |
| 3 · sílabas de tres letras | 32 | 0 | 1 | 1 | 1 |
| 4 · palabras, números de tres cifras | 18 | 11 | 16 | 24 | 0 |
| 5 · palabras, números subrayados | 0 | 4 | 9 | 12 | 0 |
| 6 · palabras, grupos de letras | 0 | 12 | 13 | 14 | 0 |
| **Total** | **106** | **27** | **52** | **55** | **6** |

  En el alfabeto, «coinciden» incluye las dos «h» (A y D), que nuestra tabla da como nulas porque la h inicial se quita al
  normalizar las glosas.
- **Es la misma cifra.** En el alfabeto y las sílabas coinciden 88 de 102 valores comparables.
- **Por qué difieren las palabras (inferido).** Nuestro alineador solo deja valer palabra entera a los números de tres cifras.
  A los números subrayados y a los grupos de letras, que en el artículo son palabras (ze = carta, gos = emperador), les da trozos
  (ze = «cart», gos = «emp»). Muchas palabras salen una o dos veces en nuestros pares.
- **Diferencias firmes** (3 usos o más y respaldo 0,5 o más en nuestra tabla): 22 = o (artículo a; 41 usos), zin = que
  (artículo qui; 83 usos), 77 = ue (artículo e y be; 13 usos), ca = en (artículo «aviendo»; 3 usos), ge = a (artículo «allí»; 3
  usos). Pueden ser errores de una de las dos tablas o variantes de la misma cifra general: NO VERIFICADO.
- **Lo que nuestra tabla añade** (firmes, no están en el artículo): 24 = o, 28 = u, v+ = de, R = r, sir = fi, sul = dor, 402 = su,
  419 = Saboya, 23 subrayado = Francia, entre otros (14 en total).
- Consecuencia: la tabla no es nuestra; es la del artículo, ampliada y corregida con los pares del tomo. Se cita siempre.

### 2. Corrección de la tabla con la carta del 5 de agosto (edición)

- Tabla v2 (`analisis/tabla_gondomar_v2.py`, `resultados/tabla_gondomar_v2.tsv`): la v1 más la cifra de 177-178 con su traducción
  de la época como un par más. La vista 152 queda fuera. La v1 no se toca.
- Grupos firmes: de 98 a 113. Cambian 88 grupos en valor o en respaldo (`resultados/tabla_v1_v2_cambios.tsv`). Cinco valores del
  diccionario pasan a coincidir con el artículo: 76 = ba, 127 = misma, 174 = qualquiera, 413 = señor, 19 = i.
- Los signos débiles siguen débiles: q_ = s (respaldo 0,30), 4t = l (0,50) y A (nulo en el 73 %). El artículo explica dos:
  - A y D valen h, que se quita al normalizar las glosas;
  - q_ vale s, y las glosas juntan «ss» en una «s», así que uno de los dos signos sobra como nulo (inferido).

### 3. Palabras enteras por documento, antes de corregir (comprobado)

`analisis/contar_palabras.py`, `resultados/palabras_enteras_v1.tsv`. Cada documento se lee con una tabla que no lo ha visto
(sin nulos). Una palabra cuenta si sale entera, letra a letra, dentro de un mismo tramo igual.

- En las 20 vistas con glosa: 894 de 1678 palabras (53 %); de 24 % (vista 231) a 74 % (vista 126).
- Carta del 5 de agosto, con la tabla sin la 171: 196 de 342 (57 %). Cyphersolver cuenta 210 de 342 sobre la salida publicada, que
  se hizo con la tabla que incluía la 171.
- **Con la clave combinada** (`analisis/clave_combinada.py`): artículo donde da valor, nuestra tabla sin la 171 donde no. El
  artículo da valor al 87 % de los grupos de esta carta. Resultado: **213 de 342 palabras (62 %)**, y recupera el **81,3 %** de las
  letras (nuestra tabla sola, 70,2 %; 200 claves combinadas barajadas, p99 25,3 %). Ninguna de las dos fuentes había visto esta
  carta. No es prueba sellada.

### 4. Lectura de la vista 152 con palabras separadas (edición)

En `lectura_152_v2.md`. Se lee con la clave combinada; la tabla nuestra es la v2. Con el artículo, 401 = Su Majestad, no
«bohemia». La frase queda así: «… acudirán a resistir a las de Su Majestad …». El tema parece ser la paz entre Baviera y la Unión
protestante (tratado de Ulm, julio de 1620), que deja libres a las tropas de la Unión frente al ejército de Spínola (inferido).

**Avance.** La tabla es en lo esencial la de Rodríguez Gómez (2022), ampliada con los pares del tomo. Leída junto con ella, la
carta del 5 de agosto sube del 70 % al 81 % de las letras de su traducción. La 152 queda leída en buena parte, con corchetes.

## Segunda respuesta de Cyphersolver y el signo 4 de la vista 152 (2026-12-28, noche)

- **Ficha.** Cyphersolver abrió `targets/bedmar1620` con la vista 152 («in progress»: 62 de 80 palabras enteras, según su cuenta) y
  la carta del 5 de agosto (leída por su traducción de la época). Copiaron solo los 70 signos que usa la 152, no la tabla del artículo.
- **Lo que pidieron.** Mirar en la foto el «4» de *los*, *entrada*, *del* y *dificultará*.
- **Comprobado** (foto ampliada, un lector, Claude; figura `docs/img/vista152_cuatros.jpg`): en *los*, *del* y *dificultará* el signo
  lleva la raya del «4t» (= l); en *entrada* es un 4 simple. La transcripción v1 se saltó la raya tres veces.
- **Transcripción v2** (`resultados/sin_glosa_v2.txt`): solo cambian esos tres signos. La v1 no se toca.
- **Lectura v2** (`python3 -I analisis/clave_combinada.py . v2` → `resultados/clave_combinada_v2.txt`): esas tres palabras salen
  enteras de la clave. Lectura comentada en `lectura_152_v3.md` y en `lectura_sin_glosa.md` / `.en.md`; lo que va sin corchetes
  sigue estando en la salida literal (97,9 %, `analisis/cotejo_lectura_gondomar_v2.py . lectura_sin_glosa.md v2`).
- **Fallo de repetición encontrado y arreglado.** `clave()` recorría `set(tab) | set(art)` sin ordenar: el orden de las claves, y con
  él el control de las 200 claves barajadas, cambiaba en cada ejecución (p99 0,253 en la publicada, 0,236 al repetir). La lectura de
  la 152 y el 81,3 % no dependen de ese orden. Ahora se recorre con `sorted(...)`; la v2 se ejecutó dos veces por separado y salió
  idéntica (p99 0,241). La salida v1 publicada se conserva; repetida, iría a `clave_combinada_v1_ordenada.txt`.
- **Respuesta en Cyphersolver** con permiso: https://github.com/dbourdeau/cyphersolver/issues/4580#issuecomment-8164818962.

## Tercera petición de Cyphersolver: la carta del 21 de julio, entera (2026-12-29; edición)

**Lo que pidieron.** Dos cosas: alinear otra vez los signos-palabra con el artículo como guía (hecho, prueba 3) y buscar si hay una edición de la carta
de la vista 152.

- **La carta seguía en la vista 153** (comprobado en la foto): tres renglones más de cifra, la fecha («De Brusselas 21 de Julio 1620») y la firma
  («El Marqués de Bedmar»). Lo que pusimos de «El Conde de Añober» como posible remitente no vale.
- **Transcripción v3** (`resultados/sin_glosa_v3.txt`) y segunda copia a ciegas (`resultados/sin_glosa_152_lector2.txt`): 205 de 207 signos iguales.
- **Tabla v3** (`analisis/tabla_gondomar_v3.py`, `resultados/tabla_gondomar_v3.tsv`): todos los pares, con los once de la prueba 3 ya gastados; unos
  6700 signos. Tiene 378 signos distintos, 172 firmes (tres usos o más y la mitad con el mismo valor). Los valores que solo da el artículo no se copian.
- **Lectura** (`resultados/lectura_152_153_v4.txt`, `lectura_152_v4.md`): 98 de 100 palabras; 91 solo con la tabla, sin los 12 signos leídos
  aparte. La carta no entra en el entrenamiento.
- **Dos signos abiertos:** 22 subrayado (¿estorbo?) y *sel* (¿empresa?). Conjeturas por el sentido y por el sitio que ocupan en la tabla.
- **Asunto comprobado en el mismo tomo** (vista 155, foto): dos cartas cuentan en claro el acuerdo entre el duque de Baviera y la Unión. Es el tratado de
  Ulm, 3 de julio de 1620.
- **Edición anterior.** No hemos encontrado ninguna, ni de la carta ni del tomo, en cuatro búsquedas en internet. NO VERIFICADO si está en la
  *Correspondencia oficial de don Diego Sarmiento de Acuña* (ed. A. Ballesteros, 1936-1945) o en A. J. Loomie, *Spain and the Jacobean Catholics*, II.
- **Rectificación del inventario.** Dijimos que solo había cifra sin glosa en la 152 y en la 177-178. La vista 155 tiene dos bloques más, sin leer.
- **Respuesta en Cyphersolver** con permiso: https://github.com/dbourdeau/cyphersolver/issues/4580#issuecomment-8194392079.

## La carta de Spínola del 22 de julio de 1620 (2026-12-29; edición, no prueba)

**De dónde sale.** De leer los dos bloques sin glosa de la vista 155. Página para el lector: [`lectura_spinola_1620.md`](lectura_spinola_1620.md).

- **Son de una carta de Ambrosio Spínola a Gondomar,** partida en el tomo: f. 151 (vistas 154-155) y f. 160 (vista 163). En medio están las copias que iban
  con ella: una carta del archiduque Leopoldo (ff. 152-153), las condiciones de Baviera con la Unión (ff. 154-155) y una carta del conde de Bucquoy
  (ff. 156-159). Remitente comprobado en el sobrescrito («El Marq.s Esp.la», vista 164) y en el título de la primera copia.
- **Copias.** Dos lectores por vista; el segundo, a ciegas (sin clave ni lectura). Iguales 234 de 241 signos (155) y 96 de 98 (163). La primera copia de
  la 163 se hizo después de probar la tabla en la 155. Consenso y motivos, en `resultados/sin_glosa_155_163_consenso.txt`.
- **Lectura** (`analisis/leer_carta_spinola_1620.py`, semilla 20319155 → `resultados/lectura_155_163_v1.txt`; repetida, sale igual). Tabla v3 sin cambios. De 339
  signos, 313 con valor visto en nuestros pares, 7 solo en el artículo y 19 leídos aparte, con su motivo.
- **Medida.** 124 de 127 palabras letra por letra y en orden (112 sin los leídos aparte); 1000 claves barajadas: mediana 35, p99 47, máximo 53. Esta cuenta es
  más generosa que la de las otras cartas (`contar_palabras_lib.enteras`), que aquí da 123 y 109. La lectura se propuso mirando la salida de la clave, así que
  la medida dice que la lectura sigue a la clave, no que sea una prueba sellada.
- **Apoyos independientes:** el texto en claro repite «el dicho Duque» y «los dichos protestantes»; una frase cifrada sigue ocho hojas después; dos renglones dan
  italiano («non se[n]za mio gran dispiacere») dentro de una carta en italiano.
- **Hallazgo sobre la clave:** «A» son dos signos, con un travesaño (*h*) y con dos (*de*); 10 de 10 en esta carta. Se vio primero por el sentido y después en la
  foto. En las copias anteriores del tomo están mezclados: la tabla v3 los tiene juntos como «A», nulo. Repasadas después (prueba 4).
- **Correcciones del secretario** (inferido): *f* por *p* en *Palatinato* y *protestantes*; 87 por 84 en *dice*.
- **Rectificación del inventario.** Las vistas 159 a 161 tienen cuatro trozos sin glosa (carta de Bucquoy), sin leer.
- **Edición anterior.** Ninguna encontrada en una búsqueda en internet. NO VERIFICADO: A. Retortillo Atienza, «El ejército de Ambrosio Spínola en el Palatinado,
  1620» (la página que lo sirve bloquea el acceso automático). NO VERIFICADO que el ejército llegara a Coblenza el 18 de agosto.
- **Enviado a Cyphersolver** con permiso: https://github.com/dbourdeau/cyphersolver/issues/4580#issuecomment-8195063082.

## La carta del conde de Bucquoy del 8 de julio de 1620 (2026-12-29; edición, no prueba)

**De dónde sale.** De los cuatro trozos sin glosa de las vistas 159 a 161. Página para el lector: [`lectura_bucquoy_1620.md`](lectura_bucquoy_1620.md).

- **Qué es** (comprobado): copia de una carta del conde de Bucquoy a Ambrosio Spínola, «Graueneck», 8 de julio de 1620; ff. 156r-158r, con el título al dorso
  (vista 163). Iba con la carta de Spínola a Gondomar del 22 de julio.
- **Copias.** Dos lectores; la primera se guardó antes de probar la clave y la segunda es a ciegas. Iguales 332 de 336 signos. Consenso y motivos en
  `resultados/sin_glosa_159_161_consenso.txt`. Un signo (*ja*, no *za*) se decidió en la foto después de probar la tabla; queda dicho.
- **Lectura** (`analisis/leer_carta_bucquoy_1620.py`, semilla 20319159 → `resultados/lectura_159_161_v1.txt`; repetida, sale igual). Tabla v3 sin cambios. De 334
  signos, 301 con valor visto en nuestros pares (270 también en el artículo), 9 solo en el artículo y 24 leídos aparte, con su motivo.
- **Medida.** 137 de 139 palabras letra por letra y en orden (123 sin los leídos aparte); 1000 claves barajadas: mediana 32, p99 41, máximo 44. La lectura se
  propuso mirando la salida de la clave: la medida dice que la sigue, no que sea una prueba sellada.
- **Las dos «A»:** 6 de 6, con las formas copiadas antes de leer. Con la carta de Spínola, 16 de 16. Las demás cartas del tomo, en la prueba 4.
- **La cruz detrás de un signo-palabra** (`analisis/cruz_forma_en_a.py` → `resultados/cruz_forma_en_a_v1.txt`): da la forma en *-a* en 22 de 25 signos, 45 de 47
  veces con la palabra en la glosa de su trozo. No encajan *quir* (conformidad) ni *ti* (comen-); *da* está sin decidir. Es una observación sobre los pares ya
  vistos (inferido). Una prueba de verdad pediría vistas con glosa sin copiar.
- **Errores del secretario** (inferido): 82 por 87 en *acaua* y 87 por 82 en *damos*. Los números están claros en la foto.
- **Dudas:** «otros no echan a esto su dilación»; la marca pegada a 178 (*reino*); en claro, «an dado por [·]» y «desuir».
- **Edición anterior.** Ninguna encontrada en dos búsquedas en internet. NO VERIFICADO: A. Retortillo Atienza (véase el apartado anterior).
- **Rectificación del inventario.** Ya no conocemos ningún trozo sin glosa por leer. No se han copiado todas las vistas.
- **Corrección (2026-12-29, más tarde).** Lo anterior no era cierto. Al menos seis trozos no tienen glosa en su página (comprobado en la foto): vistas 46 (7 renglones,
  Bruselas, 30 de abril de 1620), 54 (6, Bruselas, 7 de abril), 70 (3, Bruselas, abril), 125 (9, copia de una carta del conde de Oñate a Pedro de San Juan, del 10 de junio; sigue
  en la 126), 233 (renglón y medio) y 256 (4). Las de abril parecen de Spínola por la firma (inferido). Puede que la glosa de alguno esté en la página anterior o en la siguiente, como la del final de la 203, que está en la 204. Hemos copiado
  la cifra de 40 de las 90 vistas.
- **Enviado a Cyphersolver** con permiso: https://github.com/dbourdeau/cyphersolver/issues/4580#issuecomment-8195595203.

## Trozos con la traducción en otra página, y la tabla v5 (2026-12-30; comprobación y edición, no prueba sellada)

**De dónde sale.** De los seis trozos que el inventario daba por no traducidos (46, 54, 70, 125, 233 y 256). Página para el lector: [`lectura_onate_1620.md`](lectura_onate_1620.md).

- **Rectificación** (comprobado en la foto): cinco sí tienen traducción de la época. La de la 46 está al margen de la 45; la de la 54, en la 53; la de la 70 (hoja suelta, «Corresponde al
  n.º 32»), en la 66; la de la 233, en la 232; y la de 125-126, en la vista 127, una hoja aparte (f. 125, «Pertenece a la pág. 61») unida por un asterisco. Solo la 256 queda sin traducción
  conocida: no está ni al margen ni en las vistas 255 y 257.
- **Orden.** Las dos copias de la cifra se hicieron antes de ver las traducciones. El lector 1 (Claude) conoce la tabla v4; el lector 2 (otro modelo de Claude) solo vio recortes. Iguales 765 de 771
  signos. Decisiones y motivos, en la cabecera de `resultados/sueltos_v5_nuevos.txt`; ninguna se tomó mirando la traducción.
- **Medida** (`analisis/leer_sueltos_v5.py`, semilla 20320125 → `resultados/lectura_sueltos_v5.txt`; repetida, sale igual). Tabla v4 tal como se publicó (commit 3fe902f, 2026-12-29): 277 de 326
  palabras enteras (85,0 %) y 88,9 % de las letras; con los valores que solo da el artículo, 285 (87,4 %) y 92,9 %. 200 tablas con los valores barajados: mediana 18 palabras, máximo 32.
- **Límite de la medida.** No se escribió un umbral antes: no es una prueba sellada.
- **Tabla v5** (`analisis/tabla_gondomar_v5.py` → `resultados/tabla_gondomar_v5.tsv`): la v4 con estos seis tramos y 26 valores puestos a mano, con su sitio. 403 signos, 176 firmes. Nuevos: *Va*
  ciudad, *ho* batalla, 134 necesidad, 56_ gasto, 10_ esfuerço, 436 V.S.I., 21 = i. Confirmados: *sel* empresa y el signo de *Dios*. Con traducción de la época y ya no solo por el artículo: 407, 410,
  33_, *cos*, *po*, *me*, 79_ y D = h.
- **Un 7 pequeño debajo dobla la letra** (inferido, cinco signos): y_ y 4t_ = ll; 26_ y 28_ = uu; 12_7 = aa, dos veces («la Austria», «ordena al»). Se pasaba por alto en las copias antiguas.
- **La marca de dos rayas detrás de un signo-palabra** cambia el final (inferido): ge allá y ge= allí; 410 socorro y 410= socorre(r); 137 nueua (solo en el artículo) y 137≡ nueuo.
- **Vista 256** (`resultados/sin_glosa_256_consenso.txt`): 21 de 22 palabras. «si está [as so] todauía en el mismo propósito»: *as* vale na y *so* consideración, y no hace sentido. Sin leer.
- **Cartas sin traducción, con la v5** (`resultados/medida_v5_cartas.txt`): 378 de 388 palabras letra por letra (376 con la v4). En la del 21 de julio queda un signo sin leer, el 22_.
- **Enviado a Cyphersolver** el 2026-12-30: https://github.com/dbourdeau/cyphersolver/issues/4580#issuecomment-8205841792.
