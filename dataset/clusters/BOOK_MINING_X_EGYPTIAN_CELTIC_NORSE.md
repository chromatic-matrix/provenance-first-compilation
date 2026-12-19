# BOOK MINING X — Egyptian / Celtic / Norse Deepening

Date: 2026-12-19 (automated mining cycle). Structured facts only — no
copyrighted prose, no spell instructions reproduced, toxic materials
label-only. Every record in the companion JSON carries exact source
filename, PDF-page location, and epistemic tags
(HISTORICAL / SYMBOLIC / RITUAL / SPECULATIVE).

**Deepening pass, not new coverage:** extends Cluster M mythology
(1,118 figure records, 620 kinship edges — NOT re-extracted) and Cluster K
(runes/Ogham alphabet tables — NOT duplicated). X adds what M lacked:
colour systems, amulet schemas, calendars/festival timing, direction
schemes, clothing/linen rites, and practitioner/ritual structure.

Companion data: `egyptian_celtic_norse_extracted.json` — **133 records**
(37 egyptian_deity_correspondence, 25 egyptian_amulet, 8 celtic_station,
8 conflict, 7 egyptian_color, 6 textile_rite, 5 norse_ritual_schema,
4 afterlife_schema, 4 norse_seidr_schema, 3 calendar_schema,
3 direction_schema, 3 celtic_otherworld, 3 safety_label, 2 ritual_timing,
2 celtic_element_schema, 2 celtic_grade, 2 celtic_clothing, 7 singletons).
JSON validated (parses), 57,224 bytes.

## Corpus scan

- Index matches for egypt|book of the dead|celtic|druid|norse|viking|
  asatru|heathen|seidr|galdr|mabinogion|tuatha: **248**. Term hits:
  norse/viking/asatru group 159, egypt 103, celtic 48, deity-name group 29,
  amulet 24, irish/welsh group 18, druid 17, hieroglyph 15,
  book of the dead 6.
- Book-format (.md/.pdf/.epub/.txt/.docx): **223**; deduping
  `.md`/`.md.md`/`.pdf` editions: **95 unique titles**.
- Excluded: Evans-Wentz *Tibetan Book of the Dead* (out of scope, inside
  the hit count); `AnthonyCelticTreeZodiac.PDF` (personal-named, not opened).
- This wave read **16** readable .md editions (~1.24M words, targeted
  extraction). Cluster is **not exhaustive**: ~77 unique titles remain.

## Sources read

| Source (Drive filename, abbreviated) | Role in this wave |
|---|---|
| Heka The Practices of Ancient Egyptian Ritual and Magic.md (Rankine) | Primary Egyptian: 37 deity correspondence tables, colour ch., calendar/festivals, amulet appendix, statue-dressing cloths |
| Allen - The Book of the Dead.md | Spell 125 judgement, Field of Rushes, going-forth-by-day rubrics |
| Borghouts - Ancient Egyptian Magical Texts (Nisaba).md | Primary texts: red-linen Hathors, fine-linen figures/bandages |
| FOR BEGINNERS - Egyptian Paganism … Almond; Seddon.md | Modern elemental quarter colours (rival scheme) |
| The Ancient Egyptian Prayerbook … Siuda.md | 42 Purifications, lunar festivals, Senut timing |
| Circle of the Sun … Egyptian Pagans and Kemetics.md (LaBorde) | Solar stations, New Year dating variant |
| MAGIC - The sacred magic of ancient Egypt … Clark.md | Worlds of Creation / 42 Neteru figure schema (modern synthesis) |
| DRUIDRY - The Book of Druidry - Kristoffer Hughes.md | Grades, awen, romantic-image caveat |
| Greer - The Druid Magic Handbook.md | Eight Stations table, element triad, wheel history |
| FOLK MAGICK - Magic of the Celtic Otherworld - Blamires.md | Otherworld/Sidhe schema, robe practice |
| FOLK MAGIC - D.J. Conway - Celtic Magic.md | Grade robe colours, quarter colours, wool/dye/clothing |
| MYTH - Celtic Myth & Magick - Edain McCoy.md | Robed vs skyclad, dress historicity |
| Dean Kirkland - Seidr Magic.md | Practitioner taxonomy, staff/hood/varðloka, no-drum evidence |
| seidr-the-gate-is-open-katie-gerrard.md | High Seat rite, etymology debate |
| PAGAN MAGIC - A Practical Heathen's Guide … Lafayllve.md | Blót/sumble, fourteen holy-tide blóts, Yule |
| Anthony_Arndt_-_Blotar_A_Brief_Guide_to_Asatru_Ritual.md | Blót mechanics, boundary/hallowing schemas |

