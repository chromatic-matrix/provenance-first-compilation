# Provenance-First Compilation

![Status](https://img.shields.io/badge/status-proof--in--progress-orange)
![Dataset](https://img.shields.io/badge/edges-9%2C726-blue)
![Conflicts preserved](https://img.shields.io/badge/conflicts%20preserved-131-purple)
![Data license](https://img.shields.io/badge/data-CC--BY--SA--4.0-green)
![Code license](https://img.shields.io/badge/code-GPLv3-green)
<!-- TODO Tony: replace badge placeholders / add CI badge after first push -->

**Compile books into tools — without hallucinating, averaging away
disagreement, or losing where any fact came from.**

A domain-agnostic method for turning a dense, messy, contradictory corpus
into reliable, auditable software: census → structured extraction →
epistemic tagging → conflict preservation → ontology → prompt-as-compiler
→ dossier / compiler / session log.

> **Core rule: corresponds to ≠ identical to.** Rival schemes and
> conflicting values are preserved side by side, cited — never collapsed.

## Honest status: proof-in-progress

Developed independently by Tony (Anthony) beginning early 2025, from real
constraints in domains where averaging contradictory sources destroys
accuracy. It converges with what industry now calls GraphRAG with
provenance, neuro-symbolic pipelines, deterministic agentic workflows, and
eval-driven closed loops — arrived at from first principles.

This is **not a claim of being first in the world, and not yet a claim of
breakthrough.** Implemented and validated in part; external adoption,
physical predicted-vs-actual tests, and a blind benchmark are in progress.
This repository is the audit trail that lets you check.

## What's here

| Path | Contents |
|---|---|
| [`system/`](system/) | The method: architecture, JSON schemas, templates, starter kit, whitepaper draft |
| [`dataset/`](dataset/) | 9,726-edge conflict-preserving correspondence ontology (v0.2.0, clusters A–Z) + schema; `dataset/clusters/` holds the 20 cluster I–Z extraction JSONs + mining reports, including structured records that are honestly not edges |
| [`proofs/`](proofs/) | Pre-registered proof protocols (predicted-vs-actual, blind benchmark) — designed, not yet run |
| [`docs/lineage/`](docs/lineage/) | Ontology spec, book-mining protocol, UI Foundry/118-module summaries, sanitized mining ledger |
| [`tools/`](tools/) | `validate_edges.py` (dataset contract) + `merge_clusters.py` (reproducible I–Z merge) |
| [`docs/`](docs/) | Architecture, whitepaper, starter kit (reading copies) |
| [`licenses/`](licenses/) | GPL-3.0 full text; CC-BY-SA-4.0 note (see TODO) |

## The dataset at a glance

9,726 typed edges, 131 explicit conflict records, epistemic tag on every
edge, 4,095 page/chapter anchors. Saturn's metal is lead *and* iron;
decans have two rival rulers; the Emperor is He *and* Tzaddi — each value
cited to source, tradition, and category. Honest composition: 231 edges
are combinatorial Gates pairs and 1,768 mythology edges are labelled
associated-mentions, not curated associations (see
`dataset/MERGE_V0.2_REPORT.md`). Structured facts only; no copied prose;
no personal data.

## Companion project

CHROMATIC ALCHEMY Ω∞ — a free, open-source esoteric textile design
laboratory built with this method (GPLv3).

## License

- Code/schemas: **GPL-3.0-or-later** (full text in `licenses/GPL-3.0.txt`)
- Dataset compilation & documentation: **CC-BY-SA-4.0**
  (see `licenses/CC-BY-SA-4.0-TODO.md` — full legal text to be added
  before/at publish; summary + canonical URL included)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Corrections with citations are
especially welcome — that's the whole point.
