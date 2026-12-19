# BOOK MINING T — Chakra / Yoga / Meditation / Tantra

Date: 2026-12-19 (automated mining cycle). New book-content coverage; extends
BOOK_MINING_I_SOUND_MOVEMENT / J_SOUND (mantra/mudra/chakra-tone) with body
schemas. Structured facts only — no copyrighted prose. Every record in the
companion JSON carries source filename, PDF-page location, and epistemic tags
(HISTORICAL / SYMBOLIC / RITUAL / SPECULATIVE; anatomical/gland claims are
tagged SPECULATIVE and never presented as empirical anatomy).

Companion data: `chakra_yoga_meditation_extracted.json` — **73 records**
(41 chakra, 5 chakra_scheme, 4 nadi/prana, 4 pranayama, 2 kosha, 2 yoga_limbs,
2 meditation, 1 tantra_yantra, 12 conflict).

## Corpus scan

- Index matches for chakra|yoga|meditat|kundalini|tantra|prana|mudra|asana|
  pranayama|nadi|kosha|hatha|patanjali|upanishad|vedanta|ayurved: **236**
- Book-format (.md/.pdf/.epub/.txt/.docx): **213**; after deduping
  `.md` / `.md.md` / `.pdf` editions: **~104 unique titles**.
- This wave read **12** readable .md editions (~1.48M words sampled by
  targeted extraction, not full transcription). Cluster is **not exhaustive**:
  ~92 unique titles remain, incl. mudra-only and Ayurveda wings.

## Sources read

| Source (Drive filename, abbreviated) | Role in this wave |
|---|---|
| [Vedanta Philosophy] Swami Vivekananda - Raja Yoga (1920).md | Classical 8 limbs, Ida/Pingala/Sushumna, kundalini |
| HOLISTIC - Anodea Judith - Wheels of Life…md | Modern 7-chakra, petal sequence, koshas |
| COMPLETE BOOK - Llewellyn's Complete Book of Chakra - Cyndi Dale.md | Modern 7 + traditional tattva + Tibetan 4 + Incan 9 + Cayce 7 |
| Advanced_Yoga_Practices_eBook.md | Spinal breathing, twice-daily pacing, 7 locations |
| Sri_Swami_Sivananda_-_The_Science_Of_Pranayama….md | Ratios, nadis, 5 pranas, shat-chakra |
| Modern Tantra Donald Michael Kraig 2015.md | 6+1 scheme, koshas, planets, stones, yantra pairs |
| A Meditator's Practice Guide to - Culadasa.md | 10-stage meditation taxonomy |
| COMPLETE BOOK Llewellyns Complete Book of Meditation….md | ~35-technique taxonomy + chakra chapters |
| Serpent+Rising+The+Kundalini+Compendium.md | Kundalini circuit claims, granthis, orientation |
| 76381810-Egyptian-Yoga-Vol-1…Ashby.md | Kamitan yoga taxonomy, seven centers |
| Mind Your Breathing - The Yogi's Handbook with 37 Pranayama Exercises.md | 37-exercise taxonomy |
| Phil_Hine_-_Aspects_of_Tantra….md | Count variants 6/7/9/11, literalism critique |

Downloaded but **not mined (OCR queue)**: `MahasiSayadaw-TheSatipatthanaVipassanaMeditation.md`
— 114 PDF pages with no extracted text (scanned). PDF-only titles not
downloaded this wave, queued: Frawley *Mantra Yoga and Primal Sound* (already
on ledger OCR queue), Hirschi *Mudras, Yoga in Your Hand*, `x chakras.pdf`,
Arundale *Kundalini: An Occult Experience* (1938), plus the mudra PDF shelf
(Chauran, Saradananda, Advait series, etc.).

## Key schemas extracted

### Chakra count variants (preserved side by side) [HISTORICAL/SYMBOLIC]
3 (Kraig "original three": genital/heart/crown) · 4 (Tibetan vital wheels) ·
5/6 (Kraig, Hine; Sivananda shat-chakra + Sahasrara) · 6+1 (Kraig preferred) ·
7 (Dale modern, Judith, AYP, Cayce) · 9 (Incan pukios; Hine) · 11 (Hine) ·
547 (Kraig citing *Soul Searchers*). Minor chakras: palms, soles, back of head
(Kraig). Hine: tantric texts use symbolic language; "1000 petals" is a
magnitude metaphor (Woodroffe) vs Leadbeater's literal 960 — conflict kept.

