# BOOK MINING W — Shamanism / Healing / Reiki

Date: 2026-12-19 (automated mining cycle). Structured facts only — no
copyrighted prose, no initiation steps, no plant-medicine dosages/preparation/
sourcing. Every record in the companion JSON carries exact source filename,
PDF-page location, tradition attribution, and epistemic tags
(HISTORICAL / SYMBOLIC / RITUAL / SPECULATIVE). **All healing-efficacy claims
are SPECULATIVE, never empirical/medical.**

Companion data: `shamanism_healing_reiki_extracted.json` — **87 records**
(8 world_schema, 5 direction, 5 direction_system, 5 power_animal_direction,
3 power_animal, 2 journey_schema, 5 healing_model, 7 drum_rattle,
4 reiki_degree, 7 reiki_symbol, 6 reiki_principle, 1 reiki_history,
3 hand_position, 5 pranic_schema, 5 qigong_schema, 10 conflict,
6 safety_label). JSON validated (parses), 59,443 bytes.

## Corpus scan

- Index matches for shaman|reiki|energy healing|pranic|qigong|chi kung|
  healing touch|soul retrieval|power animal|medicine wheel|core shamanism:
  **86**. Term hits in filenames: shaman 64, qigong 9, reiki 8, pranic 4,
  energy healing 2, soul retrieval 2; chi kung / healing touch / power
  animal / medicine wheel / core shamanism **0** (concepts live inside
  books, not filenames).
- Book-format (.md/.pdf/.epub/.txt/.docx): **71**; after deduping
  `.md` / `.md.md` / `.pdf` editions: **~37 unique titles**.
- Bounded 'healing': plain `healing` alone = 126 index hits, 110 beyond the
  pattern above — mostly chakra/crystal/astrology/sound wings already mined
  in clusters J/L/T or out of scope — so it was **excluded** except the
  phrase `energy healing`. That bound is recorded in the JSON.
- This wave read **14** readable .md editions (~811k words total, targeted
  extraction). Cluster is **not exhaustive**: ~23 unique titles remain.

## Sources read

| Source (Drive filename, abbreviated) | Role in this wave |
|---|---|
| Thomas A. DuBois - An Introduction to Shamanism.md | Academic: cosmologies, soul loss/invasion, drum, naming-as-therapy |
| RONALD HUTTON - Mapping the Boundaries Shamanism.md | Scholarly definition critique |
| Nelson, Mark - Shamanism … Llewellyn Worldwide.md | Worlds, directions/colors, journey rules, canvas zones |
| Alberto Villoldo - Shaman Healer Sage.md | Direction animals, luminous field, sacred space |
| SHAMANISM - Journeying Between the Worlds - Eagle Skyfire.md | Three kingdoms, guardian/power/counterbalance |
| SHAMANISM - By Land, Sky And Sea … Fio Gede Parma.md | Celtic land/sky/sea, world tree |
| Phil_Hine_-_Techniques_of_Modern_Shamanism_Vol_II….md | Power objects: rattle/flute/drum, ethics |
| Jan Fries - Visual Magick_ A Manual of Freestyle Shamanism.md | Freestyle framing, Nepalese drum/chant label |
| HOLISTIC - Sacred path of Reiki ….md | Reiki history, principles, degrees (Reiki Warrior) |
| REIKI MASTER.md | Degrees Shoden/Okuden/Shinpiden, symbol names, hand-position appendix |
| Reiki Shamanism - A Guide to Out-of-Body Healing.md | Reiki-shamanism synthesis, 3 main symbols |
| Choa  Kok Sui - Pranic Healing.md | Levels 1–4, auras, 11 chakras, color prana |
| The_Root_of_Chinese_Qigong_by_Yang_Jwing_Ming_1997.md | Treasures, Wai/Nei Dan, regulating schema, channels |
| the book of soul retrieval … petrucelly enoch-pdf.md | Fragmentation model (SPECULATIVE) |

All 14 downloaded editions had extractable text — none scanned/empty.
**OCR / not-downloaded queue** (8 PDF/epub-only unique titles, listed in
JSON): Wu *Chinese Shamanic Cosmic Orbit Qigong* (epub), Rysdyk *Exploring
Our Multidimensional Selves*, Weatherup *Practical Shamanism*, *Sacred
Travel* (×2 copies), *Shamanic Creativity*, *Spirit Walking*, Rysdyk/
Banstola/Ingerman *The Nepalese shamanic path*, *The Shaman's Book of
Extraordinary Practices*. Remaining .md titles unmined include DeKorne
*Psychedelic Shamanism* (entheogen — label-only if mined), Brockman
*Dynamic Energetic Healing*, Charman *Crystal Shamanism*, Sherwood *Energy
Healing for Women*, *Radical Reiki, Radical Wealth*, Hine Vol. III,
Kodratoff *Seidr/Nordic Shamanism*, Wu *Fire Dragon Meridian Qigong*,
*Taoist Shaman*, Endredy, Granddaughter Crow, Alaniz, *How to Pray the
Shaman's Way*, Indonesian fasting/austerities (safety-labelled).

