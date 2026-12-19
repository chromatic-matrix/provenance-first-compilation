# BOOK MINING V — Dream / Astral / Lucid

Date: 2026-12-19 (automated mining cycle). New book-content coverage; extends
the dream/divination engines touched in clusters J/P with primary book
schemas (symbol lexicons, lucid technique taxonomies, astral body/plane
hierarchies, incubation rites). Structured facts only — no copyrighted prose.
Every record in the companion JSON carries exact source filename, PDF-page
location, and epistemic tags (EMPIRICAL only for mainstream sleep-science
claims as sourced; otherwise HISTORICAL / SYMBOLIC / RITUAL / SPECULATIVE).
Herb/substance dream aids are name-only: no dosages, preparation, or
combinations extracted, and none should become an app recommendation.

Companion data: `dream_astral_lucid_extracted.json` — **86 records**
(18 dream_symbol, 14 lucid_technique, 8 reality_check, 15 astral_schema,
8 sleep_science_claim, 9 incubation_ritual, 2 dream_type_taxonomy,
1 substance_name_only, 11 conflict). JSON validated (51,192 bytes).

## Corpus scan

- Index matches for dream|astral|lucid|out.of.body|\bobe\b|oneiromancy|
  sleep paralysis|projection: **273**
- Book-format (.md/.pdf/.epub/.txt/.docx): **239**; after deduping
  `.md` / `.md.md` / `.pdf` editions: **~118 unique titles**.
- This wave read **16** readable .md editions (~1.21M words, targeted
  extraction, not full transcription). Cluster is **not exhaustive**:
  ~102 unique titles remain.
- Excluded by name only, not opened: TGS Astral Nile passes (private TGS
  corpus), Dream Interpretation/Research Prompt files (Tony's prompts),
  Picatrix / Abramelin Astral Alchemy / Astral High Magic (astral *magic*,
  other clusters). No personal dream journals, private chart files, or
  signing/key files appeared in the matches.

## Sources read

| Source (Drive filename, abbreviated) | Role in this wave |
|---|---|
| Exploring The World Of Lucid Dreaming - S Laberge.md | MILD/WILD/DILD, state-testing, REM eye-signal science |
| DREAMS - The Art of Lucid Dreaming - Clare R. Johnson.md | 60+ practices, 5 reality checks, hypnagogia, paralysis |
| Astral Dynamics - A NEW Approach to Out-of-Body Experiences.md | Rope exit, tactile imaging, body/plane hierarchy |
| ASTRAL PROJECTIONS - Donald Tyson - Soul Flight….md | Astral history, Theosophical bodies, GD tattwa doorways |
| Holloway, Gillian - Complete Dream Book.md | Common-dream scenarios, contextual symbol reading |
| Betty Bethards The Dream Book.md | Alphabetical lexicon, astral-exit reading of flying/falling |
| DREAMS - Llewellyn's complete dictionary of dreams….md | 1,000+ entry dictionary (sampled symbols) |
| DREAMS - Dreaming the Divine_ Techniques - Scott Cunningham.md | Incubation history, dream deities, sacred symbols |
| Taunton…The Path of Shadows…Oneiromancy….md | Greek oneiromancy, Artemidorus, PGM dream oracle |
| 19783924-Carlos-Castaneda-09-The-Art-of-Dreaming.md | Seven gates, energy body, assemblage point |
| Aleister_Crowley_-_Control_of_The_Astral_Body….md | Body-of-light terms, separation tricks (see note) |
| Hacking_the_Out_of_Body_Experience….md | TPJ/PFC neuroscience framing, sleep-cycle model |
| Nicholls, Graham - Navigating the Out-of-Body Experience….md | Type 1/2 routes, vibrational state, paralysis scepticism |
| Steve_Roberts_-_Zhine_Tibetan_Dream_Yoga….md | Zhine foundation, six yogas, dream-type taxonomy |
| Advanced Lucid Dreaming - The Power of Supplements.md | Supplement taxonomy (names only), REM rebound |
| Extraordinary Dreams…by Stanley Krippner.md | 14-type extraordinary-dream taxonomy, dream theories |

Attribution note: the "Crowley" file's body is a Q&A-style text (question
dated 1977 e.v.); filename attribution is **not verified** in the body and is
flagged as such in the JSON.

Not downloaded this wave (queue): Llewellyn Complete Book of Lucid Dreaming
(Johnson, .md edition exists), Denning & Phillips *Practical Guide to
Astral Projection*, epub-only titles (Witches' Dream Book, Astral Worship —
likely astrolatry, verify relevance — unknown astral guide). No downloaded
source was scanned/empty; no OCR-blocked source this wave.

## Key schemas extracted

### Lucid technique taxonomy
- **MILD** (LaBerge): prospective-memory training — remember the future
  intention to notice dreaming. **Critical state testing**: 5–10 planned
  "am I dreaming?" tests/day (Tholey reflection-intention lineage).
- **DILD vs WILD**: dream-initiated vs wake-initiated; lab ratio claim
  72%/28% over 76 lucid dreams. **WBTB** and **FILD** named in Johnson's
  60+-practice taxonomy; Johnson's six-stage visual hypnagogia model.
