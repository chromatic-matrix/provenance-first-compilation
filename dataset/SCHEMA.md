# Schema — Provenance-First Correspondence Ontology v0.1.0

## Core rule
**"Corresponds to" never means "is identical to."** Rival schemes and
conflicting values are preserved side by side with their sources. No edge
silently picks a winner; no conflict is averaged away.

## Edge record (`edges.json` → `edges[]`)
| Field | Meaning |
|---|---|
| `id` | Stable sequential ID (`E0001`…) within this version |
| `subject` | Entity the claim is about (planet, sign, mansion, herb, sephirah…) |
| `relation` | Typed relation (`metal`, `chaldean_face_ruler`, `colour_king`, `gate_pair_231`…) |
| `object` | Claimed value, as data (never copied prose) |
| `source` | Bibliographic source the value was extracted from |
| `anchor` | Page / chapter / table anchor inside that source, when known |
| `tradition` | Tradition or scheme the claim belongs to (Agrippa, Picatrix, Golden Dawn, Chaldean faces…) |
| `epistemic` | Epistemic category (below) — never collapsed |
| `cluster` | Mining cluster the edge came from (A–H) |
| `variant_group` | Optional: groups rival-scheme edges about the same subject (e.g. decan rulers) |

## Conflict record (`edges.json` → `conflicts[]`)
Free-form records naming the field, the rival values per source, and a note.
Conflicts are first-class data, not errors. Example: Saturn's metal is
*lead* (Agrippa, 777) and *iron* (Picatrix Bk II ch.10) — both edges ship.

## Epistemic categories
- `EMPIRICAL / CHEMISTRY & PHYSICS` — measurable claims (spectral colors, toxicity)
- `COMPUTATIONAL / MATH & GEOMETRY` — derivable claims (Euler, 231 = C(22,2), aspect angles)
- `HISTORICAL / PRIMARY LINEAGE` — what a cited source actually says
- `SYMBOLIC / INTERPRETIVE` — correspondence attributions
- `RITUAL / PRACTICE` — procedural rules from practice texts
- `SPECULATIVE / EXPERIMENTAL` — reserved; none in v0.1.0

Parenthetical qualifiers (e.g. "Golden Dawn", "modern compilation") refine,
never replace, the category.

## Provenance discipline
Every edge carries source + anchor where the extraction captured one.
Edges without anchors are marked by empty `anchor` and are candidates for
verification before being treated as canon. OCR-derived values (e.g. 777
Hebrew glyphs) are flagged in the mining reports and should be visually
verified against the PDF before downstream reliance.

## Versioning
Dataset version in `edges.json` (`version`). Edge IDs are stable within a
version only. Breaking schema changes bump the major version.