## Key schemas extracted

### World schemas — rival counts/labels, never merged [HISTORICAL/SYMBOLIC]
- **Nelson (modern synthesis, PDF p.11):** upper (ethereal, human-like
  teaching spirits) / middle (physical + spiritual; ghosts) / lower
  (ancestors, power animals; explicitly not Hell), joined by world tree /
  axis mundi.
- **Skyfire (pp.70–85):** Lower Kingdom (Deeper Earth) / Middle Kingdom
  (Home Realm) / Sky Realm — same triptych, different labels.
- **Parma Celtic (pp.11–12):** land / sky / sea (~earth/air/water, author
  notes similarity not identity; fire retained as illumination), world tree
  roots=underworld, trunk=middleworld, branches=upperworld.
- **Daur Mongol via DuBois (p.60):** threefold over/middle/under **and**
  nine sky layers in one informant's account. Subterranean three-level
  example p.62. **Hine (p.5):** social/mythic/personal arenas.
- **Hutton (p.1):** "shamanism" has no agreed meaning; term is a product of
  Western scholarship — app must attribute every scheme to its tradition.

### Directions & colors [SYMBOLIC; tradition-labelled]
- **Nelson Western table (pp.65–66)** — a Western convention, *not* a
  universal medicine-wheel scheme: east/air/**yellow**/dawn/spring ·
  south/fire/**red**/midday/summer · west/water/**blue**/dusk/autumn ·
  north/earth/**black**/midnight/winter · center/spirit/**green**/timeless.
  Keywords per direction extracted.
- Direction counts **4 / 6 (+above/below) / 7 (+center) / 8** (cardinal +
  cross-quarter); encircled cross = four directions (p.64). Element systems:
  Western 4, Western 5 (+spirit), Chinese 5 (fire/water/earth/metal/wood),
  3-element and wind-for-air variants — all separate.
- Skyfire: Seven Directions and Four Directions (p.38, author's framing).
- **Medicine-wheel canvas (Nelson p.82):** cloth/canvas divided into wheel
  segments with a meaning per segment; interpreter's perspective must be
  declared — directly a zoned circular textile layout.

### Power animals by direction (Villoldo) [SYMBOLIC/RITUAL]
South **serpent** (knowledge, creative life force, gradual healing) · West
**jaguar** (sudden transformation, life/death, protection) · North
**hummingbird** (courage, epic journey) · East **eagle/condor** (vision,
clarity, self-transcendence) — PDF pp.148–153. Villoldo himself notes
archetypes vary among Native cultures in the Americas: his North hummingbird
vs **buffalo** for certain North American Indigenous peoples (p.146) —
conflict preserved, neither universalized. No colors are given for these
animals in the sampled text; pairing them with Nelson's Western colors is a
user-chosen cross-scheme mix and must be flagged as such.
Sacred-space set: four directions + Heaven (creative) + Earth (receptive),
form = sphere/cupola (pp.145–146). Skyfire triad: Guardian Spirit + Power
Animal + Counterbalance Power Animal; power animal appearing four times
honoring the Four Directions (pp.77–85). Nelson: power animal = helping
spirit providing power; merging/extraction roles (pp.13, 46).

### Healing models [HISTORICAL vs SPECULATIVE, kept apart]
- **Soul loss vs soul invasion** (DuBois pp.186–187, Sámi discussion via
  Bäckman & Hultkrantz): restore/blow back the errant soul vs remove the
  intrusive entity — two opposed intents (add/restore vs clear/remove).
- **Naming as therapy** (DuBois pp.189–190): name the cause ("why", itako
  example) → prescribed actions → patient agency.
- Villoldo Luminous Energy Field + illumination/extraction processes
  (SPECULATIVE). Petrucelly soul-fragmentation-by-"Controllers" model
  (p.44, SPECULATIVE, modern occult — never merged with historical
  soul-loss).

### Drum / rattle / flute [HISTORICAL/SYMBOLIC/RITUAL]
- North Asian drum = sun / lake / horse / reindeer; wooden structure links
  to World Tree (DuBois p.251). DuBois also notes cloth spread to create
  ritual space (p.13) — a textile precedent.
- Rattle: handle = axis/world-tree, head = sky realm; fire/purification
  link in some cultures; Warao (Venezuela) single community sacred rattle
  (Hine p.37). Flute materials/associations/gendered taboos vary by culture
  (pp.37–38). Power-objects taxonomy + Hine's ethics warnings (rare-bird
  hunting, crystal-mining labor) p.36.
- Journey drumbeat + callback change (Nelson p.26; Skyfire p.47, flute or
  recording acceptable). **No numeric BPM in any sampled source — do not
  invent one for the app.**

### Reiki [RITUAL/HISTORICAL; efficacy SPECULATIVE; names/structure only]
- Degrees: 1st **Shoden** (grounding/self-healing) · 2nd **Okuden**
  (symbols; distance/time sending claims) · Master **Shinpiden** (master
  symbol, transmission role) + separate Seichim Master. Attunement required
  per sources; **initiation steps not extracted**.
