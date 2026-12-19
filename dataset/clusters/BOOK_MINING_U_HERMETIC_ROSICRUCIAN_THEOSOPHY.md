# BOOK MINING U — Hermetic / Rosicrucian / Theosophy

Date: 2026-12-19 (automated mining cycle). Structured facts only — no
copyrighted prose. Every record in the companion JSON carries exact source
filename, PDF-page location, and epistemic tags (HISTORICAL / SYMBOLIC /
RITUAL / SPECULATIVE; occult and clairvoyant claims are never EMPIRICAL).

Companion data: `hermetic_rosicrucian_theosophy_extracted.json` — **114
records** (7 hermetic_principle, 8 plane_scheme, 17 corpus_treatise,
7 theosophical_principle, 7 ray, 10 rosicrucian_grade, 6 rosicrucian_article,
6 vestment_color, 4 grade_color, 4 element_color, 4 occult_chemistry,
3 rosicrucian_manifesto, 2 grade_system, 2 vault_schema, 2 taxonomy,
12 conflict, 13 other schema/timeline records). JSON validated with
`python3 -m json.tool` (55K).

## Corpus scan

- Index matches for hermetic|kybalion|rosicrucian|theosoph|blavatsky|
  secret doctrine|emerald tablet|corpus hermeticum|fama fraternitatis|
  anthroposoph|steiner|gurdjieff|isis unveiled|mahatma letters|rosenkreuz|
  rosae crucis|hermes trismegistus|leadbeater|besant|key to theosophy: **192**
  (includes Tony's own Hermetic prompt-forge/engine files and folders, not
  opened as book sources; nothing private/signing/key touched).
- Book-format (.md/.pdf/.epub/.txt/.docx): **155**; after deduping
  `.md` / `.md.md` / `.pdf` editions: **~83 unique titles**.
- This wave read **14** readable .md editions (~884k words, targeted
  extraction). Cluster is **not exhaustive**: ~69 unique titles remain,
  incl. Steiner/Heindel/Besant/Leadbeater epub shelf, Waite Hermetic Museum /
  Real History epub, Atkinson, Evola, Flowers, Circles of Power, Golden Dawn
  correspondence PDFs.

## Sources read

| Source (Drive filename, abbreviated) | Role |
|---|---|
| The Kybalion_ Centenary Edition….md | 7 principles, 3 great planes, 7 minor physical planes |
| Corpus Hermeticum_ Restored….md | 17 treatises, dating, 12 torments / 10 powers |
| M5-1-The Secret Doctrine.md | **Saraydarian University 24-lesson study course — NOT Blavatsky's text**; 7 cosmic planes, rays, sheaths |
| The-ocean-of-theosophy-by-William-Q.-Judge-1893….md | Septenary man, globes, kama loka/devachan, karma |
| A New Look at Theosophy….md (Wenger 2001) | Academic survey; Lansdowne plane names, Hindu lokas |
| Occult-chemistry…Besant-and-Leadbeater-1919….md | Ultimate physical atom, H=18/O=290 claims |
| Rosicrucian Trilogy…Joscelyn Godwin.md | Fama/Confessio/Chemical Wedding, 6 articles, vault |
| Arthur_Edward_Waite_-_The_Hermetic_And_Rosicrucian_Mystery….md | Triad 3-2-1 attainment |
| Complete Rosicrucian Initiations of the Fellowship of the Rosy Cross….md | Grade ceremonies, officer vestment colors |
| Anonymous_-_Rituals_Of_The_Societas_Rosicrucianis_In_Anglia….md | SRIA 9 grades, robe colors |
| PaulFosterCase-TheTrueAndInvisibleRosicrucianOrder4thEd-1985.md | 10 grades = Tree, vault operations, grey mixing |
| Initiation Into Hermetics…Bardon….md | 10 steps × 3 trainings, element/fluid colors |
| HERMETICISM - Modern Hermeticism - Erich Brown.md | Faivre criteria, 25-chapter taxonomy |
| CLAIRVOYANCE - Clairvoyance in Time - C. W. Leadbeater.md | Akashic records plane dispute |

