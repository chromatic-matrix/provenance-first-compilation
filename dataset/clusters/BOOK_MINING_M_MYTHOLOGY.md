# Book Mining M — Mythology Encyclopedias (2026-12-18)
Structured facts only; no copyrighted prose copied (names/keywords/short factual values).
Data: `mythology_extracted.json` (valid JSON, 767 KB). Ledger NOT edited (per task).
Downloads to /tmp only; no private chart files or signing key touched.

## Corpus (8 sources mined, duplicates deduped)
Index verified: each candidate exists as pdf + .md + .md.md (Man, Myth & Magic: 40 md
items = 20 vols × 2). One readable .md mined per work:
- **Daly, Norse Mythology A to Z, 3rd ed.** — 453,970 B, 140 conversion pp. Primary Norse parse.
- **Belton (ed.), Encyclopedia of Ancient Greek and Roman Mythology** (Berens/Gutenberg
  content) — 1,239,704 B, 301 pp. Primary Greek/Roman parse.
- **Snorri, Prose Edda** (Brodeur) — 373,575 B, 192 pp. Cosmology/list schemas.
- **Chisholm, The Eddas** — 429,600 B, 194 pp. Rival Nine Worlds, poem/chapter structure.
- **Sharpe, Egyptian Mythology and Egyptian Christianity (1863)** — 209,011 B, 97 pp.
  Figure list + trinities. 1863 spellings/scholarship preserved and labelled.
- **Siren, Sumerian Mythology FAQ** — 70,810 B, 21 pp. Deity sections + tier schema.
- **Ember Grant, Mythology for a Magical Life** — 435,195 B, 264 pp. Modern practice structure.
- **Man, Myth & Magic Vol. 1 (Abbo–Astr)** — 729,660 B, 143 pp. **Sample/structure only**
  (contents headwords); vols 2–20 not mined, OCR-heavy.

## Parse counts (honest)
Method: Daly em-space headword lines (capital + lowercase) + inline-gloss headwords;
Belton `Name (pronunciation)` headwords, deduped by normalized name (first kept).
Keywords = controlled-vocabulary **mentions** in first 2,000 chars of the entry segment
(category: first 500) — a mention is *not* an asserted classification/domain.
Kinship = regex `son/daughter/wife/… of X`, `married to X`.

