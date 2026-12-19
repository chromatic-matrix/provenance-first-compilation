# Cluster L — Crystals / Minerals (full ingestion pass)
2026-12-18. Method: Drive index verified (111 filename hits for crystal/gem/mineral/author terms); `.md`/`.md.md` duplicates deduped, PDFs not downloaded, Crystal Pomeroy excluded (person, false positive). 21 readable `.md` conversions downloaded to `/tmp` only and parsed programmatically for structured fields. Short factual values/keywords only — no copyrighted prose. Rival correspondences preserved per source, never collapsed. No private chart files or signing key opened.

Data: `crystals_minerals_extracted.json` (valid JSON, 283 KB) — 568 stone records + 7 tables + conflicts + safety flags, provenance (line + page) per record.

## Corpus / sources read (bytes)
Hall Crystal Bible 536,881 · Lembo Essential Guide 641,092 · Cunningham Encyclopedia of Crystal/Gem/Metal Magic 401,623 · Kynes Crystal Magic 391,819 · Kenner Crystals for Beginners 293,090 · Chen Enchanted Crystal Magic 311,618 · Webster How to Use a Crystal 331,343 · Bowman Crystal Awareness 210,390 · Bowman Crystal Ascension 195,012 · Anonymous Healing Gemstones 130,291 · Mira Ray Minerals/Gems in Indian Alchemy **1,063 (stub)** · Lembo Crystals Beyond Beginners 377,981 · Amber K Stone Witchery 342,499 · Charman Crystal Shamanism 327,994 · Mason Crystal Grids 283,331 · Crystal Power: 12 Essential Crystals 385,903 · Selman Crystal Resonance 440,628 · Book of Crystal Spells 360,464 · Kynes 365 Days of Crystal Magic 265,812 · Anonymous Pagan Stones and Gems 29,841 · Hess & Warnock Celestial Gems & Sigils 286,105.

## Extracted stone records: 568 (376 unique normalized names; 119 stones in ≥2 sources)
| Source | Records | Schema parsed | Field coverage |
|---|---:|---|---|
| Hall | 98 | COLOR / APPEARANCE / RARITY / SOURCE [EMPIRICAL] | color 96, appearance 96, rarity 95, source 97 |
| Lembo Essential Guide | 123 | colors [EMPIRICAL]; chakra/planet/element/zodiac/number [SYMBOLIC] | chakras 87, zodiac 86, planets 72, colors 51, elements 38, numbers 10, Mohs 1 |
| Cunningham | 84 | energy/planet/element/deities/powers/associated stone+metal [SYMBOLIC] | energy 84, powers 80, element 76, planet 68, deities 27, assoc. metal 12 |
| Crystal Power 12 | 12 | composition/colors [EMPIRICAL]; chakra/planet/zodiac/element/purpose [SYMBOLIC] | all 12 fields ×12 |
| Healing Gemstones | 244 | A–Z entry names; colors/chakra mentions where short-form present | only 56 with fields (colors 11, chakras 46) — name-heavy, prose not extracted |
| Pagan Stones | 7 | chakra stone + colour + alternative stones | 7/7 |

## Tables extracted
- **Kynes Appendix A** magical correspondences: 95 purpose lists, 1,704 stone mentions [SYMBOLIC].
- **Kynes Table 5** crystal system → grid shape: Cubic→Square, Tetragonal→Rectangle, Hexagonal→Hexagon, Trigonal→Triangle, Orthorhombic→Diamond, Monoclinic→Parallelogram, Triclinic→Trapezium, Amorphous→Circle [EMPIRICAL system + SYMBOLIC shape].
- **Webster Appendix C** crystals by color: 23 stone+keyword records; **Appendix D** stones not to use in water: 23 stones.
- **Amber K Appendix D** color correspondences: 13 color groups with stone lists (toxic/radioactive/very soft/fade-prone deliberately omitted by author).
- **Chen** chakra table: 9 rows (chakra, crystals, keywords).
- **Mason** crystal grids: 29 named grids (Acceptance … Willpower) [RITUAL/PRACTICE].

## Conflicts preserved (8 entries, side-by-side in JSON)
Examples: Citrine planet Sun (Cunningham) vs Jupiter (Crystal Power); Jade planet Venus vs Mercury and element Water vs Earth; Lapis Lazuli planet Venus vs Jupiter; Fluorite zodiac Gemini/Virgo (Lembo) vs Pisces (Crystal Power); Carnelian zodiac Aries/Leo/Virgo vs Aries. Low conflict count reflects sparse overlapping fields (Hall is empirical-only; Healing is name-heavy), not consensus — do not collapse.

## Safety (dye-workshop relevant)
Sourced: crocidolite/blue asbestos toxic fibres, do not inhale (Amber K); Webster's 23 not-in-water stones (incl. selenite, halite, malachite, azurite, galena, pyrite, opal, pearl, calcite, hematite…); Book of Crystal Spells elixir-toxicity warning (indirect sealed-container method only); coral secondhand/sustainable only (Amber K).
Standard empirical (tagged as such in JSON, not Drive-sourced): malachite/azurite copper-carbonate dust + soda-ash reactivity; cinnabar (HgS), realgar/orpiment (As sulfides), galena (PbS) — exclude from grinding/handling; selenite/halite dissolve in dye baths; fluorite/amethyst/rose quartz/kunzite fade in sunlight (sun-drying cloth); pyrite oxidises in damp storage; opal/pearl damaged by soda ash/vinegar baths.

## Tool implications for CHROMATIC ALCHEMY
- **Stone picker by dye palette**: Hall color/appearance + Amber/Webster color groups map directly onto Procion colourways; filter by rarity/source for obtainability.
- **Grid-cloth designer**: Mason's 29 grid intents × Kynes system→shape table gives fold/grid geometry (square/hexagon/triangle/diamond layouts on altar cloths); Kynes 95 purpose lists = intent→stone lookup for grid centers.
- **Correspondence layer**: Lembo + Cunningham + Crystal Power planet/element/zodiac/chakra fields plug into the ontology with per-source rivalry intact (electional timing: pick stone by planetary ruler, show conflicts).
- **Workshop safety gate**: not-in-water + toxic list as a hard filter before any stone is suggested for dye-bath, elixir, or sun-charging steps; photosensitivity warning on sun-dry steps.
- **Chakra cloth sets**: Chen 9-row + Pagan 7-chakra sets as preset 7-cloth series.

## Parse failures / gaps (honest)
- **Mira Ray** `.md` is a 1,063-byte stub (unrelated book-list page) — 0 records; PDF needs OCR. Indian-alchemy mineral data still missing.
- **Lembo** sidebar OCR scrambles field order: Mohs 1/123, numbers 10/123, colors 51/123 recovered; planet/element/chakra via window keyword scan (may catch keyword-line mentions). Sidebar re-OCR from PDF needed for full fidelity.
- **Hall** 98 of ~116 COLOR anchors parsed; rest are SPECIFIC COLORS sub-entries / header-OCR failures. ATTRIBUTES/POSITION prose deliberately not extracted.
- **Prose-only sources** (no per-stone field schema in `.md`): Kenner, Bowman ×2, Selman, Charman, Chen main text, Webster main text, Book of Crystal Spells, Kynes 365, Lembo Beyond (172 affirmations, prose), Celestial Gems [HISTORICAL lapidary lore]. Tables extracted where present; per-stone structured summarisation would be a further LLM pass, not done here.
- OCR-spaced names partially despaced (e.g. some Hall/Lembo headings remain imperfect); normalized-name matching used for cross-source counts.
