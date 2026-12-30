# Regression test results

Suite: `~/bb-os/code/regression_tests.py`, 12 checks, executed 2026-12-30 21:28.

```
PASS  01  contradictory record is rejected
PASS  02  missing evidence fields detected
PASS  03  timing alone supports no SSRF claim
PASS  04  status difference alone supports no SSRF claim
PASS  05  inferred-shared-check is not counted as tested
PASS  06  invalid control yields unusable evidence
PASS  07  a mutated unsigned token supports only signature checking
PASS  08  upload success alone is not a finding
PASS  09  missing OOB channel records a limitation, not a failure
PASS  10  not-executed cases excluded from the negative denominator
PASS  11  correlated observations do not raise the grade
PASS  12  scope-gated experiment is not enqueued

12 passed, 0 failed, 12 checks
```

## What each check protects

| check | rule | owner |
|---|---|---|
| 01 | a record may not carry a non-vulnerability outcome with a positive confidence | EVIDENCE_ENGINEERING |
| 02 | all 25 fields required; missing fields detected | EVIDENCE_ENGINEERING |
| 03 | timing never confirms SSRF | VULNERABILITY_METHODOLOGIES |
| 04 | status difference alone never confirms SSRF | VULNERABILITY_METHODOLOGIES |
| 05 | `inferred-shared-check` is not `individually-tested` | COVERAGE_MODEL |
| 06 | an invalid control yields unusable evidence | CONTROL_FRAMEWORK |
| 07 | a mutated unsigned token supports only "signature checked" | VULNERABILITY_METHODOLOGIES |
| 08 | upload success alone is not a finding | VULNERABILITY_METHODOLOGIES |
| 09 | a missing OOB channel is a limitation, not a failed test | CAPABILITY_GAPS |
| 10 | not-executed cases stay out of the negative denominator | BENCHMARK_DESIGN |
| 11 | correlated observations do not raise the grade | HYPOTHESIS_ENGINE |
| 12 | scope-gated experiments are not enqueued | HYPOTHESIS_ENGINE |

## What these tests do not prove

They test `rules.py`, which I wrote in the same session as the tests. This is the same
author-dependency that limits both benchmarks: the suite proves that the rules *as encoded*
behave as specified, and that a future edit which breaks them fails a check. It does not prove
the rules are the right rules, and it does not prove I apply them under pressure.

The suite's real value is regression: if someone later re-adds a "timing confirms SSRF" path or
counts inferred coverage as tested, a check fails.

## Checks defined but not implemented

| # | check | why not |
|---|---|---|
| 13 | the evidence runner asserts all 25 fields and aborts on a miss | requires rewriting `bench2.py`; specified, not done |
| 14 | a blind run's answer key is not readable by the process doing the classification | no process isolation available in this environment |
| 15 | metric computation refuses a denominator it cannot derive | implemented in `rules.metrics` (returns `unavailable`), but not yet exercised by a failing case |

## Manual review requirements

Two rules cannot be automated and stay manual, recorded in REGRESSION_CHECKLIST.md:

- whether the single variable under test was genuinely isolated (a human must list the
  differences);
- whether an architectural inference is supported by evidence or by wishful thinking.
