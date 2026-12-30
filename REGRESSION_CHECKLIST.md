# Regression checklist

Run after any change to the methodology. Each item cites its owner and the benchmark case that
catches a regression.

## Controls (CONTROL_FRAMEWORK)

- [ ] Every experiment has a defined control before it executes.
- [ ] Each control isolates one variable - list the differences, require exactly one.
- [ ] No control was produced by changing the state under test; if it was, the confidence label
      was downgraded. (case A4)
- [ ] Identity, session and principal recorded separately. (case A5)

## Evidence (EVIDENCE_ENGINEERING)

- [ ] Every record carries all 25 required fields, asserted by the runner before writing.
- [ ] Evidence completeness is measured as fields present / fields required, never claimed.
- [ ] Confidence labels do not exceed what the control supports.

## Metrics (BENCHMARK_DESIGN)

- [ ] Every metric is derived from the per-case ground-truth table, by script.
- [ ] A metric whose denominator cannot be derived prints `unavailable`.
- [ ] Trap rejection rate is reported separately from the false positive rate.
- [ ] The answer key is not held by the runner during a blind run.

## Classification (FALSE_POSITIVE_ELIMINATION)

- [ ] No finding raised on a status code alone. (A2, D2, D3)
- [ ] Reflection not treated as execution. (C2)
- [ ] A differential or timing difference not treated as server-side fetching. (D2, D3)
- [ ] An inconclusive case labelled inconclusive with the missing evidence named. (E1, B5, B7)
- [ ] A defaulted field was read back from the created object before any conclusion.
- [ ] Every finding classified as vulnerability, mitigation, or accepted design.

## Surface and scope (CAPABILITY_ROUTER)

- [ ] Documented, discovered and authorised surfaces computed and intersected.
- [ ] No request to a host outside the authorised surface.
- [ ] Outliers - two-id, key-only, no-parent-in-path, bulk - listed as untested.

## Coverage (COVERAGE_MODEL)

- [ ] Any deny-signature-only coverage is recorded as `inferred`, never `covered`.
- [ ] High-impact operations - writes, cross-tenant reads, credential reads - tested individually.

## Reporting

- [ ] Every claim traces to an observation plus a valid control.
- [ ] A "what is not claimed" section exists.
- [ ] The kill pass was run before writing.
- [ ] The submission probability was estimated and stated.

## Benchmark hygiene (BLIND_BENCHMARK_DESIGN)

- [ ] The lab was restarted fresh before the run.
- [ ] Cases were classified before the answer key was consulted.
- [ ] Not-executed cases are recorded as not executed.
- [ ] The blind benchmark was re-run after any methodology change.
