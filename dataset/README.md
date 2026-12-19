# Provenance-First Correspondence Ontology

A conflict-preserving, page-cited correspondence dataset extracted from
primary and secondary esoteric sources: Agrippa, Liber 777, Picatrix
(Books 1–4), Golden Dawn material, traditional astrology, tarot, Kabbalah,
herbal and sacred-geometry sources.

**The method is the point.** Most correspondence tables collapse every
tradition into one answer. This dataset refuses: Saturn's metal is lead
*and* iron, decans have two rival rulers, the Emperor is He *and* Tzaddi —
each value shipped with its source, page anchor, tradition, and epistemic
category. "Corresponds to" never means "is identical to."

## Contents
- `edges.json` — 1,733 typed edges + 13 explicit conflict records
  (v0.1.0, generated 2026-12-18)
- `SCHEMA.md` — record format, epistemic categories, provenance discipline

## Composition (v0.1.0)
| Cluster | Edges |
|---|---|
| H Kabbalah (sephiroth, paths, 231 Gates) | 493 |
| D Astrology (signs, dignities, decans ×2 schemes, mansions, Behenian) | 399 |
| F Picatrix mansions/garments + Cunningham herbs | 333 |
| E Tarot / mythology / alphabets | 224 |
| B Solomonic pentacles by need | 125 |
| A Correspondence classics (Agrippa/777/Picatrix) | 105 |
| G Sacred geometry | 54 |

Note: 231 of the H edges are the combinatorial letter pairs of the
231 Gates schema. Excluding them, the dataset still holds 1,502
source-extracted edges.

## What this is not
- No copied book prose — structured facts only, cited.
- No personal data of any kind.
- Not a claim of breakthrough: this is proof-in-progress, published so
  others can check, fork, and improve it.

## License
Dataset compilation: **CC-BY-SA-4.0**. Underlying facts remain cited to
their sources; attribution to this dataset and share-alike apply to the
compilation. Companion application code (CHROMATIC ALCHEMY Ω∞) is GPLv3.

## Roadmap / gaps
- Verify OCR-derived values against source PDFs (777 glyphs, Kenner decan table)
- Golden Dawn lesson OCR batch; Picatrix herb/mansion keyword completion
- Cunningham herb second pass (69 of ~117 rows extracted)
- Dye/textile craft cluster pending source ingestion
- Stable cross-version edge IDs; JSON-LD export
