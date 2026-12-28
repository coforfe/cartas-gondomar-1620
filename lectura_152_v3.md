# Vista 152: lectura con palabras separadas, versión 3 (2026-12-28, noche; edición, no prueba)

**Qué cambia respecto a la v2** ([`lectura_152_v2.md`](lectura_152_v2.md), que se conserva). Tres signos «4» de la vista, mirados de
nuevo en la foto ampliada a petición de Cyphersolver (issue 4580), llevan la raya del 4 atravesado («4t», que vale «l»): en *los*, *del*
y *dificultará*. La transcripción nueva es [`resultados/sin_glosa_v2.txt`](resultados/sin_glosa_v2.txt); la figura,
[`docs/img/vista152_cuatros.jpg`](docs/img/vista152_cuatros.jpg). Con ella, esas tres palabras salen enteras de la clave. El «4» de
*en[t]rada* es un 4 simple y se queda como estaba. Lo miró un solo lector (Claude); ninguna persona lo ha revisado.

**Qué es.** El pie cifrado de una carta de Bruselas del verano de 1620, sin glosa y sin traducción. Se lee con la clave combinada
(`python3 -I analisis/clave_combinada.py . v2`, salida en `resultados/clave_combinada_v2.txt`):
- donde el nomenclátor impreso de José Luis Rodríguez Gómez da valor (*Avisos. Noticias de la Real Biblioteca* 28, n.º 98, 2022,
  pp. 6-8), se toma ese valor;
- donde no, nuestra tabla v2 (todos los pares del tomo y la carta del 5 de agosto). La vista 152 no se usó para sacar ninguna de
  las dos tablas.
De los 151 grupos, 129 toman el valor del artículo; 17, el de nuestra tabla (4 de ellos dudosos); 5 no se han visto nunca.

**Cómo leerla.** Sin corchetes, lo que sale de la clave. Entre corchetes, lo dudoso: [·] es un grupo sin leer; [l] es una letra
corregida; [¿Liga?] es una conjetura. «Dudoso» incluye los grupos de nuestra tabla con menos de 3 usos o respaldo bajo.

**Salida de la clave** (comprobado; sin tocar):

> uuestraseñoriaauraentendidocomoelduquedebauieraaechounaformade·opazconlosereiesdealemaniadeedemandelaunionquisradearto·para
> laenoradaquiauiadeazerelnueuaedoeiercitodesumaiestadporquiquedandodesembarazadosdelasfuerzasdeldebauieraquisontodaslasdela
> conuiniente·acudiranaresistiralasdesumaiestadconquisedi·ficultarala·mucho

**Lectura con palabras separadas** (inferido):

> Vuestra Señoría aurá entendido cómo el duque de Baviera ha hecho una forma de [·] o [paz] con los herejes de Alemania, [de e de
> man] de la Unión, que [se]rá de harto [·] para la en[t]rada que auía de hazer el nueuo [e] [·] exército de Su Majestad; porque,
> quedando desembaraçados de las fuerzas del de Baviera, que son todas las de la [¿Liga?] [·], acudirán a resistir a las de Su
> Majestad, con que se di[·]ficultará la [·] mucho.

**Notas.**
- *[paz]*: 170^ sale una sola vez en nuestros pares, como «paz».
- *los, del, dificultará*: en la v2 iban como [l]os, de[l] y dificu[l]tará, porque se habían copiado como «4». En la foto llevan la
  raya del «4t» (comprobado; un lector), que vale «l» en el artículo.
- *en[t]rada*: el «4» es simple, sin raya (comprobado). El artículo le da «o» y nuestra tabla «t» (respaldo 0,35); el sentido pide «t».
- *que* frente a *qui*: el artículo da zin = qui; nuestra tabla, zin = que (105 usos). Aquí se escribe «que».
- *[¿Liga?]*: el grupo 105 lo da nuestra tabla una sola vez, como «conuiniente». En el artículo, el 105 queda sin resolver en «una
  105 entre el alemán, S.A. y los duques de Saxonia y Babiera para asistirse», donde «liga» encaja. Es una conjetura.
- *sel*: tampoco lo resuelve el artículo («venga a la sel de la Austria superior»).
- *[de e de man]*: 8, 27, v+, 93 y v no se dejan leer con seguridad.

**Tema (inferido).** Baviera ha hecho una paz o tregua con los protestantes de Alemania, la Unión. Libres de las fuerzas de
Baviera, que son todas las de la Liga católica, las de la Unión podrán acudir a resistir al nuevo ejército de Su Majestad, el de
Spínola, que va a entrar en el Palatinado. Encaja con el tratado de Ulm de julio de 1620 entre la Liga y la Unión (contexto
conocido; NO VERIFICADO aquí con otra fuente).

**Corrección a la lectura anterior.** En `lectura_sin_glosa.md` se leía «a resistir a las de Bohemia», con 401 = «bohemia»
(respaldo 0,33). Según el artículo, 401 = Su Majestad, y la frase cambia de sentido.

**Límite.** No hay descifrado de la época con que cotejarla. Un solo lector y una sola copia.
