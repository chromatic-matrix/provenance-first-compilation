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
- `edges.json` — 9,726 typed edges + 131 explicit conflict records
  (v0.2.0, generated 2026-12-19; v0.1.0 clusters A–H plus merged
  clusters I–Z — see `MERGE_V0.2_REPORT.md`)
- `clusters/` — 20 cluster extraction JSONs + mining reports (I–Z),
  including structured records that are honestly not edges
- `SCHEMA.md` — record format, epistemic categories, provenance discipline

## Composition (v0.2.0)
| Cluster | Edges |
|---|---|
| M Mythology (figures, kinship, associated-mentions) | 3,746 |
| A–H v0.1.0 subtotal (correspondences, pentacles, astrology, tarot, Picatrix/herbs, geometry, Kabbalah) | 1,733 |
| L Crystals/minerals | 1,020 |
| O Geomancy (4 rival schemes) | 399 |
| X Egyptian/Celtic/Norse | 381 |
| S Witchcraft/Wicca/Pagan | 325 |
| K Alphabets/runes | 328 |
| T Chakra/yoga/meditation | 276 |
| J Divination/crystal | 273 |
| R Angels/demons/grimoires | 237 |
| W Shamanism/healing/Reiki | 161 |
| I Sound/movement | 153 |
| P Lenormand/numerology | 136 |
| Z I Ching/Tao | 124 |
| U Hermetic/Rosicrucian/Theosophy | 119 |
| N Godwin/Zohar/Fulcanelli/Waite | 108 |
| Y Sigil/chaos/ceremonial | 62 |
| V Dream/astral/lucid | 54 |
| J Sound | 36 |
| I Alchemy | 30 |
| Q Man Myth & Magic/Ferguson/Bardon | 25 |

Honest composition notes: 231 of the H edges are combinatorial 231 Gates
letter pairs; 1,768 of the M edges are `associated_*_mention` keyword
mentions inside encyclopedia entries (labelled as mentions, not curated
associations) and 1,119 are pantheon classifications. 4,095 edges carry
page/chapter anchors. Non-edge structured records remain in `clusters/`.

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
