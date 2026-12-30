# Evidence validation results

Two independent test sets: a constructed suite with known expected answers, and 22 real
records from the workspace's own benchmarks.

## 1. Constructed suite - 12 checks, 12 pass

Run with `python3 ~/bb-os/code/regression_tests.py`. These are unit tests of the rules, not of
the methodology's discovery power. They prove the validator and metric functions behave as
documented, nothing more.

| # | check | result |
|---|---|---|
| 01 | confirmed SSRF record with a callback passes | pass |
| 02 | SSRF record lacking a callback fails | pass |
| 03 | SSRF cap 1: "request sent" alone is insufficient | pass |
| 04 | SSRF cap 2: "response differs" is not proof of fetch | pass |
| 05 | coverage state must be one of the five | pass |
| 06 | confidence label must be one of the five | pass |
| 07 | coverage computed by explicit arithmetic | pass |
| 08 | confidence requires a named control | pass |
| 09 | reportable requires a reproduction | pass |
| 10 | metric returns `unavailable`, never 0, without a denominator | pass |
| 11 | evidence grade must be one of the five | pass |
| 12 | scope-gated experiment is not enqueued | pass |

## 2. Real records - 22 validated, 0 valid

| source | records | valid | pass rate | mean fields present (of 25) |
|---|---|---|---|---|
| VAmPI blind run | 7 | 0 | 0.00 | 3.29 |
| self-authored lab | 12 | 0 | 0.00 | 2.67 |
| DVGA blind run | 3 | 0 | 0.00 | 3.00 |

**Zero of 22 records are schema-valid.** The validator was written after these records, and the
records were not retro-fitted. That is the honest state: the evidence schema exists in code and
has never been exercised by a record produced by the discovery process, because the discovery
process does not yet emit it.

## 3. Confusion matrix - benchmark 1 (VAmPI), 13 documented classes

| | ground truth vulnerable | ground truth safe |
|---|---|---|
| **reported** | 5 TP | 0 FP |
| **not reported** | 5 FN | 5 TN |

Three documented classes were never attempted and are counted as neither: they are
*inconclusive*, not false negatives. On the ten that were attempted:

| metric | value |
|---|---|
| recall | 5/10 = 0.50 |
| precision | 5/5 = 1.00 |
| false-negative rate | 5/10 = 0.50 |

**This is the number that matters and it is mediocre.** Half of what was attempted and real was
found. Precision of 1.00 is a property of reporting almost nothing, not of skill.

## 4. Benchmark 2 (DVGA), 6 documented families

| metric | value |
|---|---|
| family recall | 3/6 = 0.50 |
| precision | 3/3 = 1.00 |
| not attempted, correctly excluded as destructive or availability attacks | 7 scenarios |

Same recall, same precision, on a different architecture. The consistency is the finding: the
method reliably proves authorization and injection classes it reaches, and reliably fails to
reach anything requiring a state change or a resource attack.

## 5. What the validation does not cover

- No test of the rules against a live target's *unknown* classes: every validation set had a
  known answer sheet.
- No test of the evidence runner, because it does not assert the schema (unimplemented).
- No test of the metrics with a real denominator, because no record carries one.
