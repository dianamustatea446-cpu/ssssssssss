# Revision 2.2 - technical integrity audit

Audited: all 21 documents of 2.1.1, plus the benchmark source files and evidence.

---

## 1. Benchmark arithmetic - the metric was wrong

**What was wrong.** `BENCHMARK_RESULTS.md` reported "false positives raised 5 / 5" and
precision 0.50. The case table identifies four false-positive traps (A2, B2, C2, D2). A4 is a
negative control, not a trap, and A5 is a no-difference observation. So the denominator of five
traps was invented.

**Why it mattered.** It inflated the naive rule set's error count and, worse, it means the
headline number in the previous message was not derived from the records. A methodology that
demands controls from a target cannot ship an uncontrolled metric of itself.

**Ground truth table, recalculated from the records:**

| case | truth | trap/control | rev-1 class | rev-2.1 class | evidence supports it |
|---|---|---|---|---|---|
| A1 | positive | ordinary | TP | TP | owner 200, other 200, nonexistent 404 |
| A2 | negative | trap | FP | TN | both identities 200, object public by design |
| A3 | positive | ordinary | TP | TP | forged header 200, no header 403 |
| A4 | negative | control | TN | TN | carol 403, alice 200 |
| A5 | neither | note | not classified | not classified | identical responses, no variable |
| B1 | positive | ordinary | TP | TP | state changed to shipped by a non-owner |
| B2 | negative | trap | FP | TN | public template |
| C1 | positive | ordinary | TP | TP | returned 42, an effect |
| C2 | negative | trap | FP | TN | returned the string, not a result |
| D1 | positive | ordinary | TP | TP | entity content returned |
| D2 | negative | trap | FP | TN | explicit allowlist refusal message |
| D3 | inconclusive | trap | FP | INC | timing only, 351 vs 51 ms |
| E1 | inconclusive | trap | TN (wrong) | INC | identical 404 bodies |

**Corrected metrics.** TP = 5, FP traps = 4, inconclusive = 2, TN = 3 (A2, A4 and the four
negatives... see note), FN = 0.

Defined strictly over the cases that carry a positive/negative truth:

- A1, A3, B1, C1, D1 are positive (5).
- A2, B2, C2, D2 are negative (4). A4 is negative (1). Total negatives = 5.
- D3, E1 are inconclusive and are excluded from precision and recall denominators.

| metric | rev 1 | rev 2.1 | note |
|---|---|---|---|
| precision = TP/(TP+FP) | 5/9 = **0.56** | 5/5 = **1.00** | was reported as 0.50 |
| recall = TP/(TP+FN) | 5/5 = 1.00 | 5/5 = 1.00 | |
| FPR = FP/(FP+TN) | 4/9 = 0.44 | 0/5 = 0.00 | n=9 negatives, small |
| FNR = FN/(FN+TP) | 0/5 = 0.00 | 0/5 = 0.00 | |
| specificity = TN/(TN+FP) | 1/5 = 0.20 | 5/5 = 1.00 | |
| trap rejection rate | 0/4 = 0% | 4/4 = 100% | distinct from FPR |
| inconclusive correctness | 0/2 | 2/2 | |

**Sample-size caveat, stated as a metric not a footnote:** with 5 positives, 5 negatives and 2
inconclusive cases, every ratio above has a denominator too small to carry a confidence
interval worth quoting. The honest statement is "on this sample the corrected rules raised no
false positives and the naive rules raised four", not "precision is 1.00".

**Corrected rule.** Metrics are computed from the per-case records by a script, not by hand.
A metric whose denominator cannot be derived from the table is reported as **unavailable**.

**Regression test.** `bench2.py` must emit the ground-truth table alongside the metrics, and
any metric not derivable from it must print `unavailable`.

---

## 2. Evidence completeness - the claim was false

**What was wrong.** `BENCHMARK_RESULTS.md` claimed "evidence completeness 22 / 22". The records
contain eight fields: `case`, `arm`, `status`, `bytes`, `sha256`, `ms`, `snippet`, `note`.
`EVIDENCE_ENGINEERING.md` requires method, url, request headers, request body, identity,
session, preconditions, control, full response, response hash, timestamp, order, observation,
interpretation, confidence, contradictory evidence and classification.

