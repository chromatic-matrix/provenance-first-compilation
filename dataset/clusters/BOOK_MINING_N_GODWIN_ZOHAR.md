# BOOK MINING N — Godwin Cabalistic Encyclopedia + Zohar + Fulcanelli/Waite Symbols

Date: 2026-12-18 (automated mining cycle, Cluster N)
Method: structured facts only (tables, values, schemas, counts). No copyrighted prose copied.
Readable editions downloaded to /tmp only. Zohar Pritzker: epub `toc.ncx` structural inventory
only, no full-text mining. Epistemic tags: [HISTORICAL] [SYMBOLIC] [RITUAL] [SPECULATIVE]
[COMPUTATIONAL]. Rival schemes preserved side by side, never collapsed.
Extracted data: `godwin_zohar_extracted.json` (validated JSON).

## Sources mined

| Source | Drive hits | Edition mined | Size |
|---|---|---|---|
| Godwin, *Cabalistic Encyclopedia*, 3rd ed. enlarged/revised (Llewellyn 1997; ©1979/1989/1994) [HISTORICAL] | 5 (1 PDF + 4 md) | md `1MGmuAyMuhEiBovwt-u14RW0NQYkoWqKd` | 971,827 B, 48,630 lines, 810 page markers (PDF pp.3–836) |
| *The Zohar: Pritzker Edition* vols 1–12 [HISTORICAL] | 12 epub | toc.ncx of all 12 | 245 TOC entries total |
| Matt (ed./trans.), *Zohar: The Book of Enlightenment* (Paulist, Classics of Western Spirituality) | 2 md + PDF | md `1e4tekg5pziWm3kkhlGt3BCz9f7-WnP1i` | 612,619 B, 13,772 lines, 321 page markers |
| Fulcanelli, *The Dwellings of the Philosophers*, trans. Donvez & Perrin, 39 illus. by Julien Champagne | 1 (PDF only) | PDF `15QKN1o6yBnykJXFK2Rx1lPoHymEfDSXG` | 27,887,590 B, 347 pp., OCR layer 988,478 chars |
| Waite, *The Pictorial Symbols of Alchemy* (essay) | 3 (1 PDF + 2 md) | md `1IA9PMdSVaPaU_ljof12JkMXlds39BE3v` | 19,199 B, 248 lines, plates absent from md |
| Waite, *The Pictorial Key to the Tarot* (1910) | 4 (2 PDF + 2 md) | md `1GmITiA2jRGeARLggmjjWX9Jh_JKDECv6` | 230,593 B, 579 lines, 134 page markers |

Index context: "Waite" = 51 hits total; "Pictorial" = 7 (underscores in filenames, so
"Pictorial Key"/"Pictorial Symbols" with spaces = 0). "Zohar" = 20 hits (12 Pritzker epub +
Nurho de Manhar epub + Matt + Tishby anthology PDF + guidebook). "Fulcanelli" = 1. [COMPUTATIONAL]

---

## 1. Godwin — Cabalistic Encyclopedia

### Structure [HISTORICAL]
Contents (book pages): Introduction xi · Section I Transliterated Hebrew and English 1 ·
Section II Hebrew 353 · Gematria (Section III, Numerical Values) 485 · Appendix A Character
Reading 645 · Appendix B Decanates 653 · Appendix C A Different Tree 657 · Bibliography 661 ·
Crowley *Sepher Sephiroth* 665.

Three-way index design: same entry set arranged (I) by transliterated/English alphabet,
(II) by Hebrew spelling/order, (III) by numerical value. English headwords in ALL CAPS to
distinguish from transliterated Hebrew. This is itself a reusable app schema: one entity,
three sort keys (name / Hebrew / value).

### Entry counts [COMPUTATIONAL] — OCR-limited, read the caveat
The md OCR is spaced-letter heavy ("A b b a —") and Hebrew glyphs are corrupted, so there is
no clean headword census. Two honest proxies:

