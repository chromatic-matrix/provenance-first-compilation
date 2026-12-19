# Book Mining O — Geomancy Deep-Dive (2026-12-19)

Structured facts only; rival schemes preserved side-by-side. Full records: `geomancy_extracted.json` (16 figures × per-source schemes, houses, rules, conflicts; provenance + epistemic tags per record).

## Sources read
| Source | Format | Chars |
|---|---|---|
| Agrippa, *Of Geomancy* (Turner 1655) | .md | 60,888 |
| Farrell, *Notes on Geomancy* (2009) | .md | 160,696 (`geomancy final_nick farrell.md`, 158,628, is the same text minus back-matter — counted once) |
| Webster, *Geomancy for Beginners* | .md | 280,314 (OCR renders Carcer as "Career" throughout) |
| Gerald Cremonensis, *Astronomical Geomancy* | .md | 39,884 |
| Greer, *Art and Practice of Geomancy* (2009) | PDF 258pp, pdftotext OCR | 429,985 |
| Greer, *Geomancer's Handbook* | PDF 123pp, pdftotext OCR | 205,272 (earlier same-author version; corroborates, not an independent witness) |
| Hartmann, *Principles of Astrological Geomancy* | PDF 150pp / 2.06MB | **BLOCKER — OCR queue**: scanned, no text layer (3,178 chars); both .md editions are the 2,992-char Google Books front page only |

## 16 figures — Greer scheme [SYMBOLIC/HISTORICAL], dots [COMPUTATIONAL]
Rows Fire/Air/Water/Earth, 1=single/active, 2=double/passive. Verified against Greer active/passive lists, Agrippa Table 1, Webster row descriptions — all 16 unique.

| Figure | Dots | Keyword | Quality | Planet | Sign | Outer el. | Inner el. | Strong house |
|---|---|---|---|---|---|---|---|---|
| Puer | 1121 | Energy | Mobile | Mars | Aries | Fire | Air | 1 |
| Amissio | 1212 | Loss | Mobile | Venus | Taurus | Earth | Fire | 2 |
| Albus | 2212 | Peace | Stable | Mercury | Gemini | Air | Water | 3 |
| Populus | 2222 | Stability | Stable | Moon | Cancer | Water | Water | 4 |
| Fortuna Major | 2211 | Power | Stable | Sun | Leo | Fire | Earth | 5 |
| Conjunctio | 2112 | Interaction | Mobile | Mercury | Virgo | Earth | Air | 6 |
| Puella | 1211 | Harmony | Stable | Venus | Libra | Air | Water | 7 |
| Rubeus | 2122 | Passion | Mobile | Mars | Scorpio | Water | Air | 8 |
| Acquisitio | 2121 | Gain | Stable | Jupiter | Sagittarius | Fire | Air | 9 |
| Carcer | 1221 | Isolation | Stable | Saturn | Capricorn | Earth | Earth | 10 |
| Tristitia | 2221 | Sorrow | Stable | Saturn | Aquarius | Air | Earth | 11 |
| Laetitia | 1222 | Joy | Mobile | Jupiter | Pisces | Water | Fire | 12 |
| Cauda Draconis | 1112 | Ending | Mobile | South Node | Sagittarius | Fire | Fire | 9 |
| Caput Draconis | 2111 | Beginning | Stable | North Node | Virgo | Earth | Earth | 6 |
| Fortuna Minor | 1122 | Swiftness | Mobile | Sun | Leo | Air | Fire | 5 |
| Via | 1111 | Change | Mobile | Moon | Cancer | Water | Water | 4 |

Weakened house = opposite (+6). Anatomy, Webster month/day/valence (positive: Puer, Puella, Acquisitio, Laetitia, Caput, both Fortunes; negative: Amissio, Rubeus, Carcer, Tristitia, Cauda; neutral: Albus, Populus, Conjunctio, Via), Farrell tarot-trump labels: in JSON.

## Cluster J verdict (per figure)
- **Planet column: CONFIRMED for all 16** in the Greer/Agrippa/Webster-entry scheme. Caveat: Caput/Cauda have a GD rival — Jupiter+Venus / Saturn+Mars (Farrell; Webster for Caput, with genii Hismael/Kedemel and Zazel/Bartzabel) vs North/South Node (Greer/J). Preserve both.
- **Element column = Greer *inner* element for 14/16.** Exceptions: **Fortuna Minor** J=Air is the *outer* element (inner Fire); **Laetitia** J=Air is neither inner (Fire) nor outer (Water) — it matches only Agrippa's "vulgar" triplicity. Recommendation: relabel J's field `inner_element`, correct those two, keep outer/vulgar as rival scheme-tagged fields. There is no scheme-free "element" for a figure.

