# Starter Kit — drop into any project

1. Create `corpus/` and copy TEMPLATES/source_catalog.csv. Census everything
   before reading anything. Mark privacy/rights class per source.
2. Define your ontology: entity classes + relation types for your domain.
   Start from SCHEMAS/edge.schema.json; add domain classes, keep the
   provenance envelope unchanged.
3. Write extraction specialists (SCHEMAS/specialist-prompt-contract.md):
   one per record type, JSON schema output, evidence grade required.
4. Extract in bounded waves by cluster. Each wave ends: data file +
   report + ledger update + queue of blockers (OCR, parse failures).
5. Tag every claim epistemically. Preserve conflicts as records
   (SCHEMAS/conflict.schema.json), never resolve silently.
6. Build tools from the graph, not from notes. If a mined cluster never
   reaches a tool/dataset, it is unfinished.
7. Close the loop: every tool that predicts gets a predicted-vs-actual log
   (TEMPLATES/predicted_vs_actual.md). Score, calibrate, repeat.
8. Publish honestly: proof-in-progress wording, counts by stage,
   known gaps listed. Let adoption earn the strong claims.

Anti-patterns: vector-dump + fluent summary; averaging rival sources;
hand-transcribing long tables; claiming filename scans as content mining;
waiting on future uploads while existing corpus is unread.
