# Lectura de los bloques cifrados sin glosa (2026-12-28)

**Qué es.** Se ha aplicado la tabla de las pruebas 1 y 2, entrenada con todos los pares de cifra y glosa (3876 grupos), a tres
bloques que no llevan glosa al margen. Es edición, no prueba. Salida literal en `resultados/lectura_sin_glosa_v1.txt`; cifra en
`resultados/sin_glosa_v1.txt`. La carta de las vistas 152-153 se lee ahora con otra clave, la tabla v3; se explica en su apartado.

**Ojo:** la vista 171, con glosa, es otra copia de la segunda mitad de la carta de 177-178. Esa parte ya la leyó la secretaría de
Gondomar; lo nuevo de 177-178 es sobre todo el principio.

**Cómo leer esta página.**
- *Salida de la tabla* (comprobado): lo que da `analisis/leer_sin_glosa.py`, cada grupo con su valor no nulo más frecuente, sin
  tocar.
- *Lectura propuesta* (inferido): la salida con la ortografía regularizada y separada en palabras. Entre corchetes va lo que se
  completa o se corrige a mano; [·] es un grupo que no se ha leído.

**Corrección al inventario.** El inventario marcaba sin glosa las vistas 74, 88, 121 y 232, pero sí tienen glosa al margen. El 28 de
diciembre dijimos que solo había bloques sin glosa en la 152 y en la 177-178. No es así (visto en las fotos el 29 de diciembre). Los de las vistas
155 y 163 son de una carta de Spínola, ya leída: [`lectura_spinola_1620.md`](lectura_spinola_1620.md). En las vistas 159 a 161 hay otros cuatro, en la
copia de una carta del conde de Bucquoy, también leídos: [`lectura_bucquoy_1620.md`](lectura_bucquoy_1620.md). Puede haber más.

## Carta de Bedmar al Rey, 5 de agosto de 1620 (vistas 177 y 178)

La 177 se titula «Copia de Carta del Marq. de Bedmar … a su Mag. a 5 de Ag.to 1620». Está toda en cifra salvo «Señor» y la
despedida.

**La traducción de la época existe.** En la página derecha de la 178 y arriba de la 179 está la misma carta en claro; una nota a
lápiz arriba dice «84 traduc…». Se vio después de leer la cifra. Se copió (`resultados/traduccion_177_178.txt`, commit babec2c)
sin cambiar la tabla, y se cotejó (`analisis/cotejar_traduccion_sin171.py`):

| Tabla con que se lee | Recuperado de la traducción |
|:---:|:---:|
| Todos los pares menos la vista 171, sin nulos | 70,2 % |
| La misma, con nulos | 64,3 % |
| 200 tablas barajadas (p99) | 18,7 % |

Son 820 grupos frente a 1558 letras de traducción, con p = 0,005 (`resultados/cotejo_traduccion_177_178_sin171.txt`).

**Corrección del mismo día.** Primero se cotejó con la tabla de todos los pares y salió el 74,5 %. Pero la vista 171, que está entre
esos pares, lleva con su glosa la segunda mitad de esta misma carta con la misma cifra: 418 grupos en tramos iguales. Ese número
estaba inflado. El bueno es el de la tabla sin la 171, que no ha visto este texto: **70,2 %**.

**Lectura propuesta (inferido).** Lo que va sin corchetes sale de la cifra. Lo que va entre corchetes falta o sale mal en la salida y
se ha completado con la traducción de la época; «…» es un trozo que se salta.

> El residente [de] Ing[laterra] que está en esta corte habló a Sus Altezas de parte de su Rey, diziendo que corría fama de que [el
> exército] se l[e]u[a]ntaua para inuadir el Pa[la]tina[do] … que se le respondió luego con bue[nas] pal[a]bras … y por auer pedido
> respuesta por [e]s[c]ri[to] se le dio en la [sustancia] … [Embaxa]dores extraordinarios del [mismo] que tuuieron [audiencia] de [Sus
> Al]tezas … [instan]cias fueron [para que] sobreseyese [la] execución contra el Pal[at]ina[do] … [las mismas] razones que representó
> el [agente] Ingles, asegurando[les] que hasta entonces no auía el … tomado resolución sobre lo que se auría de hazer con el
> exército [que] se ha iuntado agora …
> y en los [ha]uer visitado me hablaron en la conformidad, y yo respondí, remitiéndome a la respuesta de Su [Alteza], sin que … [con
> muchas] réplicas que me [hi]zieron; pero fue forçoso añadir … [esca]ndalosas … [las acciones] del Palatino en re[b]e[l]ar[se] sin
> causa contra el Emp[erador], que es su [señor] natu[ra]l, usurpándole y re[b]oluiéndole [sus] reinos … el [mismo] Palatino con voto
> expresso [ha]uía aceptado a Su Cesárea [Majestad] por … y luego elegido por Emp[erador], y que [el mismo Rey de Inglaterra], aunque
> era su suegro, repro[baua] … tan mal [hechas] … todo lo oyeron bien … [y noté] que quando nombrauan al Palatino [le] llamauan el
> hierno del Rei, que es un término medio que deuen auer inuentado para no preiudicar[le] ni ofender al Emp[erador] ni … [a V. Mag.]
> y a [su] casa.