## Rival schemes preserved (do not collapse)
1. **Signs (4 schemes):** Greer/Farrell/Webster-entry zodiac-order (above) vs Agrippa planetary-house (Puella Taurus, Amissio Libra, Acquisitio Pisces, Laetitia Sagittarius, Caput Capricorn, Cauda Scorpio, rest same) vs Agrippa alternate distribution (Acquisitio Aries, Fortunes Taurus, Laetitia Gemini, Puella+Rubeus Cancer, Albus Leo, Via Virgo, Caput+Conjunctio Libra, Puer Scorpio, Tristitia+Amissio Sagittarius, Cauda Capricorn, Populus Aquarius, Carcer Pisces) vs Cremonensis Ascendant table (Acquisitio Aries, Laetitia+F.Minor Taurus, Puer+Rubeus Gemini, Albus Cancer, Via Leo, Conjunctio+Caput Virgo, Puella Libra, Amissio+Tristitia Scorpio, Cauda Sagittarius, Populus Capricorn, F.Major Aquarius, Carcer Pisces).
2. **Elements:** Greer inner vs Greer outer (= Webster's element except Fortuna Minor, where Webster says Fire) vs Farrell (= Webster except Rubeus Fire, Puella "Earth, Air") vs Agrippa's three triplicities (sign-derived uneven 4/4/3/5; planet-nature, which Agrippa prefers; vulgar — full lists in JSON).
3. **House placement (3 schemes):** sequential creation order → houses 1–12 (Greer, Webster basic, Agrippa main) vs Farrell/GD angular (figures 1–12 → houses 10,1,4,7,11,2,5,8,12,3,6,9) vs Webster-"Agrippa" triplicity (Mothers→1,10,7,4; Daughters→2,11,8,5; Nieces→3,6,9,12 derived within elemental triangles 1-5-9/2-6-10/3-7-11/4-8-12; Agrippa's footnote alternate cadent method corroborates this family).
4. **Stop rule [RITUAL]:** Rubeus/Cauda in 1st house → abort, wait ≥2h (Greer) vs Carcer/Cauda in 1st (Farrell/GD).
5. **Internal conflicts:** Farrell entry gives Tristitia Scorpio but his own p.49 conversion table gives Aquarius; that table's OCR omits Fortuna Major/Populus signs (entries give Leo/Cancer). Agrippa p.3 "Puella and Rubeus…Scorpio" corrected by editor's footnote to Puer=Aries. Webster month/day anomalies recorded as-is (Puer Monday, Puella Wednesday, Populus December vs Via July).

## Houses, shield, interpretation, timing
- **12 houses (Greer, keywords):** 1 querent · 2 money/movable property/theft · 3 siblings/neighbors/short journeys/news · 4 land/building/relocation/father/end of matter · 5 children/sexuality/parties/letters · 6 employees/service/pets/illness · 7 spouse/marriage/partnerships/conflict/known enemies · 8 death/spirits/querent's magic/loans · 9 long journeys/religion/higher ed/divination · 10 career/reputation/authority/mother/weather · 11 friends/help/hopes/undisclosed question · 12 restrictions/debts/secrets/unknown enemies/large animals. Webster variant + Cremonensis question-topics (2 substance, 3 brethren, 4 stay/leave, 6 sick recover/die, 7 theft, 8 manner of death, 9 journeys, 10 honour from rulers, 11 ship sailing/wind, 12 imprisonment) in JSON. No 15-house system in any source read; 15th figure = Judge, optional 16th = Reconciler.
- **Shield [COMPUTATIONAL]:** Mothers (16 parity rows) → Daughters (transpose) → Nieces (pairwise XOR) → Witnesses → Judge; Reconciler = Judge + First Mother. Judge always even parity; only 8 possible Judges (Acquisitio, Amissio, Carcer, Conjunctio, Fortuna Major/Minor, Populus, Via) — Webster explicit, confirms cluster J engine.
- **Cremonensis rival engine [HISTORICAL]:** no Witnesses/Judge; one figure sets Ascendant sign, then 4 point-lines per planet/node counted mod 12 place each planet in a house; judged as horary astrology.
- **Perfection (Greer):** occupation (same figure, both significator houses), conjunction (adjacent), mutation (both pass to neighbours), translation (third figure adjacent to both). **Company:** paired houses 1-2…11-12, simple/demi-simple (same planet)/compound (opposites)/capitular (same Fire line). **Opposites** = bitwise complements (8 pairs). **Projection of points:** single dots in first 12 figures mod 12 → hidden-factor house.
- **Timing:** no numeric when/duration formula in any source. Greer: geomantic hours (act in favourable figure's hour, ideally ruling planet's day) [RITUAL]; Webster: per-figure month/day correspondences [SYMBOLIC].
- Figure-in-12-houses tables exist (Webster 16×12; Farrell appendix Agrippa-derived 16×12) and Webster's 64 Witness-pair Judge table — schemas recorded, prose not copied; parse-on-demand candidates for the app.

## Gaps / queue
Hartmann OCR (150pp). Greer OCR noise is manageable but figure-entry fields were cross-checked across both Greer books + Webster/Farrell. Next: Hartmann after OCR; optional structured parse of Webster Judge-pair valence exceptions and 16×12 house tables.