PDF-only, not downloaded (OCR/queue): Bardon *Initiation into Hermetics* PDF
(md read), `Franz Bardon - The Kybalion.pdf` (filename misattribution —
Kybalion is "Three Initiates"), Golden Dawn correspondence lessons 01–178
(already on ledger OCR batch), Pantano/Stefanka *The magic door*.

## Key schemas extracted

### Kybalion seven principles (pp.30–41) [SYMBOLIC/SPECULATIVE]
Mentalism · Correspondence · Vibration · Polarity · Rhythm · Cause and
Effect · Gender. Three Great Planes (Physical/Mental/Spiritual, p.72 —
author admits arbitrary divisions) and Seven Minor Physical Planes
(Matter A/B/C, Ethereal Substance, Energy A/B/C, p.75). **Provenance
warning**: modern synthesis presented as ancient teaching; see conflict.

### Corpus Hermeticum [HISTORICAL]
17 treatises inventoried from contents (p.5). Editor: Roman Egypt/Alexandria,
earliest layers late 1st–early 2nd c. CE into 3rd c., heterogeneous
authorship (p.7). CH XIII: **12 torments** (ignorance, sorrow, intemperance,
desire, injustice, greed, error, envy, deceit, anger, recklessness, malice)
expelled by **10 Powers**; hymn names 8 (Knowledge, Self-Control,
Righteousness, Sharing-with-all, Truth, Good, Life, Light) — full ten not
cleanly listed in this edition, not completed from memory.

### Theosophical septenaries [SYMBOLIC/SPECULATIVE]
- Judge human constitution (p.45): Rupa, Prana-Jiva, Linga-Sarira, Kama-Rupa
  (lower quaternary, transitory) + Manas, Buddhi, Atma (higher triad).
- Course sheaths (p.174): Atmic, Buddhic, Causal, Mental, Astral, Etheric,
  Physical — rival member list, same count.
- Planes ×4 rival namings: course cosmic (Atomic/Monadic/Atmic/Buddhic/
  Mental/Astral-Emotional/Physical, p.46), Wenger/Lansdowne (adi…physical,
  p.7), Hindu lokas (bhu…satya, p.18), Kybalion 3+7. Each plane ×7 subplanes
  in Theosophical scheme (49 cells).
- Seven Rays (course p.266): Will/Power, Love-Wisdom, Activity, Harmony,
  Concrete Science, Devotion/Abstract Idealism, 7th label truncated in
  source sample — verify before app use.
- Cycles: 7 globes × 7 rounds × 7 root-races (Judge); kama loka → devachan →
  reincarnation; karma 3 classes/3 fields. Root-race material is period
  racial-evolution doctrine — label HISTORICAL/SPECULATIVE, never endorse.
- Leadbeater akasha dispute: early = astral light, later = mental-plane
  matter, records proper beyond astral (pp.8–12).

### Occult Chemistry [SPECULATIVE — contradicts empirical physics]
Ultimate physical atom in 2 types (positive/negative force flow), 3 main
whorls + 7 finer; hydrogen claimed 18 ultimate atoms, oxygen 290
(290/18≈16.1), sodium worked example 418/18=23.22; claimed occultum/kalon/
meta-kalon elements do not exist in the empirical table. Design value only:
3+7 spiral parameters.

### Rosicrucian manifestos [HISTORICAL]
Fama 1614, Confessio 1615, Chemical Wedding 1616 (7-day structure).
Legendary chronology: born 1378, lived 106 years, tomb opened 1604 after
120 sealed years, brotherhood secret 100 years, 4 founders → 8 brethren.
**Six articles** (Fama p.31): heal gratis; **no distinctive garb**; annual
assembly; seek successor; C.R. seal/password; 100-year secrecy.
**Vault geometry** (pp.34–36): 7 sides × 5 ft wide × 8 ft high, 14 triangles,
3 parts (ceiling triangles / walls 7×10 quadrilateral sections / floor
triangles), round altar, 4 circumscriptions. Case adds 7 corner operation
words clockwise: Dissolution, Purification, Azoth Pondus, Solution,
Multiplication, Fermentation, Projection (p.115).

