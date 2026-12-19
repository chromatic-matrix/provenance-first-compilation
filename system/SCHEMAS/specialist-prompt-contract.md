# Specialist Prompt Contract
Each specialist is a numbered module, not a chat prompt.
- ID + version; purpose in one line; domain scope and exclusions.
- Input contract: exact fields/files accepted.
- Output contract: JSON schema; every record carries provenance + epistemic tag + evidence grade.
- Rules: extract structured facts only; never copy prose; preserve conflicts; flag missing cells instead of guessing; safety-gate hazardous content.
- Manifest: SHA256 of prompt + schema; execution ledger entry per run; checkpoint state for resumability.
