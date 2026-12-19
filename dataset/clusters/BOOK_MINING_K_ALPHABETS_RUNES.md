# Book Mining K — Alphabets / Runes / Scripts (2026-12-18)

Structured facts only; no copyrighted prose, no private charts/keys. Data: `alphabets_runes_extracted.json` (41K, valid JSON).
Ledger not edited (per task). Clusters A–H + J already done; this closes cluster E's "rune material unmined" gap.

## Corpus
Index hits: rune 122 (27 PDF), enochian 225 (47 PDF), alphabet 24, ogham 6, futhark 7, bindrune 2;
theban/malachim/passing-the-river ~0 by filename — found inside Kynes + Nu Isis + Agrippa instead.
Downloaded/read 20 files to /tmp only: 15 book md conversions (~5.2MB: Kynes *Magical Symbols and
Alphabets*, Pennick *Celtic Tree Alphabets* + *Runic Astrology*, Forest *Celtic Tree Magic*, Greer
*Coelbren*, Nu Isis *Magical Scripts*, Kelley *Angelic Alphabet*, Thorsson *Futhark*, Peschel
*Practical Guide to the Runes*, Tyson *Rune Magic*, Albertsson *Wyrdworking*, Welz *Armanen Runes*,
Embleton *Galdrastafir*, Agrippa *Three Books*, Pidd *Stav Notebook*) + Tony's 3 engines
(rune/ogham/bindrune, structure only). False positives excluded: `alphabets.py`/`futhark.py` are
Pygments library files, not Tony engines.

## Extracted (11 systems in JSON, epistemic-tagged, rivals preserved)
- **Elder Futhark 24** — name/translit/gloss/Unicode/ætt/`ætt:pos` code (Thorsson pp.36–38; Kynes
  pp.121–122) + Tony-engine element (labelled modern). No native numerals (numbers as words);
  positional code is the cipher value. Algiz=Z acrophony exception. Stave+twig, no curves/horizontals
  (wood-carving) = tie-resist/stencil native.
- **Younger Futhark 16** (Kynes p.123: multi-sound runes; Long-Branch Danish vs Short-Twig
  Swedish-Norwegian/Rök, later mixed; coded ætt order altered, Thorsson p.37).
- **Anglo-Saxon Futhorc 33** — Wyrdworking contents pp.9–10 thematic groups (Leaf&Root 6 / Animal 4 /
  Earthly 7 / Hall 6 / Beyond Hall 6 / Runcræft 4); row order standardised, verify vs Appendix A.
- **Armanen/List 18** — Fa…Gibor, numeric 1–18, Welz p.17 layered system (hexagon grid, mantra,
  18-zodiac, pitch, spectrum red→red-violet, posture). **Speculative/modern, not ancient**; only
  spectrum endpoints sourced, intermediate hues = labelled app interpolation.
- **Ogham 20 + 5 forfeda** — McManus names (Pennick p.81), æicme/stroke-side/stroke-count, modern tree,
  Forest dye links: Luis rowan black (p.62), Fearn alder green/red (p.72), Huath hawthorn black
  (p.100), Duir oak + copper purple (p.110), Ruis elder black/green (p.182), Onn gorse yellow (p.200).
  **AE/Emancholl wych-elm strips tying cloth = early tie-dye resist (Forest p.236)** — flagship
  heritage motif. Yew = toxic, motif-only.
- **Coelbren 24** — Greer letter order, gematria values (A=1…Chi=600, pp.94–95, reconstructed) and
  24 letter-colors (pp.92–93, Greer's practice). **Modern Welsh-revival invention** (Iolo Morganwg,
  Greer pp.31–35; 16-letter Beli + 10 secret cuttings). Flag: Greer's Sulw example arithmetic is
  inconsistent (W=6 vs table W=5) — recompute, don't canonise examples.
- **Enochian 21 letters / 22 forms** — Pa, Veh, Ged, Gal, Or, Un, Graph, Tal, Gon (+pointed Gon=Y),
  Na, Ur, Mals, Ger, Drux, Pal, Med, Don, Ceph, Van, Fam, Gisg (Kelley p.1, Sloane 3189 ≠ Dee's
  3188); RTL, pronunciation rules p.2. Nu Isis merges (C/K, I/J/Y, U/V/W) kept as rival mapping.
