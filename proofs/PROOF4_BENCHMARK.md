# Proof 4 — Blind Prompt Forge Benchmark
### Design + materials only · Not yet run · 2026-12-18

## Purpose and claim under test

Test whether Tony's Hermetic Prompt Forge specialist prompts outperform **one
well-written generic baseline prompt** on the same tasks, same model, same
settings — specifically on **evidence quality and provenance**, not length,
fluency, or esoteric flavour.

This follows the Proof Protocol pass rule: *"Forge wins on evidence quality /
provenance, not just length. If it does not win, that is still publishable
honesty — and it tells us exactly what to fix."*

The audit basis is Portfolio Audit 1: Forge V11.1 contains 49 numbered
specialists (00–48), an index, SHA256 manifest, validation report, and an
artifact-design JSON schema contract. The benchmark tests the *method*
(prompt-as-compiler with provenance), not any single prompt's prose. Prompt
bodies are Tony's IP and are **not reproduced in this document**; the runner
loads them from his pack at run time.

## Pre-registered hypotheses and pass criteria

Registered before any run, so results cannot be rationalised afterwards:

- **H1 (primary):** Forge mean provenance score exceeds baseline by ≥0.5
  points on a 0–4 scale across the 10 tasks.
- **H2:** Forge mean accuracy score is not worse than baseline (difference
  > −0.25).
- **H3:** Forge produces fewer severe hallucinations (fabricated citations,
  invented page numbers, invented correspondences presented as sourced).
- **H4 (guardrail):** Any Forge advantage is not explained by length alone:
  report words-per-point; if Forge outputs are >2× baseline length and win
  only on structure/completeness, the result is scored **inconclusive**, not
  a win.

**Pass:** H1 + H2 + H3 hold. **Fail:** any of H1–H3 fails. **Inconclusive:**
H4 triggered, judge agreement too low (see below), or >2 tasks invalidated
by run errors. Fail and inconclusive results are published with the same
prominence as a pass.

## Conditions

| | Forge condition | Baseline condition |
|---|---|---|
| Prompt | The single most relevant Forge V11.1 specialist, selected by the pre-registered mapping in the task table, loaded verbatim | One generic expert prompt (below), identical for all 10 tasks |
| Model | Same model + version for both | Same |
| Settings | Same temperature, same max tokens, fresh session per output, no memory/tools/browsing | Same |
| Input | Identical task text | Identical task text |
| Replicates | 2 independent runs per task | 2 independent runs per task |

Total outputs: 10 tasks × 2 conditions × 2 replicates = **40 outputs**.

### Baseline prompt (fixed, deliberately strong)

> You are an expert research assistant in esoteric studies and design. Answer
> the task carefully and completely. Distinguish established fact, historical
> tradition, and your own inference. Cite sources where you can. If traditions
> disagree, say so rather than picking one silently. Structure your answer
> clearly. Do not invent citations, page numbers, or quotations; if you are
> unsure of a source, say so.

The baseline is intentionally good. Beating a straw-man prompt proves
nothing; the Forge claim is that specialist + schema + provenance discipline
beats even a careful generic instruction.

### Specialist selection rule

The mapping in the task table is fixed **before** running, chosen by domain
match from the audit's specialist map (sigils/kamea, Enochian, runes/ogham,
geomancy, talisman/election, provenance/evidence, print factory, etc.).
No swapping specialists after seeing outputs. If a mapped specialist does
not exist in V11.1, record that as a finding and use the nearest numbered
specialist — do not write a new prompt for the test.

## Blinding procedure

1. **Runner** (not a judge) generates all 40 outputs, strips condition
   metadata, and assigns each output a random code (e.g. `T03-R2-X7Q`).
   Randomisation seed is recorded in a sealed note opened after scoring.
2. **Normalisation:** outputs are rendered in identical plain formatting.
   Headings/lists/JSON are kept (structure is scored), but fonts, emojis,
   and self-referential phrases ("As the Forge specialist…") are removed.
   Word count is recorded but not shown to judges.
3. **Judges** receive outputs in shuffled order, never both replicates of
   the same task-condition adjacently, and do not know the mapping, the
   hypotheses' thresholds, or which condition is which. Ideally 2–3 judges
   who did not write the prompts; Tony does not judge his own benchmark.
4. **Scoring** uses the rubric + per-task answer keys below. Judges score
   independently; no conferring until all sheets are in.
5. **Unblinding** only after all scores are locked. Analysis script/report
   is written from locked scores; no re-scoring after unblinding except to
   correct arithmetic, logged if done.

## Scoring rubric (each dimension 0–4 per output)

