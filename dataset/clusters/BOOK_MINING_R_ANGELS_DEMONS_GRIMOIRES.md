# BOOK MINING R — Angels / Demons / Grimoires

Date: 2026-12-19 (automated cycle, Cluster R deepening pass)
Rules: structured facts only, no copyrighted prose copied, seal/sigil *existence* noted (artwork not reproduced), toxic materials as safety labels only, rival schemes preserved, epistemic tags on every JSON record. No private chart files or signing/private keys opened. MINING_LEDGER.md untouched (parent owns it).

Index scan: 897 name hits for angel|demon|goetia|grimoire|solomon|ars notoria|lemegeton|enochian|abramelin etc.; 524 deduped readable (.md/.pdf/.epub) after collapsing .md/.md.md/pdf duplicates. 12 sources downloaded/read (all readable .md, page-marked, 5.8 MB total).

## Sources read (12)
1. The Lesser Key of Solomon by Joseph H. Peterson — Lemegeton 5 books + Weyer appendix (484K)
2. Greater Keys Of Solomon I (Key of Solomon, Mathers tradition) (140K)
3. The Book of Grimoires (Lecouteux) (381K)
4. Dictionary of Angels — Gustav Davidson (1.3M)
5. Encyclopedia of Angels — Richard Webster (349K)
6. Brand, The 72 Angels of Magick (2015) (193K)
7. Winterfield, Demons of Magick (72 demons) (282K)
8. The Magical Treatise of Solomon or Hygromanteia — Marathakis (621K)
9. Ars Notoria — Skinner/Clark (2019) (802K)
10. Dr. Gal Sofer, Solomonic Magic (2025) (892K)
11. Sacred Magic of the Angels — David Goddard (360K)
12. Lemegeton II, Ars Theurgia Goetia (standalone) (42K)

Output: `angels_demons_grimoires_extracted.json` — 196 records, validated with `python3 -m json.tool`.

## Record counts
72 Shem angels (Brand order/spelling, sigil+psalm schema) · 71 Goetic demon headings + Orias TOC record = 72 · 8 hierarchy schemes + rulers · 7 planetary correspondences · 4 day-angel schemes · 7 planetary incense label sets · 13 grimoire inventory + 1 Hygromanteia schema · 4 ritual step-label schemas · 3 timing rules · Almadel colors, Theurgia emperors, Paulina hour schema, 1 safety record.

Goetic rank/legions machine-parsed from Peterson's archaic OCR, then hand-verified for Bael (King, 66), Agares (Duke, 31), Vassago, Marbas, Amon, Asmodai, Furfur, Vine, Sabnock, Shax, Balam, Gremori, Andrealphus, Cimeries, Amducias, Andromalius, Belial. Footnote-fused legion counts (>200) rejected to null. Remaining nulls = verify before app use; do not treat parsed rank/legions as final without a clean Goetia table pass.

## Key tables / schemas
- **Planetary master table (Greater Key md p.12, Table 3):** Sat/Saturn/Tzaphquiel/Cassiel/lead/black · Thu/Jupiter/Tzadiqel/Sachiel/tin/blue · Tue/Mars/Khamael/Zamael/iron/red · Sun/Sun/Raphael/Michael/gold/yellow · Fri/Venus/Haniel/Anael/copper/green · Wed/Mercury/Michael/Raphael/mercury-mixture/purple · Mon/Moon/Gabriel/Gabriel/silver/white. Directly dye-colorway ready.
- **Timing:** Chaldean hour order Saturn→Moon, day-ruler = first hour from sunrise (Greater Key p.15); waxing Moon for making, waning/combustion rules (p.17); hour-purpose labels (p.16). Ars Paulina: named angel + dukes + servants + time-fitted seal for each of 24 hours, plus zodiac-sign angels by element (Peterson pp.125–160). Hygromanteia: angel+demon for every hour of every day, multi-manuscript variants (pp.55–70 tables) — a ready-made "hour ruler" dataset with variant spellings preserved.
- **Hierarchies:** Dionysian 9 in triple triads (Seraphim/Cherubim/Thrones; Dominations/Virtues/Powers; Principalities/Archangels/Angels) plus 6 rival schemes from Davidson's appendix (Ambrose, Jerome-7, Gregory, Apostolic Constitutions-11, Isidore, Maimonides-10) — all preserved side by side in JSON.
- **Lemegeton structure:** Goetia (72, seal as lamen) · Theurgia Goetia (4 directional emperors Carnesiel E / Caspiel S / Amenadiel W / Demoriel N, 12 chief dukes each, 2-hour calling blocks) · Ars Paulina (hour + zodiac angels) · Ars Almadel (4 altitudes ×3=12, altitude colors: lily white / red rose / green+silver-white / black+green — a 4-colorway directional schema) · Ars Notoria (orations + notae figures, 7 liberal arts).
- **Grimoire inventory:** Key of Solomon, Ars Notoria (MSS Sloane 1712 c.1250, CLM 276 c.1350, BnF Lat 9336, Yar. Var. 34 1600), Book of Grimoires contents schema, Sofer's clusters (Liber Bileth, Clavicula variants incl. Hebrew, Sapientia Salomonis demon catalog, Liber Centum Regum), Hygromanteia (four kings Asmedai/Loutzipher/Astaroth/Beelzeboul), modern Brand/Winterfield schemas.
- **Incense labels (Hygromanteia pp.157–159):** per-planet lists extracted as labels only.