## Key schemas extracted

### Egyptian
- **Colour system (Rankine ch.5, pp.89–92):** 6 main colours with Egyptian
  terms (kem, irtiu/khesbedj, wadj, desher, hedj/shesep, khenet/kenit),
  meanings, deities, historical pigments; brown/grey/orange/pink secondary
  only. Colour hieroglyph also = being/character/nature. **Interchange
  rules:** black↔green (fertility/resurrection), black↔blue (night sky/
  underworld). Red is double-valent (chaos/Set/desert vs blood/fire/life,
  Re, Hathor "Mistress of the red cloth", Sekhmet "Lady of the Red Linen").
- **37 deity correspondence records** parsed from Rankine's tables
  (amulets/animals/colours/concepts per deity, Amun→Wepwawet + Hathor).
- **25 amulets** (Appendix A, pp.190–195) with form/use/placement, plus the
  Sau system: papyrus vs crystal/faience types, bead strings, dozens placed
  strategically in mummy wrappings — a body-zoned layout schema.
- **Textile rites:** statue-dressing cloth sequence red→(purify)→white→blue→
  green→red with per-colour function (p.187); 5 epagomenal deities drawn on
  clean white linen, worn at neck 5 days (p.179); 7 knotted garment threads
  (p.176); seven Hathors in red-linen wrappings and fine-linen drawn figures
  (Borghouts pp.8–16); black Isis-consecrated cloth dream oracle (p.198);
  purity rule avoiding wool/leather clothing (p.152); priestly white clothing.
- **Afterlife:** Spell 125 — hall of Two Truths, 42 named jurors, negative
  confession (Allen p.107); Field of Rushes / going forth by day (p.16);
  42 Purifications as liturgy + Pesdjentiu/Tepy-Semdet lunar festivals (Siuda).
- **Calendar:** 3 seasons (Akhet/Peret/Shemu) × 4 months × 30 days + 5
  epagomenal; month names; good/bad-day festival tables with examples;
  12+12 variable hours; 7-stage linear time. Sacred numbers 2/3/4/7
  (5, 6 notably absent).
- **Directions:** funerary guardians Serket E / Isis S / Neith W / Nephthys N;
  Four Balls Wadjet S / Sekhmet N / Bastet E / Sechemtet W; sunwise movement.

### Celtic
- **Eight Stations (Greer Table 2-3, p.78):** station × date × planet ×
  element × colour pair × emblem — a ready festival-cloth palette table,
  labelled modern (see conflicts).
- **Element schema:** 5 elements with direction/season/time, spirit triad
  nwyfre/gwyar/calas = 7 elements; Ogham 5×5 element-subelement grid noted
  (alphabet itself stays Cluster K).
- **Grades/clothing:** Conway's Bard blue / Ovate green / Druid white robes
  (SPECULATIVE antiquity); wool dyed bright red/green/blue/yellow, plaid/
  check/stripe cloaks pinned at right shoulder; plant dyes woad→blue,
  acorns→brown, Queen Anne's lace→yellow-green, alder bark/flowers/twigs→
  red/green/brown. Fairy clothing colours (green favourite, red next).
- **Otherworld:** extension-of-this-world schema, Sidhe as powerful
  independent beings, courtesy protocol; robe symbols sewn into fabric,
  uniform robes as equality; robed-vs-skyclad historicity discussion.

### Norse
- **Practitioner taxonomy (Kirkland pp.38–41):** völva (staff-bearer),
  seiðkona, spákona, vísendakona, galdrakona (galdr chant specialist),
  fjölkyngiskona (folk charms/herbs), rider terms + male counterparts.
