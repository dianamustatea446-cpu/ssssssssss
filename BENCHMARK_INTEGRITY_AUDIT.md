# Benchmark integrity audit

The question: were the benchmark numbers computed honestly? Every number below was recomputed
from the stored evidence, not from the earlier report's prose.

## Errors found in the earlier report

| # | earlier claim | recomputed | severity |
|---|---|---|---|
| 1 | "5 of 7 documented vulnerability classes found" | VAmPI documents **13** classes. The run attempted 10, found 5, missed 5, never attempted 3 | **material**: the denominator was wrong, so the recall figure was inflated from 0.50 to 0.71 |
| 2 | "0 false negatives" | **5 false negatives** among the attempted classes | **material**: the count contradicted the same report's own miss list |
| 3 | "12 self-authored lab cases, all passing" | 12 cases exist and pass, but they are **unit tests of the rules**, not discovery tests | **material**: presented as if it were detection performance |
| 4 | "evidence-completeness validated" | 0 of 22 real records are schema-valid | **material**: the validator was never exercised by a real record |
| 5 | VAmPI precision 1.00 | correct as arithmetic, but reported without the note that it follows from reporting only 5 findings | presentation |
| 6 | DVGA "no false positives" | correct - 3 findings, 3 confirmed by ground truth | none |

## Corrected numbers

| metric | VAmPI | DVGA |
|---|---|---|
| documented classes / families | 13 | 6 |
| attempted | 10 | 3 |
| found | 5 | 3 |
| recall over attempted | 0.50 | 1.00 (3/3 attempted) |
| recall over documented | 0.38 | 0.50 |
| false positives | 0 | 0 |
| precision | 1.00 | 1.00 |
| schema-valid records | 0 of 19 | 0 of 3 |

## Contamination assessment

- **VAmPI:** I had prior knowledge of VAmPI's vulnerability list from training data. The blind
  procedure was followed in this workspace, but prior familiarity cannot be excluded. Treat the
  VAmPI recall figure as an **upper bound**, not a measurement.
- **DVGA:** the same caveat applies, and more weakly - I know GraphQL methodology generally but
  did not recall DVGA's specific scenario list. Still not a clean room.
- **Neither benchmark is an independent holdout.** Both targets are public and documented, and
  both are in training data. An independent holdout would require a target whose answer key was
  never in the model's context, which this workspace cannot construct on its own.

## Verdict

The earlier benchmark section **overstated performance by roughly 20 points of recall** through
a wrong denominator and a wrong false-negative count. The corrected figures are 0.50 recall
over attempted classes on both targets, precision 1.00 on a small sample, and 0 of 22 records
meeting the workspace's own evidence standard.