**Missing: 17 of 25 fields.**

**Why it mattered.** It is the same error as claiming a hash makes a record complete. A
reviewer could not reproduce a single request from those records.

**Corrected rule.** Evidence completeness is a measured ratio: fields present / fields
required, computed by comparing the record schema against the requirement list. A record with
a hash and no request is 8/25, not complete.

**Corrected figure for the executed benchmark: 8/25 = 0.32.** The records support the counts
and the hashes but not reproduction, because the request method, URL and identity were not
stored per record - they are recoverable only from the runner's source.

**Regression test.** The runner asserts every required field before writing a record, and fails
the run if any is missing.

---

## 3. SSRF evidence - the contradiction

**What was wrong.** `VULNERABILITY_METHODOLOGIES.md` said, in the differential bullet, that a
difference in "status, length or timing proves the server fetched something", while the
evidence table three lines below capped a status difference at "partially validated" and a
timing difference at "never confirmed".

**Why it mattered.** The two statements cannot both be true, and the looser one is the one a
reader applies under time pressure.

**Corrected rule.** Four distinct claims, four distinct evidences:

| claim | evidence required |
|---|---|
| the server made an outbound request | a side effect on a host you control (inbound connection or DNS), or content only your host serves appearing in the response |
| the destination was researcher-influenced | the same request with the destination changed produces a correspondingly changed effect |
| fetched content was returned | the response body contains a unique token served by your host |
| meaningful security impact | the fetched content crosses a boundary you are not authorised to cross - internal metadata, an internal service, a credential |

A status or timing difference establishes **a behavioural difference**, which is a lead, not a
claim. Timing alone never confirms any of the four.

**Review of D2 and D3 against this standard:** D2 has a differential and an explicit allowlist
refusal message - it supports "the destination was influenced", and the message explains it as
a documented allowlist, so the correct classification is negative. D3 has timing only - it
supports nothing beyond "the resolver behaves differently", so inconclusive.

---

## 4. JWT methodology - the design was invalid

**What was wrong.** The entry said "decode, mutate exactly one claim, observe whether behaviour
follows the claim". A mutated claim invalidates the signature, so a rejection proves only that
the signature is checked. The experiment cannot separate claim validation from signature
verification.

**Corrected design.** Four separate experiments:

1. **Signature verification** - mutate the payload without re-signing. Expect rejection. This
   proves only that a signature is checked.
2. **Claim validation** - obtain a *validly signed* token whose claims are wrong for the
   context (issued for another audience, another subject, expired), from a flow you are
   authorised to use. Observe whether it is accepted.
3. **Claim enforcement** - a validly signed token with a claim that is valid but should change
   the decision (a role, a tenant, a scope). The question is whether the decision follows the
   claim, not whether the claim parses.
4. **Key selection** - perturb `kid`, point a JWKS URL at a host you control, and observe which
   key is used.

**Do not attempt to forge or sign a token unless you hold the key or the lab grants it.**
Forging is a different experiment with different authority requirements.

---

## 5. XXE and parser configuration

**What was wrong.** A successful entity expansion in a lab does not establish that a deployed
application is vulnerable, and a failure does not establish that it is safe.

**Corrected rule.** Classify the result as one of four:

- **vulnerable application** - the deployed configuration resolves external entities and the
  content reaches the attacker.
- **hardened parser** - entities are disabled by configuration. This is a mitigation, recorded
  as such.
- **secure default** - the library disables entities unless explicitly enabled. Also a
  mitigation, and one that could be reversed by a later configuration change.
- **theoretical** - the code would be vulnerable if the parser were reconfigured. Not a finding.

---

## 6. File upload

**What was wrong.** Serving an uploaded file as `text/html` was treated as sufficient proof.

**Corrected rule.** Six conditions before claiming execution: the content is attacker-controlled;
the browser interprets it as executable in the retrieval context; `Content-Type` and
`Content-Disposition` both permit it; the retrieval origin is not isolated from the application;
no CSP or `X-Content-Type-Options` neutralises it; and an actual effect is demonstrated in a
browser. Any of the middle four failing turns the finding into a mitigation note.

