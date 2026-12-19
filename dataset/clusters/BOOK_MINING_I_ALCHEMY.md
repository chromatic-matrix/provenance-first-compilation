# BOOK MINING I — Alchemy (existing Drive)

Date: 2026-12-18. Method: `drive_index.json` (117,706) filename search — `alchem`
161 hits (43 PDF, 6 EPUB, 84 MD), `hermetic` 121, `paracelsus` 16, `philosopher` 22,
`spagyric` 9, `rosicruc` 25. Downloaded/read **18 files** (below), text-extracted,
structured facts only, no prose reproduced, toxic-process parameters omitted.
Machine-readable: `alchemy_extracted.json`. Avoids Cluster C duplication
(Handbook/Ars Alchemica/Practical Alchemy ops already there) and Cluster F
(Picatrix garment colors, Cunningham herbs).

## Files mined (all had usable text layers; no OCR needed in this batch)
| File | Size | Pages/chars |
|---|---|---|
| AlchemyKey18ed.pdf (*The Alchemy Key*) | 6.2 MB | 642 pp / 1.18M chars |
| Case, *Hermetic Alchemy* (1931) | 9.7 MB | 311 pp / 447k |
| *Esoteric Keys of Alchemy* | 4.8 MB | 152 pp / 274k |
| Stavish, *Path of Alchemy* | 3.5 MB | 256 pp / 402k |
| Goddard, *Tower of Alchemy* | 2.8 MB | 187 pp / 586k |
| Regardie/Cicero, *Gold* | 2.7 MB | 225 pp / 464k |
| Al-Kimia (Islamic alchemy) | 1.0 MB | 142 pp / 237k |
| Regardie, *Philosopher's Stone* .md | 898 KB | 893k, 535 page markers |
| Stavish, *Intro to Alchemy: GD Perspective* | 885 KB | 60 pp / 191k |
| French, *Art of Distillation* (1651) epub | 727 KB | 321k |
| *Lessons in the Unfoldment of the Philosopher's Stone* .md | 299 KB | 121 page markers |
| Waite (tr.), *Turba Philosophorum* .md | 238 KB | 219 page markers |
| *Book of Symbols* (hermetic/alchemical sigils) .md | 222 KB | 552 page markers |
| Basil Valentine, *Twelve Keys* .md | 89 KB | 94 page markers |
| Tschoudy, *Alchemical Catechism* .md | 49 KB | 12 page markers |
| Paracelsus, *Tincture of the Philosophers* .md | 46 KB | 12 page markers, 7 chapters |
| *Emerald Tablet Spagyric Tincture Instructions* .md | 26 KB | 9 page markers |
| *Golden Tractate of Hermes* .md | 26 KB | 8 page markers |

## 1. Color-stage schemes — rival versions preserved `[HISTORICAL/SYMBOLIC]`

**Headline gap: `citrinitas` has 0 hits in all 18 texts.** The familiar 4-stage
nigredo→albedo→citrinitas→rubedo is *not* attested in this corpus sample; the
app must not cite these books for it.

a) **Classical 3-stage** (Al-Kimia pdfp.70; Regardie *Stone* glossary CROW p.469,
GREEN LION p.474, PHOENIX p.484): nigredo/black ↔ putrefaction; albedo/white ↔
calcination (Al-Kimia) vs washing/whitening (Alchemy Key — conflict preserved);
rubedo/red = Red Stone / Red Sulphur (*kibrit al-ahmar*).

b) **Planetary-rules sequence** (Alchemy Key pdfpp.280–284) — richest dye-sequence
schema found: **Saturn** black mass/nigredo (crow/raven) → **Jupiter** peacock's
tail (iridescent, oil-on-water refraction) → **Luna** white/albedo/white dove/
*rosa alba* → **Venus** king+queen union → green lion → **Mars** azure/grey/
citrine overcome green lion → red earth/sulphur → **Sol** Tyrian sparkling red/
vermillion. ⚠️ **Source process is antimony-based (antimony ×70 in this book) —
TOXIC. Colors/order only; no materials, doses, temperatures or timings are
extracted or to be surfaced as instructions.**

c) **Sufi color semantics** (Al-Kimia pdfp.70, Iraqi tradition): red = strength on
the Path, yellow = weakness, blue = loving-kindness blended, green = absolute
perfection. Plus a 7-color schema: 4 element primaries + white/black/orange-or-
sandalwood (spirit) assigned to weekday planets (exact assignment table not
cleanly extracted — gap).

d) **Goddard GD scales** (*Tower* App. I, pdfp.167): 4 worlds × 10 sephiroth
King/Queen/Knight/Page color scales + 22 tarot path colors. Likely duplicates
Clusters A/H — cross-check before ingest, don't double-count.

→ Tool: **Alchemical Dye Sequence designer** — stage palette for overdye/resist
planning (black ground → peacock iridescent split → white reserve → green lion →
azure/grey/citrine → red) with rival-scheme toggle; peacock's-tail = ice-dye
split/iridescence simulator target. `[SYMBOLIC]` design layer over empirical dye.

## 2. Spagyric plant schema → dye extraction `[HISTORICAL/PRACTICE + EMPIRICAL safety]`

Tria prima in the vegetable realm (Emerald Tablet Spagyric p.6; Stavish ch.2
pdfp.41): **sulfur** = essential oils ("soul"), **mercury** = alcohol extract
("spirit/bond"), **salt** = ash-derived mineral salts ("body").