- **Seiðr technology:** no drums in völva graves (Price 2019 via Kirkland);
  staff (seiðstafr) + varðloka chant + face-covering hood (Thorbjorg);
  High Seat (seiðhjallr) rite structure (Gerrard); etymology debated.
- **Ritual calendar:** blót + sumble as the two main rites; fourteen
  holy-tide blóts; Yule 12 nights from solstice after Mothers' Night;
  Winternights begins winter; blót mechanics (hazel stakes + natural-fiber
  rope boundary, hammer hallowing N→clockwise, ancestor plate).
- Nine Worlds rival lists remain Cluster M's — not re-extracted.

## Conflicts preserved (8 records)
Egyptian direction colours (funerary guardians/Four Balls vs modern
elemental quarters); Celtic quarter colours ×3 schemes; eightfold wheel
antiquity (Greer: Nichols/Gardner 1950s fusion, no earlier exactly-eight
trace); druid robe-colour antiquity; Egyptian New Year anchoring
(Rankine fixed 1 Aug vs mid-July tradition vs Sirius drift); seiðr trance
technology (drum model vs staff/chant/hood evidence); black/green/blue
interchange vs single-meaning chips; red's double valence.

## Safety labels (3)
Orpiment (arsenic trisulphide) yellow pigment; cinnabar dream-ink;
malachite/copper-oxide green — all label-only, never dye recommendations,
no preparation instructions extracted.

## Textile / app implications
- **Egyptian Colour Engine:** 6-colour system with interchange rules and
  double-valent red — palette presets must allow black↔green/blue swaps
  and context-tagged red, not fixed chips. Deity picker from 37
  correspondence records (animal/colour/amulet chips, sourced).
- **Statue-Dressing / Layered Cloth sequence:** red→white→blue→green→red
  as a 5-layer dye-order preset with per-layer function labels.
- **Amulet Body-Zone Layout:** 25 amulets with placement (neck/chest/
  wrappings) → zoned altar-cloth/garment motif placement; shen/cartouche
  as name-sigil container frame.
- **Festival timing:** Egyptian 3-season calendar + good/bad days and
  Celtic Eight Stations (colour pairs + emblems) and Norse holy tides as
  three rival, epistemically-tagged calendar layers — never merged.
- **Direction presets:** Egyptian guardians, Four Balls, Celtic/Wiccan
  quarters, Greer 5-element — selectable rival schemes for altar cloths.
- **Grade robe presets:** blue/green/white with SPECULATIVE tag;
  Celtic plaid/check cloak + plant-dye palette (woad/alder/acorn) as
  historical-dye colourway, safety-checked.
- **Seiðr preset correction:** staff/hood/chant iconography, no drum.

## OCR / unmined queue & honest remainder
- ~77 unique titles remain in-cluster (of 95 deduped). Notable unmined:
  Egyptian Yoga (Ashby), Draconian Egyptian Grimoire, Egyptian Magick
  (Morgan), Invoking the Egyptian Gods (Page), Celtic Golden Dawn,
  Celtic Tree Magic/Rituals/Mysteries, Hedge Druidry, Druid Path/Primer,
  Elves Witches and Gods, Myrkþursablót, Galdr/Galdrabók set, Enoksen
  Norse titles, Asatru guides.
- PDF/epub-only (need conversion/OCR check): Budge *Egyptian Magic* (epub),
  Steiner *Egyptian Myths* (epub), Brown *Wisdom of the Egyptians* (epub),
  *Complete Encyclopedia of Egyptian Deities* (pdf only), Enoksen
  *Galdrs of the Edda / Heathen Rites / Norse Sorcery* (pdf only),
  Greer *Druidry Handbook* (pdf only).
- Rankine deity tables for Hu/Khonsu/Sia split across pages and were not
  cleanly parsed (37 of ~40 captured); Clark's Worlds-of-Creation figures
  need plate tracing. Conway correspondence tables (ch.11) sampled, not
  fully parsed. Festival day-tables (Rankine pp.159–175) exemplified, not
  fully transcribed — a full 365-day parse is a bounded follow-up.
- Not exhaustive. Ledger NOT edited (coordinator does that).
