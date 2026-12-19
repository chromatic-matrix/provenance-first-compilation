# BOOK MINING Q — Man, Myth & Magic census + Ferguson Ogham + Bardon Cipher Alphabet

Date: 2026-12-19 · Structured facts only (headwords, tables, schemas); no copyrighted prose copied. Epistemic tags per record. Full extracted data: `mmm_ferguson_bardon_extracted.json` (valid JSON). MINING_LEDGER.md not edited (per task).

## 1. Man, Myth & Magic — inventory + sampled headword census [HISTORICAL]

**Inventory:** 40 index files = **20 unique volumes by filename, each duplicated** (`.md` and `.md.md` copies; the unnumbered file is vol. 1 by its contents header). Filename volumes 1–20 all present. Sampled (6 files, cap respected): filename vols **1, 2, 5, 10, 15, 20**. Unsampled: 3, 4, 6, 7, 8, 9, 11–14, 16–19.
Edition (front matter of sampled vols): 1995 Marshall Cavendish, continuous encyclopedia pagination across volumes.

**⚠ Anomaly:** the file named vol (15) has contents header **“CONTENTS Volume 16”** (Rastafarians p.2167 → Science Fiction and Fantasy p.2297). Filename numbering cannot be trusted for at least this file — every unsampled file's contents header must be verified before census; true vol. 15 may be duplicated/missing under another filename.

Method: contents-page headword + encyclopedia-page pairs; OCR interleaves the two contents columns, de-interleaved and sorted by page. Full headword lists with page provenance are in the JSON (298 headwords across sampled entry volumes).

| Filename vol | Contents-header vol | Entries (contents) | Alphabetical range | Encyclopedia pages |
|---|---|---|---|---|
| 1 (unnumbered) | 1 | 56 | Abbots Bromley – Astrology | 46–97 paired (detached OCR page block to 138; long Astrology entry closes volume) |
| 2 | 2 | 78 | Atavism – Giordano Bruno | 151–288 |
| 5 | 5 | 50 | Dionysus – Egg | 583–717 |
| 10 | 10 | 54 | Illuminati – Judas | 1303–1440 |
| 15 | **16** | 60 | Rastafarians – Science Fiction and Fantasy | 2167–2297 |
| 20 | — (index vol.) | — | A–Z index + study indexes | 13,502 index lines with vol:page refs; 991 “see” cross-reference lines; 16 classified study indexes |

Caveats: vol. 1 second contents column lost its page numbers in OCR (detached numeric block 98–138, not reliably assignable — headwords kept, pages null in JSON). Occasional OCR headword noise preserved as-is (e.g. “IDreams”, “[Dowsing” in vol. 5).

**Coverage estimate:** sampled entry volumes run 50–78 contents entries; 19 entry volumes × ~65 ≈ **1,200–1,400 headword entries** for the full set (vol. 20 = index). Estimate only — 14 volumes remain uncensused, and the vol.15/16 anomaly must be resolved first. Next step: census remaining vols by contents header (not filename), ~14 downloads.

## 2. Ferguson, *Ogham Inscriptions in Ireland, Wales, and Scotland* (1887) [HISTORICAL]

Source: `oghaminscription00ferguoft.epub` — Sir Samuel Ferguson, Edinburgh: David Douglas, **1887** (public domain; facts only extracted regardless). EPUB: 178 page files (0–184), OCR self-reports only ~20–28% accuracy per page — names/legends carry OCR uncertainty.

**Classification schema:** 7 chapters — I general (pp.1–18; certainty convention: Roman capitals = verified from casts, italic = less certain; pagan-vs-Christian origin question), II Kerry/Corkaguiny (19–41), III Kerry/Limerick/Clare + west/north Ireland (42–63), IV east/south-east Ireland incl. Killeen Cormac, Ardmore (64–84), V Cork/Waterford/Kerry (85–112), VI British/Welsh/Devon, frequently bilingual with Roman epigraphs (113–132), VII Scottish — Shetland, Orkney, Aberdeenshire, Fife, Sutherland (133–154). **Index to Ogham Legends** (pp.155–157): schema = paragraph no. | transliterated legend | site | county/region | book page; paragraph numbers observed 29–226. OCR column-flattening blocks reliable per-record parsing this pass; site census by chapter (from contents) is in the JSON — 23 + 19 + 18 + 42 + 20 + 9 = **131 named sites** across chapters II–VII.

**Alphabet table (book p.4, epub page_21)** — Bethluisnion, four aicmes of five, 1–5 strokes = 1st–5th letter:

| Aicme | Letters | Stroke position |
|---|---|---|
| B | **B, L, F, S, N** | under stem line |
| H | H, D, T, C, Q | over stem line |
| M | M, G, NG, **ST**, R | across stem line |
| A | A, O, U, E, I | on stem line |

Plus Forfeda: fifth supplementary division of five diphthong signs, later addition, absent from older examples (p.5).

**Cross-check:** Ferguson confirms historical **B-L-F-S-N**; the engine order B-L-N-F-S noted in the ledger is wrong (N transposed ahead of F/S) — fix in app data. Rival scheme preserved: Ferguson writes the M-aicme 4th letter **“ST”** where other schemes write Z (Straif); do not collapse.

## 3. Bardon Cipher Alphabet [RITUAL]

Source: `Franz Bardon - Cipher Alphabet.pdf` — 1 page, A4, 45,125 bytes, PDF 1.3 (created 2003-02-11). **Text layer present and clean** (pdftotext; Times New Roman only; **no embedded images/glyphs — no figure tracing, no OCR queue needed**). Stated use (short-label paraphrase): cipher alphabet used by Franz Bardon to communicate spirit names to students/friends.

**25 mappings** (letter/digraph substitution, German-influenced digraphs CH, LH, TZ, ZH, SCH):
A=E, B=R, CH=H, D=M, E=A, F=V, G=W, I=O, K=Z, L=S, LH=SCH, M=L, N=G, O=U, P=F, R=T, S=N, T=B, TZ=K, U=I, V=D, W=P, Y=J, ZH=CH, Z=C.

**Structure:** not a pure involution. Cycles: A↔E (only reciprocal pair); B→R→T→B and I→O→U→I (3-cycles); D→M→L→S→N→G→W→P→F→V→D (10-cycle). Chains: ZH→CH→H, TZ→K→Z→C, LH→SCH, Y→J. Keys without inverse: TZ, LH, ZH, Y; values never keys: H, C, SCH, J. Any in-app cipher tool must specify encode vs decode direction explicitly.

## Blockers / next steps
- MMM: resolve vol.15/16 filename-vs-contents mismatch; census remaining 14 vols by contents header.
- Ferguson: per-inscription records (par. 29–226) need a better OCR/layout pass over Index to Ogham Legends pp.155–157 before record-level extraction.
- Bardon: complete; no blocker.
