# BOOK MINING Z — I Ching / Tao (2026-12-19 cycle)

**Wave type:** book-content deepening. Extends pass 8 (`i_ching_hexagram_engine.py`
structure note: yarrow probabilities, trigram decomposition → cloth bands) and
cluster W (qigong schemas — **not duplicated here**; Z adds the neidan stage
sequences and book tables W did not extract). Structured facts only, exact
source + md-page provenance, epistemic tags
[MATHEMATICAL/HISTORICAL/SYMBOLIC/RITUAL/SPECULATIVE]. No copyrighted prose;
hexagram/chapter names as structured data only. No private chart or signing
files opened (none in hit set).

**Deliverable:** `iching_tao_extracted.json` — 120 records, 70,478 bytes,
JSON validated. By type: 64 hexagram_name_mcelroy, 11 conflict, 8 trigram,
6 textile_application, 5 wuxing_phase, 5 neidan_schema, 3 trigram_system,
3 wuxing_cycle, 3 feng_shui_schema, 2 casting_method, 2 bagua_arrangement,
1 each hexagram_order, hexagram_structure, line_change_rule, wuxing_schema,
sexagenary_schema, lo_shu, he_tu, tao_te_ching_structure.

## Corpus scan

Index 117,706 items. Filename keyword hits: dao 26, tao (word) 26, chinese 34,
taoist 12, hexagram 7, neidan 5, feng shui 4, taoism 4, yijing 3, i ching 2,
yi king 2, trigram 2, legge 2, komjathy 13, wang liping 5; **bagua, pa kua,
wuxing, five phase, five element, tao te, laozi/lao tzu, zhuangzi, book of
changes: 0** (concepts live inside books, not filenames — same pattern as W).
Union 129 items → 85 book-format → **47 unique titles** after deduping
`.md`/`.md.md`/`.pdf`/`.epub` editions. **17 readable .md editions read**
(all had extractable text, none scanned/empty):

| Source file | Used for |
|---|---|
| FOR BEGINNERS - I Ching for Beginners … McElroy, Mark.md | 64 modern hexagram names (King Wen order), coin/card casting, line-change rules |
| CHINESE MAGIC - The Pristine Yi King … Louis T. Culling.md | Fu-Hsi trigram numbering, upper/lower trigram roles, rival naming claim |
| Bernardo - YiJing Dictionary.md | 8-trigram attribute table, ZhouYi composition/order, concordance schema, four virtues |
| Crowley - Tao.md | Tao Teh King 81-chapter structure + chapter titles; trigram plate (flagged) |
| (Taoism) Chia, Mantak - Healing Light of the Tao.md | five-process direction table, Fusion/Kan-Li level labels |
| Lu K'uan Yu - Taoist Yoga - Alchemy and Immortality_text.md | 16-chapter neidan stage labels |
| Daoist Meditation - Louis Komjathy.md | 5 meditation types, Huiming jing 8-stage neidan sequence, history |
| Daoist Internal Mastery by Wang Liping.md | neidan lineages (N/S/E/W/Central), ritual vs cultivation systems |
| FOR BEGINNERS - Feng Shui For Beginners … .md | wuxing table+cycles, Later Heaven sitting table, ming gua formula, East/West houses, 8 locations, Lo Shu |
| FENG SHUI - Classical feng shui for health, beauty & longevity.md | Early/Later Heaven bagua, Luo Pan rings, glossary trigram directions |
| The Tao of Craft … Benebell Wen.md | Earlier/Later Heaven + He Tu/Lo Shu basis, wu xing phase doctrine (tables figure-only) |
| Daoist Alchemy in the West The Esoteric Paradigms.md | five-agent direction schema, Daodejing/Yijing reception history |
| A Comprehensive Guide to Chinese Medicine by Ping-Chung Leung.md | five-element qualities, seasonal cycle, dating claim |
| ASTROLOGY - Chinese Astrology - Donna Stellhorn.md | wuxing color/season/planet/shape/emotion table, cycles, stems/sexagenary |
| Tao Magic.md | He Tu creative vs Lo Shu destructive order mapping |
| Daoist-Magical-Incantations-Hand-Seals-And-Star-Stepping.md | prenatal (Fu Xi) vs postnatal (King Wen) bagua, hand-seal schema labels |
| NUMEROLODY - Chinese numerology … Webster, Richard.md | Lo Shu presence check (not deep-extracted) |

## Key schemas extracted