Stavish basic tincture schema (pdfpp.48–51): ratio **1 oz herb : 4–8 oz alcohol
(1:4–1:8)**; begin in planetary hour of herb's ruler; macerate **7–14 days**,
up to **40 days** ("alchemical month"); shake 1–2×/day; dark, sealed, no metal
contact. Plant-stone variant: calcine residue, leach salt, recombine (schema
only). Emerald Tablet variant (pp.1–9): grind→menstruum→daily agitation→filter
(mercury fraction)→dry/calcine (salt fraction)→leach/crystallize→recombine.
⚠️ High-proof alcohol + open-flame calcination = fire/ventilation/legal gate;
ingestion claims in sources are **not** endorsed — textile analog only:
pigment extract = mercury fraction, plant-ash alkali = salt/pH modifier,
volatiles = sulfur. That mapping is an app inference, tagged `[SPECULATIVE]`.

Stavish herb–planet table (pdfp.49), 7 rows: Sat/Saturn horsetail *Equisetum
arvense*; Sun eyebright *Euphrasia officinalis*; Moon watercress *Nasturtium
officinale*; Mars basil *Ocimum basilicum*; Mercury fennel *Foeniculum vulgare*;
Jupiter lemon balm *Melissa officinalis*; Venus lady's mantle *Alchemilla
vulgaris*; + sundew claimed all-7-planets `[SPECULATIVE]`. Each row also carries
power/organ fields (in JSON). Preserve beside Cunningham (Cluster F), never merge.

## 3. Operations vocabulary `[HISTORICAL]`
Frequency (Case / Regardie *Stone* / Stavish): separation 26/38/10, dissolution
18/37/2, distillation 19/38/45, calcination 21/29/9, putrefaction 29/17/0,
sublimation 18/12/1, fixation 22/4/3, fermentation 17/12/5, projection 13/31/13,
conjunction 3/12/3. Case + Esoteric Keys are spiritual-alchemy lesson courses —
vocabulary/structure yield only, low textile yield. Extends Cluster C ops mapper
with per-source weighting; no single canonical 7/12-operation list was stated
as such in these texts (searched — absent), so don't fabricate one.

## 4. Twelve Keys of Basil Valentine `[HISTORICAL/SYMBOLIC]`
Page-anchored theme schema (full list in JSON): 1 purification (p.24),
2 dissolution/waters (p.28), 3 sulphur overcome by water (p.32), 4 decomposition
to earth/earthy salt (p.35), 5 life of earth (p.39), 6 male–female conjunction
(p.44), 7 natural heat/element proportion (p.47), 8 putrefaction before
multiplication (p.51), 9 Saturn chief key (p.59), 10 stone contains all
elements (p.64), 11 augmentation (p.67), 12 skilled use (p.70).
⚠️ Antimony tradition — themes only. → 12-step piece journal/checklist schema.

## 5. French, *Art of Distillation* (1651) `[HISTORICAL]`
6-book structure: kinds of distillation; compound waters/spirits; minerals;
animals; spagyrical experiments miscellany; spagyrical anatomy of gold/silver.
Menstruum taxonomy by frequency: spirit of wine ×90, spirit of salt ×28, aqua
vitae ×17, oil of tartar ×13, spirit of vinegar ×11, spirit of nitre/vitriol ×5
each. ⚠️ Mineral acids corrosive — taxonomy only. Closes Cluster C's queued
French EPUB extraction.

## 6. Metal–planet–mordant `[HISTORICAL correspondence + EMPIRICAL inference]`
**`mordant` = 0 hits in all 18 texts** — alchemy cluster contains no dye/mordant
recipes (confirms Cluster C gap). Correspondence rows with modern safety layer
(app inference, not source claims; copper–Venus anchored *Book of Symbols*
p.475): Saturn–lead **banned**, Jupiter–tin (brightens reds, irritant),
Mars–iron (saddens, black w/ tannin), Sun–gold (no practical use), Venus–copper
(greens/blues, aquatic toxin), Mercury–quicksilver **banned** (incl. cinnabar
pigment), Moon–silver (nitrate caustic). Alum appears ×4–7 in Alchemy Key/
French/Symbols/Turba; alum-as-mordant is modern empirical knowledge pending
dye-book ingestion. UI must disambiguate symbolic "Mercury/Sulfur/Salt" from
literal toxic substances everywhere.

## Safety blocklist (flag, never instructions)
Antimony/antimony trichloride (Alchemy Key, Twelve Keys tradition, Stavish GD
×25); mercury/quicksilver + cinnabar; lead/white lead (Turba lead ×50);
mineral acids (French); high-proof alcohol + flame calcination (Stavish,
Emerald spagyric).

## Gaps / queue
- Citrinitas unattested here; Al-Kimia 7-color planet assignment unextracted.
- Dubuis *Mineral Alchemy Vol 2* still scanned/no-text (Cluster C) — OCR queue.
- Not yet mined (in Drive): Fulcanelli *Dwellings*, Waite *Pictorial Symbols* /
  *What Is Alchemy*, Warnock *Treasure of Alexander*, Brand *Angels of Alchemy*,
  Wang Liping Taoist Alchemy ×3, *Alchemy Unveiled*, Powell, Cockren *Alchemy
  Rediscovered*, Ayurveda metallic medicines, Indian alchemy minerals/gems,
  Paracelsus *Treasure of Treasures* + Waite Paracelsus vols 1–2.
- No private chart files or signing key touched; downloads in /tmp only.