### Modern seven (Dale pocket snapshot, pp.64–67) [SYMBOLIC; glands SPECULATIVE]
Muladhara hips/adrenals/red/Lam/earth · Svadhisthana abdomen/ovaries-testes/
orange/Vam/water · Manipura solar plexus/pancreas/yellow/Ram/fire · Anahata
heart/heart/green/Yam/air · Vishuddha throat/thyroid/blue/Ham/ether · Ajna
forehead/pituitary/purple/Om/light · Sahasrara crown/pineal/white/Visarga.
Judith petal sequence base→crown: **4, 6, 10, 12, 16, 2, 1000**; cerulean
throat vs indigo brow. Judith notes some systems reverse 6th/7th glands.

### Traditional tattva layer (Dale per-chakra chapters) [HISTORICAL/SYMBOLIC]
Element-colors differ sharply from the modern rainbow: earth=**yellow**,
water=transparent/white/light-blue, fire=**fire-red**, air=colorless/gray/
tepid-green, ether=smoky purple, light=transparent/white lotus, crown=none/
white-rainbow. Petals 4/6/10/12/16/2/1000 with petal-letter sets (e.g.
Anahata 12 syllables kam…ttham), sound carriers (elephant, makara, ram,
antelope…), tanmatras (smell/taste/sight/touch/sound), deities (Indra, Varuna,
Agni, Vayu/Ishana/Kakini, Shiva/Shakti on Ajna's two petals). Sahasrara:
~20 layers × ~50 petals. This is a second, older color system for the app —
do not merge with the rainbow scheme.

### Tibetan four vital wheels (Dale pp.716–717) [HISTORICAL/RITUAL]
Head 32 spokes triangular white (waking) · throat 16 circular red
(talking/dreaming) · heart 8 circular white (mental/sleeping) · navel 64
triangular red (procreation). Spoke counts are directly usable as radial
motif parameters.

### Incan nine pukios (Dale pp.875–879, Villoldo) [SYMBOLIC/SPECULATIVE]
7 in-body (red→violet, earth/water/fire/air/light/pure light/pure energy,
archetypes serpent/jaguar/hummingbird/condor/Huascar/Quetzalcoatl/Pachakuti)
+ 8th gold/soul + 9th translucent-white/spirit above the body. Gland claims
shift vs Dale pocket (root=ovaries/testes, sacral=adrenals).

### Cayce seven (Dale pp.970–973) [SYMBOLIC/SPECULATIVE]
Adds musical notes Do-Re-Mi-Fa-So-La-Ti, planets Saturn/Neptune/Mars/Venus/
Uranus/Mercury/Jupiter, Revelation churches, plexus levels (L4/T9/T4/C3),
and reverses brow/crown glands (6th=pineal indigo, 7th=pituitary violet).

### Kraig 6+1 (ch.11) [SYMBOLIC/RITUAL]
Element/location/planet/stones/memory-cue per chakra. Planets Mars/Sun/
Venus/Mercury/Moon/Saturn — **no position agrees with Cayce's scheme**.
Stones lists per chakra extracted (e.g. root: black tourmaline, hematite,
obsidian, smoky quartz, tiger's-eye). Sri Vidya yantra pairs: 10 Mahavidya
deity↔yantra; Sri Yantra color layers noted (yellow periphery, blue
16-petal lotus, red 8-petal lotus).

### Koshas (5) [HISTORICAL/SYMBOLIC]
annamaya (physical) · pranamaya (energy/breath) · manomaya (mind) ·
vijnanamaya (wisdom/intellect) · anandamaya (bliss). Kraig orders
inner→outer bliss-first; Judith lists physical-first — same set, reversed
presentation. Natural model for layered/overdyed textile stacks.

### Nadis & prana [HISTORICAL/SYMBOLIC; counts SPECULATIVE]
72,000 nadis / 72 known / 10 chief (Ida, Pingala, Sushumna, Gandhari,
Hastijihva, Pusa, Yusasvini, Alambusa, Kuhuh, Sankhini) from the Kanda;
Ida=Moon/left/cooling, Pingala=Sun/right/heating, Sushumna=Agni/central.
Five pranas: Prana (heart), Apana, Samana, Udana, Vyana. Kundalini 3.5 coils
at Muladhara (Sivananda/Judith). Serpent Rising: middle chakras radiate
horizontally, root/crown vertically; three granthis on the path.

### Yoga limbs & disciplines [HISTORICAL/RITUAL]
Patanjali 8: Yama (5 restraints) · Niyama (5 observances) · Asana ·
Pranayama · Pratyahara · Dharana · Dhyana · Samadhi (Vivekananda).
Ashby Kamitan mapping: Rekh/Jnana, Ushet/Bhakti, meditation, postures,
Maat/Karma, tantra, Uraeus/serpent-power; seven rays = seven centers.

### Pranayama parameters [RITUAL; safety-labelled]
- Sivananda nadi-shuddhi: inhale:retain:exhale = **16:64:32 matras (1:4:2)**,
  A/U/M letter meditation; breath-length by tattva 12/16/4/8/0 finger-breadths;
  historical volume claims 80×4=320/day — **label only, not instructions**.
- AYP: spinal breathing root↔third-eye circuit, twice-daily pacing; source
  itself warns binge pranayama is hazardous.
- *Mind Your Breathing*: full 37-exercise taxonomy (alternate-nostril,
  kapalabhati, bhastrika, ujjayi, bhramari, sama/vishama vritti incl. 1:2,
  square/rectangular breathing, 166-count, crown-churn, etc.); ~15 breaths/
  min = 21,600/day claim (also Dale hamsa 21,600 repetitions).
- Dale: left-nostril (water/moon) vs right-nostril (fire) 1–3 min, with
  source contraindication note (high blood pressure/heart disease).

### Meditation taxonomies [RITUAL]
Culadasa 10 stages (establishing practice → tranquility/equanimity) with
gates (count ten breaths), Six-Point Preparation, Four-Step Transition.
Llewellyn: ~35 named techniques (breath mindfulness, body scan, zazen,
tonglen, dhikr, koan, Sri Yantra, deity yoga, dzogchen, mahamudra, latihan…)
organized under 7 chakra chapters — ready-made design-intent tag set.

## Conflicts preserved (12 records in JSON)
Count (3–547) · root/sacral/solar/heart/throat/brow/crown colors across
modern vs traditional vs Cayce vs Incan · gland assignments (root adrenals
vs ovaries/testes; 6th/7th reversal) · planet rulers Kraig vs Cayce (zero
positional agreement) · 1000 vs 960 crown petals · lower-centre locations
(hips/abdomen vs perineum/genitals vs navel).

## Safety labels (labels only — app must not instruct)
Prolonged kumbhaka/retention ratios and volume counts · kapalabhati/
bhastrika/fire-breath · kundalini-awakening practices (incl. traumatic/
drug-triggered discussion in Serpent Rising) · fasting (Kraig crown) ·
vase breathing/darkness meditation (Llewellyn, with its own disclaimer) ·
alternate-nostril contraindications noted by Dale.

## App-tool implications (CHROMATIC ALCHEMY)
1. **Body-mapped garment zones**: scheme switcher (3/4/6+1/7/9) placing
   chakra motifs at front/back body coordinates; crown motif above-head/
   hood/collar zone for 6+1 and Incan 8–9.
2. **Two color systems, never merged**: modern rainbow vs traditional
   tattva element-colors as alternate palettes per scheme, conflict badge
   shown (provenance-first).
3. **Petal/spoke radial generator**: 4/6/10/12/16/2/1000 petals, Tibetan
   32/16/8/64 spokes, petal-letter rings (bija + petal syllables) as
   tie-resist / stencil parameters.
4. **Nadi paths as sinew lines**: Ida/Pingala helix + Sushumna center line
   for spine-aligned designs; kosha 5-layer stack = overdye layer model.
5. **Ratio-driven pattern repeats**: 1:4:2, 1:2, square/rectangular breath
   ratios as stripe/repeat count generators (numbers only, no practice
   instruction).
6. **Intent tags**: Culadasa stages + Llewellyn technique taxonomy +
   8 limbs as design-intent/consecration metadata; safety labels attached
   to any breath/kundalini-tagged design.

## Blockers / next
- OCR queue above (Mahasi verified scanned; mudra PDF shelf; Frawley).
- ~92 unique titles unmined in this cluster (Ayurveda, more kundalini/
  tantra, dream yoga, Daoist meditation) — cluster not exhaustive.
- Mudra tables proper still belong to Carroll *Mudras of India* (touched in
  cluster I) + PDF-only Hirschi/Chauran — recommend a mudra deepening pass
  after OCR.