### Trigrams [MATHEMATICAL + SYMBOLIC]
8 = 2³ line combinations; hexagram = lower + upper trigram, 8×8 = 64
(Bernardo md p.26). Full attribute table in JSON (lines bottom→top, family
member, body part, season, Bernardo color, Later Heaven direction, action
keyword): Qian 111 Heaven/father/head/NW/deep red; Kun 000 Earth/mother/
belly/SW/yellow; Zhen 100 Thunder/eldest son/feet/E; Kan 010 Water/middle
son/ears/N; Gen 001 Mountain/youngest son/hands/NE; Xun 011 Wind/eldest
daughter/thighs/SE/white; Li 101 Fire/middle daughter/eyes/S; Dui 110
Lake/youngest daughter/mouth/W. Bernardo caveat preserved: no proof trigrams
preceded hexagrams — may be abstracted between ZhouYi and Ten Wings [HISTORICAL].
Culling's Fu-Hsi numbering (1 Khien … 8 Khwan, with Air/Sun/Moon renamings)
and upper=controlling / lower=carrying-out role schema extracted as a rival
scheme [SPECULATIVE]; his claim that trigram-pair deduction agrees with King
Wan in 35/64 hexagrams is his own unverified count.

### Hexagrams: order and naming [HISTORICAL]
King Wen/ZhouYi order: 64 chapters, ordering unchanged since Han; Judgment
attributed to King Wen, line texts to Duke of Zhou, Ten Wings later
(Bernardo md pp.6–7). McElroy's 64 modern names extracted in King Wen order
(author: neither translation nor paraphrase, md p.13) — a third naming layer
beside traditional names and Culling's proposed trigram-derived corrections
to 15+ names. Concordance schema: hexagram.line (.0 Judgment, .1–.6 lines,
.7 all-change comment for hexagrams 1–2 only, .X Image); four virtues
Yuan/Heng/Li/Zhen, all four in Judgments of 1, 2, 3, 17, 19, 25, 49
(Bernardo md pp.30, 32). No Mawangdui sequence in sampled sources.

### Casting probabilities [MATHEMATICAL]
- **Coins** (McElroy md pp.28–32): Binomial(3,½) = 1-3-3-1 over 8 → changing
  lines 2/16 each polarity, stable 6/16 each. Face-to-polarity assignment
  varies by convention and McElroy's glyph table is OCR-garbled — flagged,
  probabilities symmetric under the swap.
- **Yarrow / Karcher 16 tokens / McElroy 16 cards** (md pp.27–30): token
  counts 1-3-5-7 of 16 → old yin 1/16, old yang 3/16, young yang 5/16,
  young yin 7/16 (standard assignment; card glyph table garbled, verify).
- **Contrast worth implementing:** both methods give total change rate 4/16,
  but coins are polarity-symmetric while yarrow biases changing-yang 3:1.
  This is the exact math pass 8's `cast_yarrow_stalk_line` needs.
- Line-change rule: old lines flip → secondary hexagram; read primary →
  changing-line commentaries (primary only) → secondary; no changing lines =
  no secondary (McElroy md pp.22–25). Example: 12 with lines 4,5,6 changing
  → 2.

### Five phases (wuxing) [SYMBOLIC]
Table (Stellhorn md pp.20–21 + Feng Shui Beginners md pp.42–43 + Leung
md p.74): Wood green/spring/E/Jupiter; Fire red/summer/S/Mars; Earth
yellow/center/Saturn; Metal white-or-gold/autumn/W/Venus; Water
black/winter/N/Mercury (Wen: also Moon). Cycles: generating Wood→Fire→
Earth→Metal→Water→Wood; controlling Wood⊣Earth⊣Water⊣Fire⊣Metal⊣Wood;
plus Feng Shui Beginners' third **reducing/neutralizing** cycle (insert the
mediating phase). Wen doctrine: phases/processes, not elements (md pp.48–49);
her tables 1.5–1.11 are figure-only in md → tracing queue. 5 phases × yin/yang
= 10 Heavenly Stems; 12 signs × 5 phases = 60 sexagenary combinations
(Stellhorn md pp.14, 44).

### Bagua arrangements [HISTORICAL/SYMBOLIC]
Earlier Heaven/Fu Xi (prenatal, He Tu basis, complementary trigrams opposite)
vs Later Heaven/King Wen (postnatal, Lo Shu basis, cyclical change, south at
top) — Wen md pp.57–62, Classical md pp.71–73, Incantations md p.52.
**Later Heaven direction table is text-sourced** (Bernardo + Feng Shui
Beginners sitting table md p.81 + Classical glossary): Qian NW, Kun SW,
Zhen E, Xun SE, Kan N, Li S, Gen NE, Dui W. **Earlier Heaven direction table
is figure-only in every sampled md** — not extracted from memory;
figure-tracing queue. Lo Shu: 3×3, all lines sum 15, trigrams around center
5 (Feng Shui Beginners md pp.41, 92); numeric grid figure-only.

