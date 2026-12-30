# Evidence schema validation

Executed: `~/bb-os/code/rules.py` + the validator run over `~/bb-lab/evidence-full.json`.
This replaces the hand-counted completeness figure, which was wrong twice.

## The schema

25 required fields, defined in `EVIDENCE_ENGINEERING.md` and enforced in `rules.REQUIRED_FIELDS`:
`id, ts, hypothesis, preconditions, control, request, response, observation, interpretation,
contradictory_evidence, confidence, outcome, identity, session, method, url, request_headers,
request_body, response_full, response_hash, order, classification, contradictory, limits,
reproduced`.

## Result on the 22 benchmark records

```
records: 22   valid: 0   invalid: 22
fields present by name: 8   (case, arm, status, bytes, sha256, ms, snippet, note)
required fields present: 0 / 25
semantic coverage:       3 / 25   (case≈id, status≈response.status, sha256≈response_hash)
```

**Every record fails validation.** The eight fields the runner wrote are not the eight the
schema requires - the names differ, and the semantics cover three of the twenty-five.

## Correction to the correction

Revision 2.2 said completeness was "8 of 25 = 0.32". That was still too generous: it counted
fields that exist in the file rather than fields the schema requires. The measured figure is
**3 of 25 = 0.12** by semantic mapping, **0 of 25** by exact name.

This is the third time the same claim has been wrong in the same direction - each time by
counting what was there instead of what was required. That is now the argument for the
validator: a hand-count of completeness has been wrong three times and a script has been wrong
zero times.

## What the validator rejects

| condition | why |
|---|---|
| any required field missing or empty | the record cannot be reproduced |
| `confidence` outside the five labels | an invented label cannot be compared |
| `outcome` outside the five outcomes | same |
| a non-vulnerability outcome with a positive confidence | internally contradictory |
| `refuted` confidence with a `vulnerable` outcome | internally contradictory |
| no `control` | a record without a control cannot confirm anything |

## Historical records

The 22 benchmark records and the 48 blind-benchmark observations are **not** rewritten. They
stay as they were produced, and this document records that they fail the schema. Silently
repairing history would destroy the only evidence that the gap was real.

## What would pass

A record written by the updated runner, which asserts all 25 fields before writing and aborts
the run if any is missing. That runner change is specified but **not yet implemented** - see
REGRESSION_TEST_RESULTS.md, check 13.
