# Revision 2.3 - technical integrity audit and independent validation

## Verdict

The implementation is real, the rules are executable, and the numbers in my last report were
wrong. This revision corrects the numbers and states the corrected position.

## 1. What was audited

36 documents, `code/rules.py`, `code/regression_tests.py`, 22 stored evidence records, and two
benchmark runs.

## 2. Errors found in my own 2.2 report

| # | what I said | what is true |
|---|---|---|
| 1 | "5 of 7 documented classes found" | VAmPI documents 13 classes. I attempted 10, found 5, missed 5, never attempted 3 |
| 2 | "0 false negatives" | 5 false negatives among the attempted classes |
| 3 | "12 lab cases all passing" | they are unit tests of the rules, not discovery tests |
| 4 | "evidence completeness validated" | 0 of 22 real records are schema-valid |

Corrected recall: **0.50 over attempted classes**, not 0.71. Precision 1.00, but on a sample of
five findings, which is a property of reporting almost nothing.

## 3. Independent validation - second blind run

DVGA (Damn Vulnerable GraphQL Application), a different architecture, answer key withheld until
after classification. Installed and run locally on loopback.

| documented family | found |
|---|---|
| introspection | yes |
| SQL injection | yes - control quadruple: `OR 1=1` returns every row, `AND 1=2` returns none |
| authorization bypass (users, audits, systemHealth unauthenticated) | yes |
| OS command injection | no |
| denial of service (5 variants) | not attempted - availability attacks, excluded by design |
| file write / path traversal | not attempted - both routes destructive |

**Families found 3 of 6. Recall 0.50. Precision 1.00. Zero false positives.**

The SQLi is the first finding in this workspace proven by a full boolean control pair rather
than by error text. `deleteAllPastes` was reachable and was not called.

## 4. Feature status

| feature | documented | implemented | tested | independently validated |
|---|---|---|---|---|
| 25-field schema, validator, caps, metrics | yes | yes | 12/12 checks | no |
| evidence runner asserting the schema | yes | **no** | no | no |
| answer-key isolation | yes | **no** | no | no |
| HTTP harness | yes | yes | smoke only | no |
| independent holdout with hidden key | yes | **no** | no | no |

## 5. Rules corrected in 2.3

Seven corrections, listed in REVISION_2_3_CHANGELOG.md. The three that change conclusions:

1. A nonexistent-id control proves the absence of an enumeration oracle. It never proves safety.
2. Idempotency is a property of the operation, not evidence of serialisation.
3. CSP classifies impact on an injection; it does not make an injection safe.

## 6. What this revision cannot claim

- That any of this improves discovery on a live program. It has never been tested on one.
- That the evidence schema works. No record has ever satisfied it.
- That either benchmark is clean. Both targets are public and in training data; recall figures
  are upper bounds, not measurements.

## 7. The position, plainly

The agent is a competent authorization and injection tester with a working evidence discipline
and a real safety boundary. It cannot reach state-changing classes, cannot emit its own evidence
format, and has never had a finding survive a program's triage.

On the objective - a valid paid finding - it is at zero. That has not changed tonight, and no
amount of revision changes it. What changed is that the numbers now say so.

## Files

36 documents in `~/bb-os/`. New in this revision: REVISION_2_3_TECHNICAL_AUDIT.md,
REVISION_2_3_CHANGELOG.md, EVIDENCE_VALIDATION_RESULTS.md, BENCHMARK_INTEGRITY_AUDIT.md,
INDEPENDENT_HOLDOUT_BENCHMARK.md, AGENT_PERFORMANCE_ASSESSMENT.md, REPORT_REVISION_2_3.md.