### Feng shui direction schemas [SYMBOLIC/RITUAL]
Ming gua personal-trigram formula with remainder map (Feng Shui Beginners
md p.80; century handling unspecified — verify before implementing);
East Four Houses (Li/Kan/Zhen/Xun) vs West Four (Qian/Kun/Gen/Dui);
8 locations (Fu Wei, Tien Yi, Nien Yi, Sheng Chi favorable; Chueh Ming,
Ho Hai, Lui Shar, Wu Kuei unfavorable) assigned by sitting trigram
(md pp.82–87). Classical Luo Pan ring schema: Later Heaven bagua first ring,
San Yuan = 64-hexagram ring + one 24-mountain ring, San He = three
24-mountain rings (Classical md pp.73–75). Efficacy claims not extracted.

### Internal alchemy, label-level [RITUAL/HISTORICAL]
Komjathy: 5 meditation types; neidan systematized late Tang/10th–12th c.
(Zhong-Lü, Nanzong, Quanzhen), uses Yijing trigram/hexagram symbology;
Huiming jing 8-stage diagram sequence (Dissipation → Six Phases → Governing/
Conception Channels → Embryo of the Dao → Emergence → Transformation Body →
Wall Gazing → Disappearance into Empty Void), lower dantian + Microcosmic
Orbit schema. Lu K'uan Yu 16-chapter stage labels. Wang Liping lineage map
(Northern/Southern/Eastern/Western/Central schools; ritual vs cultivation
systems). Chia level labels (Iron Shirt, Fusion I–III, Kan and Li) +
direction table agreeing with wuxing table. Health/immortality/sexual-practice
detail not extracted; claims SPECULATIVE.

### Tao Te Ching structure [HISTORICAL]
Readable edition exists: Crowley (Ko Yuen) *Tao Teh King*, Liber CLVII —
**81 chapters confirmed by heading count**, all 81 Crowley chapter titles in
JSON. Author's own account: paraphrase of Legge with Qabalistic commentary
(md p.5) — label accordingly, not a scholarly translation. Legge *Texts of
Taoism* parts 1–2 are epub-only in Drive, not downloaded this wave.

## Conflicts preserved (11 records)
Gen direction/season (Bernardo SE/winter vs Classical+Feng NE/early spring —
Bernardo outlier); season granularity (Kun/Li/Qian); trigram colors incomplete
in Bernardo (none for Li/Dui/Gen; three rival Zhen colors; Kan red) — do not
backfill from wuxing colors unlabelled; Classical glossary bagua naming swap
(md p.297 vs its own p.71); cycle=bagua conflation (Feng Shui Beginners and
Tao Magic map generating/destructive onto Early/Later Heaven, Wen/Classical
keep systems distinct); trigram origin dates (3322 vs 2953–2838 vs 2500 BCE
vs Bernardo no-proof); three hexagram naming layers; Earth season (none vs
Indian/late summer); wuxing dating (Wen 8th c./350–270 BCE vs Leung Yin/Zhou);
Crowley trigram plate label disorder (figure/OCR — do not ingest);
Feng Shui Beginners unexplained "sixteen trigrams" claim (md p.38).

## Textile relevance (synthesis, [SPECULATIVE] design records)
Bagua-zoned cloth from the text-sourced Later Heaven table (8 sectors +
earth center); five-phase palettes — generating order as gradient sequence,
controlling as contrast pairing, reducing as mediator-color insertion;
hexagram 6-band stripe schema (solid = dye band, broken = center resist gap,
changing = discharge marker, primary→secondary two-panel cloth) extending
pass 8; trigram 3-band fold blocks with complement pairing; coin-vs-yarrow
casting toggle with exact probabilities, seed-reproducible; 64/81 numbered
series cloths (King Wen numbers, or McElroy names only with attribution).

## Remainder / queue
~30 unique titles unmined: Legge epub ×2, Komjathy scripture PDFs ×10,
Wang Liping *Alchemy* vols 1–3 PDF, *Tao of Celestial Foxes* vols 1–3,
*Opening the Dragon Gate*, *Taoist Shaman*, *Daoist Dietetics*, Chia
*Tao Yin*, Barefoot Doctor *Tao of Manifestation*, Giles epub, Wu *Cosmic
Orbit Qigong* epub (W queue), Enochian hexagram docx ×2 (keyword false
positive), Crowley *Liber Trigrammaton* (not I Ching), *Root of Chinese
Qigong* (done in W). Figure-tracing queue: Wen tables 1.5–1.11 + bagua
figures, Earlier Heaven direction table, Lo Shu numeric grid, Culling
Table 1, Crowley trigram plate, McElroy coin/card glyph tables.
Not exhaustive — cluster Z first wave done, remainder above.
