# Dataset v0.2.0 Merge Report — Clusters I–Z (2026-12-19)

Local only at time of writing; counts below are for Tony's review before
any push.

## Totals
- Base v0.1.0 (clusters A–H): **1,733 edges, 13 conflicts**
- Merged from clusters I–Z: **+7,993 edges, +118 conflict records**
- **v0.2.0 total: 9,726 edges, 131 conflicts**, 4,095 edges with
  page/chapter anchors, 929 new edges in rival-scheme `variant_group`s.
- Validator: `python3 tools/validate_edges.py` →
  `OK: 9726 edges (v0.2.0), conflicts=131, anchored=4095, 20 cluster JSONs valid, no sensitive patterns`

## New edges by cluster
I alchemy 30 · I sound/movement 153 · J sound 36 · J divination/crystal 273 ·
K alphabets/runes 328 · L crystals/minerals 1,020 · M mythology 3,746 ·
N Godwin/Zohar 108 · O geomancy 399 · P Lenormand/numerology 136 ·
Q MMM/Ferguson/Bardon 25 · R angels/demons/grimoires 237 ·
S witchcraft/Wicca/Pagan 325 · T chakra/yoga 276 ·
U Hermetic/Rosicrucian/Theosophy 119 · V dream/astral/lucid 54 ·
W shamanism/healing/Reiki 161 · X Egyptian/Celtic/Norse 381 ·
Y sigil/chaos/ceremonial 62 · Z I Ching/Tao 124

Clusters U–Z extraction JSONs and mining reports were added to
`dataset/clusters/` in this merge (previously only I–T were packaged).

## What counted as an edge — and what did not
Edge = typed subject–relation–object attribution, short scalar object,
captured source provenance (`tools/merge_clusters.py`, criteria in
`SCHEMA.md`). Stayed as cluster data: keyword-mention lists, procedure
steps, inventories/censuses, counts/metadata, long prose, lists >12 items
(95 purpose→stone appendix lists excluded whole rather than capped into
a biased subset), positional row arrays, OCR queues, gaps.
Merge accounting: 126 exact duplicates dropped (incl. against A–H),
87 self-loops dropped, 971 list fields and 34 long/empty fields skipped.

## Honest composition caveats
- Mythology dominates: of M's 3,746 edges, 1,768 are
  `associated_*_mention` (keyword mentioned inside an encyclopedia entry,
  labelled as mention — not a curated association), 1,119 are pantheon
  classifications, 565 kinship, 274 alternate names.
- 231 H edges remain combinatorial 231 Gates pairs (from v0.1.0).
- 1,205 new edges cite the cluster extraction file as immediate source
  because the extraction captured no per-record source; anchor empty.
  Candidates for source verification, not canon.
- Epistemic tags normalized to the six canonical categories; combined
  tags (e.g. HISTORICAL + SYMBOLIC) preserved where the extraction
  carried both. Untagged correspondence fields are marked
  "(untagged in extraction; source-cited)" rather than silently upgraded.
- Conflicts: explicit conflict records from the extractions carried into
  `conflicts[]` (118 new); rival values never collapsed. Geomancy's four
  rival sign/element schemes, chakra bija/mudra rivals, Ogham order
  error, and similar all remain side by side.

## Privacy scrub
28 Drive file IDs found in packaged cluster JSON copies
(godwin/geomancy/lenormand/mmm sources sections) were replaced with
`[redacted: Drive file ID removed for publication]` in the package copies
only; Tony's Drive originals untouched. Note: the I–T cluster files
already pushed to GitHub in v0.2-prep contained those IDs — worth a
follow-up push of the scrubbed copies. Validator now fails on any
unredacted Drive ID, email, or private marker in edges or cluster JSONs.
No personal/natal data, keys, or copied prose in the merged edges
(sensitive-pattern scan clean).

## Reproducibility
`tools/merge_clusters.py` performs the merge from a v0.1.0 base and
refuses to run on an already-merged file (not idempotent by design).
Edge IDs renumbered sequentially in v0.2.0 (stable within version only,
per SCHEMA.md).