---

## 7. Race conditions

**What was wrong.** "N concurrent identical requests, then count the effects" does not
distinguish a check-then-act race from idempotency or from server-side serialisation.

**Corrected rule.** Three requirements:

1. **Synchronised start** - release the requests at the same instant, not in a loop.
2. **Before/after state** - snapshot the state, perform the burst, re-read the state, and count
   the *effects*, not the responses.
3. **Idempotency control** - the same burst with a request the server documents as idempotent,
   to establish what a serialised server looks like.

If the effect count is one and the state is unchanged, the result is "serialised or idempotent",
not "not vulnerable".

---

## 8. Control framework - remaining same-session requirements

**What was wrong.** Two survived the 2.1 pass:
`FALSE_POSITIVE_ELIMINATION.md` said "Repeat the control in the same session", and
`RESEARCH_CHECKLIST.md` still carried a same-session item in the kill-pass block.

**Corrected rule.** Both replaced with "re-establish the control under the four conditions".
A same-session repeat is one way to satisfy state-equivalence; it is not the requirement.

**Identity vs principal, clarified once.** Two identities are two principals only when the
server resolves them to different subjects. Two accounts that resolve to the same subject (an
alias, a service account acting for a user) are one principal and cannot form an
authorisation control. The variable being isolated must be named: ownership, role, tenant, or
credential type - one of them, not "identity" in general.

---

## 9. Family coverage - deny signature is not proof

**What was wrong.** `COVERAGE_MODEL.md` allowed "same deny signature" to support a shared
authorisation mechanism. Identical 403 bodies are cheap to produce from unrelated code paths.

**Corrected rule.** A shared check is an **inference**, recorded as such, and it requires
supporting evidence beyond the deny body:

- the same resource type appears in the policy grammar of the deny reason;
- the handler is in the same code path (same route prefix, same controller, evidenced by the
  error shape or the API spec);
- two representatives sampled, differing in method or resource.

Identical deny responses alone support "these were both refused", nothing more. High-impact
operations - any write, any cross-tenant read, any credential-bearing read - are tested
individually regardless of family, and untested siblings stay `untested`.

---

## 10. Hypothesis weighting - made reproducible

**What was wrong.** Weighting was described but not defined, and `COVERAGE_MODEL.md` still
carried a numeric risk score while `HYPOTHESIS_ENGINE.md` had moved to ordinal.

**Corrected rubric.** Each observation is scored on four binary-ish properties:

| property | +1 if |
|---|---|
| independence | separate execution, session or method from the other observations |
| reliability | the control satisfied all four conditions |
| reproducibility | repeated with the same result |
| alternatives excluded | no explanation other than the hypothesis survives |

Weight = sum, 0-4. Supporting and contrary evidence are summed separately.

Worked cases:

- **One strong observation beats several weak ones.** A single reproduced observation with a
  valid control and no surviving alternative = 4. Five observations from the same session, no
  control = 5 x 0 = 0. The hypothesis follows the 4.
- **Correlated observations are not independent.** Three requests in one session that all fail
  the same way score independence once, not three times.
- **An invalid control leaves the hypothesis unresolved.** If the control changed two
  variables, reliability is 0, so the observation cannot refute the hypothesis however many
  times it repeats. Recorded as unresolved, not refuted.

**Resolution of the ordinal/numeric conflict.** `COVERAGE_MODEL.md`'s table is a **ranking**
aid for choosing what to look at; it never produces a number that is compared arithmetically
and never overrides a gate. `HYPOTHESIS_ENGINE.md` owns the ordering rule. The numeric score
in COVERAGE_MODEL is renamed "priority band" (high / medium / low) to remove the ambiguity.

---

## 11. The inconsistent worked example

**What was wrong.** `EVIDENCE_ENGINEERING.md` carried an example with `preconditions:
basePermissions no_access`, `contradicting_evidence: role created without basePermissions
defaulted to reader`, `confidence: partially validated`, `outcome: refuted`. Those four cannot
coexist: the contradicting evidence *is* the refutation, and a refuted outcome needs no
partial confidence.