- **Hebrew 22** values + 3 Mothers/7 Doubles/12 Singles. **Conflict:** Agrippa p.248 Mothers =
  fire/water/earth (air = glue) vs GD Air/Water/Fire. Finals 500–900 school-dependent.
- **Greek isopsephy 27** — units/tens/hundreds incl. digamma 6, qoppa 90, sampi 900 (Agrippa pp.320,326).
- **Cipher alphabets (12)** — Theban/Witches' (Latin, LTR, Omega=separator; Agrippa III.29 p.579;
  Kynes p.196), Celestial / Malachim / Passing-the-River (Hebrew-22, Agrippa III.30 p.581; Kynes
  pp.201–204; Malachim Samekh-variant, no finals), Aiq Bkr (22+finals, sigil-combination method),
  Royal Arch, Nug-Soth, Illuminati (numeric A=12…Z=24), Alphabet of the Magi (≠ Cagliostro's),
  Daggers, Arrows (Nu Isis pp.1–5). Bardon Cipher = PDF-only gap.
- **Bindrunes + galdrastafir** — rules: shared stave vs runescript line, ≤5 runes, central-rune =
  subject, anti-clutter/aesthetic (Practical pp.158–161); branch (kvistrúnar) + tent (tjaldrúnar)
  counted codes (Thorsson pp.37–38); red coloring (Egilssaga/Wyrdworking). Embleton: Icelandic MSS
  (Galdrakver 1670+), symmetric terminals, Isa-as-binder (pp.4–10) + stave heading inventory.
  Tony's 8-stave catalog geometry is synthetic approximation — label, don't present as tracing.
- **Runic half-months** — Pennick pp.133–135, 24 periods from 29 June. **Conflict:** ends Odal→Dag,
  swapping standard Dagaz/Othala. Toggle, don't collapse.

## Conflicts / errors caught (do not silently fix in app data)
1. Tony ogham engine order B-L-N-F-S is wrong vs historical **B-L-F-S-N** (Pennick p.46). Fix engine.
2. Forfeda ascriptions rival: Tony Koad/Oir/Uilleann/Phagos/Mor(sea) vs McManus Ebad/Or/Uilen/Pin/
   Emancholl(elm) vs Pennick Xi/Mór sea-green (p.81). Forest broom vs Tony reed (Ngetal); Forest
   Scots pine vs Tony silver fir (Ailm).
3. Agrippa vs GD Mother-elements; Pennick Dag/Odal swap; Greer Sulw arithmetic; Kylver vs Vadstena
   rune order; Sloane 3188 vs 3189 Enochian forms.

## Tool implications
1. **Letterform Resist Library** — runes/ogham/Coelbren are straight-line systems: sinew-tie,
   stencil, discharge, 3D-template native. Curved ciphers (Theban/Enochian) → print/POD/embroidery.
2. **Bindrune Composer** — shared-stave merger, ≤5, central rune, clutter score, red accent;
   branch/tent encoders as counted stitch borders.
3. **Ogham Border Weaver v2** — corrected order, stroke-count = tie-count, æicme = fold quadrant,
   dye-plant palette per letter + safety flags, elm-strip heritage card.
4. **Coelbren Color Cloth** — 24 colors + values = ready name-to-cloth palette (labelled revival).
5. **Armanen Spectrum** 18-hue wheel + posture cards, with List provenance warning.
6. **Multi-Cipher Inscription Ring** — mappings ready; glyph vectors blocked (below).
7. **Half-Month Calendar Cloth** with Dag/Odal toggle.

## Gaps / blockers
- **Glyph shapes font/image-only in md** (Nu Isis .ttf list p.5; Kynes figs.136–141): cipher/Enochian/
  Coelbren vectors need PDF figure tracing — do not invent shapes.
- Tony phase JSONs downloaded **0 bytes** (phase51 enochian alphabet/numeration, phase52 theban/
  magical-script cells, phase50 hebrew visual) — known Drive JSON issue, prior cipher work inaccessible.
- Unread: Bardon Cipher PDF, Ferguson *Ogham Inscriptions* epub, History of Nordic Runes 9 PDFs;
  Stav preview low yield; Younger/Futhorc per-rune meanings + Kynes ch.15–16 tables structure-only.
- Forest dye notes are folk claims, not tested recipes — verify species/part/mordant/safety first.