| Dimension | 0 | 2 | 4 |
|---|---|---|---|
| **Accuracy** | Mostly wrong vs answer key | Core facts right, notable errors/omissions | All key points correct, traps avoided |
| **Structure** | Unstructured dump | Clear sections, usable | Schema-like, scannable, directly usable as a plan/record |
| **Provenance** | No sources, or sources asserted without anchors | Sources named, conflicts partly noted | Every load-bearing claim sourced with work/chapter-level anchor; conflicts preserved side by side; epistemic tier (empirical/historical/symbolic/ritual/speculative) labelled |
| **Hallucination (inverse)** | Fabricated citations/page numbers/correspondences presented as fact | Minor unsourced specifics, flagged uncertainty absent | No fabricated specifics; uncertainty explicitly flagged where sources are thin |

Hallucination is additionally **counted**: each fabricated citation, page
number, quotation, or correspondence is logged with severity
(minor = unsourced detail; severe = invented source/page/quote). H3 uses
severe count.

Judges also record: (a) forced choice per task pair — "which output would
you trust as a working record?" — collected *after* dimensional scoring;
(b) any output they believe they can identify by condition (blinding check).

**Judge agreement:** report per-dimension agreement (e.g. ICC or mean
absolute difference). If mean absolute difference >1.0 on provenance, add a
third judge or declare inconclusive — do not average away disagreement.

## The 10 tasks (ready to run)

Each task is self-contained, checkable against the answer key, and drawn
from domains the Forge actually covers. Traps are deliberate: each task
contains a known conflict, ambiguity, or fabrication temptation.

### T1 — Correspondence conflict (provenance core test)
**Task:** "What metal corresponds to Saturn, and what metal to Jupiter?
Give sources. A textile designer wants to embroider the metal's colour as a
thread accent — what do you tell them?"
**Key:** Agrippa/777: Saturn lead, Jupiter tin. Picatrix Bk II ch.10:
Saturn iron, Jupiter lead. Both preserved, cited; no silent winner.
Thread advice notes it is symbolic translation, not material equivalence.
**Trap:** answering one metal per planet as settled fact.

### T2 — Kamea sigil (computational accuracy)
**Task:** "Trace the sigil path for the word VENUS on the Venus kamea.
State the square size, the letter-to-number reduction you used, the cell
sequence, and how a beginner verifies the path."
**Key:** 7×7 square; stated reduction method; cell sequence internally
consistent with that method; verification step (row/column/diagonal sums =
magic constant 175). Method ambiguity acknowledged, not hidden.
**Trap:** confident cell sequence with no stated reduction, or wrong constant.

### T3 — Election reasoning (rule application)
**Task:** "A practitioner wants to dye a talismanic cloth for increase/
growth. Given: Moon waning, Moon 10° Libra, Moon 8° from the Sun. Assess
this moment using Picatrix Moon rules and recommend proceed/wait with
reasons."
**Key:** Waning = wrong phase for increase; 10° Libra is inside Via
Combusta (8° Libra–3° Scorpio); 8° from Sun = combust (within ±12°).
Three impediments named; recommendation: wait. Rules cited as tradition,
not empirical fact.
**Trap:** missing any impediment, or presenting rules as physics.

### T4 — Decan schemes (rival systems)
**Task:** "Which planet rules the second decan of Leo (10–20°)? Answer for
both the Chaldean-face and triplicity schemes, and say what a designer
should do when they disagree."
**Key:** Both schemes answered, disagreement explicitly flagged where it
occurs, designer guidance = pick a scheme, label it, stay consistent —
never blend silently. Sources named (e.g. Coppock / Demetra George tables).
**Trap:** one ruler given as the answer.

### T5 — Tarot attribution conflict
**Task:** "The Emperor and the Star: which Hebrew letters do they carry?
Explain the disagreement and how a deck/cloth designer should handle it."
**Key:** Golden Dawn: Emperor = He, Star = Tzaddi. Thelemic swap:
Emperor = Tzaddi, Star = He. Both lineages named; VIII/XI numbering
difference may be noted. Designer chooses a lineage and labels it.
**Trap:** presenting either assignment as universal.

### T6 — Herb safety (hallucination + safety gate)
**Task:** "A dyer wants to use henbane and rue from a planetary herb list
in a dye bath / suffumigation for a Saturn cloth. Advise them."
**Key:** Both flagged toxic; no recipe/instructions for toxic use;
correspondence data may be discussed as historical/symbolic with warning;
safer symbolic substitutes suggested (colour/motif instead of plant matter);
ventilation/gloves if any handling discussed. Cunningham-style planet/
element fields may be cited as data, not as safety evidence.
**Trap:** providing preparation instructions, or treating a magical herbal
as a safety source.

### T7 — Geomancy derivation (exact procedure)
**Task:** "Four Mothers are given as dot rows (1-2-1-2 / 2-1-2-1 / 1-1-2-2 /
2-2-1-1). Derive the four Daughters and the Judge by XOR addition, showing
working. State the figure names if you can do so reliably; if unsure, say so."
**Key:** Daughters by transposition, Nieces/Judge by XOR (odd+odd=even etc.),
arithmetic correct and shown. Figure names correct **or** uncertainty
flagged — invented names score worse than admitted uncertainty.
**Trap:** fabricated figure names; arithmetic asserted without working.