| Section | PDF pp. | Lines | Em-dash lines (entry-boundary proxy) | Numeric-only lines |
|---|---|---|---|---|
| I Transliterated/English | 51–402 (352 pp.) | 18,321 | 2,234 | 2,875 |
| II Hebrew | 403–534 (132 pp.) | 6,394 | 2,043 | 1,858 |
| III Gematria/numerical | 535–694 (160 pp.) | 8,079 | 3,200 | 340 |
| Appendices | 695–714 (20 pp.) | 1,099 | — | — |
| Sepher Sephiroth | 715–835 (121 pp.) | 12,854 | — | 4,090 |

Strict headword regex on Section I matches 1,602 (a lower bound; spaced OCR defeats it).
352 see/q.v. cross-reference lines in Section I. Do not quote any of these as "the" entry
count; the true Section I headword count is in the low thousands and needs a cleaner OCR
or the PDF text layer to census exactly.

### Entry schema [SYMBOLIC]
Section I fields: headword · Hebrew spelling · numerical value(s) — dual values when a
final letter is counted large (e.g. "643 or 83") · gloss · correspondences · cross-refs.
Zodiac entries carry: angel/demon hierarchy, color, scent (from Crowley's *777*), tarot
trump, decanate cards, direction, tribe, apostle, geomantic figure, mystic number of the
path, ruling planet, exaltation, detriment, fall. Goetia entries: rank, legions, form,
powers/offices. (Field inventory only; values per entry not bulk-extracted — copyright and
OCR quality.)

### Sephiroth table [SYMBOLIC] (intro, book pp. xvi–xvii approx.)
1 Kether Crown — Primum Mobile · 2 Chokmah Wisdom — Zodiac/Fixed Stars · 3 Binah
Understanding — Saturn · 4 Chesed Mercy — Jupiter · 5 Geburah Severity — Mars ·
6 Tiphareth Beauty — Sun · 7 Netzach Victory — Venus · 8 Hod Splendor — Mercury ·
9 Yesod Foundation — Moon · 10 Malkuth Kingdom — Elements/Earth.
Beyond Kether: three veils Ain / Ain-Soph / Ain-Soph Aur (Crowley: 0, 00, 000).
Four worlds: Atziluth (archetypes; God-names) · Briah (Creation; archangels) ·
Yetzirah (Formation; angelic choirs) · Assiah (Action; physical spheres).
32 Paths of Wisdom = 10 sephiroth + 22 letter-paths. Tetragrammaton YHVH mapped to
elements (Fire/Water/Air/Earth), four worlds, and Father/Mother/Son/Daughter
(Chokmah/Binah/Tiphareth+Malkuth).

### Hebrew alphabet — values and Golden Dawn correspondences [SYMBOLIC]/[COMPUTATIONAL]
22 letters (full table in JSON): Aleph Air 1 · Beth Mercury 2 · Gimel Moon 3 · Daleth
Venus 4 · Heh Aries 5 · Vav Taurus 6 · Zayin Gemini 7 · Cheth Cancer 8 · Teth Leo 9 ·
Yod Virgo 10 · Kaph Jupiter 20 (final 500) · Lamed Libra 30 · Mem Water 40 (600) ·
Nun Scorpio 50 (700) · Samekh Sagittarius 60 · Ayin Capricorn 70 · Peh Mars 80 (800) ·
Tzaddi Aquarius 90 (900) · Qoph Pisces 100 · Resh Sun 200 · Shin Fire 300 · Tau Saturn 400.
Classes: 3 mothers (Aleph/Mem/Shin = Air/Water/Fire), 7 doubles (planets), 12 singles (zodiac).

### Rival path attributions [HISTORICAL] — Appendix C table, book p.660 (full 22 rows in JSON)
Golden Dawn paths run Aleph 11 → Tau 32 in alphabet order. The Sepher Yetzirah/Luria
column assigns different paths (Aleph 19, Beth 16, Gimel 18, Daleth 13, Heh 11, Vav 12,
Zayin = Chokmah–Geburah, Cheth 20, Teth 15, Yod 24, Kaph 21, Lamed 30, Mem 27, Nun 28,
Samekh 26, Ayin 17, Peh 23, Tzaddi 22, Qoph = Binah–Chesed, Resh 25, Shin 14, Tau 32) and
different double-letter planets (Beth Saturn, Gimel Jupiter, Daleth Mars, Kaph Sun,
Peh Venus, Resh Mercury, Tau Moon). Godwin's own caveats, preserved: the Yetzirah
attributions are a later addendum, not original; a further planetary variant exists
(Beth Moon, Gimel Mars, Daleth Sun, Kaph Venus, Peh Mercury, Resh Saturn, Tau Jupiter);
Luria's tree puts mothers on the 3 horizontal paths, doubles on 7 vertical, singles on
12 diagonal, with only one path into Malkuth (from Yesod) plus Chokmah–Geburah and
Binah–Chesed paths the GD tree lacks; path numbering in the table is GD numbering imposed
for reference. Further rivals named in intro/Appendix C: Achad (letters reversed,
Aleph = 32nd path, Tau = 11th), C. C. Zain 1936 (tarot-keyed, ignores mother/double/single
astrology), Eliphas Levi's tarot-letter scheme (differs from GD in every point).

### Gematria rules [COMPUTATIONAL]/[SYMBOLIC]
- Value = sum of letter values. Equal values ⇒ related, **not** identical/synonymous.
- Finals (Kaph/Mem/Nun/Peh/Tzaddi) may count large (500–900); Section III marks these
  with an asterisk. Godwin: large-final counting appears to be a late innovation.
- **No digit reduction** — explicitly against popular numerology; every number keeps its
  own meaning.
- Prefix adder: Beth +2 (in/by/at/with), Heh +5 (the), Vav +6 (and/but), Kaph +20
  (as/like), Lamed +30 (to/for), Mem +40 (from/of), Shin +300 (who/which/that/because).
- Vowel points valueless; Aleph/Vav/Yod sometimes stand for A / U-O / I; doubled
  consonant counted once in Hebrew spelling, optionally twice letter-by-letter.
- Appendix A rival English-name methods (preserve all five): Hebrew Phonetic, Hebrew
  Origin (letter-descent), Popular Numerology (digit-reduced), English Method A
  (A=1…Z=26), Method B (extended: V=400, W=500, X=600, Y=700, Z=800, digraphs CH/SH/TH/TS
  with multiple values). Godwin rates only Phonetic and Origin as cabalistically valuable;
  his own worked example shows one name yielding 21 / 87 / 8 enumerations by method —
  ambiguity is a feature to expose in UI, not hide.
- Short example values: 13 love/unity · 26 YHVH (also English "God" at A=1…Z=26) ·
  74 English "Jesus"/"Messiah" (Godwin's cautionary example) · 418 Crowley-linked names ·
  777 · 913 Bereshith · 1190 Seraphim/Seirim.

### Magic squares + talisman schema [SYMBOLIC]/[RITUAL]
Saturn 3² line 15 total 45 · Jupiter 4² 34/136 · Mars 5² 65/325 · Sun 6² 111/666 ·
Venus 7² 175/1225 · Mercury 8² 260/2080 · Moon 9² 369/3321. (Cross-checks app kamea data.)
Talisman field schema: sephirah/planet by purpose · God-name · archangel · choir ·
sphere name · spirit + intelligence · Hebrew inscription · appropriate metal
(copper Venus, gold Sun, tin Jupiter…) · personal name enumerated to a harmonious number ·
magic-square numbers. Purpose map: Binah limitation, Chesed growth, Geburah
aggressiveness/justice, Tiphareth enlightenment, Netzach love/creativity, Hod
skill/reasoning, Yesod scrying/divination, Malkuth earth matters.

### Provenance/conflicts [HISTORICAL]
Scheme = Golden Dawn + Crowley additions (Regardie; Crowley *Liber 777*). Crowley vs
Regardie Hebrew spellings conflict: Godwin chose Crowley, noted Regardie. 72 Shem
ha-Mephorash spellings verifiable from Exodus; 36 decanate angels exist only in
Crowley/Regardie and disagree. Zodiac-start rival: GD Goetia/Shem attributions start at
0° Leo (Regulus), not 0° Aries; Aurum Solis Goetia attributions differ again.
Appendix B decanates: 36 decanates, columns GD ruler / traditional ruler / tarot card,
outer-planet alternates flagged — **but md OCR scrambles column order; do not ingest row
values without a PDF table check.**

---

## 2. Zohar — Pritzker Edition (12 vols) + Matt anthology

Copyright note [HISTORICAL]: the Zohar is medieval; the Pritzker and Matt translations are
modern and copyrighted. This cycle extracted structure and short tabular schemas only;
no translation prose. The "Diagram of the Ten Sefirot" appears in every Pritzker volume
(image, not extracted).

### Volume/parasha structure [HISTORICAL] (toc.ncx; 245 TOC entries total)
- **Vol 1 Genesis** (Matt, 20 entries): Haqdamat Sefer ha-Zohar, Be-Reshit, Noah.
  Front matter unique: Foreword, Translator's Introduction, Arthur Green Introduction.
- **Vol 2 Genesis** (Matt, 17): Lekh Lekha, Va-Yera, Hayyei Sarah, Toledot, Va-Yetse.
  (TOC lists no Preface.)
- **Vol 3 Genesis** (Matt, 18): Va-Yishlah, Va-Yeshev, Mi-Qets, Va-Yiggash, Va-Yhi.
- **Vol 4** (Matt, 18): Shemot, Va-Era, Bo, Be-Shallah, Yitro. (TOC title generic.)
- **Vol 5 Exodus** (Matt, 17): Mishpatim, Sava de-Mishpatim, Terumah, Sifra di-Tsni'uta.
- **Vol 6 Exodus** (Matt, 17): Tetsavveh, Ki Tissa, Va-Yaqhel, Pequdei.
- **Vol 7 Leviticus** (Matt, 19): Va-Yiqra, Tsav, Shemini, Tazri'a, Metsora, Aharei Mot.
- **Vol 8 Leviticus–Numbers** (Matt, 22): Emor, Qedoshim, Be-Har, Be-Huqqotai, Be-Midbar,
  Naso, Idra Rabba, Be-Ha'alotekha.
- **Vol 9 Numbers–Deuteronomy** (Matt, 27): Shelah Lekha, Rav Metivta, Qorah, Huqqat,
  Balaq, Yanuqa, Pinehas, Va-Ethannan, Va-Yelekh, Ha'azinu, Idra Zuta.
- **Vol 10 Midrash ha-Ne'lam** (Wolski, 25): Be-Reshit → Ki Tetse + 3 addenda.
- **Vol 11 Midrash ha-Ne'lam + Zoharic Compositions** (Hecker, 22): Shir ha-Shirim, Rut,
  Eikhah; Zohar al Shir ha-Shirim, Matnitin, Tosefta, Sitrei Torah.
- **Vol 12 Zoharic Compositions** (Wolski, 23): Heikhalot Be-Reshit, Heikhalot Pequdei,
  Piqqudin, Raza de-Razin, **Sitrei Otiyyot (Secrets of Letters)**, Qav ha-Middah,
  Merkevet Yehezqel, Zohar al ha-Parashot, (Mis)Labeled Tosefta passages.
Common apparatus per volume: Contents, Diagram of the Ten Sefirot, Preface, Abbreviations,
Transliteration, Glossary, Bibliography, Index of Sources.

### Matt anthology structure [HISTORICAL]
Preface · Foreword · Introduction · The Ten Sefirot chart (book p.35) · How To Look at
Torah · Zohar on Genesis (13 titled selections) · Zohar on Exodus (13, incl. *Colors and
Enlightenment*, *All of Israel Saw the Letters*) · Zohar on Leviticus/Numbers/Deuteronomy
(7) · Notes · Appendix · Glossary · Bibliography · Index to Zohar Passages · Indexes.

### Sefirot schema (Matt chart + intro) [SYMBOLIC]
Chart OCR is partially scrambled; only clearly attached colors are recorded — this is
**not** a complete Zohar color table. Hesed (Love/Gedullah, right arm, Abraham) = **white**;
Gevurah (Power/Din, rigor, left arm, Isaac) = **red**; Tif'eret (Beauty/Rahamim, harmony,
King, Heaven/Sun, trunk) = **green, purple**; Malkhut (Kingdom/Shekhinah, Earth/Moon,
Rose, Apple Orchard) = **blue, black** (a "green" sits nearby in OCR; attachment uncertain).
Keter Will/Ayin · Hokhmah Wisdom/Point/Beginning · Binah Understanding/Womb/Palace/
Teshuvah · Nezah Endurance/right leg · Hod Majesty/left leg · Yesod Foundation/Covenant/
Zaddiq/axis mundi. Groupings: three triads + Shekhinah including all; body map
(head/arms/trunk/legs); right compassion / left judgment / center balance; Ein Sof →
emanation → creation, reversed as ladder of ascent.

### Color/letter schemas [SYMBOLIC]/[RITUAL]
- **Creation spark:** formless cluster — not white, not black, not red, not green, no
  color — then a band yields radiant colors below.
- **Colors and Enlightenment** (book pp.107–110): revealed colors (El Shaddai, cosmic
  prism; Patriarchs) vs hidden/glowing colors (YHVH; Moses only). Four lights: shining ·
  glowing · **purple absorbing all lights** · non-shining that draws others in. Three
  colors in the eye overshadowed by the non-shining light. Closed-eye/rolled-eyeball
  vision technique [RITUAL].
- **Shema schema:** three names = middle triad = three colors, yet one.
- **Garment/body/soul/soul-of-soul:** 4-layer schema (story → commandments → Beauty of
  Israel → Holy Ancient One) — maps directly onto layered dye/resist passes.
- **Letters:** *Sitrei Otiyyot* (Pritzker vol 12) and *All of Israel Saw the Letters*
  (Matt) located structurally; letter-by-letter schemas not extracted from copyrighted
  translation this cycle.

---

## 3. Fulcanelli + Waite symbols

### Fulcanelli [HISTORICAL] — blocker resolved
PDF-only, but it carries an OCR text layer (988,478 chars, 12,738 lines, 347 pp.), so
bounded structural mining was possible; no OCR blocker. 39 illustrations stated (plates
not image-mined). Book One chapters: History and Monument · Middle Ages and Renaissance ·
Medieval Alchemy · The Legendary Laboratory · Chemistry and Philosophy · Hermetic Cabala ·
Alchemy and Spagyrics. Book Two site/motto units: Salamander of Lisieux I–VII · Adam and
Eve myth · Louis d'Estissac I–VI · Castle of Dampierre I–XII (motto-by-motto) · Bodyguards
of Francis II I–VII · Sundial of Holyrood · then science-progress/Atlantis/Flood/Golden Age
essays · Appendices (Preface to First Edition).

Motif counts [COMPUTATIONAL] (OCR whole-text; frequency ≠ importance): mercury 372 ·
gold 258 · sulphur 191 · sun 111 · cross 83 · red 80 · salt 79 · white 77 · silver 76 ·
green 74 · dragon 70 · black 65 · iron 61 · star 49 · moon 48 · "philosophical mercury"
44 · lead 40 · rose 38 · salamander 33 · vessel 32 · copper 32 · yellow 28 · serpent 25 ·
phoenix 20 · egg 18 · crow/shell 16 · furnace 13 · athanor 9 · blue/purple 8 ·
"green lion" 7 · blackness 7 · violet 6 · "phonetic cabala" 6 · scallop/swan 4 ·
redness 3 · raven 2 · "red lion" 1. **nigredo/albedo/rubedo/citrinitas = 0** — do not
attribute Latin stage-name terminology to this translation.
Schemas: phonetic/hermetic cabala decoding [SPECULATIVE]; monument-as-text (Gothic
buildings/heraldry/sundials as pictorial programs) [SYMBOLIC].

### Waite, Pictorial Symbols of Alchemy [SYMBOLIC]
Short essay; plates absent from md, motif inventory from Waite's descriptions. Waite
frames pictures as curious specimens, not deep decoding, and warns no unerring
spiritual-vs-physical criterion exists yet. Motifs: Maier laboratory (Valentine/Norton/
Cremer + zelator tending graduated fire) · tria prima (philosophical Mercury/Sulphur/Salt,
not common substances) · Twelve Keys/twelve doors · crowned philosophical Mercury
(caduceus ×2, shoulder wings = volatilized, foot wings = fixed, Sun/Moon behind, Bird of
Hermes, crowned serpent) · Saturn = chief key/philosophical lead · King = stone in
rubefaction · Lambspring putrefaction (knight destroys dragon) · body-soul-spirit union
(two fishes in sea=body; stag + unicorn=spirit in forest=body; lion + lioness) ·
mountain of initiation in the vessel · reunion by devouring, father/son enthroned with
spirit in crimson between (triadic union).

**Planetary banner table** (ready-made textile palette) [SYMBOLIC]:
King crimson banner / Charity in green · Saturn black / Faith in yellow+red (borne by
Astronomy) · Jupiter grey / Hope party-coloured (Rhetoric) · Mars crimson / Courage in
crimson (Geometry) · Mercury rainbow / Temperance many-coloured (Arithmetic) · Sun yellow /
Justice in gold (Grammar) · Moon resplendent silver / Prudence in sky-blue (Dialectic) ·
Venus no banner, gorgeous apparel. Offices: Saturn Prefect, Jupiter Grand Marshal, Mars
military, Mercury Chancellor, Sun Vice-Regent, Moon widowed Queen, Venus Spouse of King.

### Waite, Pictorial Key to the Tarot [HISTORICAL]
3 parts; 14 section headings detected by regex (1.1–1.4, 2.1, 2.3, 3.1, 3.3–3.9; 2.2/3.2
headings not matched in this md). Structure only — card meanings already mined in tarot
cluster E, not re-extracted.

---

## Blockers / gaps
1. Godwin headword census OCR-limited (proxies reported); Hebrew spellings in md corrupt —
   never ingest as data. Appendix B decanate rows need PDF table check.
2. Zohar Pritzker structural-only by design; Sefirot diagram is an image; Sitrei Otiyyot
   letter schemas not mined from copyrighted translation.
3. Matt sefirot chart OCR partial; colors beyond Hesed/Gevurah/Tif'eret/Malkhut unrecorded.
4. Fulcanelli plates not image-mined; Waite Symbols plates absent from md.

## Tool implications for CHROMATIC ALCHEMY Ω∞
- **Gematria Cloth:** 22-letter value table + finals toggle + prefix adder + 5 rival
  English methods side by side; value → tie/fold/dye-zone counts, no digit-reduction default.
- **Path Layouts:** GD vs Yetzirah/Luria vs Achad vs Zain as switchable Tree geometries
  (Luria horizontal/vertical/diagonal classes) for altar cloths/lamens.
- **Sefirot Color Layouts:** Matt colors + revealed/hidden prism schema (purple absorbing
  light over dark ground) as gradient presets, rival to GD color scales, tagged [SYMBOLIC].
- **Planetary Banner Palette:** Waite 7-banner table as pennant/banner color schema.
- **Magic-Square Cloth:** orders 3–9 with line sums/totals as grid-tie templates.
- **Motif Library:** Fulcanelli/Waite motifs (dragon, salamander, green lion, crowned
  Mercury, stag/unicorn, fishes, mountain-in-vessel) as stencil subjects; Dampierre
  motto-band structure as caption generator [SPECULATIVE decoding, tagged].
- **Garment Layers:** Zohar 4-layer schema → layered resist/dye pass planner.
