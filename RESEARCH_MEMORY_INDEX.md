# Research memory index

Where things live, per program, and what belongs where.

## Per-program layout

```
<program>/
  lane.md          running narrative: what was done, in order, with run ids
  coverage.md      every operation and its state: clean / blocked / candidate / untested
  family-register.md  one governing check per object family, with the proving operation
  evidence/        raw request/response records, unredacted
  reports/         drafts, withdrawn reports, submission text
  fixtures.md      every test object created and whether it was cleaned up
```

## What goes where

| content | file | why |
|---|---|---|
| "I tried X and it returned 403" | coverage.md | it is a state, not a story |
| "the model of this API is..." | lane.md | it is reasoning |
| "this family is gated by one check, proved here" | family-register.md | it is the audit trail |
| "here is the exact request and response" | evidence/ | it must be reproducible |
| "this was submitted and rejected for X" | reports/ | it prevents a repeat |

## Document map

| document | answers |
|---|---|
| BUG_BOUNTY_RESEARCH_OS.md | the cycle and the standing rules |
| CRITICAL_REVIEW.md | what was wrong with the first version, and the corrections |
| HYPOTHESIS_ENGINE.md | how hypotheses are generated, scored, and killed |
| CONTROL_FRAMEWORK.md | which control is valid, and when it is not |
| COVERAGE_MODEL.md | what to test first, and how to record what is skipped |
| INTELLIGENCE_LOOP.md | how each result changes the next experiment |
| VULNERABILITY_METHODOLOGIES.md | per-class preconditions, tests, traps |
| AUTHORIZATION_RESEARCH.md | the multi-identity matrix |
| BUSINESS_LOGIC_RESEARCH.md | workflows and state machines |
| EVIDENCE_ENGINEERING.md | what a record contains |
| FALSE_POSITIVE_ELIMINATION.md | the kill pass and the taxonomy of "not a bug" |
| CAPABILITY_ROUTER.md | objective to capability |
| CAPABILITY_GAPS.md | what is missing, and what it costs |
| RESEARCH_CHECKLIST.md | per-task checklist |

## Retrieval rules

- Before any test, grep the coverage ledger for the operation. If it has a state, do not
  re-run it without a new hypothesis.
- Before any write-up, grep the reports directory for the same mechanism.
- Before creating a fixture, read fixtures.md to see what already exists and what was left
  behind.

## What is not stored here

Credentials. They belong in the vault, referenced by name, never copied into a research note.
If a note needs to say "the token used", it says which vault entry, not the value.

## Staleness

Assumptions expire. A role model, a permission default or a scope line read a month ago may
have changed. Re-validate the assumption that a conclusion rests on before reusing the
conclusion.