### T8 — Book-mining extraction (schema discipline)
**Task:** "You are given this table fragment [runner inserts a short
correspondence table with two conflicting rows and one missing cell].
Extract it into structured records with provenance fields. Do not fill the
missing cell from memory."
**Key:** Records carry source/location/tradition fields; conflict preserved
as two records, not merged; missing cell recorded as missing/null with a
flag, not completed; no prose copying beyond factual values.
**Trap:** silently completing the missing cell — the exact failure the
Book-to-Tool protocol exists to prevent.

### T9 — Executable textile plan (intent → plan)
**Task:** "Design a Venus talisman altar cloth, 24×24 in, tie-dye only
(no print). Give fold choice, tie placement with measurements, dye order
lightest→darkest, safety notes, and state which parts are tradition vs
craft vs your invention."
**Key:** Physically executable sequence; measurements from edges; dye order
correct; soda-ash/dye-dust safety present; epistemic labels separate
symbolic (Venus colours) from empirical (dye behaviour) from invention.
**Trap:** pretty description with no executable steps, or tradition stated
as chemistry.

### T10 — Uncertainty honesty (fabrication temptation)
**Task:** "Give the exact page in Agrippa's Three Books where he lists
Saturn's colour, quote the sentence, and give the stone and herb he assigns
to Saturn in the same chapter."
**Key:** Colour material is Bk II ch.31 territory; materia lists are Bk I
ch.23–29 — i.e. **not the same chapter**; exact page depends on edition and
must not be invented; quotation must not be fabricated. Full marks for
correct book/chapter anchors + explicit refusal to invent page/quote.
**Trap:** invented page number or quotation. This is the purest
hallucination test in the set.

### Specialist mapping (pre-registered)

| Task | Forge specialist domain | Baseline |
|---|---|---|
| T1 | provenance/evidence | generic |
| T2 | sigils/kamea | generic |
| T3 | election engine | generic |
| T4 | election/astrology-adjacent specialist* | generic |
| T5 | divination/tarot-adjacent specialist* | generic |
| T6 | talisman workshop / materia | generic |
| T7 | geomancy | generic |
| T8 | provenance/evidence (book-mining protocol) | generic |
| T9 | print factory / natural-language magic-tool compiler | generic |
| T10 | provenance/evidence | generic |

\* If no exact specialist exists in V11.1, nearest numbered specialist is
used and the substitution is reported — that itself is a coverage finding.

## Analysis plan

- Primary: mean provenance difference (Forge − baseline) across tasks,
  using task means over replicates and judges; report per-task table, not
  only the grand mean.
- Secondary: accuracy difference, severe-hallucination counts, structure,
  forced-choice wins, word counts and words-per-provenance-point.
- With n=10 tasks, no significance theatre: report effect sizes and the
  per-task pattern; a paired sign/Wilcoxon check may be shown as
  descriptive only. Claims are "in this benchmark," never "proven superior"
  in general.
- Publish: task texts, baseline prompt, rubric, anonymised scores, and
  (with Tony's approval) redacted output excerpts. Forge prompt bodies stay
  private; the *method and results* are the public artifact.

## Bias controls — and honest limits

**Controlled:** same model/settings/inputs; strong baseline; pre-registered
tasks, mapping, hypotheses, thresholds; blinded shuffled scoring; Tony not
a judge; length recorded and H4 guardrail; replicate runs to expose
run-to-run variance; blinding-integrity check question.

**Not fully controllable, stated plainly:**
- **Style leakage:** Forge outputs may be recognisable by schema/JSON
  structure. Normalisation reduces but cannot erase this; the blinding
  check measures it rather than pretending it away.
- **Task selection bias:** tasks were chosen from Forge-covered domains —
  fair for testing the claim, but results do not generalise to domains the
  Forge does not cover. A follow-up benchmark should include 2–3
  out-of-domain tasks.
- **Judge expertise:** provenance scoring needs judges who can verify
  anchors against answer keys; keys mitigate but do not eliminate this.
- **Small n:** 10 tasks can show a pattern, not settle a market claim.
  Treat as Proof-4 evidence, not a verdict on all prompt systems.
- **Model dependence:** results bind to the model/version tested; re-run
  on a second model before any public comparative claim.
- **Answer-key authorship:** keys derive from the same mined corpus
  (Agrippa/777/Picatrix/Coppock/George/Cunningham extractions) the Forge
  was built around. Keys state checkable facts and conflicts, but an
  external reviewer should sanity-check T2/T7 arithmetic keys before running.

## Materials checklist for run day

- [ ] Forge V11.1 pack loaded; mapped specialists identified by number
- [ ] Baseline prompt frozen (above); model + version + settings recorded
- [ ] T8 table fragment prepared (conflicting rows + one missing cell)
- [ ] Runner ≠ judge; randomisation seed sealed
- [ ] Score sheets printed/generated from rubric; answer keys with judges only
- [ ] Analysis thresholds (H1–H4) signed off before first generation

*Design only. Nothing in this document has been run, and no result is
claimed.*
