# Lectura de los bloques cifrados sin glosa (2026-12-28)

**Qué es.** Se ha aplicado la tabla de las pruebas 1 y 2, entrenada con todos los pares de cifra y glosa (3876 grupos), a tres
bloques que no llevan glosa al margen. Es edición, no prueba. Salida literal en `resultados/lectura_sin_glosa_v1.txt`; cifra en
`resultados/sin_glosa_v1.txt`.

**Ojo:** la vista 171, con glosa, es otra copia de la segunda mitad de la carta de 177-178. Esa parte ya la leyó la secretaría de
Gondomar; lo nuevo de 177-178 es sobre todo el principio.

**Cómo leer esta página.**
- *Salida de la tabla* (comprobado): lo que da `analisis/leer_sin_glosa.py`, cada grupo con su valor no nulo más frecuente, sin
  tocar.
- *Lectura propuesta* (inferido): la salida con la ortografía regularizada y separada en palabras. Entre corchetes va lo que se
  completa o se corrige a mano; [·] es un grupo que no se ha leído.

**Corrección al inventario.** El inventario marcaba sin glosa las vistas 74, 88, 121 y 232, pero sí tienen glosa al margen. Solo se
han encontrado bloques sin glosa en la 152 y en la 177-178.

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

## Pie de una carta de la vista 152, verano de 1620

No tiene glosa y no se ha encontrado traducción. La parte en claro de la carta habla de don Antonio y del «nueuo Exercito de Su
Mag. que ha de sacar en Campaña el S. Marques Spinola». Quién la firma no se ha comprobado: una nota al margen de la vista parece
decir «El Conde de Añober» (NO VERIFICADO).

**Salida de la tabla** (comprobado): «sauraentendidocoelsudelosaachounana de·opazcontosnasde·iadeudemandelau nnirtenquesradeaarto·
paralaentradaque auiadeaazerelexercitolledoportdebohemiaporquequeda ndodesemronrazadosdelaszossdetdelosqueso ntodaslasdela
conuiniente·acudiranaresistira lasdebohemiaconquesedi·ficuttarala·mucho».

**Lectura propuesta (inferido, más dudosa que la anterior).**

> [V.S. ha]urá entendido … de los … para la entrada que auía de hazer el exército … de Bohemia, porque queda[ndo] … todas las de la
> [·] … acudirán a resistir a las de Bohemia, con que se dificultará la … mucho.

El tema parece ser la entrada del ejército de Spínola y su efecto en la guerra de Bohemia. Quién acude a resistir a quién no se puede
decir con seguridad: falta la palabra que va tras «todas las de la».

## Límite

- En los tres bloques, entre el 56 % y el 63 % de los grupos tienen un valor firme: vistos 3 veces o más y respaldados por la mitad
  de sus usos al menos. El resto es dudoso o no se ha visto nunca.
- La lectura de la 152 no tiene con qué cotejarse.
- La traducción de 177-178 se vio después de leer la cifra, pero antes de calcular el cotejo; no es una prueba sellada.
- Lo que va sin corchetes en las dos lecturas está, en orden, en la salida literal de la tabla: el 96,1 % de las letras en 177-178 y
  el 99,3 % en la 152 (`analisis/cotejo_lectura_gondomar.py`).
