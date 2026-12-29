# Reading of the ciphered blocks without a gloss (2026-12-28)

**What this is.** The key from tests 1 and 2, trained on all the cipher-and-gloss pairs (3876 groups), was applied to three stretches
that have no gloss in the margin. This is an edition, not a test. Literal output in `resultados/lectura_sin_glosa_v1.txt`; cipher in
`resultados/sin_glosa_v1.txt`. The letter on views 152-153 is now read with another key, table v3; its section explains it. The quotations stay in the Spanish of 1620; an English summary follows each one.

**Note:** view 171, which has a gloss, is another copy of the second half of the letter on 177-178. That part had already been read by
Gondomar's secretariat; what is new in 177-178 is mostly the beginning.

**How to read this page.**
- *Output of the key* (checked): what `analisis/leer_sin_glosa.py` gives, each group with its most frequent non-null value, untouched.
- *Proposed reading* (inferred): the output with regularised spelling and split into words. Brackets hold what is filled in or
  corrected by hand; [·] is a group that has not been read.

**Correction to the inventory.** The inventory marked views 74, 88, 121 and 232 as unglossed, but they do have a marginal gloss. On 28
December we said that blocks without a gloss were found only on 152 and 177-178. That is not so (seen in the photos on 29 December). Those on views 155
and 163 belong to a letter from Spínola, now read: [`lectura_spinola_1620.md`](lectura_spinola_1620.md#in-english). On views 159 to 161 there are four
more, in the copy of a letter from the Count of Bucquoy, also read: [`lectura_bucquoy_1620.md`](lectura_bucquoy_1620.md#in-english). There may be others.

## Bedmar's letter to the King, 5 August 1620 (views 177 and 178)

View 177 is headed “Copia de Carta del Marq. de Bedmar … a su Mag. a 5 de Ag.to 1620” (copy of a letter of the Marquis of Bedmar to
His Majesty). All of it is in cipher except “Señor” and the closing.

**The translation of the time exists.** On the right-hand page of view 178 and at the top of 179 the same letter is written in clear;
a pencil note at the top says “84 traduc…”. It was noticed after the cipher had been read. It was copied
(`resultados/traduccion_177_178.txt`, commit babec2c) without changing the key, and compared (`analisis/cotejar_traduccion_sin171.py`):

| Key used for the reading | Share of the translation recovered |
|:---:|:---:|
| All pairs except view 171, without nulls | 70.2% |
| The same, with nulls | 64.3% |
| 200 shuffled keys (p99) | 18.7% |

That is 820 groups against 1558 letters of translation, with p = 0.005 (`resultados/cotejo_traduccion_177_178_sin171.txt`).

**Same-day correction.** The first comparison used the key built from all the pairs and gave 74.5%. But view 171, which is among those
pairs, carries with its gloss the second half of this same letter in the same cipher: 418 groups in identical runs. That figure was
inflated. The right one is from the key without view 171, which has not seen this text: **70.2%**.

**Proposed reading (inferred).** What is outside brackets comes from the cipher. What is in brackets is missing or wrong in the output
and has been completed from the translation of the time; “…” is a skipped stretch.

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

*In English.* The English resident at this court spoke to Their Highnesses on behalf of his King: rumour had it that the army being
raised here was to invade the Palatinate. He was answered with good general words and, having asked for a written answer, was given
one to the same effect. Two special ambassadors then came, and all their requests were that any action against the Palatinate be
suspended; they were assured that Archduke Albert had not yet decided what to do with the army gathered now. They visited Bedmar,
who referred them to Their Highnesses' answer, but felt bound to add how unjust and scandalous were the actions of the Elector
Palatine in rebelling without cause against the Emperor, his natural lord, usurping his kingdoms, after accepting him by express
vote as King of Bohemia and electing him Emperor; and that the King of England himself, though his father-in-law, disapproved. They
heard it all well. Bedmar noticed that they called the Palatine “the King's son-in-law”, a middle term invented so as not to
prejudice him nor offend the Emperor, nor Your Majesty and your house.

**Historical comment.** In the summer of 1620 Spínola's army was being made ready in Flanders to enter the Palatinate. James I of
England was the father-in-law of Frederick V, the Elector Palatine whom the Bohemian rebels had chosen as their king. His agent in
Brussels and two special ambassadors asked the Archdukes not to attack. Bedmar tells the King how he answered them. He also says that
the English called Frederick “the King's son-in-law”, without giving him the title of King of Bohemia (checked in the translation;
the context is well known, NOT VERIFIED here against another source).

## Bedmar's letter to Gondomar, 21 July 1620 (views 152 and 153)

The cipher starts at the foot of view 152 and ends at the top of 153. It has no gloss and no translation has been found. Below it, in clear,
come the date and the signature: “De Brusselas 21 de Julio 1620. El Marqués de Bedmar”.

**Which key is used.** Since 29 December 2026, our table v3: this volume's cipher-and-gloss pairs, aligned again with the printed
nomenclator of José Luis Rodríguez Gómez (*Avisos. Noticias de la Real Biblioteca* 28, no. 98, 2022, pp. 6-8) as a guide. It never saw this
letter.

**Output of the key** (checked, `resultados/lectura_152_153_v4.txt`; 12 of the 207 signs were read separately, with the reason given):

```text
usauraentendidocomoelduquedebauieraaechounaformadetreguaopazconloseregessdealemaniaquellamandelaunionqueseradearto·paral
aentradaqueauiadeazerelnueuoexercitodesumagestadporquequedandodesembarazadosdelasfuerzasdeldebauieraquesontodaslasdelali
gacatolicaacudiranaresistiralasdesumagestadconquesedifficultarala·muchomasdeloquesepensauaiasiseuamirandoenellodesdelueg
oconmuchaatencionpararesoluerloquemasconuenga
```

**Proposed reading (inferred).** 98 of its 100 words are read. What is in brackets is conjecture. The reasons are in
[`lectura_152_v4.md`](lectura_152_v4.md#in-english).

> V.S. aurá entendido cómo el duque de Bauiera ha hecho una forma de tregua o paz con los hereges de Alemania que llaman de la Unión,
> que será de harto [¿estorbo?] para la entrada que auía de hazer el nueuo exército de Su Magestad; porque, quedando desembarazados de
> las fuerzas del de Bauiera, que son todas las de la Liga Católica, acudirán a resistir a las de Su Magestad, con que se difficultará
> la [¿empresa?] mucho más de lo que se pensaua; y así se ua mirando en ello desde luego con mucha atención para resoluer lo que más
> conuenga.

*In English.* “Your Lordship will have understood how the Duke of Bavaria has made a kind of truce or peace with the heretics of Germany whom
they call ‘of the Union’, which will be a great [hindrance?] to the entry that His Majesty's new army was to make; because, being rid of the
forces of the Duke of Bavaria, which are all those of the Catholic League, they will hasten to resist those of His Majesty, whereby the
[undertaking?] will become much harder than was thought; and so it is already being looked into with great attention, to decide what is most
fitting.”

**What it is about.** The Duke of Bavaria has come to terms with the Protestants of Germany, the Union. Rid of Bavaria's forces, which are
those of the Catholic League, they will be free to go against the King's new army, the one Spínola is to take into the Palatinate. It is the
Treaty of Ulm, of 3 July 1620. Two other letters in the volume tell the same in clear (view 155, checked in the photo); one is
[Spínola's of 22 July](lectura_spinola_1620.md#in-english).

**What changes from the reading of 28 December.**
- The cipher was not complete: the three lines of view 153, the date and the signature were missing. We had said the writer was unknown.
- “el nueuo [e] [·] exército” was “el nueuo exército”: the group is struck out in the letter.
- “[de e de man] de la Unión” was “que llaman de la Unión”: we had copied two different triangles as the same sign.
- 420 = *tregua* (truce), 105 = *liga* (league) and zu = *católico* (Catholic) now come from glosses on other letters of the volume.
- The earlier versions are kept, in Spanish: [`lectura_152_v2.md`](lectura_152_v2.md) and [`lectura_152_v3.md`](lectura_152_v3.md).

**Correction (28 December 2026).** The first reading, made only with our table from tests 1 and 2, said “acudirán a resistir a las de
Bohemia” (they will hasten to resist those of Bohemia). That was a mistake: group 401 is “Su Majestad” (His Majesty), so the army they will
resist is the Spanish one. The output of that reading is still in `resultados/lectura_sin_glosa_v1.txt`.

## Limits

- With the key from tests 1 and 2, in the three stretches, between 56% and 63% of the groups have a firm value: seen 3 times or more and supported by at least half
  their uses. The rest are doubtful or have never been seen.
- The reading of views 152-153 has no gloss or translation to be checked against.
- The translation of 177-178 was seen after the cipher was read, but before the comparison was computed; it is not a sealed test.
- What is outside brackets in both readings is, in order, in the literal output each was read from: 96.1% of the letters in 177-178 and
  100% in 152-153 (`analisis/cotejo_lectura_gondomar_v2.py . lectura_sin_glosa.md v3`).
