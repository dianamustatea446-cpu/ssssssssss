# Revision 2.3 - technical audit

Scope: the implementation, not the prose. Every claim below was checked against a file or a run.

## Feature status: documented / implemented / tested / independently validated

| feature | documented | implemented | tested | independently validated |
|---|---|---|---|---|
| 25-field evidence schema | yes | yes (`code/rules.py`) | yes (12 checks) | no |
| record validator | yes | yes | yes - 22 records, 0 valid | no |
| SSRF evidence caps | yes | yes | yes (checks 03, 04) | partial - D2/D3 in the self-authored lab |
| coverage states | yes | yes | yes (check 05) | no - no ledger uses them yet |
| evidence grades | yes | yes | yes (check 11) | no |
| metric functions with `unavailable` | yes | yes | yes (check 10) | no |
| regression suite | yes | yes | yes - 12/12 | no |
| evidence runner asserting the schema | yes | **no** | no | no |
| answer-key isolation | yes | **no** | no | no |
| HTTP harness | yes | yes (`~/bb-harness/h.py`) | yes (local smoke test) | no |
| blind benchmark, target 1 (VAmPI) | yes | - | yes | partial - prior familiarity |
| blind benchmark, target 2 (DVGA) | yes | - | yes | partial - prior familiarity with GraphQL |
| independent holdout with hidden key | yes | **no** | no | no |

## Defects found in 2.3

| # | defect | where | consequence | corrected |
|---|---|---|---|---|
| 1 | IDOR wording still implied a nonexistent-id control could show safety | VULNERABILITY_METHODOLOGIES | a reader could mark an endpoint safe from a 404 | the random-id arm is recorded as "no oracle", never as safety |
| 2 | the six-condition upload rule excluded valid scenarios | VULNERABILITY_METHODOLOGIES | a real upload finding could be dismissed for lacking one condition | replaced with an evidence checklist whose failing items lower confidence rather than forbidding the finding |
| 3 | race-condition guidance conflated idempotency with serialisation | VULNERABILITY_METHODOLOGIES | "only one succeeded" read as "serialised" | idempotency is a property of the operation, not a serialisation control |
| 4 | SSRF text still described a status/length/timing difference as proof, in one bullet | VULNERABILITY_METHODOLOGIES | direct contradiction with the table | corrected in 2.2.1; re-verified in this audit |
| 5 | confidence "confirmed" required "no surviving alternative explanation" | EVIDENCE_ENGINEERING | an unachievable standard | "no plausible material alternative remaining, with residual uncertainty recorded" |
| 6 | XSS guidance treated CSP presence as a determinant | VULNERABILITY_METHODOLOGIES | unsafe reflection dismissed because a CSP existed | CSP is a mitigating factor that changes impact, not a classification |
| 7 | XXE guidance required reflected file contents | VULNERABILITY_METHODOLOGIES | side-effect and error-based paths were excluded | in-band, error-based and side-effect are three separate evidence paths |

## What this audit could not do

- It could not independently validate anything: every test in this workspace was designed by me.
- It could not verify the evidence runner against the schema, because the runner does not assert
  the schema yet (check 13, unimplemented).
- It could not establish that the corrected rules improve *discovery* on a live target, only
  that they discriminate on constructed cases and that they found 3 of 6 documented families on
  one independent application.