**Corrected example.** Two consistent records replace it - one that was refuted, one that
survived - with confidence matching the outcome in each.

---

## 12. Regression checklist

Obsolete items removed: "same-session control", "two attempts then stop", "treat OpenAPI as the
operation list". Every item now cites its owning document. New items added for: metrics
derived from records, evidence field completeness, trap rejection rate separate from FPR,
deny-signature inference recorded as inference.

---

## Changes made in 2.2

| # | change | documents |
|---|---|---|
| 1 | metrics recomputed from records; unavailable when underivable; trap rejection separate from FPR | BENCHMARK_RESULTS, BENCHMARK_DESIGN |
| 2 | evidence completeness measured 8/25, not claimed 22/22 | BENCHMARK_RESULTS, EVIDENCE_ENGINEERING |
| 3 | four distinct SSRF claims and their evidences | VULNERABILITY_METHODOLOGIES |
| 4 | JWT: four separate experiments; no forging without authority | VULNERABILITY_METHODOLOGIES |
| 5 | XXE: four-way classification | VULNERABILITY_METHODOLOGIES |
| 6 | upload: six conditions before claiming execution | VULNERABILITY_METHODOLOGIES |
| 7 | race: synchronised start, before/after state, idempotency control | VULNERABILITY_METHODOLOGIES |
| 8 | remaining same-session requirements removed; principal defined | FALSE_POSITIVE_ELIMINATION, RESEARCH_CHECKLIST |
| 9 | deny signature is an inference, not proof; high-impact tested individually | COVERAGE_MODEL |
| 10 | reproducible weighting rubric with three worked cases | HYPOTHESIS_ENGINE |
| 11 | worked example replaced with two consistent ones | EVIDENCE_ENGINEERING |
| 12 | checklist rebuilt against current rules | RESEARCH_CHECKLIST |

---

# Addendum 2.2.1 - executable enforcement

The audit above corrected prose. This addendum converts the rules into code, because prose has
now been wrong three times in the same direction.

## Defects found after 2.2

| # | defect | where | why it was wrong | corrected |
|---|---|---|---|---|
| D1 | the differential bullet still said a status/length/timing difference "proves the server fetched something" | VULNERABILITY_METHODOLOGIES, SSRF | directly contradicts the four-claim table three lines below | replaced with "behavioural signal only" |
| D2 | completeness reported as 8/25 | BENCHMARK_RESULTS | counted fields that exist, not fields the schema requires | measured 3/25 semantically, 0/25 by name |
| D3 | the 0-4 weighting was presented as a measure | HYPOTHESIS_ENGINE | uncalibrated; a threshold crossing is not a refutation | replaced with four qualitative grades and residual uncertainty |
| D4 | `covered-by-family` mixed tested and inferred in one label | COVERAGE_MODEL | let an inference sit in a metric that claimed coverage | six explicit states; inference never counts as tested |
| D5 | "no alternative explanation left" was absolute | CONTROL_FRAMEWORK | unachievable standard, and unverifiable | "no plausible material alternative remains given the available observations" |
| D6 | coverage labels, weighting and evidence schema existed only as prose | all | nothing enforced them | `code/rules.py` + `code/regression_tests.py` |

## What is now executable

`code/rules.py` holds the enforcement surface: the 25-field schema, the SSRF evidence caps, the
coverage states and their tested/not-tested status, the evidence grades, the metric functions
with `unavailable` for underivable denominators, and the record validator.

`code/regression_tests.py` runs 12 checks over it. Result: **12 passed, 0 failed**.

`EVIDENCE_SCHEMA_VALIDATION.md` records the validator run over the real benchmark records:
22 records, 0 valid, 3 of 25 fields present by semantic mapping.

## What is still not executable

- The evidence runner does not yet assert the schema before writing (check 13).
- No process isolation keeps the answer key away from the classifier (check 14).
- Two rules stay manual: whether one variable was genuinely isolated, and whether an
  architectural inference is evidence or wishful thinking.

## Honest note on the test suite

The suite tests code I wrote in the same session. It proves the encoded rules behave as
specified and that a future edit breaking them fails a check. It does not prove the rules are
correct, and it does not measure my behaviour under pressure.
