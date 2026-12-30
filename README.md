# Ciphered letters to the Count of Gondomar, 1620: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas#carta-1620).**

> **Status:**
> - **The key of the time has been rebuilt and passed three tests**, with the prediction sealed before looking.
> - **Most of the ciphers in the volume were already read by Gondomar's secretariat**: their decipherment is written in the margin.
> - **We have read four letters that have no gloss.** For Bedmar's to the King, of 5 August, the volume holds the translation of the time, which
>   confirms the reading. Of Bedmar's to Gondomar, of 21 July, we read 99 of its 100 ciphered words. Ambrogio Spínola's to Gondomar, of 22
>   July, and the Count of Bucquoy's to Spínola, of 8 July, can be read whole. These three have no translation.
> - **The key was already in print** (Rodríguez Gómez, *Avisos* 98, 2022), rebuilt from another letter; we found it after our own. We have found no earlier reading of these letters. Reported to Cyphersolver: [notice 4580](https://github.com/dbourdeau/cyphersolver/issues/4580); it has an entry there, [`bedmar1620`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/bedmar1620).
>   **Still to come:** review by an expert.

**Go to:** [Context and people](#historical-context-and-people) · [What they say](#what-they-say-in-spanish-and-in-english) · [The key and the system](#the-key-and-the-cipher-system) ·
[Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [Limits](#limits) ·
[Reproducing it](#how-to-reproduce-it)

## Executive summary

*Last updated: 30 December 2026.*

Diego Sarmiento de Acuña, **Count of Gondomar**, was Philip III's ambassador in London. In 1620 he received many letters from
Brussels, nearly all from the **Marquis of Bedmar**, the king's ambassador to the Archdukes Albert and Isabella. The Biblioteca
Nacional de España keeps them in one volume, MSS/18421, and publishes it openly. There is cipher on 90 of its 265 views. On many of
them, Gondomar's secretariat wrote the clear text in the margin.

This is a historical and linguistic study. “Cipher”, “key” and “decipher” refer only to these seventeenth-century texts.

![Left, lines of numbers and syllables such as “san 142 q car gen”; right, the same letter in ordinary handwriting: “El residente, o agente como aquí dizen, de Ingalaterra que está en esta corte…”](docs/img/carta_1620_cifra_y_traduccion.jpg)

*Bedmar's letter to the King, 5 August 1620. Left, the end of the ciphered copy; right, the “translation” of the time, the same letter
in clear. Photo: Biblioteca Nacional de España, MSS/18421, view 178, CC BY 4.0; cropped.*

### What we know

- **The marginal gloss is the decipherment of the time.** We checked it on a ciphered letter from the King to Bedmar that has its clear
  copy in the same volume: the groups of numbers match the copy word for word.
- **The key comes from those glosses.** We matched cipher and gloss group by group, with an automatic alignment, on part of the
  letters.
- **Test 1** (sealed): that key reads five views not used to build it. It recovers 51% of the letters of their gloss; 200 shuffled
  keys, 20% at most (p99).
- **Test 2** (sealed): with more pairs, and reading each group with its most frequent value, it recovers 65% on five other set-aside
  views. Shuffled keys stay at 24%.
- **Test 3** (sealed): with the pairs aligned again, and the printed key as a guide, 80% of the words come out whole on eleven set-aside
  views. With the previous key, 71% did.
- **Test 4** (sealed): the “A” is two signs. With one crossbar it is *h*; with two, *de*. Two blind readers agree on all 103, and the gloss confirms it.
- **Check against a translation of the time.** A letter from Bedmar to the King is entirely in cipher with no gloss, and its
  translation is two pages later. The key recovers 70% of its letters without having seen that text; shuffled keys, 19%.
- **Another check, on five new stretches.** Their translation of the time was on another page of the volume. Table v4, published one day before we found it, reads 277
  of their 326 words whole (85%); with values dealt out at random, 32 at most ([`lectura_onate_1620.md`](lectura_onate_1620.md#in-english)).

### What we do not know

- **Whether there is more than one key in the volume.** Bedmar's letters read worse than the King's.
- **The values of rare groups.** Of the 403 signs in table v5, 176 are firm: seen three times or more in our pairs, with the same value in at
  least half of the cases.
- **One sign in the letter of 21 July:** underlined 22. We have a conjecture, not a reading.
- **Who “is still of the same mind”** in Bedmar's letter of 22 December (view 256): two signs unread.
- **What the rest of the cipher says.** We have copied the cipher of 45 of the 90 views. On nearly all the others the translation of the time can be seen.
- **How much the transcription errs.** Nearly all of it was made by a single reader, a Claude model. The letter of 21 July has two readers,
  both Claude models: they agree on 205 of 207 signs. So do the one of 22 July, 330 of 339, and the
  one of 8 July, 332 of 336.

<!-- contexto -->
## Historical context and people

**Why it was written.** In 1619 the Bohemian rebels chose as king Frederick V, Elector Palatine and son-in-law of James I of England. In the summer of 1620 Spínola gathered an army in Flanders to enter the Palatinate, and in September he took its first strongholds.

**What was worrying them.** That James I might go to war to defend his son-in-law's lands. His envoys asked in Brussels that the army not be sent against the Palatinate. Bedmar answered that the Elector had rebelled against the Emperor without cause, and noticed that the English did not call him King of Bohemia but “the King's son-in-law”.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Felipe-III-de-Espana_A-Vidal.jpg"><img src="docs/img/retratos/1605_felipe_iii.jpg" width="110" alt="Portrait of Philip III"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Philip_III_of_Spain">Philip III</a></b><br>recipient of the copy of 5 August</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Isabella_Rubens.jpg"><img src="docs/img/retratos/1629_isabel_clara_eugenia.jpg" width="110" alt="Portrait of Isabella Clara Eugenia"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Isabella_Clara_Eugenia">Isabella Clara Eugenia</a></b><br>with Archduke Albert, “Their Highnesses”</sub></td>
</tr>
</table>

- *Writer:* the **[Marquis of Bedmar](https://en.wikipedia.org/wiki/Alfonso_de_la_Cueva,_1st_Marquess_of_Bedmar)**, Alonso de la Cueva, Philip III's ambassador to the Archdukes in Brussels; **[Ambrogio Spinola](https://en.wikipedia.org/wiki/Ambrogio_Spinola)**, who commands the army (the letter of 22 July); the **[Count of Bucquoy](https://en.wikipedia.org/wiki/Charles_Bonaventure_de_Longueval,_2nd_Count_of_Bucquoy)**, who commands the Emperor's in Austria (the one of 8 July, to Spinola), and other correspondents.
- *Recipient:* the **[Count of Gondomar](https://en.wikipedia.org/wiki/Diego_Sarmiento_de_Acu%C3%B1a,_1st_Count_of_Gondomar)**, Diego Sarmiento de Acuña, ambassador in London; the copy of the letter of 5 August is addressed to **[Philip III](https://en.wikipedia.org/wiki/Philip_III_of_Spain)**.
- *Mentioned:* **[James I](https://en.wikipedia.org/wiki/James_VI_and_I)** of England; his son-in-law **[Frederick V](https://en.wikipedia.org/wiki/Frederick_V_of_the_Palatinate)**, the Elector Palatine; “Their Highnesses”, **[Archduke Albert](https://en.wikipedia.org/wiki/Albert_VII_of_Austria)** and **[Isabella Clara Eugenia](https://en.wikipedia.org/wiki/Isabella_Clara_Eugenia)**; and **[Maximilian of Bavaria](https://en.wikipedia.org/wiki/Maximilian_I,_Elector_of_Bavaria)**, head of the Catholic League.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Philip III:** Pedro Antonio Vidal, 1617. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Felipe-III-de-Espana_A-Vidal.jpg)
- **Isabella Clara Eugenia:** workshop of Rubens, about 1615; National Gallery, London. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Isabella_Rubens.jpg)

</details>

<!-- /contexto -->

## What they say, in Spanish and in English

Full commented reading: [in English](lectura_sin_glosa.en.md) · [en español](lectura_sin_glosa.md).

### Bedmar to the King, Brussels, 5 August 1620 (views 177 and 178)

- England's agent in Brussels spoke to the Archdukes on behalf of his king: rumour had it that the new army was meant to invade the
  Palatinate.
- Then two special ambassadors of James I came. They asked that any action against the Palatinate be suspended; they were told that
  Archduke Albert had not yet decided what to do with the army.
- They visited Bedmar, who referred them to Their Highnesses' answer. He added that the Elector Palatine's actions were unjust and
  scandalous: he had rebelled against the Emperor, his natural lord, after accepting him as King of Bohemia and electing him Emperor.
- Bedmar notes that the English do not call Frederick King of Bohemia but “the King's son-in-law”: “a middle term they must have
  invented so as not to prejudice him nor offend the Emperor”.

*En español.* Bedmar cuenta a Felipe III que el agente de Jacobo I y dos embajadores extraordinarios pidieron a los Archiduques que el
nuevo ejército no fuera contra el Palatinado. Él respondió que el Palatino se había rebelado sin causa contra el Emperador, y notó que
los ingleses llamaban a Federico «el yerno del Rey», un término medio para no ofender al Emperador.

### Bedmar to Gondomar, Brussels, 21 July 1620 (views 152 and 153)

The ciphered part, whole (inferred; brackets hold a conjecture; the reasons are in [`lectura_152_v4.md`](lectura_152_v4.md#in-english)):

> “Your Lordship will have understood how the Duke of Bavaria has made a kind of truce or peace with the heretics of Germany whom they call
> ‘of the Union’, which will be a great [hindrance?] to the entry that His Majesty's new army was to make; because, being rid of the forces
> of the Duke of Bavaria, which are all those of the Catholic League, they will hasten to resist those of His Majesty, whereby the
> undertaking will become much harder than was thought; and so it is already being looked into with great attention, to decide what is
> most fitting.”

- It is the news of the Treaty of Ulm, of 3 July 1620. No longer threatened by Bavaria, the German Protestants will be free to go against the
  army Spínola is to take into the Palatinate.
- Two other letters in the same volume tell of the agreement in clear (view 155, checked in the photo); one is Spínola's, just below.

*En español.* El duque de Baviera ha hecho «una forma de tregua o paz» con los protestantes alemanes de la Unión (el tratado de Ulm). Libres de
las fuerzas de la Liga Católica, irán contra el nuevo ejército de Su Majestad, y la campaña de Spínola será mucho más difícil de lo que se
pensaba.

### Spínola to Gondomar, Brussels, 22 July 1620 (views 154, 155 and 163)

The whole letter, clear and ciphered, is in [`lectura_spinola_1620.md`](lectura_spinola_1620.md#in-english). The ciphered part (inferred; brackets hold
corrections):

> “[that the men be in] Koblenz (the country of Trier) by 18 August, which is when we reckon the troops from Italy could arrive there. And when we stand
> at this point, and agreed with the Duke of Bavaria that at the same time as the entry into the Palatinate was made from here, he was to break with the
> Protestants over there with the army he has […]
>
> [I leave Your Lordship to consider] the anxiety into which this news has put us at such a moment. The Duke of Bavaria [says] that he will assist the
> Emperor in the matter of Bohemia. We shall see what comes of it. And meanwhile it is certain that the army the Protestants had against the Duke of
> Bavaria will now all gather in the Palatinate.”

- **The plan was to attack at the same time:** Spínola in the Palatinate and Bavaria on his side. The Treaty of Ulm undid it.
- **The meeting point was Koblenz,** on 18 August, with the troops coming from Italy.

*En español.* Spínola cuenta a Gondomar que su gente se iba a reunir en Coblenza el 18 de agosto, y que el duque de Baviera había concertado atacar a los
protestantes a la vez. Baviera acaba de hacer las paces con ellos, así que todo su ejército se juntará en el Palatinado, contra él.

### The Count of Bucquoy to Spínola, 8 July 1620 (views 159 to 161)

Spínola sent Gondomar a copy with his own letter. The whole of it, clear and ciphered, is in
[`lectura_bucquoy_1620.md`](lectura_bucquoy_1620.md#in-english). The ciphered part (inferred; brackets hold what is in clear, supplied or corrected):

> “[The Duke of Bavaria is so punctual a prince] that he never fini[sh]es composing and adjusting his designs. Others do not put their delay down to this,
> although [His] Imperial Majesty, by word of mouth, but through a very trusted person, tells me to be sure that all will go well; but of this I still see
> no effect.
>
> [The greatest harm that can come to us is] from that side, from Hungary. And while the people of that kingdom are at their Diet, if they saw the arms of
> [His] Imperial Majesty prosper, I think they would go with the bridle in their hand. And the help they so hastily promise now would set out more slowly.
> But we [gi]ve room for everything with our own slowness, and please God it may not be at great cost and harm.
>
> [In short, there is no lack] of traitors here, only of the punishment they deserve.
>
> [I am anxious about] the town of Krems (which is our crossing of the Danube). [His] Imperial Majesty wants me to keep an eye on Vienna until things are
> better set on their way.”

- **Bucquoy commands the Emperor's army in Austria** and is waiting for help that does not come. Bavaria had just signed the Treaty of Ulm, and he did not
  know it yet: he reports it as “nonsense” spread by the enemy.
- **Krems** is a town on the Danube, upstream from Vienna.

*En español.* Bucquoy, que manda el ejército del Emperador en Austria, se queja a Spínola de que Baviera nunca acaba de fijar sus planes. Teme un ataque
desde Hungría, dice que hay traidores sin castigo y le preocupa Krems, su paso del Danubio, mientras el Emperador quiere que vigile Viena.

### The Count of Oñate's letter, 10 June 1620 (views 125 to 127)

The copy is in cipher, and its translation of the time is on a loose leaf in the volume. The whole of it is in
[`lectura_onate_1620.md`](lectura_onate_1620.md#in-english). In short:

- Bavaria wants to occupy Ulm, subdue Upper Austria and enter Bohemia. Saxony advises against it: it would take long and anger the free cities.
- Saxony asks for the Lusatias in pledge for its expenses, and the Emperor grants them.
- Bucquoy is ordered to risk nothing until the others arrive. The Bohemians want a battle before that.

*En español.* Baviera quiere ocupar Ulma, someter la Alta Austria y entrar en Bohemia. Sajonia lo desaconseja y recibe las Lusacias en prenda de sus gastos. Bucquoy tiene
orden de no arriesgarse hasta que lleguen los demás; los bohemios quieren dar antes la batalla.

### Bedmar to Gondomar, Brussels, 22 December 1620 (view 256)

Three ciphered lines, the only ones copied so far for which we have found no translation (inferred; the ciphered part in bold):

> “…and since what they contain is of such weight, **and the time of its effects is so near, it is very necessary to know whether [· ·] is still of the same mind**; and
> so I beg Your Lordship to let me know as soon as possible.”

*En español.* «…y por ser de tanta consideración lo que contienen, y estar tan cerca el tiempo de los efectos de ello, es mui necesario sauer si está [· ·] todauía en
el mismo propósito; y assí suppl.co a V.S. se sirua de auisarme dello con la mayor breuedad que sea possible».

<!-- clave -->
## The key and the cipher system

**Origin.** This is the *cifra general* of 1620, whose key was already published: José Luis Rodríguez Gómez, «Criptoanálisis de una carta en cifra del conde de Oñate al archiduque Alberto y reconstrucción del nomenclátor», *Avisos. Noticias de la Real Biblioteca* 28, no. 98 (2022), pp. 6-8. He rebuilt it from a letter of the Count of
Oñate to Archduke Albert (Vienna, 28 June 1620; Real Biblioteca, II/2209, doc. 69). We first built our table, without knowing of the
article, from the cipher-and-gloss pairs of this volume. Compared with his, 88 of 102 letter and syllable values agree. Our pairs add
some values his table lacks (24 = o, 28 = u, 419 = Saboya, 23 underlined = Francia), and his table gives many words ours had only as
fragments. We do not reproduce his table; we cite it. Details in [`informe_gondomar.md`](informe_gondomar.md).

**The system** combines four devices:
- **Swapped syllables.** One syllable is written and another with the same vowel is read, through fixed frames:

| Frame | Stands for | Examples |
|:---:|:---:|:---:|
| f·n | s· | fan sa, fen se, fin si, fon so, fun su |
| g·n | t· | gan ta, gen te, gin ti, gon to |
| s·n | r· | san ra, sen re, sin ri, son ro |
| f·r | p· | far pa, fer pe, fir pi, for po, fur pu |
| c·r | p·r | car par, cer per, cor por |
| x·r | g· | xar ga, xor go, xur gu |
| z·n | que | zin, zan, zen |

- **Reversed syllables:** os = no, as = na, es = ne, is = ni.
- **Swapped letters:** v = n, y = l, q = r, t = n, m = b, z = f, f = p, x = g.
- **One- and two-digit numbers** for letters and syllables, several for the same one: 10, 12 and 13 = a; 14, 16 and 17 = e; 22 and
  24 = o; 83 = de, 85 = do, 91 = co, 87 = ca, 72 = es, 71 = as, 74 = os.
- **Three-digit numbers**, nearly always with a mark above, for words: 446 = venecianos (Venetians), 177 = rey (king), 188 = respuesta
  (answer), 419 = Saboya (Savoy), 175 = qual (which), 171 = particularmente (particularly), 420 = tregua (truce), 105 = liga (league),
  170 = paz (peace), 435 = V.S. (Your Lordship), 436 = V.S.I. (Your Most Illustrious Lordship), 401 = Su Majestad (His Majesty),
  134 = necesidad (need), 407 = suceso (outcome), 410 = socorro (help).
- **Underlined numbers**, also for words: 13 = España (Spain), 16 = estado (state), 17 = execución (execution), 18 = exército (army),
  23 = Francia (France), 36 = forma (form), 71 = hereges (heretics), 10 = esfuerço (effort), 33 = fuerça (force), 56 = gasto (expense),
  79 = Inglaterra (England).
- **Groups of letters that stand for a word:** tra = duque (duke), mu = Baviera (Bavaria), sul = embaxador (ambassador), sil = effecto (effect),
  sal = enemigo (enemy), zu = católico (Catholic), tre = Duque de Saboya (Duke of Savoy), tri = Duque de Mantua (Duke of Mantua), sel = empresa (undertaking), ho = batalla (battle), Va = ciudad (city), cos = dilación (delay),
  po = conuiniente (fitting), me = bueno (good). A circle with a cross inside and a stem below = Dios (God).
- **A stroke or cross** sometimes changes the value: 4 with a stroke = l; q with a stroke below = s; “A” with one crossbar = h, with two = de (test 4).
- **A small 7 below doubles the letter:** y (= l) with a 7 = ll; 26 and 28 (= u), uu; 12 (= a), aa.
- **A cross after a word sign** gives it the ending *-a*: *otro* and *otra* (other), *camino* (road) and *camina* (walks), *imperio* (empire) and *imperia-l*
  (inferred; it fits 22 of the 25 word signs with a cross, [list](resultados/cruz_forma_en_a_v1.txt)).
- **Numbers with an “x” or several crosses above** (76, 77, 78, 79, 96) stand for nothing; they mark the beginning or the end of a ciphered stretch.

**The most frequent groups**:

| Group | Value | Group | Value | Group | Value |
|:---:|:---:|:---:|:---:|:---:|:---:|
| v | n | y | l | 13 | a |
| 83 | de | 14 | e | 12 | a |
| zin | que | fen | se | 85 | do |
| 24 | o | 91 | co | san | ra |

The full key, with how often each sign occurs in our pairs and how many times with that value, is in
[`resultados/tabla_gondomar_v5.tsv`](resultados/tabla_gondomar_v5.tsv), including the signs seen only in the letters with no translation. Where only the article gives the value, the table says “(artículo)” and
does not copy it. The earlier versions ([v1](resultados/tabla_gondomar_v1.tsv), [v2](resultados/tabla_gondomar_v2.tsv), [v3](resultados/tabla_gondomar_v3.tsv), [v4](resultados/tabla_gondomar_v4.tsv)) are kept.
<!-- /clave -->

## Recent changes and conclusions

### Five stretches had their translation on another page, and the key reads them well · 30 December 2026

![A line in cipher with its reading, “por la dilación que podría tener esta empresa”; below, the same sentence on the loose leaf, in ordinary handwriting; another line, “se esperan de Dios buenos sucesos”; and the three lines of view 256](docs/img/carta_onate_1620.jpg)

*The same sentence in cipher and on the loose leaf with the translation of the time; one more line of the letter; and the stretch still without a translation. Photo: Biblioteca
Nacional de España, MSS/18421, views 125, 126, 127 and 256, CC BY 4.0; cropped and annotated.*

- **We correct the inventory again.** Of the six stretches we took for untranslated, five are translated, but on another page
  ([`lectura_onate_1620.md`](lectura_onate_1620.md#in-english)). The longest is the letter of the Count of Oñate, ambassador in Vienna, with its translation on a loose leaf.
- **Table v4 reads 277 of their 326 words whole (85%).** It was published one day before those translations were found. With values dealt out at random, 32 at most. This is
  not a sealed test.
- **“Empresa” (undertaking) is no longer a conjecture.** The letter of 21 July now stands at 99 of 100 words. “Dios” (God), in Bucquoy's, is confirmed too.
- **New values, with a translation of the time:** city, battle, need, expense, effort and V.S.I. (Your Most Illustrious Lordship). They are in
  [table v5](resultados/tabla_gondomar_v5.tsv).
- **A small 7 below doubles the letter.** We had seen it in *ll*; it also holds for *aa* and *uu*.
- **View 256 still has no translation.** We read 21 of its 22 words; what is missing is who it speaks of.

### The two “A”s, checked in the other letters, and a new table · 29 December 2026, night

![Three lines in cipher with one “A” circled in red and their reading: “promesas del Palatino, o de algún”, “pliegos de cartas del” and “la composición del Monferrato”; below, five enlarged “A”s with a single crossbar](docs/img/dos_signos_a_1620.jpg)

*The three “A”s with two crossbars that have a decipherment of the time, and five with one crossbar. Photo: Biblioteca Nacional de España, MSS/18421, views
73, 169, 171, 213, 219 and 231, CC BY 4.0; cropped and annotated.*

- **The “A” is two signs in every letter we have copied** (test 4, sealed and passed). Two readers counted the crossbars of 103 “A”s without knowing what for, and
  agreed on every one. With two it stands for *de* (of); with one, for *h*.
- **The one that seemed to fail was our own mistake.** We had split the gloss of view 231 in the wrong place. The line says “la composición del Monferrato”
  (the settlement over Montferrat): where there is a gloss, the “A” with two crossbars is *de* all three times.
- **The earlier readings hardly change.** The glossed letters have only those three.
- **Table v4** ([`tabla_gondomar_v4.tsv`](resultados/tabla_gondomar_v4.tsv)). It gets 76.5% of the words whole in the glossed views, each read with a table that has
  not seen it; v3 gets 74.9%. The rule of the cross helps most. This is not a sealed test.
- **Two new values, from the gloss:** *tre* is “Duque de Saboya” (Duke of Savoy) and *tri*, “Duque de Mantua” (Duke of Mantua).
- **Correction.** We said that no known stretch without a gloss was left unread. That was wrong: there are at least six (views 46, 54, 70, 125, 233 and 256).
  One is from a letter of the Count of Oñate.

### The Count of Bucquoy's letter, whole, and what the cross does · 29 December 2026, night

![Three lines in cipher with their reading in red, “la villa de Crems (que es nuestro paso del Danuvio)”; two more, “por acá traidores, pero el castigo que”; and three enlarged signs with a cross after them](docs/img/carta_bucquoy_1620.jpg)

*What worries Bucquoy, the traitors, and three words with a cross after them. Photo: Biblioteca Nacional de España, MSS/18421, views 159, 160 and 161,
CC BY 4.0; cropped and annotated.*

- **The four stretches still without a gloss can be read whole** ([`lectura_bucquoy_1620.md`](lectura_bucquoy_1620.md#in-english)). They belong to the copy of
  a letter from the Count of Bucquoy to Spínola, of 8 July 1620. Of its 139 ciphered words, 137 come out letter for letter; with 1000 shuffled keys, 44 at
  most.
- **What it says.** Bavaria never makes up his mind, the danger comes from Hungary, there are traitors unpunished, and Krems is at risk.
- **The cross puts the word in *-a*.** *Otro* becomes *otra*, *camino* becomes *camina*, and *imperio*, *imperia-l*. It fits 22 of the 25 word signs with a
  cross.
- **The two “A”s, confirmed.** The readers told the two shapes apart before anything was read: six out of six are right.
- **This is editing, not a sealed test.** We have found no earlier edition or reading ([limits](lectura_bucquoy_1620.md#limits)).

### A letter from Spínola, whole, and split in two in the volume · 29 December 2026, night

![Above, the last line of one leaf and the first lines of another, with their reading in red; in the middle, two ciphered lines inside a letter in Italian; below, five enlarged “A” signs](docs/img/carta_spinola_1620.jpg)

*The sentence that runs from one leaf to the other, the two lines in Italian and the two “A” signs. Photo: Biblioteca Nacional de España, MSS/18421,
views 155 and 163, CC BY 4.0; cropped and annotated.*

- **The two blocks on view 155 belong to a letter from Ambrogio Spínola,** of 22 July 1620. Its second leaf is on view 163, with eight leaves in between.
  The broken sentence goes on there.
- **It can be read whole** ([`lectura_spinola_1620.md`](lectura_spinola_1620.md#in-english)). Of its 127 ciphered words, 124 come out letter for letter; with
  1000 shuffled keys, 53 at most. In the other three we have corrected one sign.
- **What it tells.** Spínola and the Duke of Bavaria were going to attack at the same time. Bavaria has made peace with the Protestants, and Spínola fears
  that all their troops will gather in the Palatinate.
- **The same key gives Italian.** In the copy of a letter from the Archduke Leopold, two lines say “non se[n]za mio gran dispiacere” (not without great
  displeasure of mine).
- **A mistake of ours.** The “A” is two signs: with one crossbar it is *h*; with two, *de*. We had copied them alike throughout the volume. The other letters
  still have to be gone over.
- **Still unread:** four stretches of the copy of a letter from the Count of Bucquoy (views 159 to 161).
- **We have found no earlier edition or reading** ([limits](lectura_spinola_1620.md#limits)).

### The letter of 21 July, almost whole: 98 of 100 words · 29 December 2026

![The last three lines of cipher in the letter, with their reading in red below, and the date and signature: “De Brusselas 21 de Julio 1620. El Marqués de Bedmar”](docs/img/carta_153_final.jpg)

*The three lines on view 153 that we had missed, with their reading below, and the date and signature. Photo: Biblioteca Nacional de
España, MSS/18421, view 153, CC BY 4.0; cropped and annotated.*

- **The letter went on overleaf.** We thought the cipher ended on view 152. It has three more lines, the date and the signature: it is from the
  Marquis of Bedmar, Brussels, 21 July 1620.
- **The signs that stand for words, aligned again.** Cyphersolver asked for it. An underlined number or a group of letters may now stand for a
  whole word, and Rodríguez Gómez's article serves as a guide.
- **Test 3, sealed and passed.** On eleven views nobody had copied, the words that come out whole go from 71% to 80% (674 of 838). The
  word signs are right 76% of the time; dealt out at random, 17% at most (p99).
- **“Truce” was in another letter.** Sign 420, which we could not read, occurs on view 233 with its gloss: “la continuación de la tregua”.
- **Two mistakes of ours, corrected.** We had read a group that is struck out, and copied two different triangles as one sign.
- **Two signs remain unread.** We give a conjecture for each, marked as such.
- **We have found no earlier edition or reading of the letter.** We could not look inside two printed collections that might include it
  ([details](lectura_152_v4.md#in-english)).
- **Another correction.** We said there were only two unglossed blocks. View 155 has two more, still unread.

### Three signs on view 152, corrected from the photo · 28 December 2026, night

![Six enlarged signs: three «4» with a stroke, a plain «4» and two «4» with a stroke for reference](docs/img/vista152_cuatros.jpg)

*Left to right: the «4» of* los, entrada, del *and* dificultará*, and two sure «4t» from the same view. Photo: Biblioteca Nacional
de España, MSS/18421, view 152, CC BY 4.0; cropped.*

- **Cyphersolver has opened an entry** for view 152 and the letter of 5 August: [`targets/bedmar1620`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/bedmar1620), with our name and
  José Luis Rodríguez Gómez's. They count 62 of the 80 words of view 152 as coming whole from the key.
- **They asked us to look at one sign.** In *los*, *del* and *dificultará*, the «4» has the stroke of «4t», which stands for «l»; in
  *entrada* it is a plain 4 (checked; one reader, Claude). We had copied it without the stroke. With the corrected transcription
  (`resultados/sin_glosa_v2.txt`), those three words come whole from the key ([`lectura_152_v3.md`](lectura_152_v3.md)).
- **A repeatability fault, fixed.** `analisis/clave_combinada.py` went through an unordered set, and the shuffled-key control changed
  a little on every run (p99 between 0.24 and 0.25). It now goes in order and always gives the same result (p99 0.241). The conclusion
  does not change: 81.3% against at most 25%.

### The key was already in print; read together with it, the letter of 5 August comes out at 81% · 28 December 2026

![Heading “Copia de Carta del Marq. de Bedmar … a su Mag. a 5 de Ag.to 1620” and lines of numbers and syllables: “Señor 14 4t sen fin 83 v gen 24 13 54…”](docs/img/carta_177_cifra.jpg)

*Start of the ciphered copy of Bedmar's letter to the King of 5 August 1620. Photo: Biblioteca Nacional de España, MSS/18421, view
177, CC BY 4.0; cropped.*

This answers four questions from the Cyphersolver maintainers
([issue 4580](https://github.com/dbourdeau/cyphersolver/issues/4580)).

- **The key was published.** José Luis Rodríguez Gómez, «Criptoanálisis de una carta en cifra del conde de Oñate al archiduque Alberto y reconstrucción del nomenclátor», *Avisos. Noticias de la Real Biblioteca* 28, no. 98 (2022), pp. 6-8, rebuilt the nomenclator of this *cifra general*. It is the same cipher: 88 of 102 letter and
  syllable values agree with our table. The key is his, enlarged with this volume's pairs.
- **Read with his key where it gives a value, and ours elsewhere**, the letter of 5 August recovers 81.3% of the letters of its period
  translation (our table alone, 70.2%; shuffled keys, 25%) and 213 of its 342 words whole. Neither source had seen that letter.
- **View 152 changes meaning.** With the printed key, 401 is “Su Majestad”, not “Bohemia”: the Union's troops will go against Spínola's
  army ([`lectura_152_v2.md`](lectura_152_v2.md)).
- **Whole words, before any correction:** 53% across the 20 glossed views, from 24% to 74% (`resultados/palabras_enteras_v1.tsv`).
- **Table v2**, with the letter of 5 August added: 113 firm groups instead of 98 (`resultados/tabla_gondomar_v2.tsv`).

### The key reads an unglossed letter, and its period translation confirms it · 28 December 2026

![Seven lines of numbers and syllables at the foot of a letter: “435.13.28.san.14…”](docs/img/carta_152_cifra.jpg)

*The unglossed ciphered block on view 152, at the foot of a letter from Brussels of summer 1620. Photo: Biblioteca Nacional de
España, MSS/18421, view 152, CC BY 4.0; cropped.*

- **Two sealed tests, passed.** The key built from the glosses reads letters not used to build it: 51% of their letters in test 1 and
  65% in test 2, against 20-24% for shuffled keys.
- **Unglossed blocks.** We found only two: Bedmar's letter to the King of 5 August 1620 (views 177-178) and the foot of the letter on
  view 152.
- **The translation of the time confirms the reading.** The letter to the King is in clear two pages later. The key, untouched,
  recovers 70% of its letters; shuffled keys, 19%.
- **A same-day correction.** We first gave 74.5%, with a key that had seen view 171. That view is another copy of half the letter in
  the same cipher, so we repeated the check without it.

## All the tests, in order

| Test | Question | Result | Measure | Threshold |
|:---:|:---|:---:|:---:|:---:|
| 1 | Does the key from the glosses read five set-aside views? | Passed | 51% of the gloss; shuffled p99 20% | > shuffled p99 and ≥ 39% |
| 2 | Does the enlarged key, read without nulls, read five other set-aside views better? | Passed | 65% against 48% for the test-1 key; shuffled p99 24% | > p99 and at least 5 points more |
| 3 | Does the key with the word signs aligned again read eleven set-aside views better? | Passed | 80.4% of the words whole against 70.5% with the previous key; letters, 0.872 against 0.826; word signs, 76% (random p99 17%) | ≥ 5 points more; ≥ 0.02 more; ≥ 50% and > p99 |
| 4 | Is the “A” two signs in every letter copied: with one crossbar, *h*; with two, *de*? | Passed | the 2 places where the gloss asks for *de* have two crossbars, and only 1 of the other 82 has; controls, 16 of 16; shuffled shapes, p = 0.0001 | 2 of 2; at most 4 of 82; ≥ 14 of 16 controls |
| — | Check of the 177-178 letter against its translation, key without view 171 (not sealed) | Matches | 70.2% of the translation; shuffled p99 18.7% | — |
| — | Five stretches whose translation turned up later on another page, table v4 already published (not sealed) | Matches | 277 of 326 words whole (85.0%); letters, 88.9%; values at random, 32 words at most | — |
| — | The same letter with the printed key of Rodríguez Gómez (2022) where it gives a value, ours elsewhere (not sealed) | Matches | 81.3%; 213 of 342 words whole; shuffled p99 25.3% | — |

Details, sealed predictions and limits in [`informe_gondomar.md`](informe_gondomar.md) (in Spanish). Fingerprints of the predictions in
[`resultados/PREDICCIONES_SELLADAS.tsv`](resultados/PREDICCIONES_SELLADAS.tsv).

## Limits

- **Readers that are the same model.** All the transcription was made by Claude: nearly always a single reader; in test 3, three readers who
  knew neither the key nor the prediction, and in test 4, two who saw only separate cut-outs. They may share errors. On two views a few words of the gloss were glimpsed before
  the cipher was fully copied; this is recorded.
- **The measure is partial.** It counts the gloss letters that appear in order in the reading; it does not say the reading is clean.
- **The readings of the letters of 8, 21 and 22 July are editorial:** they have no gloss or translation to check them against.
- **The commented reading matches the key.** Of the letters outside brackets, 96% (177-178) and 100% (152-153) are in the literal output
  each block was read from.
- **Search for earlier readings.** The key of this *cifra general* was published by Rodríguez Gómez (2022), from a letter of the Count of Oñate; we learnt of it from the Cyphersolver maintainers on 28 December 2026. The volume is not in the Cyphersolver catalogue (checked on 27 December 2026). We have found no
  earlier reading.

## How to reproduce it

The programs only read the transcriptions of these letters and the text of *Don Quixote* (Project Gutenberg, book 2000, in
`datos/referencia/`). The photographs are not in the repository: they are downloaded from the BNE, as explained in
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
# these need a local copy of the printed key (not in this repository):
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

## Licence and credits

- **Photographs:** Biblioteca Nacional de España, MSS/18421, CC BY 4.0.
- **Printed key:** José Luis Rodríguez Gómez, *Avisos. Noticias de la Real Biblioteca* 28, no. 98 (2022), pp. 6-8. Cited, not reproduced.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
- **This work:** code under the MIT licence ([LICENSE](LICENSE)); texts, figures and results under CC BY 4.0
  ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcription, key and reading made with Claude Code (Claude, by Anthropic), directed by the author.
