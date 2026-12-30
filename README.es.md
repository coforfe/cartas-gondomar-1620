# Cartas en cifra al conde de Gondomar, 1620: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1620).**

> **Estado:**
> - **La tabla de la época está reconstruida y probada tres veces**, con la predicción sellada antes de mirar.
> - **La mayoría de las cifras del tomo ya las leyó la secretaría de Gondomar**: su descifrado va escrito al margen.
> - **Hemos leído cuatro cartas que no tienen glosa.** De la de Bedmar al Rey, del 5 de agosto, está en el tomo la traducción de la época, que
>   confirma la lectura. De la de Bedmar a Gondomar, del 21 de julio, leemos 99 de sus 100 palabras cifradas. La de Ambrosio Spínola a
>   Gondomar, del 22 de julio, y la del conde de Bucquoy a Spínola, del 8 de julio, se leen enteras. Estas tres no tienen traducción.
> - **La clave ya estaba impresa** (Rodríguez Gómez, *Avisos* 98, 2022), sacada de otra carta; la conocimos después de sacar la nuestra. No hemos encontrado ninguna lectura anterior de estas cartas. Avisado en Cyphersolver: [aviso 4580](https://github.com/dbourdeau/cyphersolver/issues/4580); allí tiene ficha, [`bedmar1620`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/bedmar1620).
>   **Falta** que lo revise una persona experta.

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dicen](#qué-dicen-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) ·
[Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) ·
[Reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 30 de diciembre de 2026.*

Diego Sarmiento de Acuña, **conde de Gondomar**, era el embajador de Felipe III en Londres. En 1620 recibió muchas cartas de Bruselas,
casi todas del **marqués de Bedmar**, embajador del rey ante los archiduques Alberto e Isabel. La Biblioteca Nacional de España las
conserva en un tomo, el MSS/18421, y lo publica en abierto. Hay cifra en 90 de sus 265 vistas. En muchas, la secretaría de Gondomar
escribió al margen el texto en claro.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos del siglo XVII.

![A la izquierda, renglones de números y sílabas como «san 142 q car gen»; a la derecha, la misma carta en letra corriente: «El residente, o agente como aquí dizen, de Ingalaterra que está en esta corte…»](docs/img/carta_1620_cifra_y_traduccion.jpg)

*Carta de Bedmar al Rey, 5 de agosto de 1620. A la izquierda, el final de la copia en cifra; a la derecha, la «traducción» de la época,
la misma carta en claro. Foto: Biblioteca Nacional de España, MSS/18421, vista 178, CC BY 4.0; recortada.*

### Lo que sabemos

- **La glosa al margen es el descifrado de la época.** Lo comprobamos con una carta cifrada del Rey a Bedmar que tiene su copia en
  claro en el mismo tomo: los grupos de números caen palabra por palabra en la copia.
- **De esas glosas sale la tabla.** Casamos cifra y glosa grupo a grupo, con un alineado automático, en una parte de las cartas.
- **Prueba 1** (sellada): esa tabla lee cinco vistas que no se usaron para sacarla. Recupera el 51 % de las letras de su glosa;
  200 tablas barajadas, el 20 % como mucho (p99).
- **Prueba 2** (sellada): con más pares, y leyendo cada grupo con su valor más frecuente, recupera el 65 % en otras cinco vistas
  apartadas. Las barajadas se quedan en el 24 %.
- **Prueba 3** (sellada): con los pares alineados de nuevo, y la clave impresa como guía, salen enteras el 80 % de las palabras en once
  vistas apartadas. Con la clave anterior salían el 71 %.
- **Prueba 4** (sellada): la «A» son dos signos. Con un travesaño vale *h*; con dos, *de*. Dos lectores a ciegas coinciden en las 103, y la glosa lo confirma.
- **Cotejo con una traducción de la época.** Una carta de Bedmar al Rey va entera en cifra y sin glosa, y su traducción está dos
  páginas después. La tabla recupera el 70 % de sus letras sin haber visto ese texto; las barajadas, el 19 %.
- **Otra comprobación, con cinco trozos nuevos.** Su traducción de la época estaba en otra página del tomo. La tabla v4, publicada un día antes de encontrarla, lee
  enteras 277 de sus 326 palabras (85 %); con los valores al azar, 32 como mucho ([`lectura_onate_1620.md`](lectura_onate_1620.md)).

### Lo que no sabemos

- **Si hay más de una tabla en el tomo.** Las cartas de Bedmar se leen peor que la del Rey.
- **Los valores de los grupos raros.** De los 403 signos de la tabla v5, 176 son firmes: vistos tres veces o más en los pares y con el
  mismo valor en la mitad de los casos al menos.
- **Un signo de la carta del 21 de julio:** el 22 subrayado. Tenemos una conjetura, no una lectura.
- **Quién «está todavía en el mismo propósito»,** en la carta de Bedmar del 22 de diciembre (vista 256): dos signos sin leer.
- **Qué dice el resto de la cifra.** Hemos copiado la de 45 de las 90 vistas. En las demás, la traducción de la época está a la vista en casi todas.
- **Cuánto falla la transcripción.** Casi toda la hizo un solo lector, un modelo de Claude. La carta del 21 de julio tiene dos lectores, los
  dos modelos de Claude: coinciden en 205 de 207 signos. También la del 22 de julio, 330 de 339, y la del 8 de julio, 332 de
  336.

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** En 1619 los rebeldes de Bohemia eligieron rey a Federico V, elector del Palatinado y yerno de Jacobo I de Inglaterra. En el verano de 1620 Spínola reunió en Flandes un ejército para entrar en el Palatinado, y en septiembre tomó sus primeras plazas.

**Qué preocupaba.** Que Jacobo I entrara en la guerra para defender las tierras de su yerno. Sus enviados pidieron en Bruselas que el ejército no fuera contra el Palatinado. Bedmar les contestó que el Palatino se había rebelado sin causa contra el Emperador, y notó que los ingleses no lo llamaban rey de Bohemia, sino «el yerno del Rey».

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Felipe-III-de-Espana_A-Vidal.jpg"><img src="docs/img/retratos/1605_felipe_iii.jpg" width="110" alt="Retrato de Felipe III"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Felipe_III_de_Espa%C3%B1a">Felipe III</a></b><br>recibe la copia del 5 de agosto</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Isabella_Rubens.jpg"><img src="docs/img/retratos/1629_isabel_clara_eugenia.jpg" width="110" alt="Retrato de Isabel Clara Eugenia"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Isabel_Clara_Eugenia_de_Austria">Isabel Clara Eugenia</a></b><br>con el archiduque Alberto, «Sus Altezas»</sub></td>
</tr>
</table>

- *Escribe:* el **[marqués de Bedmar](https://es.wikipedia.org/wiki/Alonso_II_de_la_Cueva_y_Benavides)**, Alonso de la Cueva, embajador de Felipe III ante los archiduques en Bruselas; **[Ambrosio Spínola](https://es.wikipedia.org/wiki/Ambrosio_Sp%C3%ADnola)**, que manda el ejército (la carta del 22 de julio); el **[conde de Bucquoy](https://es.wikipedia.org/wiki/Carlos_Buenaventura_de_Longueval)**, que manda el del Emperador en Austria (la del 8 de julio, a Spínola), y otros corresponsales.
- *Recibe:* el **[conde de Gondomar](https://es.wikipedia.org/wiki/Diego_Sarmiento_de_Acu%C3%B1a)**, Diego Sarmiento de Acuña, embajador en Londres; la copia de la carta del 5 de agosto va dirigida a **[Felipe III](https://es.wikipedia.org/wiki/Felipe_III_de_Espa%C3%B1a)**.
- *Se menciona a:* **[Jacobo I](https://es.wikipedia.org/wiki/Jacobo_I_de_Inglaterra_y_VI_de_Escocia)** de Inglaterra; su yerno **[Federico V](https://es.wikipedia.org/wiki/Federico_V_del_Palatinado)**, el elector palatino; «Sus Altezas», el **[archiduque Alberto](https://es.wikipedia.org/wiki/Alberto_de_Austria)** e **[Isabel Clara Eugenia](https://es.wikipedia.org/wiki/Isabel_Clara_Eugenia_de_Austria)**; y el **[duque Maximiliano de Baviera](https://es.wikipedia.org/wiki/Maximiliano_I_de_Baviera)**, jefe de la Liga Católica.

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Felipe III:** Pedro Antonio Vidal, 1617. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Felipe-III-de-Espana_A-Vidal.jpg)
- **Isabel Clara Eugenia:** taller de Rubens, hacia 1615; National Gallery de Londres. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Isabella_Rubens.jpg)

</details>

<!-- /contexto -->

## Qué dicen, en español y en inglés

Lectura comentada completa: [en español](lectura_sin_glosa.md) · [in English](lectura_sin_glosa.en.md).

### Bedmar al Rey, Bruselas, 5 de agosto de 1620 (vistas 177 y 178)

- El agente de Inglaterra en Bruselas habló a los Archiduques de parte de su rey: corría la fama de que el nuevo ejército era para
  invadir el Palatinado.
- Luego vinieron dos embajadores extraordinarios de Jacobo I. Pidieron que se suspendiera cualquier acción contra el Palatinado; se
  les dijo que el archiduque Alberto aún no había decidido qué hacer con el ejército.
- Visitaron a Bedmar, que se remitió a la respuesta de Sus Altezas. Les añadió que las acciones del Palatino eran injustas y
  escandalosas: se había rebelado contra el Emperador, su señor natural, después de haberlo aceptado como rey de Bohemia y de haberlo
  elegido emperador.
- Bedmar nota que los ingleses no llaman a Federico rey de Bohemia, sino «el yerno del Rey»: «un término medio que deuen auer
  inuentado para no preiudicar[le] ni ofender al Emp[erador]».

*In English.* Bedmar tells Philip III that James I's agent and two special ambassadors asked the Archdukes not to send the new army
against the Palatinate. He answered that the Elector Palatine had rebelled against the Emperor without cause, and noticed that the
English called Frederick “the King's son-in-law”, a middle term so as not to offend the Emperor.

### Bedmar a Gondomar, Bruselas, 21 de julio de 1620 (vistas 152 y 153)

Lo cifrado, entero (inferido; entre corchetes, una conjetura; los motivos, en [`lectura_152_v4.md`](lectura_152_v4.md)):

> V.S. aurá entendido cómo el duque de Bauiera ha hecho una forma de tregua o paz con los hereges de Alemania que llaman de la Unión,
> que será de harto [¿estorbo?] para la entrada que auía de hazer el nueuo exército de Su Magestad; porque, quedando desembarazados de
> las fuerzas del de Bauiera, que son todas las de la Liga Católica, acudirán a resistir a las de Su Magestad, con que se difficultará
> la empresa mucho más de lo que se pensaua; y así se ua mirando en ello desde luego con mucha atención para resoluer lo que más
> conuenga.

- Es la noticia del tratado de Ulm, del 3 de julio de 1620. Sin la amenaza de Baviera, los protestantes alemanes podrán ir contra el
  ejército que Spínola va a llevar al Palatinado.
- Otras dos cartas del mismo tomo cuentan el acuerdo en claro (vista 155, comprobado en la foto); una es la de Spínola, aquí debajo.

*In English.* The Duke of Bavaria has made a kind of truce or peace with the German Protestants of the Union (the Treaty of Ulm). Rid of the
forces of the Catholic League, they will turn against His Majesty's new army, and Spínola's campaign will be much harder than was thought.

### Spínola a Gondomar, Bruselas, 22 de julio de 1620 (vistas 154, 155 y 163)

La carta entera, con lo claro y lo cifrado, está en [`lectura_spinola_1620.md`](lectura_spinola_1620.md). Lo cifrado (inferido; entre corchetes, lo
corregido):

> [que la gente se halle en] Confluencia (país de Treueres) a los 18 de agosto, que es el tiempo en que hacemos cuenta podría llegar allí la gente
> de Italia. Y quando nos hallamos en estos términos, y de concierto con el Duque de Babiera que a la misma saçón que por acá se hiciese la entrada
> en el [P]alatinato, huuiese él de romper con los [p]rotestantes por hallá con el exército que tiene […]
>
> [Dexo considerar a V.S.I.] el cuidado en que nos ha puesto esta nouedad en ocasión semeiante. El Duque de Babiera [di]ce que asistirá al Emperador
> en lo de Bohemia. Veremos lo que será. Y entretanto es cierto que el exército de los protestantes, que tenían contra el Duque de Babiera, se
> iuntará todo ahora al Palatinato.

- **El plan era atacar a la vez:** Spínola por el Palatinado y Baviera por su lado. El tratado de Ulm lo deshizo.
- **El punto de reunión era Coblenza,** el 18 de agosto, con la gente que venía de Italia.

*In English.* Spínola tells Gondomar that his men were to gather at Koblenz by 18 August, and that the Duke of Bavaria had agreed to attack the
Protestants at the same time. Bavaria has now made peace with them, so their whole army will gather in the Palatinate, against him.

### El conde de Bucquoy a Spínola, 8 de julio de 1620 (vistas 159 a 161)

Spínola mandó a Gondomar una copia con su carta. Entera, con lo claro y lo cifrado, está en [`lectura_bucquoy_1620.md`](lectura_bucquoy_1620.md). Lo cifrado
(inferido; entre corchetes, lo que está en claro, lo repuesto y lo corregido):

> [El Duque de Babiera es príncipe tan puntual] que nunca a[ca]ua de componer y aiustar sus disinios. Otros no echan a esto su dilación, aunque [Su]
> Magestad Cesaria de palabra, pero por persona mui confidente, me manda esté seguro que todo irá bien; pero desto aún no veo effecto.
>
> [El mayor mal que nos puede venir es] de esa parte de Ungría. Y mientras los de aquel reino están en su dieta, si uiesen prosperar las armas de [Su]
> Magestad Cesárea, pienso andarían con la brida en la mano. Y los socorros que prometen tan a priesa ahora se encaminarían con más tardança. Pero a todo
> [da]mos lugar con la nuestra, y plegue a Dios que no sea con mucho interés y daño.
>
> [En fin, no faltan] por acá traidores, pero el castigo que merecen.
>
> [Dame cuydado] la uilla de Crems (que es nuestro paso del Danuuio). [Su] Magestad Cesaria quiere que tenga el ojo a Uiena hasta que las cosas tengan
> meior encaminamiento.

- **Bucquoy manda el ejército del Emperador en Austria** y espera una ayuda que no llega. Baviera acababa de firmar el tratado de Ulm, y él aún no lo
  sabía: lo cuenta como un «disparate» del enemigo.
- **Krems** es una villa a orillas del Danubio, aguas arriba de Viena.

*In English.* Bucquoy, who commands the Emperor's army in Austria, complains to Spínola that Bavaria never settles his plans. He fears an attack from
Hungary, says there are traitors who go unpunished, and is anxious about Krems, his crossing of the Danube, while the Emperor wants him to watch Vienna.

### La carta del conde de Oñate, 10 de junio de 1620 (vistas 125 a 127)

La copia va en cifra, y su traducción de la época, en una hoja suelta del tomo. Está copiada entera en [`lectura_onate_1620.md`](lectura_onate_1620.md). Dice, en
resumen:

- Baviera quiere ocupar Ulma, someter la Alta Austria y entrar en Bohemia. Sajonia lo desaconseja: tardaría mucho y enfadaría a las ciudades libres.
- Sajonia pide las Lusacias en prenda de sus gastos, y el Emperador se las da.
- Bucquoy tiene orden de no arriesgarse hasta que lleguen los demás. Los bohemios quieren dar antes la batalla.

*In English.* Bavaria wants to occupy Ulm, subdue Upper Austria and enter Bohemia. Saxony advises against it and holds the Lusatias in pledge for its expenses. Bucquoy
is ordered to risk nothing until the others arrive; the Bohemians want a battle before that.

### Bedmar a Gondomar, Bruselas, 22 de diciembre de 1620 (vista 256)

Tres renglones en cifra, los únicos copiados hasta ahora para los que no hemos encontrado traducción (inferido; en negrita, lo cifrado):

> …y por ser de tanta consideración lo que contienen, **y estar tan cerca el tiempo de los efectos de ello, es mui necesario sauer si está [· ·] todauía en el
> mismo propósito**; y assí suppl.co a V.S. se sirua de auisarme dello con la mayor breuedad que sea possible.

*In English.* “…and since what they contain is of such weight, and the time of its effects is so near, it is very necessary to know whether [· ·] is still of the same
mind; and so I beg Your Lordship to let me know as soon as possible.”

<!-- clave -->
## La clave y el sistema de cifrado

**Origen.** Es la *cifra general* de 1620, cuya clave ya estaba publicada: José Luis Rodríguez Gómez, «Criptoanálisis de una carta en cifra del conde de Oñate al archiduque Alberto y reconstrucción del nomenclátor», *Avisos. Noticias de la Real Biblioteca* 28, n.º 98 (2022), pp. 6-8. La reconstruyó a partir de una carta del conde de
Oñate al archiduque Alberto (Viena, 28 de junio de 1620; Real Biblioteca, II/2209, doc. 69). Nosotros sacamos primero nuestra tabla, sin
conocer el artículo, de los pares de cifra y glosa de este tomo. Comparada con la suya, coinciden 88 de 102 valores de letras y sílabas.
Nuestros pares añaden algunos valores que su tabla no tiene (24 = o, 28 = u, 419 = Saboya, 23 subrayado = Francia), y su tabla da muchas
palabras que la nuestra solo tenía a trozos. No reproducimos su tabla; la citamos. Detalle en [`informe_gondomar.md`](informe_gondomar.md).

**El sistema** mezcla cuatro recursos:
- **Sílabas cambiadas.** Se escribe una sílaba y se lee otra con la misma vocal, por marcos fijos:

| Marco | Vale | Ejemplos |
|:---:|:---:|:---:|
| f·n | s· | fan sa, fen se, fin si, fon so, fun su |
| g·n | t· | gan ta, gen te, gin ti, gon to |
| s·n | r· | san ra, sen re, sin ri, son ro |
| f·r | p· | far pa, fer pe, fir pi, for po, fur pu |
| c·r | p·r | car par, cer per, cor por |
| x·r | g· | xar ga, xor go, xur gu |
| z·n | que | zin, zan, zen |

- **Sílabas al revés:** os = no, as = na, es = ne, is = ni.
- **Letras cambiadas:** v = n, y = l, q = r, t = n, m = b, z = f, f = p, x = g.
- **Números de una o dos cifras** para letras y sílabas, con varios para la misma: 10, 12 y 13 = a; 14, 16 y 17 = e; 22 y 24 = o;
  83 = de, 85 = do, 91 = co, 87 = ca, 72 = es, 71 = as, 74 = os.
- **Números de tres cifras**, casi siempre con una marca encima, para palabras: 446 = venecianos, 177 = rey, 188 = respuesta,
  419 = Saboya, 175 = qual, 171 = particularmente, 420 = tregua, 105 = liga, 170 = paz, 435 = V.S., 436 = V.S.I., 401 = Su Majestad,
  134 = necesidad, 407 = suceso, 410 = socorro.
- **Números subrayados**, también para palabras: 13 = España, 16 = estado, 17 = execución, 18 = exército, 23 = Francia, 36 = forma,
  71 = hereges, 10 = esfuerço, 33 = fuerça, 56 = gasto, 79 = Inglaterra.
- **Grupos de letras que valen una palabra:** tra = duque, mu = Baviera, sul = embaxador, sil = effecto, sal = enemigo, zu = católico,
  tre = Duque de Saboya, tri = Duque de Mantua, sel = empresa, ho = batalla, Va = ciudad, cos = dilación, po = conuiniente, me = bueno. Un círculo con una cruz
  dentro y un palo abajo = Dios.
- **Una raya o cruz** cambia a veces el valor: 4 con raya = l; q con raya debajo = s; «A» con un travesaño = h, con dos = de (prueba 4).
- **Un 7 pequeño debajo dobla la letra:** y (= l) con un 7 = ll; 26 y 28 (= u), uu; 12 (= a), aa.
- **Una cruz detrás de un signo-palabra** le pone el final en *-a*: *otro* y *otra*, *camino* y *camina*, *imperio* e *imperia-l* (inferido; encaja en 22 de los
  25 signos-palabra con cruz, [lista](resultados/cruz_forma_en_a_v1.txt)).
- **Números con una «x» o varias cruces encima** (76, 77, 78, 79, 96): no valen nada; marcan el principio o el fin de un trozo en cifra.

**Los grupos más frecuentes**:

| Grupo | Valor | Grupo | Valor | Grupo | Valor |
|:---:|:---:|:---:|:---:|:---:|:---:|
| v | n | y | l | 13 | a |
| 83 | de | 14 | e | 12 | a |
| zin | que | fen | se | 85 | do |
| 24 | o | 91 | co | san | ra |

La tabla completa, con las veces que sale cada signo en nuestros pares y cuántas tiene ese valor, está en
[`resultados/tabla_gondomar_v5.tsv`](resultados/tabla_gondomar_v5.tsv), con los signos vistos solo en las cartas sin traducción. Donde el valor solo lo da el artículo, se dice «(artículo)» y no
se copia. Las versiones anteriores ([v1](resultados/tabla_gondomar_v1.tsv), [v2](resultados/tabla_gondomar_v2.tsv), [v3](resultados/tabla_gondomar_v3.tsv), [v4](resultados/tabla_gondomar_v4.tsv)) se conservan.
<!-- /clave -->

## Cambios recientes y conclusiones

### Cinco trozos tenían su traducción en otra página, y la tabla los lee bien · 30 de diciembre de 2026

![Un renglón en cifra con su lectura, «por la dilación que podría tener esta empresa»; debajo, la misma frase en la hoja suelta, en letra corriente; otro renglón, «se esperan de Dios buenos sucesos»; y los tres renglones de la vista 256](docs/img/carta_onate_1620.jpg)

*La misma frase en cifra y en la hoja suelta con la traducción de la época; un renglón más de la carta; y el trozo que sigue sin traducción. Foto: Biblioteca Nacional de
España, MSS/18421, vistas 125, 126, 127 y 256, CC BY 4.0; recortada y anotada.*

- **Corregimos otra vez el inventario.** De los seis trozos que dábamos por no traducidos, cinco lo están, pero en otra página ([`lectura_onate_1620.md`](lectura_onate_1620.md)).
  El más largo es la carta del conde de Oñate, embajador en Viena, con su traducción en una hoja suelta.
- **La tabla v4 lee enteras 277 de sus 326 palabras (85 %).** Se publicó un día antes de encontrar esas traducciones. Con los valores al azar, 32 como mucho. No es una
  prueba sellada.
- **«Empresa» deja de ser una conjetura.** La carta del 21 de julio queda en 99 de 100 palabras. También se confirma «Dios», en la de Bucquoy.
- **Valores nuevos, con traducción de la época:** ciudad, batalla, necesidad, gasto, esfuerço y V.S.I. Están en la [tabla v5](resultados/tabla_gondomar_v5.tsv).
- **Un 7 pequeño debajo dobla la letra.** Lo habíamos visto en *ll*; vale también para *aa* y *uu*.
- **La vista 256 sigue sin traducción.** Leemos 21 de sus 22 palabras; falta saber de quién habla.

### Las dos «A», repasadas en las demás cartas, y una tabla nueva · 29 de diciembre de 2026, noche

![Tres renglones en cifra con una «A» rodeada en rojo y su lectura: «promesas del Palatino, o de algún», «pliegos de cartas del» y «la composición del Monferrato»; debajo, cinco «A» ampliadas con un solo travesaño](docs/img/dos_signos_a_1620.jpg)

*Las tres «A» de dos travesaños que tienen descifrado de la época, y cinco de un travesaño. Foto: Biblioteca Nacional de España, MSS/18421, vistas 73, 169,
171, 213, 219 y 231, CC BY 4.0; recortada y anotada.*

- **La «A» son dos signos en todas las cartas que hemos copiado** (prueba 4, sellada y superada). Dos lectores contaron los travesaños de 103 «A» sin saber para qué era, y
  coincidieron en todas. Con dos vale *de*; con uno, *h*.
- **La que parecía fallar era un error nuestro.** Habíamos cortado mal la glosa de la vista 231. El renglón dice «la composición del Monferrato»: con
  glosa, las «A» de dos travesaños son *de* las tres veces.
- **Las lecturas anteriores casi no cambian.** En las cartas con glosa solo hay esas tres.
- **Tabla v4** ([`tabla_gondomar_v4.tsv`](resultados/tabla_gondomar_v4.tsv)). Saca enteras el 76,5 % de las palabras de las vistas con glosa, leyendo cada una con
  una tabla que no la ha visto; la v3, el 74,9 %. Lo que más ayuda es la regla de la cruz. No es una prueba sellada.
- **Dos valores nuevos, de la glosa:** *tre* es «Duque de Saboya» y *tri*, «Duque de Mantua».
- **Rectificación.** Dijimos que no quedaba ningún trozo conocido sin glosa por leer. No es así: hay al menos seis (vistas 46, 54, 70, 125, 233 y 256).
  Uno es de una carta del conde de Oñate.

### La carta del conde de Bucquoy, entera, y lo que hace la cruz · 29 de diciembre de 2026, noche

![Tres renglones en cifra con su lectura en rojo, «la villa de Crems (que es nuestro paso del Danuvio)»; otros dos, «por acá traidores, pero el castigo que»; y tres signos ampliados con una cruz detrás](docs/img/carta_bucquoy_1620.jpg)

*Lo que preocupa a Bucquoy, los traidores y tres palabras con una cruz detrás. Foto: Biblioteca Nacional de España, MSS/18421, vistas 159, 160 y 161,
CC BY 4.0; recortada y anotada.*

- **Los cuatro trozos que quedaban sin glosa se leen enteros** ([`lectura_bucquoy_1620.md`](lectura_bucquoy_1620.md)). Son de la copia de una carta del conde de
  Bucquoy a Spínola, del 8 de julio de 1620. De sus 139 palabras cifradas, 137 salen letra por letra; con 1000 claves barajadas, 44 como mucho.
- **Qué cuenta.** Baviera no acaba de decidirse, el peligro viene de Hungría, hay traidores sin castigo y Krems está en riesgo.
- **La cruz pone la palabra en *-a*.** *Otro* pasa a *otra*, *camino* a *camina* e *imperio* a *imperia-l*. Encaja en 22 de los 25 signos-palabra con cruz.
- **Las dos «A», confirmadas.** Los lectores separaron las dos formas antes de leer: aciertan seis de seis.
- **Es edición, no una prueba sellada.** No hemos encontrado ninguna edición ni lectura anterior ([límites](lectura_bucquoy_1620.md#límites)).

### Una carta de Spínola, entera, y partida en dos en el tomo · 29 de diciembre de 2026, noche

![Arriba, el último renglón de una hoja y los primeros de otra, con su lectura en rojo; en medio, dos renglones cifrados dentro de una carta en italiano; abajo, cinco signos «A» ampliados](docs/img/carta_spinola_1620.jpg)

*La frase que pasa de una hoja a la otra, los dos renglones en italiano y los dos signos «A». Foto: Biblioteca Nacional de España, MSS/18421,
vistas 155 y 163, CC BY 4.0; recortada y anotada.*

- **Los dos bloques de la vista 155 son de una carta de Ambrosio Spínola,** del 22 de julio de 1620. Su segunda hoja está en la vista 163, con ocho
  hojas en medio. La frase cortada sigue allí.
- **Se lee entera** ([`lectura_spinola_1620.md`](lectura_spinola_1620.md)). De sus 127 palabras cifradas, 124 salen letra por letra; con 1000 claves
  barajadas, 53 como mucho. En las otras tres hemos corregido un signo.
- **Qué cuenta.** Spínola y el duque de Baviera iban a atacar a la vez. Baviera ha hecho las paces con los protestantes, y Spínola teme que todas sus
  tropas se junten en el Palatinado.
- **La misma clave da italiano.** En la copia de una carta del archiduque Leopoldo, dos renglones dicen «non se[n]za mio gran dispiacere».
- **Un error nuestro.** La «A» son dos signos: con un travesaño vale *h*; con dos, *de*. Los copiábamos igual en todo el tomo. Falta repasar las demás
  cartas.
- **Sin leer:** cuatro trozos de la copia de una carta del conde de Bucquoy (vistas 159 a 161).
- **No hemos encontrado ninguna edición ni lectura anterior** ([límites](lectura_spinola_1620.md#límites)).

### La carta del 21 de julio, casi entera: 98 de 100 palabras · 29 de diciembre de 2026

![Los tres últimos renglones de cifra de la carta, con su lectura en rojo debajo, y la fecha y la firma: «De Brusselas 21 de Julio 1620. El Marqués de Bedmar»](docs/img/carta_153_final.jpg)

*Los tres renglones de la vista 153 que nos habíamos dejado, con su lectura debajo, y la fecha y la firma. Foto: Biblioteca Nacional de
España, MSS/18421, vista 153, CC BY 4.0; recortada y anotada.*

- **La carta seguía en la página siguiente.** Creíamos que la cifra acababa en la vista 152. Tiene tres renglones más, la fecha y la firma: es
  del marqués de Bedmar, Bruselas, 21 de julio de 1620.
- **Los signos que valen palabras, alineados de nuevo.** Nos lo pidió Cyphersolver. Ahora un número subrayado o un grupo de letras puede valer
  una palabra entera, y el artículo de Rodríguez Gómez sirve de guía.
- **Prueba 3, sellada y superada.** En once vistas que nadie había copiado, las palabras que salen enteras pasan del 71 % al 80 % (674 de
  838). Los signos-palabra aciertan el 76 % de las veces; repartidos al azar, el 17 % como mucho (p99).
- **«Tregua» estaba en otra carta.** El signo 420, que no sabíamos leer, sale en la vista 233 con su glosa: «la continuación de la tregua».
- **Dos errores nuestros, corregidos.** Habíamos leído un grupo que está tachado y copiado como uno solo dos triángulos distintos.
- **Quedan dos signos sin leer.** Damos una conjetura para cada uno, marcada.
- **No hemos encontrado ninguna edición ni lectura anterior de la carta.** No hemos podido mirar por dentro dos colecciones impresas que
  podrían traerla ([detalle](lectura_152_v4.md#límites)).
- **Otra rectificación.** Dijimos que solo había dos bloques sin glosa. La vista 155 tiene otros dos, sin leer.

### Tres signos de la vista 152, corregidos en la foto · 28 de diciembre de 2026, noche

![Seis signos ampliados: tres «4» con raya, un «4» simple y dos «4» con raya de referencia](docs/img/vista152_cuatros.jpg)

*De izquierda a derecha: el «4» de* los, entrada, del *y* dificultará*, y dos «4t» seguros de la misma vista. Foto: Biblioteca Nacional
de España, MSS/18421, vista 152, CC BY 4.0; recortada.*

- **Cyphersolver ha abierto ficha** para la vista 152 y la carta del 5 de agosto: [`targets/bedmar1620`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/bedmar1620), con nuestro nombre y
  el de José Luis Rodríguez Gómez. Cuentan 62 de 80 palabras de la vista 152 que salen enteras de la clave.
- **Nos pidieron mirar un signo.** En *los*, *del* y *dificultará*, el «4» lleva la raya del «4t», que vale «l»; en *entrada* es un 4
  simple (comprobado; un lector, Claude). Lo habíamos copiado sin raya. Con la transcripción corregida
  (`resultados/sin_glosa_v2.txt`), esas tres palabras salen enteras de la clave ([`lectura_152_v3.md`](lectura_152_v3.md)).
- **Un fallo de repetición, arreglado.** `analisis/clave_combinada.py` recorría un conjunto sin ordenar, y el control de las claves
  barajadas cambiaba un poco en cada ejecución (p99 entre 0,24 y 0,25). Ahora va ordenado y da siempre lo mismo (p99 0,241). La
  conclusión no cambia: 81,3 % frente a un 25 % como mucho.

### La clave ya estaba impresa; leída con ella, la carta del 5 de agosto sale al 81 % · 28 de diciembre de 2026

![Encabezado «Copia de Carta del Marq. de Bedmar … a su Mag. a 5 de Ag.to 1620» y renglones de números y sílabas: «Señor 14 4t sen fin 83 v gen 24 13 54…»](docs/img/carta_177_cifra.jpg)

*Principio de la copia cifrada de la carta de Bedmar al Rey de 5 de agosto de 1620. Foto: Biblioteca Nacional de España, MSS/18421,
vista 177, CC BY 4.0; recortada.*

Responde a cuatro preguntas de los responsables de Cyphersolver
([issue 4580](https://github.com/dbourdeau/cyphersolver/issues/4580)).

- **La clave estaba publicada.** José Luis Rodríguez Gómez, «Criptoanálisis de una carta en cifra del conde de Oñate al archiduque Alberto y reconstrucción del nomenclátor», *Avisos. Noticias de la Real Biblioteca* 28, n.º 98 (2022), pp. 6-8, reconstruyó el nomenclátor de esta *cifra general*. Es la misma cifra: coinciden con
  nuestra tabla 88 de 102 valores de letras y sílabas. La clave es la suya, ampliada con los pares de este tomo.
- **Leída con su clave donde da valor, y la nuestra donde no**, la carta del 5 de agosto recupera el 81,3 % de las letras de su
  traducción de la época (nuestra tabla sola, 70,2 %; tablas barajadas, 25 %) y 213 de sus 342 palabras enteras. Ninguna de las dos
  fuentes había visto esa carta.
- **La vista 152 cambia de sentido.** Con la clave impresa, 401 es «Su Majestad», no «Bohemia»: las tropas de la Unión irán contra el
  ejército de Spínola ([`lectura_152_v2.md`](lectura_152_v2.md)).
- **Palabras enteras, antes de corregir:** el 53 % en las 20 vistas con glosa, del 24 % al 74 % (`resultados/palabras_enteras_v1.tsv`).
- **Tabla v2**, con la carta del 5 de agosto: 113 grupos firmes en vez de 98 (`resultados/tabla_gondomar_v2.tsv`).

### La tabla lee una carta sin glosa, y su traducción de la época lo confirma · 28 de diciembre de 2026

![Siete renglones de números y sílabas al pie de una carta: «435.13.28.san.14…»](docs/img/carta_152_cifra.jpg)

*El bloque cifrado sin glosa de la vista 152, al pie de una carta de Bruselas del verano de 1620. Foto: Biblioteca Nacional de
España, MSS/18421, vista 152, CC BY 4.0; recortada.*

- **Dos pruebas selladas, superadas.** La tabla sacada de las glosas lee cartas que no se usaron para sacarla: el 51 % de sus
  letras en la prueba 1 y el 65 % en la prueba 2, frente a un 20-24 % con tablas barajadas.
- **Bloques sin glosa.** Solo hemos encontrado dos: la carta de Bedmar al Rey de 5 de agosto de 1620 (vistas 177-178) y el pie de
  la carta de la vista 152.
- **La traducción de la época confirma la lectura.** La carta al Rey está en claro dos páginas después. La tabla, sin tocarla,
  recupera el 70 % de sus letras; las barajadas, el 19 %.
- **Una corrección el mismo día.** Primero dimos un 74,5 %, con una tabla que había visto la vista 171. Esa vista es otra copia de
  media carta con la misma cifra, así que repetimos el cotejo sin ella.

## Todas las pruebas, en orden

| Prueba | Pregunta | Resultado | Medida | Umbral |
|:---:|:---|:---:|:---:|:---:|
| 1 | ¿Lee la tabla de las glosas cinco vistas apartadas? | Superada | 51 % de la glosa; barajadas p99 20 % | > p99 de las barajadas y ≥ 39 % |
| 2 | ¿Lee mejor la tabla ampliada, sin nulos, otras cinco vistas apartadas? | Superada | 65 % frente a 48 % de la tabla de la prueba 1; barajadas p99 24 % | > p99 y al menos 5 puntos más |
| 3 | ¿Lee mejor la tabla con los signos-palabra alineados de nuevo, en once vistas apartadas? | Superada | 80,4 % de las palabras enteras frente a 70,5 % con la clave anterior; letras, 0,872 frente a 0,826; signos-palabra, 76 % (azar p99 17 %) | ≥ 5 puntos más; ≥ 0,02 más; ≥ 50 % y > p99 |
| 4 | ¿Son dos los signos «A» en todas las cartas copiadas: con un travesaño, *h*; con dos, *de*? | Superada | los 2 sitios donde la glosa pide *de* llevan dos travesaños, y solo 1 de los otros 82; controles, 16 de 16; formas barajadas, p = 0,0001 | 2 de 2; 4 como mucho de 82; ≥ 14 de 16 controles |
| — | Cotejo de la carta de 177-178 con su traducción, tabla sin la vista 171 (sin sellar) | Coincide | 70,2 % de la traducción; barajadas p99 18,7 % | — |
| — | Cinco trozos cuya traducción apareció después en otra página, tabla v4 ya publicada (sin sellar) | Coincide | 277 de 326 palabras enteras (85,0 %); letras, 88,9 %; valores al azar, 32 palabras como mucho | — |
| — | La misma carta con la clave impresa de Rodríguez Gómez (2022) donde da valor, la nuestra donde no (sin sellar) | Casa | 81,3 %; 213 de 342 palabras enteras; barajadas p99 25,3 % | — |

Detalle, predicciones selladas y límites en [`informe_gondomar.md`](informe_gondomar.md). Huellas de las predicciones, en
[`resultados/PREDICCIONES_SELLADAS.tsv`](resultados/PREDICCIONES_SELLADAS.tsv).

## Límites

- **Lectores que son el mismo modelo.** Toda la transcripción la hizo Claude: casi siempre un solo lector; en la prueba 3, tres lectores que
  no conocían la clave ni la predicción, y en la 4, dos que solo veían recortes sueltos. Pueden compartir errores. En dos vistas se vieron de refilón palabras sueltas de la
  glosa antes de acabar de copiar la cifra; está anotado.
- **La medida es parcial.** Cuenta las letras de la glosa que salen en orden en la lectura; no dice que la lectura sea limpia.
- **Las lecturas de las cartas del 8, el 21 y el 22 de julio son edición:** no tienen glosa ni traducción con que cotejarse.
- **La lectura comentada casa con la clave.** De las letras que van sin corchetes, el 96 % (177-178) y el 100 % (152-153) están en la
  salida literal con que se leyó cada bloque.
- **Búsqueda de lecturas anteriores.** La clave de esta *cifra general* la publicó Rodríguez Gómez (2022), a partir de una carta del conde de Oñate; nos la señalaron los responsables de Cyphersolver el 28 de diciembre de 2026. El tomo no está en el catálogo de Cyphersolver (comprobado el 27 de diciembre de 2026). No
  hemos encontrado ninguna lectura anterior.

## Cómo reproducirlo

Los programas solo leen las transcripciones de estas cartas y el texto del *Quijote* (Proyecto Gutenberg, libro 2000, en
`datos/referencia/`). Las fotos no van en el repositorio: se descargan de la BNE, como explica
[`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/prueba_tabla_glosas.py . comprobar
python3 -I analisis/prueba_tabla_ampliada.py . comprobar
python3 -I analisis/leer_sin_glosa.py . resultados/sin_glosa_v1.txt
python3 -I analisis/cotejar_traduccion_sin171.py .
python3 -I analisis/cotejo_lectura_gondomar_v2.py . lectura_sin_glosa.md v3
python3 -I analisis/contar_carta_152_153.py .
python3 -I analisis/tabla_gondomar.py .
python3 -I analisis/tabla_gondomar_v2.py .
python3 -I analisis/contar_palabras.py .
# estos necesitan una copia local de la clave impresa (no está en este repositorio):
python3 -I analisis/cotejar_rodriguez2022.py .
python3 -I analisis/clave_combinada.py . v2
python3 -I analisis/prueba_signos_palabra.py . comprobar
python3 -I analisis/tabla_gondomar_v3.py .
python3 -I analisis/leer_carta_spinola_1620.py .
python3 -I analisis/leer_carta_bucquoy_1620.py .
python3 -I analisis/cruz_forma_en_a.py .
python3 -I analisis/prueba_dos_a.py . comprobar
python3 -I analisis/a_es_h.py .
python3 -I analisis/tabla_gondomar_v4.py .
python3 -I analisis/medir_v3_v4.py .
python3 -I analisis/leer_sueltos_v5.py .
python3 -I analisis/tabla_gondomar_v5.py .
```

## Licencia y créditos

- **Fotos:** Biblioteca Nacional de España, MSS/18421, CC BY 4.0.
- **Clave impresa:** José Luis Rodríguez Gómez, *Avisos. Noticias de la Real Biblioteca* 28, n.º 98 (2022), pp. 6-8. Se cita; no se reproduce.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
- **Este trabajo:** el código va con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0
  ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcripción, tabla y lectura hechas con Claude Code (Claude, de Anthropic), dirigido por el autor.
