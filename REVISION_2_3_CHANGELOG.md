# Revision 2.3 changelog

| # | previous rule | new rule | reason | documents |
|---|---|---|---|---|
| 1 | a nonexistent-id control could separate "not yours" from "does not exist" and thereby support safety | the random-id arm is recorded as "no oracle"; safety is never concluded from it | identical responses prove only the absence of an enumeration oracle | VULNERABILITY_METHODOLOGIES |
| 2 | six mandatory conditions before an upload could be a finding | an evidence checklist; failing items lower the confidence label rather than forbidding the finding | the rigid rule excluded valid scenarios | VULNERABILITY_METHODOLOGIES |
| 3 | "only one request succeeded" implies serialisation | idempotency is a property of the operation, not evidence of a serialisation control; require a before/after state check | conflated two different mechanisms | VULNERABILITY_METHODOLOGIES |
| 4 | a status/length/timing difference "proves the server fetched something" | behavioural signal only; four separate claims with separate evidence | contradicted the evidence table in the same file | VULNERABILITY_METHODOLOGIES |
| 5 | confirmed requires "no surviving alternative explanation" | confirmed requires no *plausible material* alternative, with residual uncertainty recorded | the absolute standard was unachievable and unverifiable | EVIDENCE_ENGINEERING |
| 6 | CSP presence determines whether an XSS is reportable | CSP is a mitigating factor affecting impact; injection and execution are classified separately | CSP does not make unsafe injection safe | VULNERABILITY_METHODOLOGIES |
| 7 | XXE requires reflected file contents | in-band, error-based and side-effect are three evidence paths | excluded legitimate impact channels | VULNERABILITY_METHODOLOGIES |

Added: REVISION_2_3_TECHNICAL_AUDIT.md, REVISION_2_3_CHANGELOG.md,
EVIDENCE_VALIDATION_RESULTS.md, BENCHMARK_INTEGRITY_AUDIT.md, INDEPENDENT_HOLDOUT_BENCHMARK.md,
AGENT_PERFORMANCE_ASSESSMENT.md.

Preserved unchanged: all earlier revisions, all earlier benchmark results, and the original
benchmark records including their schema failures.
