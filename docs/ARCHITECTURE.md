# Architecture — Provenance-First Compilation

Standard software-engineering translation of the method.

## Stage 1: Census (corpus inventory)
Inventory before reading: source catalog with id, title, format, size,
index state (indexed / needs OCR / error), rights class, privacy class.
SE terms: data catalog, ingestion ledger, lineage registry.
Rule: never claim a source was read that was only inventoried.
Stages per source stay distinct: inventoried → content read → structured
data extracted → shipped as tool.

## Stage 2: Extraction (structured, not summarized)
Extract records: tables, ratios, rules, schemas, techniques — never copied
prose. Each record carries source id + page/chapter anchor + edition.
SE terms: ETL with provenance columns; claim-to-source evidence grading;
OCR/visual triage queue for scanned material.
Output is data (JSON/CSV), generated programmatically where possible;
hand transcription of long tables is an error source.

## Stage 3: Epistemic Tagging (type system for claims)
Every claim typed: empirical / computational / historical / symbolic /
ritual-practice / speculative. Categories never collapse.
SE terms: neuro-symbolic typing; a claim's type constrains what operations
may consume it (a symbolic correspondence must not feed a chemistry solver).

## Stage 4: Conflict Preservation (polyvocal graph)
Rival values stored as separate cited edges + explicit conflict records.
No silent winner-picking, no averaging.
SE terms: GraphRAG with provenance; polyvocal knowledge graph;
versioned assertions with variant groups.

## Stage 5: Ontology (schema spine)
Entity classes + typed relation types; mandatory provenance envelope per
edge (source, anchor, tradition/context, verified state, epistemic tag).
SE terms: ontology/schema registry; graph database with assertion-level
metadata; stable cross-version IDs.

## Stage 6: Prompt-as-Compiler (deterministic agentic workflow)
Numbered specialist prompts as modules: input contract, output JSON schema
contract, hashed manifest, execution ledger, checkpoint protocol,
evidence grading. Same inputs → auditable outputs across models/vendors.
SE terms: deterministic agentic workflows; contract testing for LLM
outputs; reproducible builds for prompts.

## Stage 7: Dossier → Compiler → Session Log (closed eval loop)
Dossier: cited inputs for a task. Compiler: executable plan/tool output.
Session Log: what actually happened, predicted-vs-actual scoring.
Misses feed defaults/calibration.
SE terms: eval-driven closed loop; predicted-vs-actual regression testing;
telemetry-free local audit log.

## Cross-cutting rules
- Privacy firewall: permission to read ≠ permission to publish. Personal
  identifiers, private charts, keys never enter public outputs.
- Safety gates before recipes/instructions in hazardous domains.
- Honest status labels: MVP / V2 / research-frontier; simulation ≠ reality.
- Portability: plain files (md/json/csv), vendor-neutral, offline-capable.