**Comentario histórico.** En el verano de 1620 el ejército de Spínola se preparaba en Flandes para entrar en el Palatinado. Jacobo I
de Inglaterra era el suegro de Federico V, el elector palatino al que los rebeldes de Bohemia habían elegido rey. Su agente en
Bruselas y dos embajadores extraordinarios pidieron a los Archiduques que no atacaran. Bedmar cuenta al Rey cómo les respondió.
Dice también que los ingleses llamaban a Federico «el yerno del Rey», sin darle el título de rey de Bohemia (comprobado en la
traducción; el contexto es conocido, NO VERIFICADO aquí con otra fuente).

## Carta de Bedmar a Gondomar, 21 de julio de 1620 (vistas 152 y 153)

La cifra empieza al pie de la vista 152 y acaba arriba de la 153. No tiene glosa y no se ha encontrado traducción. Debajo, en claro, la
fecha y la firma: «De Brusselas 21 de Julio 1620. El Marqués de Bedmar».

**Con qué clave se lee.** Desde el 29 de diciembre de 2026, con nuestra tabla v3: los pares de cifra y glosa del tomo, alineados de nuevo
con el nomenclátor impreso de José Luis Rodríguez Gómez (*Avisos. Noticias de la Real Biblioteca* 28, n.º 98, 2022, pp. 6-8) como guía. No
ha visto esta carta.

**Salida de la clave** (comprobado, `resultados/lectura_152_153_v4.txt`; 12 de los 207 signos se han leído aparte, con su motivo):

```text
usauraentendidocomoelduquedebauieraaechounaformadetreguaopazconloseregessdealemaniaquellamandelaunionqueseradearto·paral
aentradaqueauiadeazerelnueuoexercitodesumagestadporquequedandodesembarazadosdelasfuerzasdeldebauieraquesontodaslasdelali
gacatolicaacudiranaresistiralasdesumagestadconquesedifficultarala·muchomasdeloquesepensauaiasiseuamirandoenellodesdelueg
oconmuchaatencionpararesoluerloquemasconuenga
```

**Lectura propuesta (inferido).** Se leen 98 de sus 100 palabras. Lo que va entre corchetes es conjetura. Los motivos, en
[`lectura_152_v4.md`](lectura_152_v4.md).

> V.S. aurá entendido cómo el duque de Bauiera ha hecho una forma de tregua o paz con los hereges de Alemania que llaman de la Unión,
> que será de harto [¿estorbo?] para la entrada que auía de hazer el nueuo exército de Su Magestad; porque, quedando desembarazados de
> las fuerzas del de Bauiera, que son todas las de la Liga Católica, acudirán a resistir a las de Su Magestad, con que se difficultará
> la [¿empresa?] mucho más de lo que se pensaua; y así se ua mirando en ello desde luego con mucha atención para resoluer lo que más
> conuenga.

**De qué trata.** El duque de Baviera ha pactado con los protestantes de Alemania, la Unión. Libres de las fuerzas de Baviera, que son las de
la Liga Católica, podrán ir contra el nuevo ejército del Rey, el que Spínola va a llevar al Palatinado. Es el tratado de Ulm, del 3 de
julio de 1620. Otras dos cartas del tomo cuentan lo mismo en claro (vista 155, comprobado en la foto); una es la
de [Spínola del 22 de julio](lectura_spinola_1620.md).

**Qué cambia respecto a la lectura del 28 de diciembre.**
- La cifra no estaba entera: faltaban los tres renglones de la vista 153, la fecha y la firma. Decíamos que no se sabía quién la escribió.
- «el nueuo [e] [·] exército» era «el nueuo exército»: el grupo está tachado en la carta.
- «[de e de man] de la Unión» era «que llaman de la Unión»: habíamos copiado igual dos triángulos distintos.
- 420 = *tregua*, 105 = *liga* y zu = *católico* salen ahora de glosas de otras cartas del tomo.
- Las versiones anteriores se conservan: [`lectura_152_v2.md`](lectura_152_v2.md) y [`lectura_152_v3.md`](lectura_152_v3.md).

**Corrección (28 de diciembre de 2026).** La primera lectura, hecha solo con nuestra tabla de las pruebas 1 y 2, decía: «acudirán a resistir a
las de Bohemia». Era un error: el grupo 401 es «Su Majestad», así que a quien van a resistir es al ejército español. La salida de
aquella lectura sigue en `resultados/lectura_sin_glosa_v1.txt`.

## Límite

- Con la tabla de las pruebas 1 y 2, en los tres bloques, entre el 56 % y el 63 % de los grupos tienen un valor firme: vistos 3
  veces o más y respaldados por la mitad de sus usos al menos. El resto es dudoso o no se ha visto nunca.
- La lectura de la 152-153 no tiene glosa ni traducción con que cotejarse.
- La traducción de 177-178 se vio después de leer la cifra, pero antes de calcular el cotejo; no es una prueba sellada.
- Lo que va sin corchetes en las dos lecturas está, en orden, en la salida literal con que se leyó cada una: el 96,1 % de las letras en
  177-178 y el 100 % en la 152-153 (`analisis/cotejo_lectura_gondomar_v2.py . lectura_sin_glosa.md v3`).