- Symbol names/aliases only, glyphs not reproduced: **Cho Ku Rei** (Power),
  **Sei He Ki** (Mental/Emotional), **Hon Sha Ze Sho Nen** (Distance),
  **Dai Ko Myo** (Master), Tam-A-Ra-Sha (Balancing); Seichim extras Infinity,
  Mai-Yur-Ma. Three-main-symbol set (Reiki Shamanism p.58) vs four-plus in
  the manual — variant preserved.
- Five principles (no anger / no worry / honor elders / honest living /
  gratitude; wording varies by lineage) + author's added sixth "be aware"
  (Sacred Path pp.40–45) — 5 vs 6 conflict kept.
- History schema as sourced: Usui (d. 9 Mar 1926 as stated), Hayashi clinic
  + illness-specific hand positions (p.35). Hand-position variants: Hayashi
  vs Reiki Warrior unique vs intuitive — no canonical list. Typical session
  30–60 min, fully clothed, no manipulation (manual p.56). Japanese
  technique name taxonomy (Tanden Chiryo, Reiji-Ho, Byosen, Gassho, etc.,
  names only).

### Pranic healing [SPECULATIVE]
Levels 1 Elementary (cleansing+energizing) / 2 Intermediate (11 major
chakras) / 3 Absent / 4 Advanced color prana. Three prana sources: solar
(potent; excess caution), air/ozone, ground. Aura layers inner/outer/health;
cleanse-then-energize pair; blue/light-blue "stabilizing" finish claim
(p.70). Eleven-major-chakra list incl. front/back heart split (plates p.9)
— vs 7-chakra Reiki map and 8th-above-crown claim in Reiki Shamanism p.37.

### Qigong [HISTORICAL/SYMBOLIC; health claims SPECULATIVE]
Three Treasures Jing/Qi/Shen; Dan Tian; San Hua Ju Ding; Wu Qi Chao Yuan.
Wai Dan (External) vs Nei Dan (Internal). Six regulating (Tiao): body,
breath (six stages), emotional mind, essence, qi, spirit. Progression
physical → energy → mental → spiritual. Twelve paired channels; Wu Xing
example lungs=metal, heart=fire. Yang himself notes replicable hard-science
physiology of Qi is largely lacking (p.18) — caution preserved in JSON.

## Conflicts preserved (10 records in JSON)
North animal hummingbird vs buffalo · no universal direction-color table
(Nelson Western vs Villoldo animals-no-colors vs Skyfire counts) · world
count/labels 3 vs 3 vs land/sky/sea vs 9 layers vs Hine arenas · lower-world
valence (not-Hell vs underworld-of-bad-dead) · Reiki principles 5 vs 6 ·
symbol set 3 vs 4+ · chakra count 7 vs 11 vs 8th · soul-loss etiologies by
epistemic class · hand-position canons · definition of shamanism itself.

## Safety / attribution labels (labels only — app must not instruct)
Entheogen/plant-medicine material label-only by name, no dosage/preparation/
sourcing (DeKorne not mined this wave); toxic-plant flag rule recorded, none
extracted. Fasting/austerities title safety-labelled, unmined. All healing
efficacy SPECULATIVE. Appropriation guardrails from the sources themselves:
Nelson p.63 (culture-specific tools, e.g. pipe only for pipe carriers),
Hine p.36 (animal-part/crystal ethics), Villoldo p.146 (archetype variation).
Every direction/animal/color scheme carries its tradition label in the JSON.

## App-tool implications (CHROMATIC ALCHEMY)
1. **Quartered/wheel cloth generator**: 4/6/7/8-sector fold geometry with
   scheme switcher — Nelson Western colors, Villoldo animals, Skyfire
   counts — each labelled, mixes flagged; per-segment meaning + declared
   perspective (Nelson canvas, p.82).
2. **Triptych world layouts**: vertical upper/middle/lower vs Celtic
   land/sky/sea tri-band vs 9-layer stack; axis-mundi center line = sinew
   spine; drum-head circle = sun/lake/wheel medallion.
3. **Body-zone healing overlays**: Reiki session zones, pranic front/back
   heart split, Dan Tian center point — intent metadata only, SPECULATIVE
   badge, no treatment claims.
4. **Five/six-panel principle bands**; symbol name-label slots (no glyphs
   until a licensed/sourced glyph set with lineage note exists).
5. **Cleanse→energize→blue-finish sequence** as an overdye-order metaphor;
   restore-vs-remove as opposed design intents (soul loss vs invasion).
6. **Rhythm repeats**: drum/rattle structure extracted but BPM unsourced —
   needs a sourced parameter before any tempo feature ships.

## Blockers / next
- ~23 unique titles remain (8 PDF/epub-only OCR queue above; ~15 .md titles
  incl. Brockman, Charman, Sherwood, Hine III, Kodratoff, Taoist Shaman).
- Pranic full color-prana table and Reiki hand-position diagrams not
  extracted (diagram/table pages) — candidate deepening pass.
- No medicine-wheel color table from a named Native tradition exists in the
  sampled sources; do not fill that gap from memory — needs a sourced,
  attributed text (and appropriation review) before app use.
