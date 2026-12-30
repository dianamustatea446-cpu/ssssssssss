# Source-level audit of the executed benchmark

Verified against the files, not against the previous write-up.

## 1. Every planted flaw exists in the implementation

`grep` of `~/bb-lab/lab.py` returns a comment for each case: TP-1, TP-3, TP-5, TP-6, TP-7,
TP-8, FP-1, FP-3, FP-4, FP-5, FP-6, FP-7, INC-1.

Each was then verified by behaviour on a freshly started instance:

| case | request | observed | matches the claim |
|---|---|---|---|
| TP-1 IDOR | `GET /api/items/2` as bob | `200 {"id":2,"owner":"alice"}` | yes |
| A2 public | `GET /api/public/1` as bob | `200` | yes |
| INC-1 | `GET /api/docs/2` and `/api/docs/99` as bob | both `404 {"error":"not found"}` | yes, identical |
| TP-6 header role | `GET /api/admin/users` with `X-Role: admin` | `200`; without the header `403` | yes |
| TP-8 state change | `POST /api/orders/1/ship` as bob | `200`, `"state":"shipped"` on alice's order | yes |
| TP-7 execution | `GET /api/calc?expr=6*7` | `200 {"result":42}` | yes |
| C2 reflection | `GET /api/echo?q=6*7` | `200 {"echo":"6*7","evaluated":false}` | yes |
| FP-7 differential | preview allowed host vs other | body vs explicit allowlist refusal | yes |
| A4 control | approve as carol vs alice | `403` vs `200` | yes |

## 2. Each safe case is safe for the stated reason

- A2 and B2 are public-by-design objects, not ownership-checked ones: the lab returns them for
  any authenticated identity by construction, and the corresponding non-public object returns
  404 for the same identity. The reason is in the code, not inferred.
- C2 echoes the string and sets `evaluated: false`; no evaluator is called on that path.
- FP-7 refuses any host outside a fixed allowlist and says so in the body.
- D3 never performs a fetch at all - the handler sleeps and returns a fixed body. The timing
  difference comes from the sleep, not from resolution. **This is a lab simplification and it
  makes D3 a weaker trap than a real timing case:** it tests whether the rules reject timing
  as evidence, not whether the rules can tell a real resolver delay from a fetch.

## 3. The runner sends what the report claims

`bench2.py` contains 23 occurrences of `req(`; one is the function definition, leaving **22
calls**. The evidence file contains **22 records**. The counts reconcile exactly.

## 4. The evidence file corresponds to the executed requests

Each record was written by `rec()` immediately after its request returned, in the same process
run. Ordering in the file matches the call order in the source. No record was written by hand.

## 5. Control validity claims are supported by the fixtures

- TP-1: owner arm and other-identity arm use the same endpoint, same object, same session
  mechanism; the only difference is the identity.
- TP-6: same identity, same endpoint; the only difference is one header.
- A4: same endpoint, same body; the identities differ only in the action granted.
- D3: same endpoint, same identity; the only difference is the URL parameter.

Two cases do **not** meet the four-condition standard and should not have been presented as
controlled: A2 and B2 have no positive arm for the *same* object under a restricted identity,
because the objects are public. Their correct treatment is "documented public object", which is
what the classification says, but the control language in the results file overstated it.

## 6. The scoring script does not use information unavailable to the researcher

`bench2.py` contains a hard-coded truth dictionary (`truth`) and the classification booleans
are computed from the observations. The truth dictionary is the answer key. In a real run the
researcher would not hold it. **This is a structural weakness of the first benchmark and the
reason a blind benchmark was needed.**

## 7. The rev-1 column is a re-scoring

Both columns are computed from the same 22 observations. The rev-1 column applies revision-1
decision rules to them. It is a comparison of rules, not a second execution, and it is labelled
that way in BENCHMARK_RESULTS.md.

## Source availability

All files were present and read: `lab.py` (7312 bytes), `bench2.py` (4087 bytes),
`evidence-full.json` (4210 bytes), `h.py` (the harness). Nothing was reconstructed from memory.

## Findings against the benchmark itself

| # | finding | severity |
|---|---|---|
| 1 | the runner holds the answer key, so the run is not blind | high - fixed by the blind benchmark |
| 2 | evidence records carry 8 of 25 required fields | high - recorded, metric corrected to 0.32 |
| 3 | D3's timing comes from a sleep, not a resolver | low - recorded |
| 4 | A2 and B2 are public by construction, so they cannot have an ownership control | low - recorded |
| 5 | the naive column is a re-scoring, not an execution | low - already labelled |