- **Reality checks** (8 records): text re-read, digital clock, floatiness/
  jump, finger-through-palm, nose-pinch, wall solidity, personalised
  dream-sign trigger, state-test scheduling rule.
- **Castaneda seven gates**: only gates 1–4 outlined in-volume (find hands →
  wake in another dream → see self asleep → travel/intent). Krippner notes
  the Yaqui-lineage claim is doubtful (Tart caveat) — preserved as conflict.
- **Tibetan dream yoga**: zhine (calm abiding, letter-A concentration) as
  foundation; dream yoga is one of the Six Yogas; three dream types
  (ordinary karmic / clear-light / lucid).

### Dream-symbol lexicon (rival meanings preserved)
18 symbols sampled across Holloway / Bethards / Llewellyn dictionary, each
record carrying per-source meaning schemas side by side. Sharpest rivals:
snake = trouble (Holloway, 1st of 4) vs kundalini power (Bethards) vs
transformation (Llewellyn); falling = bad astral re-entry (Bethards) vs
surrender (Llewellyn); flying = conscious astral exit (Bethards) vs common
dream scenario (Holloway) vs REM lucid activity (LaBerge/Johnson). Fixed
lexicon vs life-context vs personal dream-sign vs Artemidorus'
"day-residue dreams mean nothing" are kept as an explicit conflict record.

### Astral body / plane hierarchies
- **Bruce**: physical → etheric/energy body (enmeshed, 7 primary centres) →
  real-time double/zone → astral body/planes → mental body/planes; rope
  exit + tactile imaging trigger a "projection reflex".
- **Tyson/Theosophy**: physical → etheric (decays post-mortem) → astral;
  soul-flight umbrella covers OBE, NDE, bilocation, doppelganger, remote
  viewing, scrying, Rising on the Planes; Golden Dawn tattwa + tarot
  pathworking doorways.
- **Nicholls**: Type 1 (waking) vs Type 2 (sleeping/dream) practitioners,
  vibrational state, "mind awake / body asleep".
- **Hacking OBE**: TPJ (proprioception) + PFC framing, Blanke/Persinger
  stimulation citations, author explicitly leaves nonphysical component
  unproven. **Castaneda**: luminous ball, assemblage point, inorganic beings.

### Sleep science (EMPIRICAL-tagged only as sourced)
REM vivid dreaming + pre-agreed eye-signal verification (LaBerge/Worsley);
five ~90-minute cycles with hypnagogic/NREM/REM/hypnopompic parts and
brain-wave bands (Hacking); REM rebound (Yuschak); sleep paralysis as REM
atonia protection (Tyson/Johnson/Nicholls) vs Bruce's mind-split account —
conflict preserved. Supplement chapter list extracted **name-only**
(galantamine, choline, nicotine, piracetam, Mucuna, yohimbine, 5-HTP,
melatonin, huperzine A) with safety label; melatonin/REM-suppression
disagreement noted.

### Incubation / oneiromancy
Cunningham's 12-step sacred-sleep schema (question → purification → altar →
offerings → invocation → ritual posture → sleep); ancient dream temples
(Egypt/Babylon/Greece/Rome); Sumerian dream-deity schema (Mamu, Zakar,
Shamash, Ishtar); Artemidorus lineage and day-residue exclusion; PGM
dream-oracle on a **strip of clean linen** (Taunton) — a direct ritual-
textile precedent; Asklepios/Amphiaraios serpent-form healing incubation.

## Conflicts preserved (11 records)
Flying/falling/snake meanings; sleep-paralysis mechanism; silver-cord
reality (Tyson survey vs Bruce vs Nicholls' paralysis-illusion suspicion);
OBE-vs-lucid-dream identity; fixed lexicon vs context; etheric separability;
sleep amount for induction; melatonin/REM; Castaneda lineage status.

## Textile / app relevance (only where real)
- **Dream-symbol motif library**: 18 rival-meaning symbol records are
  directly usable as cloth-design motifs with provenance + conflict display
  (snake, water, house, birds, black, anchor…), extending J/P dream engines
  from engine logic to sourced lexicon data.
- **Incubation altar cloth / sleep cloth**: Cunningham's altar + bedroom
  purification steps and the PGM linen-strip oracle give a historically
  grounded design brief for a dream-incubation cloth (linen substrate,
  written name/sigil, deity-symbol catalogue from Cunningham Appendix 2).
- **Reality-check / lucidity anchors** map to wearable/print design only as
  a named schema (personal trigger symbols); no efficacy claim made.
- Safety: supplement/herb names must stay name-only in-app with no dosage,
  preparation, or recommendation UI.

## Remaining
~102 unique titles unmined in-cluster (incl. Denning & Phillips, McCoy,
Webster, Minero, Goldberg, Bruce *Mastering Astral Projection*, Johnson
*Elixir of Sleep* / Complete Book of Lucid Dreaming, Lennox, Andrews,
Corak, Stavish Kabbalistic guide, Mason/Kerval Dream Gates, dream-animal
and lotto-number wings). Next wave should take the practical-guide shelf
(Denning & Phillips, McCoy, Webster) and Johnson's remaining titles.