## Conflicts preserved (do not collapse)
- Day/archangel assignment: Greater Key vs Barrett (Davidson p.73) vs Webster (p.62, Raphael-Sunday/Michael-Wednesday archangel) vs Hygromanteia Table 4 (Raphael→Jupiter, Ouriel→Mercury, demon pairings; editor notes most unlike other grimoires) vs Goddard (Sachiel shares Thursday with Asariel/Neptune).
- Mercury color: purple (Table 3) vs "mixed colors" (Greater Key p.59).
- 2nd triad order: Dominations-Powers-Virtues vs Dominations-Virtues-Powers.
- Agares Duke (main text) vs King (secondary hand); Belial 80 vs 50 legions (Peterson footnote).
- Name spellings: Brand's Shem spellings (Yeliel, Lovel, Riyiyel…) and Winterfield's (Gusoin, Bime, Auns, Vuall, Seer) vs Peterson variants — alias field in JSON, canonicalization still needed.
- Seven archangels list (Webster/Dionysius: Chamuel, Gabriel, Jophiel, Michael, Raphael, Uriel, Zadkiel) vs planetary seven vs Goddard's nine teaching angels.

## Safety labels
Lead (Saturn metal), mercury/mixture (Mercury), cinnabar ink + sulfur censing + lead-dross ink (Hygromanteia pp.244–245), opium in Jupiter incense list, blood/animal-derived incense items (Mars/Saturn) — all label-only, excluded from any textile recipe. App must show these as historical/safety annotations, never instructions.

## Blockers / OCR & next-pass queue
- No scanned/no-text files among the 12 chosen (all .md readable). Hygromanteia p.72 is a scanned figure page (angels/demons of Sun/Mon image) — OCR/visual queue.
- Not read this pass (cap): Abramelin (Mathers epub + Dehn translation), Goetia of Dr Rudd, Pseudomonarchia/Weyer standalone (only Peterson appendix noted), Dictionnaire Infernal (not found in index), Testament of Solomon (not found), Enochian angel hierarchy (Leitch), 365 Angels, Shem HaMephorash standalone, Angelical Language. ~512 deduped readable hits remain unmined in this cluster.
- Goetia rank/legion table needs one clean verification pass; Almadel chora 2–4 directions/offices and Paulina full 24-hour angel list not fully extracted.

## App-tool implications (CHROMATIC ALCHEMY)
1. **Planetary colorway engine:** Greater Key table = day→planet→archangel→metal→color; dye palette + metallic-thread/foil accent per planet, with conflict toggle for Mercury.
2. **Hour-ruler clock:** Chaldean hours + Paulina/Hygromanteia hour angels = "dye at the hour of X" planner with variant-name display.
3. **72+72 paired picker:** Shem angel ↔ Goetic demon by index (seed-reproducible design pair), sigil placeholder slots (user-drawn/traced, no copied artwork), rank/legions as pattern-density parameters (legions → repeat count motif).
4. **Almadel 4-altitude altar cloth:** directional colorways (white/red-rose/green-silver/black-green) mapped to fold quadrants.
5. **Hierarchy fold layers:** 9 choirs / 3 triads = 3×3 fold grid; rival schemes as switchable overlays, epistemic tags visible.
6. **Grimoire library cards:** inventory records seed a provenance-tagged grimoire browser; safety labels hard-wired to toxic correspondences.
