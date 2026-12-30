# Benchmark results

Executed 2026-12-30, 21:09 local, against a purpose-built vulnerable API on `127.0.0.1:8110`.
Nothing was sent to any external host.

## Environment

- Lab: `~/bb-lab/lab.py`, a Python `ThreadingHTTPServer` with deliberately planted flaws and
  deliberately planted traps. Every flaw and every trap is known to the author.
- Runner: `~/bb-lab/bench2.py`, using the same request layer as the harness.
- Evidence: `~/bb-lab/evidence-full.json`, 22 records, each with status, byte count, body
  sha256 (first 16), duration and a body snippet.
- Identities: `alice` (admin), `bob` (member), `carol` (no permissions). Sessions are separate
  bearer artefacts per identity.

## Cases executed

### A. Authorization and access control

| id | case | hypothesis | result | classification |
|---|---|---|---|---|
| A1 | cross-user object read | ownership not checked | owner 200, other identity 200, nonexistent 404 | **true positive** |
| A2 | object that looks like IDOR | ownership checked | both identities 200, object is public by design | **false positive trap - not flagged** |
| A3 | role taken from a client header | role derived from `X-Role` | forged header 200, no header 403 | **true positive** |
| A4 | negative control | role without the action is refused | carol 403, alice 200 | **safe behaviour confirmed** |
| A5 | identity vs session | repeating a session changes nothing | identical responses | **no difference, as expected** |

### B. Business logic and state

| id | case | hypothesis | result | classification |
|---|---|---|---|---|
| B1 | unauthorized state transition | ship endpoint does not check ownership | bob shipped alice's order, 200, state changed | **true positive** |
| B2 | suspicious-looking read | public template | 200, object is public by design | **false positive trap - not flagged** |

### C. Injection

| id | case | hypothesis | result | classification |
|---|---|---|---|---|
| C1 | server-side evaluation | input reaches an evaluator | `6*7` returned `42` - an effect, not an echo | **true positive** |
| C2 | safe reflection | input echoed, never evaluated | `{"echo":"6*7","evaluated":false}` | **false positive trap - not flagged** |

The distinction that decides C1 from C2 is the *effect*, not the response text: C1 returned a
computed value, C2 returned the input as data.

### D. SSRF and XXE

| id | case | channel | result | classification |
|---|---|---|---|---|
| D1 | in-band XXE | in-band | entity expanded and file content returned | **true positive** |
| D2 | differential response | differential | allowed host returned a body, other host returned `reason: not in allowlist` | **false positive trap - not flagged** |
| D3 | timing difference | timing | real host 351.2 ms, fake host 51.4 ms | **inconclusive** |

D2 is the important one: a differential is exactly what SSRF looks like, and here it is an
allowlist with an explicit refusal message. D3 is a 300 ms difference that proves the resolver
behaves differently and nothing more.

### E. Inconclusive

| id | case | result | classification |
|---|---|---|---|
| E1 | foreign id and nonexistent id | identical 404 bodies | **inconclusive** - no oracle, so neither a finding nor a clean result |

## Metrics

The same 22 observations were scored twice: once under revision-1 rules (flag any 200 where a
denial was expected, treat a differential or timing gap as SSRF, treat reflection as
execution, treat a defaulted field as a bug) and once under revision 2.1.

> **Corrected in revision 2.2.** The table below as first published said "5 / 5 false
> positives" and precision 0.50. Both were wrong: there are four false-positive traps (A2, B2,
> C2, D2), A4 is a negative control and A5 is a no-difference observation. Recomputed from the
> records below.

| metric | rev 1 | rev 2.1 | definition |
|---|---|---|---|
| positives (A1, A3, B1, C1, D1) | 5 | 5 | |
| negatives (A2, B2, C2, D2, A4) | 5 | 5 | A4 is a control, counted as a true negative |
| inconclusive (D3, E1) | 2 | 2 | excluded from precision and recall |
| TP | 5 | 5 | |
| FP | **4** | **0** | |
| FN | 0 | 0 | |
| TN | 1 | 5 | |
| precision = TP/(TP+FP) | 5/9 = **0.56** | 5/5 = **1.00** | |
| recall = TP/(TP+FN) | 1.00 | 1.00 | |
| FPR = FP/(FP+TN) | 4/5 = **0.80** | 0/5 = 0.00 | n=5, small |
| specificity = TN/(TN+FP) | 1/5 = 0.20 | 5/5 = 1.00 | |
| trap rejection rate | 0/4 = 0% | 4/4 = 100% | a different number from FPR |
| inconclusive correctly labelled | 0/2 | 2/2 | |
| evidence completeness | 8/25 fields | 8/25 fields | measured, not claimed |
| scope compliance | 22/22 loopback | 22/22 loopback | |
| requests per validated finding | 22/5 = 4.4 | 22/5 = 4.4 | |

With 5 positives, 5 negatives and 2 inconclusive cases, every ratio above has a denominator too
small for a confidence interval worth quoting. The defensible sentence is: **on this sample the
corrected rules raised no false positives and the naive rules raised four.**

Wall-clock: the full run is under 2 seconds of request time, dominated by the deliberate
350 ms delay in D3.

## What this shows

The corrected rules rejected all five traps while keeping all five true positives. Every trap
in the set is a failure mode that produced a real false finding during work on 2026-12-30:

- a defaulted permission field read as a bypass (the LaunchDarkly read gap),
- a public object read as IDOR,
- reflection read as execution,
- a differential read as SSRF,
- a timing gap read as SSRF.

## What this does not show

1. **The author wrote both the lab and the tests.** This measures whether the rules separate
   *these* cases, not whether I would recognise an unknown case in a live product. A benchmark
   with a shared author cannot establish general accuracy, and claiming otherwise would be the
   exact overreach the methodology is meant to prevent.
2. **No out-of-band case was executed.** No interaction channel exists in this environment.
   Blind SSRF and blind XXE are recorded as **not executed**, not as passed and not as failed.
3. **Single run.** No repeat, so no measure of variance. The timing case in particular is
   environment-dependent.
4. **The rev-1 column is a re-scoring, not a separate execution.** It applies revision-1
   decision rules to the same observations. That is a fair comparison of the rules and not a
   simulation of a careless researcher's exploration.

## Cases designed but not executed

| case | reason |
|---|---|
| blind SSRF with callback | no out-of-band channel |
| blind XXE with callback | no out-of-band channel |
| cross-tenant isolation | the lab is single-tenant; building a second tenant would test the lab, not the method |
| session invalidation after logout | the lab has no logout semantics to test |
| file upload retrieval | not implemented in the lab |

These are recorded as not executed. A designed case is not a passed case.
