# Contributing

Corrections and additions are welcome — with provenance. That's the method.

## Ground rules (the core rule applies to contributions too)

1. **Corresponds to ≠ identical to.** Never overwrite a rival value with
   yours. Add your value as a new cited edge and, where it disagrees with
   an existing one, add/extend a conflict record.
2. **Every edge needs provenance:** source, page/chapter anchor where
   possible, tradition, epistemic category (empirical / computational /
   historical / symbolic / ritual / speculative), verified state.
3. **Structured facts only.** No copied book prose, no artwork, no
   personal data, no private links or credentials — ever.
4. **Tag honestly.** Symbolic claims are welcome labelled symbolic; they
   must not be dressed as empirical. Safety-relevant entries (toxic
   materia, hazardous processes) must carry safety flags.
5. **Validate before submitting:** `edges.json` and all schemas must parse
   as JSON; edge/conflict counts in the header must match array lengths.

## How to contribute

- Small fixes: pull request with citation in the commit/PR description.
- New clusters: open an issue first describing sources and schema fit.
- Disputes about a value: add the rival edge + conflict record; do not
  delete the other side. Maintainer merges on provenance quality, not on
  which tradition "wins."

## Licensing of contributions

Code/schema contributions: GPL-3.0-or-later. Dataset/documentation
contributions: CC-BY-SA-4.0. By submitting you agree to license your
contribution accordingly.
