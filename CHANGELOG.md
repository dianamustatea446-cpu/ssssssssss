# Revision history

## rev 2.2.1 - 2026-12-30

Rules converted into executable checks. Added `code/rules.py` (schema, SSRF caps, coverage
states, grades, metrics, validator) and `code/regression_tests.py` (12 checks, 12 pass).
Corrected three more defects found by running them: the SSRF differential bullet still
contradicted the evidence table; evidence completeness was 3/25 not 8/25; the 0-4 weighting was
withdrawn for qualitative grades. Added EVIDENCE_SCHEMA_VALIDATION, REGRESSION_TEST_RESULTS,
BENCHMARK_CONFUSION_MATRIX, INDEPENDENT_BENCHMARK_PLAN. The independent benchmark is planned and
**not executed**.

## rev 2.2 - 2026-12-30

Technical integrity audit. Two published figures were wrong and are corrected: the benchmark's
"5/5 false positives" (four traps exist; precision 0.56, not 0.50) and the evidence-completeness
claim of 22/22 (8 of 25 fields present). SSRF, JWT, XXE, upload and race-condition methods
rewritten. Remaining same-session requirements removed. Family coverage downgraded from proof to
inference. Weighting given a reproducible rubric. Blind benchmark designed and executed against
an independently authored target: 5 of 7 documented classes found, 0 false positives, 1 false
negative recorded.

## rev 2.1.1 - 2026-12-30

Benchmark extended to 13 cases across five categories and executed. Added BENCHMARK_RESULTS.md
and REGRESSION_CHECKLIST.md. Measured: rev-1 rules raise 5/5 traps, precision 0.50; rev-2.1
raises 0/5, precision 1.00, both find 5/5 true positives in 22 requests. Out-of-band cases not
executed - no channel available.

## rev 2.1 - 2026-12-30

Consistency audit across all fifteen documents, and a validation design.

Changed:
- One unified control standard: isolation, state-equivalence, channel-equivalence,
  attribution. Session identity is a mechanism, not a requirement. Identity and session
  defined separately. Confidence labels restated so they follow the standard.
- Three-surface model: documented, discovered, authorised. A route is testable only in all
  three. The OpenAPI spec is the documented surface, not the surface.
- Prioritisation made ordinal, with side-effect, scope and detection gates applied *before*
  scoring rather than as discounts. No multi-factor product presented as a probability.
- Family coverage now requires four conditions: same decision point, same deny signature, two
  representatives differing in method or resource, and no structural shape difference.
  Outliers are recorded as untested.
- SSRF evidence table: what each channel can and cannot establish. Timing never confirms.
- Contradictory evidence weighted by independence, reliability, reproducibility and surviving
  alternatives, instead of counted.
- Corrections to IDOR, JWT, XSS, XXE, authentication and file upload; the
  vulnerability / mitigation / accepted-design distinction stated explicitly.
- Checklist items now cite the document that defines them; a missing vendor document is a
  recorded limitation, not a failure.

Added: REVISION_2_1_AUDIT.md, BENCHMARK_DESIGN.md, DOCUMENT_MAP.md, CHANGELOG.md.

First benchmark run executed against a purpose-built local lab, seven cases, two rule sets.
Rev 1 naive: precision 0.40, raised all three false-positive traps. Rev 2.1: precision 1.00,
raised none, and labelled the inconclusive case correctly. Both found both true positives in
14 requests. Limitation recorded: the lab and the tests share an author, so this measures rule
discrimination, not general accuracy. Out-of-band cases not executed - no channel available.

## rev 2 - 2026-12-30

Critical review of rev 1 and corrections. Eight flaws found and fixed; the review is kept as
CRITICAL_REVIEW.md rather than deleted, because the corrections are only meaningful alongside
the errors they fix.

Added: CRITICAL_REVIEW.md, HYPOTHESIS_ENGINE.md, CONTROL_FRAMEWORK.md, COVERAGE_MODEL.md,
INTELLIGENCE_LOOP.md.

## rev 1 - 2026-12-30

First version: ten documents covering the cycle, capability routing, per-class methods,
authorization, business logic, evidence, false positives, memory, checklist, gaps.