- **Daly: 448 records** (5 subentry suspects flagged: Balder's Dreams, The Gods at Play,
  Dvalin's Delight, Hoddmimir's Wood, Mimir's Well). 95 records with kinship, **151 edges**.
  196 mention god/goddess in the opening (mention ≠ deity count).
- **Belton: 612 records** from 626 candidates, 14 duplicate names dropped (conversion
  duplicates some entry text, e.g. Muses, Eros/Psyche). 246 with kinship, **469 edges**.
  101 mention god/goddess in the opening. Inline subentries (e.g. Hygeia under Asclepias)
  are included as records — they are real figures.
- **Sumerian (Siren): 34 records. Egyptian (Sharpe woodcut list): 24 records.**
- **Total figure records: 1,118. Festival records: 8** (alfablot, disablot, Cerealia,
  Daphnephoria, Eleusinian, Panathenæa, Thesmophoria, Vestalia). No festival *dates*
  in these sources — do not invent a calendar from this cluster.
- Spot checks: Thor (Daly p.115) thunder/lightning/fertility, hammer/belt/chariot/gloves;
  Freya (p.47) love/fertility/war/gold, boar/falcon, sister_of Frey, spouse_of Od;
  Zeus (Belton p.286) son_of Cronus + Rhea; Hestia (p.141) daughter_of Cronus + Rhea, fire.
  Noise is visible too (Thor segment mentions horse/serpent) — chips need curation.

## Cosmology schemas extracted
- **Nine Worlds, Daly 3-level** [SPECULATIVE as enumerated list; realms HISTORICAL]
  (Yggdrasil headword, conv. p.134): upper Asgard/Vanaheim/Alfheim; middle
  Midgard/Jotunheim/Svartalfheim/Nidavellir; roots Muspellheim + Niflheim incl. Hel.
  Count = 9 only because Hel folds into Niflheim and Nidavellir ≠ Svartalfheim.
- **Nine Worlds, Chisholm root-triangles/valknut** [SPECULATIVE] (p.69):
  A Asgard/Light-Elfhome/Midgard; B Hel/Muspelheim/Niflheim;
  C Vanaheim/Dwarfhome/Ettinhome. Hel separate; single Dwarfhome.
  **Rival lists preserved side by side, never merged.**
- **Yggdrasil**: 3 wells (Urdarbrunn, Mimir's Well, Hvergelmir), eagle + hawk Vedrfolnir,
  squirrel Ratatosk, 4 deer + goat, Nithog; Odin 9 nights; Lif/Lifthrasir survive.
- **Alvissmal 13 words × 6 speaker groups** (men/Aesir/Vanir/giants/dwarves/elves;
  Daly p.18 table) — word list extracted, **grid cell values need PDF verification**
  (OCR column scramble) before canon.
- **Snorri**: Gladsheim 12 seats + high-seat, Vingolf; 10 named Aesir steeds
  (Sleipnir 8-footed first); Odin's 12 names in Elder Asgard.
- **Olympians**: Belton does **not** enumerate the Twelve (only Vulcan "ranked among
  the twelve great gods of Olympus", p.284). Roster remains Cluster E's sourced list
  with Hestia/Hercules variants; Belton supplies the per-figure records.
- **Sumerian tiers** (Siren): Nammu → Four Primary (grouping may be modern — Siren's
  own caveat) → Seven who decreed fate → Annuna (50 great gods *vs* 7 netherworld
  judges, rival counts kept) → demigods/heroes/monsters; Kur/Abzu; 94 me to Inanna.
- **Egyptian trinities by site** (Sharpe): Thebes Amun-Ra/Maut/Chonso; Philae
  Osiris/Isis/Horus; Seboua Pthah/Kneph/Athor; Silsilis Amun-Ra/Horus-Ra/Hapimou.
  Sharpe's "Ogdoad" = Gnostic aeons, **not** Hermopolitan eight — label collision flagged.
- **Chisholm**: 15 Eddic poems listed; Vol. II 4 practical chapters; 3 levels of
  meaning (narrative / natural-seasonal / initiatory).
- **Ember Grant**: 12 chapter themes Story→Sacrifice [RITUAL/PRACTICE]; top figure
  mentions Inanna 61, Sedna 38, Odin 34, Sekhmet 11 (mention counts, not rankings).
- **Man, Myth & Magic Vol. 1**: ~50 contents headwords sampled (Abbots Bromley–Astrology).

## Conflicts preserved
Nine Worlds Daly vs Chisholm; Annuna 50 vs 7; Four Primary grouping caveat;
Ogdoad label collision; Olympian roster absent in Belton; Daly vs Snorri/Chisholm
spellings (Balder/Baldr, Muspellheim/Muspelheim, Bilrost/Bifröst) kept per source.

## Textile tool implications
- **Pantheon Motif Cloth v2**: 1,060 encyclopedia records with animal/plant/object/color
  chips → deity palette/motif picker; chips labelled "mentioned in entry" until curated.
- **Nine Worlds Fold Layouts (rival presets)**: Daly = 3 dye bands, 3/4/2 panels;
  Chisholm = 3 interlocking valknut triangles × 3 worlds. Epistemic tags shown.
- **Yggdrasil altar cloth**: trunk fold, 3 root-corner wells, eagle/hawk crown,
  Ratatosk spiral, deer/goat border repeat.
- **Kinship Graph Cloth**: 620 kinship edges → genealogy resist-line mandala.
- **Alvissmal kenning grid cloth** (13×6, after PDF verify); **festival cloths**
  (8 named festivals, no dates yet); **Ember 12-panel practice-year series**;
  **Sumerian tier cloth** with 50/7 Annuna toggle; **Egyptian site-triad cloths**.

## Gaps / queue
Man, Myth & Magic vols 2–20 (contents-page harvest is cheap); Alvissmal grid verify;
keyword chips need hand curation (planet/element/color especially); festival dates
need a calendar source; Sharpe is dated scholarship; Lewis Spence *Introduction to
Mythology* (epub) and *Myrkthursablot* not mined this cycle.