### Grade systems and colors [RITUAL/SYMBOLIC] — three rival systems
- **SRIA 9 grades** (founded 1866): learning Zelator/Theoricus/Practicus/
  Philosophus, teaching Adeptus Minor/Major/Exemptus, ruling Magister
  Templi/Magus. Robe colors: **scarlet → blue → yellow/gold → green**
  (each grade wears prior color under next veil color).
- **Case 10 grades**: Zelator 1=10 … Ipsissimus 10=1 mapped to Malkuth…
  Kether, in 3 Orders (First 10–7, Second 6–4, Third 3–1). Grey of Chokmah
  = white+black = any complementary pair balanced (p.290) — dye-mixing rule
  to test empirically.
- **Waite Fellowship 10 ceremonies**: Neophyte 0=0 … Return in Light, incl.
  Portal. Vestments: Philosophus green robe/black habit/red collar/Yod
  lamina/lion embroidered left; Aquarius blue surplice/orange collar/
  downward-triangle lamina; Neophyte black garment, brown cord interwoven
  red, crimson cross on white collar; Adeptus Minor orange cassock+cloak,
  rose-cross on blue ribbon; Theoreticus blue girdle (Moon/Air).

### Bardon / modern Hermeticism
Bardon: 10 steps × mental/psychic/physical = 30 cells; 3 planes
(material/astral/mental) + akasa; element colors **fire red, air blue,
water green, earth yellow**; electric fluid red / magnetic blue / dark
purple center (p.9). Brown: Faivre 4 intrinsic + 2 non-intrinsic criteria;
25 chapters in 3 parts. Waite triad 3→2→1 as rival organizing number.

## Conflicts preserved (12 records in JSON)
Plane counts/names · human-constitution member lists · grade counts
(9 vs 10 vs 10 ceremonies) · grade/element color systems ×3 · Kybalion
antiquity vs Corpus dating · Secret Doctrine file provenance (course, not
Blavatsky) · occult chemistry vs physics · akasha location · Rosenkreuz
historicity + 100 vs 120 years · root-race doctrine labelling · septenary
vs triad · Fama no-garb rule vs grade-robe systems.

## App-tool implications (CHROMATIC ALCHEMY)
1. **Heptagon vault altar cloth**: 7 sides × 10 panels = 70 cells, 14
   triangles, 7 operation words as border ring, round center altar medallion.
2. **Grade-color progressions**: SRIA scarlet-blue-yellow-green and Waite
   vestment specs (robe/collar/cord/emblem placement) as altar-cloth and
   robe palettes; Case 10-grade Tree ladder as 10-band cloth.
3. **Plane palettes**: 7×7 Theosophical grid, Kybalion 3-plane/7-minor
   gradients, Bardon red/blue polarity + purple center — scheme switcher,
   never merged, conflict badges shown.
4. **Principle scaffolds**: polarity = complementary dye pairs, rhythm =
   wave period, correspondence = above/below mirrored fold; Case grey rule
   as testable complementary-mixing swatch protocol.
5. **Count motifs**: 12 torments vs 10 powers, 3+7 whorls, 30-cell Bardon
   tracker, 7-day Chemical Wedding sequence as design-intent tags.

## Blockers / next
- ~69 unique titles remain (Steiner/Heindel/Besant epub shelf, Waite epub
  pair, Atkinson *Secret Doctrine of the Rosicrucians*, Evola, Flowers,
  Westcott, Golden Dawn lesson PDFs → OCR batch).
- Verify 7th Ray label and full Ten Powers list from cleaner editions
  before app use; Blavatsky *Secret Doctrine* / *Isis Unveiled* proper not
  present as readable md in matches (only course + Key epub).
- No scanned/no-text downloads this wave; all 14 .md editions readable.
