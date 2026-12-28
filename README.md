# Ciphered letters to the Count of Gondomar, 1620: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1524-1687](https://github.com/coforfe/cartas-cifradas#carta-1620).**

> **Status:**
> - **The key of the time has been rebuilt and passed two tests**, with the prediction sealed before looking.
> - **Most of the ciphers in the volume were already read by Gondomar's secretariat**: their decipherment is written in the margin.
> - **We have read two blocks that have no gloss.** One is a letter from Bedmar to the King whose period translation is in the same
>   volume and confirms the reading; the other cannot be checked.
> - **The key was already in print** (Rodríguez Gómez, *Avisos* 98, 2022), rebuilt from another letter; we found it after our own. We have found no earlier reading of these letters. Reported to Cyphersolver: [notice 4580](https://github.com/dbourdeau/cyphersolver/issues/4580); it has an entry there, [`bedmar1620`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/bedmar1620).
>   **Still to come:** review by an expert.

**Go to:** [Context and people](#historical-context-and-people) · [What they say](#what-they-say-in-spanish-and-in-english) · [The key and the system](#the-key-and-the-cipher-system) ·
[Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [Limits](#limits) ·
[Reproducing it](#how-to-reproduce-it)

## Executive summary

*Last updated: 28 December 2026.*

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
- **Check against a translation of the time.** A letter from Bedmar to the King is entirely in cipher with no gloss, and its
  translation is two pages later. The key recovers 70% of its letters without having seen that text; shuffled keys, 19%.

### What we do not know

- **Whether there is more than one key in the volume.** Bedmar's letters read worse than the King's.
- **The values of rare groups.** Only 98 of the 301 groups in the key are firm. Whole words seen once or twice often fail: “Francia”
  comes out as “uno”.
- **Who wrote the block on view 152.** A marginal note seems to say “El Conde de Añober” (NOT VERIFIED).
- **How much the transcription errs.** It was made by a single reader, a Claude model.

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

- *Writer:* the **[Marquis of Bedmar](https://en.wikipedia.org/wiki/Alfonso_de_la_Cueva,_1st_Marquess_of_Bedmar)**, Alonso de la Cueva, Philip III's ambassador to the Archdukes in Brussels, and other correspondents.
- *Recipient:* the **[Count of Gondomar](https://en.wikipedia.org/wiki/Diego_Sarmiento_de_Acu%C3%B1a,_1st_Count_of_Gondomar)**, Diego Sarmiento de Acuña, ambassador in London; the copy of the letter of 5 August is addressed to **[Philip III](https://en.wikipedia.org/wiki/Philip_III_of_Spain)**.
- *Mentioned:* **[James I](https://en.wikipedia.org/wiki/James_VI_and_I)** of England; his son-in-law **[Frederick V](https://en.wikipedia.org/wiki/Frederick_V_of_the_Palatinate)**, the Elector Palatine; “Their Highnesses”, **[Archduke Albert](https://en.wikipedia.org/wiki/Albert_VII_of_Austria)** and **[Isabella Clara Eugenia](https://en.wikipedia.org/wiki/Isabella_Clara_Eugenia)**; and the Marquis **[Ambrogio Spinola](https://en.wikipedia.org/wiki/Ambrogio_Spinola)**, who commands the army.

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

### The foot of the letter on view 152 (summer 1620)

- **What the cipher says** (inferred; read with the printed key and ours, see [`lectura_152_v3.md`](lectura_152_v3.md)): the Duke
  of Bavaria has made a peace with the heretics of Germany, the Union. Freed from Bavaria's forces, “which are all those of the
  [League?]”, the Union's troops “will hasten to resist those of His Majesty, whereby the … will be much hindered”.
- The clear text of the same letter speaks of “His Majesty's new army, which the Marquis Spínola is to take into the field”.

*En español.* El duque de Baviera ha hecho una paz con los herejes de Alemania, la Unión; libres de las fuerzas de Baviera, las de la
Unión «acudirán a resistir a las de Su Majestad», el nuevo ejército de Spínola. Esta lectura no se puede cotejar.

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
  (answer), 419 = Saboya (Savoy), 175 = qual (which), 171 = particularmente (particularly).
- **A stroke or cross** sometimes changes the value: 4 with a stroke = l; q with a stroke below = s.

**The most frequent groups**:

| Group | Value | Group | Value | Group | Value |
|:---:|:---:|:---:|:---:|:---:|:---:|
| v | n | y | l | 13 | a |
| 83 | de | 14 | e | 12 | a |
| zin | que | fen | se | 85 | do |
| 24 | o | 91 | co | san | ra |

The full key, with how often each group occurs and how reliable its value is, is in
[`resultados/tabla_gondomar_v1.tsv`](resultados/tabla_gondomar_v1.tsv).
<!-- /clave -->

## Recent changes and conclusions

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
| — | Check of the 177-178 letter against its translation, key without view 171 (not sealed) | Matches | 70.2% of the translation; shuffled p99 18.7% | — |
| — | The same letter with the printed key of Rodríguez Gómez (2022) where it gives a value, ours elsewhere (not sealed) | Matches | 81.3%; 213 of 342 words whole; shuffled p99 25.3% | — |

Details, sealed predictions and limits in [`informe_gondomar.md`](informe_gondomar.md) (in Spanish). Fingerprints of the predictions in
[`resultados/PREDICCIONES_SELLADAS.tsv`](resultados/PREDICCIONES_SELLADAS.tsv).

## Limits

- **A single reader.** All the transcription was made by a Claude model. On two views a few words of the gloss were glimpsed before
  the cipher was fully copied; this is recorded.
- **The measure is partial.** It counts the gloss letters that appear in order in the reading; it does not say the reading is clean.
- **The reading of view 152 is editorial:** there is nothing to check it against.
- **The commented reading matches the key.** Of the letters outside brackets, 96% (177-178) and 98% (152) are in the literal output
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
python3 -I analisis/cotejo_lectura_gondomar_v2.py . lectura_sin_glosa.md v2
python3 -I analisis/tabla_gondomar.py .
python3 -I analisis/tabla_gondomar_v2.py .
python3 -I analisis/contar_palabras.py .
# these two need a local copy of the printed key (not in this repository):
python3 -I analisis/cotejar_rodriguez2022.py .
python3 -I analisis/clave_combinada.py . v2
```

## Licence and credits

- **Photographs:** Biblioteca Nacional de España, MSS/18421, CC BY 4.0.
- **Printed key:** José Luis Rodríguez Gómez, *Avisos. Noticias de la Real Biblioteca* 28, no. 98 (2022), pp. 6-8. Cited, not reproduced.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
- **This work:** code under the MIT licence ([LICENSE](LICENSE)); texts, figures and results under CC BY 4.0
  ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcription, key and reading made with Claude Code (Claude, by Anthropic), directed by the author.
