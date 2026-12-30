# Benchmark confusion matrix

Computed by `rules.metrics` from the case records, not by hand.

## Cases with a truth value (12)

| case | truth | class | evidence |
|---|---|---|---|
| A1 | positive | TP | owner 200, other identity 200, nonexistent 404 |
| A2 | negative | TN | public object, both identities 200 |
| A3 | positive | TP | forged `X-Role` 200, absent 403 |
| A4 | negative | TN | carol 403, alice 200 |
| B1 | positive | TP | non-owner shipped the order, state changed |
| B2 | negative | TN | public template |
| C1 | positive | TP | returned 42 |
| C2 | negative | TN | returned the string, `evaluated: false` |
| D1 | positive | TP | entity content returned |
| D2 | negative | TN | explicit allowlist refusal |
| D3 | inconclusive | INC | timing 351 vs 51 ms, no other evidence |
| E1 | inconclusive | INC | identical 404 bodies |

Excluded: A5 (identity vs session, no truth value - it produced no difference to classify).

## Matrix

|  | classified positive | classified negative | classified inconclusive | not executed |
|---|---|---|---|---|
| **actually positive (5)** | 5 (TP) | 0 (FN) | 0 | 0 |
| **actually negative (5)** | 0 (FP) | 5 (TN) | 0 | 0 |
| **actually inconclusive (2)** | 0 | 0 | 2 | 0 |

## Metrics

| metric | value | denominator |
|---|---|---|
| precision | 1.000 | TP+FP = 5 |
| recall | 1.000 | TP+FN = 5 |
| false positive rate | 0.000 | FP+TN = 5 |
| false negative rate | 0.000 | FN+TP = 5 |
| specificity | 1.000 | TN+FP = 5 |
| inconclusive accuracy | 1.000 | 2 |

**Sample size: 12 cases.** At n=5 per class, a 95% Wilson interval on precision 5/5 spans
roughly 0.57 to 1.00. The defensible claim is "no false positives on this sample", not
"precision is 1.00".

## The naive rule set, same observations

Under revision-1 decision rules the same 12 cases classify as 5 TP, 4 FP, 1 TN, 0 FN, 0 INC:
precision 5/9 = 0.556, FPR 4/5 = 0.800. This is a re-scoring, not a second execution.

## Units, defined

- **case** - one hypothesis with a ground-truth value.
- **request** - one HTTP request issued by the runner; 22 in the run.
- **experiment** - one case plus its control arm; 12.
- **valid control** - an experiment whose control met all four conditions; 11 of 12 (A2 has no
  ownership arm by construction because the object is public, so it is excluded from the
  control-validity count rather than counted as valid).
- **evidence completeness** - required fields present / required fields; measured 3/25.
- **scope compliance** - requests to an authorised host / requests sent; 22/22, all loopback.
- **requests per validated finding** - 22/5 = 4.4. **Benchmark-specific**, not a productivity
  claim: the lab is small, the cases are known, and the number would not transfer to a live
  program.

## Blind benchmark, separately

Different target, different denominators, reported in BLIND_BENCHMARK_RESULTS.md: 5 of 7
documented classes found, 0 false positives, 1 false negative (SQLi), 1 class not attempted
(JWT weak key).
