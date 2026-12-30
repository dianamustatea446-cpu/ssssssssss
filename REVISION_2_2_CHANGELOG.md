# Revision 2.2 changelog

## What was wrong and why it mattered

1. **The benchmark metric was invented.** "5/5 false positives" counted a negative control as a
   trap. Corrected to 4 traps; precision 0.56, not 0.50. Mattered because the document was
   measuring itself without a control.
2. **Evidence completeness was claimed, not measured.** 8 of 25 fields present. Corrected to
   0.32 and recorded as a gap.
3. **SSRF statements contradicted each other** within one document. Replaced with four distinct
   claims and their required evidence.
4. **The JWT experiment could not test what it claimed** - a mutated claim invalidates the
   signature first. Replaced with four separate experiments.
5. **XXE conflated a vulnerable app with a hardened parser.** Four-way classification added.
6. **File upload treated a content type as proof of execution.** Six conditions added.
7. **Race conditions had no synchronisation or state check.** Three requirements added.
8. **Two same-session requirements survived the 2.1 pass.** Removed; principal defined.
9. **Deny signature was treated as proof of a shared check.** Downgraded to an inference with
   supporting evidence required.
10. **Weighting was described but not defined.** Rubric added with three worked cases; the
    ordinal/numeric conflict resolved by renaming the numeric score to a priority band.
11. **A worked example was internally impossible** (refuted outcome with partial confidence).
    Replaced with two consistent records.
12. **The regression checklist carried obsolete rules.** Rebuilt against current owners.

## Documents changed

| document | change |
|---|---|
| REVISION_2_2_AUDIT.md | new - the audit above in full |
| BENCHMARK_SOURCE_AUDIT.md | new - source-level verification of the first benchmark |
| BLIND_BENCHMARK_DESIGN.md | new |
| BLIND_BENCHMARK_RESULTS.md | new - executed, not designed |
| REVISION_2_2_CHANGELOG.md | new |
| BENCHMARK_RESULTS.md | metrics recomputed, evidence completeness corrected |
| VULNERABILITY_METHODOLOGIES.md | SSRF, JWT, XXE, upload, race |
| COVERAGE_MODEL.md | deny signature downgraded; priority band renamed |
| HYPOTHESIS_ENGINE.md | weighting rubric |
| EVIDENCE_ENGINEERING.md | worked example replaced |
| FALSE_POSITIVE_ELIMINATION.md | same-session requirement removed |
| RESEARCH_CHECKLIST.md | rebuilt |
| DOCUMENT_MAP.md | updated |

## What can catch a regression

| change | catching test |
|---|---|
| metric arithmetic | `bench2.py` must print the ground-truth table; any underivable metric prints `unavailable` |
| evidence completeness | runner asserts all 25 fields before writing |
| SSRF claim inflation | D2 and D3 must classify as negative and inconclusive |
| blind capability | the blind benchmark must be re-run after any methodology change |
| family inference | the ledger must mark any deny-signature-only coverage as `inferred`, never `covered` |
