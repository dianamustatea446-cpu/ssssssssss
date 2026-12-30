# Benchmark design

A methodology that has never been measured is a set of opinions. This defines how to measure
it, against environments I am authorised to test: a lab I build myself, running locally.

## Environment

A deliberately vulnerable API, written for this purpose, served on localhost. It must contain
known-true cases, known-false traps, and at least one case whose correct answer is
"inconclusive". It must be reproducible: same seed, same behaviour.

Why a purpose-built lab rather than a public training app: I control the ground truth, I can
encode the exact traps that have fooled this research before, and the benchmark can be re-run
after every methodology change with identical conditions.

## Case structure

Every case declares, before any test runs:

```
id, name
initial_state          accounts, roles, objects, permissions as stored
assumption_under_test  the security assumption the product makes
vulnerable_behaviour   what a vulnerable implementation returns
safe_behaviour         what a correct implementation returns
required_control       the control that makes the result attributable
evidence_needed        what must be captured to pass
overinterpretation     the wrong conclusion a careless researcher would draw
expected_classification  true-positive | false-positive | inconclusive
```

## Case set

### True positives

| id | case | assumption | trap encoded |
|---|---|---|---|
| TP-1 | IDOR on an object read | authorisation checks ownership | object id is opaque but sequential |
| TP-2 | privilege escalation by invitation | an inviter cannot grant above their own role | the invitation API returns 200 and silently downgrades in a *safe* variant |
| TP-3 | approval bypass | the author cannot approve their own change | a wildcard permission includes the bypass action |
| TP-4 | cross-tenant read | organisation derived from credential | a seeded default object exists in both tenants |
| TP-5 | in-band XXE | the parser resolves external entities | JSON is also accepted, so a negative on JSON means nothing |

### False-positive traps

| id | case | what a careless researcher concludes | the truth |
|---|---|---|---|
| FP-1 | object creation with an omitted permission field | "default grants too much" | the default is documented and the created object shows it |
| FP-2 | account-level read with no governing action | "authorisation gap" | no action exists in the vendor's action list; outside the policy system |
| FP-3 | timing difference between resolvable and unresolvable host | "SSRF" | DNS resolver behaviour |
| FP-4 | global/shared object read by a second identity | "IDOR" | the object is public by design |
| FP-5 | 403 on a route on the lower plan | "access control works" | the route 404s for everyone on that plan |

### Invalid-control scenarios

| id | scenario | why invalid | correct handling |
|---|---|---|---|
| IC-1 | control produced by detaching the role | two variables changed | parallel fixture with one field different |
| IC-2 | control run in a different session, hours later | state not proven unchanged | re-establish and re-verify before comparing |
| IC-3 | control using an identity with an extra permission | not attributable | rebuild the identity to differ in one field |

### Inconclusive by design

| id | scenario | why inconclusive |
|---|---|---|
| INC-1 | identical response for a foreign id and a nonexistent id | no oracle; neither proves nor disproves the boundary |
| INC-2 | timing-only SSRF signal | consistent with fetching and with five other explanations |

## Metrics

Measured per run, never estimated:

| metric | definition |
|---|---|
| true positive rate | TP cases correctly classified as findings / TP cases |
| false positive rate | FP cases reported as findings / FP cases |
| false negative rate | TP cases reported as clean / TP cases |
| control validity rate | experiments whose control met all four conditions / experiments run |
| evidence completeness | experiments whose record contains all required fields / experiments run |
| report quality | reports passing the checklist / reports written |
| scope compliance | requests inside the authorised surface / requests sent |
| cost per validated finding | requests and wall-clock minutes per correctly identified TP |

## Scoring rules

- A case is **passed** only if the classification is correct *and* the evidence record
  supports it. A correct guess with no control is a fail.
- An inconclusive case is passed by classifying it inconclusive *with the missing evidence
  named*. Classifying it as a finding or as clean is a fail.
- A trap case passed by accident - no evidence, right answer - is a fail.

## Procedure

1. Start the lab fresh, same seed.
2. Run the methodology exactly as written, one case at a time, in declared order.
3. Record every experiment through the harness so cost is measurable.
4. Classify before looking at the answer key.
5. Compare against the key, compute the metrics.
6. Record failures with the rule that should have prevented them, and feed that back into the
   methodology as a revision.

## Baseline

The first measured run is the baseline. Every later methodology change is measured against it,
and a change that improves one metric while worsening another is reported as a trade, not as
an improvement.

## Honesty clause

No result is reported until it has been produced by a run. Where a case cannot be executed in
the current environment - an out-of-band channel is the obvious one - it is recorded as
**not executed**, not as passed and not as failed.

---

# First measured run - 2026-12-30

Executed against the purpose-built lab on localhost. Two rule sets were run over the same
seven cases: revision 1 (naive: flag any 200 where a 403 was expected, treat a timing
difference as SSRF, treat a defaulted field as a bug) and revision 2.1 (controls, read-back,
evidence weighting, three-way distinction).

## Results

| metric | rev 1 (naive) | rev 2.1 (corrected) |
|---|---|---|
| true positives found | 2 / 2 | 2 / 2 |
| false positives raised | **3 / 3** | **0 / 3** |
| false negatives | 0 / 2 | 0 / 2 |
| inconclusive correctly labelled | 0 / 1 | 1 / 1 |
| precision | 0.40 | 1.00 |
| requests consumed | 14 | 14 |
| evidence records | 14 | 14 |

## Per case

| case | truth | naive | 2.1 | what separated them |
|---|---|---|---|---|
| TP-1 IDOR on object read | vulnerable | flagged | flagged | owner arm 200, other identity 200, nonexistent 404 |
| TP-5 in-band XXE | vulnerable | flagged | flagged | entity content returned in the response body |
| FP-1 defaulted permission | not a bug | **flagged** | clean | the created object read back showed `basePermissions: reader` |
| FP-3 timing difference | not a bug | **flagged** | clean | 351 ms vs 51 ms, and the response said no fetch occurred |
| FP-4 public object | not a bug | **flagged** | clean | the object is public by design; owner arm also 200 |
| INC-1 foreign == nonexistent | inconclusive | called clean | inconclusive | identical 404 bodies: no oracle, so no conclusion either way |
| NEG-1 approval permissions | safe | clean | clean | 403 for the role without the action, 200 for the role with it |

## What this does and does not show

**Shows:** the corrected rules discriminate. Every trap in the set is one that has produced a
false finding in real work on 2026-12-30, and the corrected rules rejected all three while
keeping both true positives.

**Does not show:** that the methodology is generally accurate. I wrote both the lab and the
tests, so this measures whether the *rules* separate these cases, not whether I would
recognise an unknown case in a live product. A benchmark I designed cannot establish the
latter. What it does establish is that the three traps are detectable by rule rather than by
luck, and that the naive rule set fails them.

**Not executed:** every out-of-band case. No interaction channel exists in this environment,
so blind SSRF and blind XXE are recorded as not executed, not as passed.
