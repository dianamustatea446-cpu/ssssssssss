# Revision 2.1 - internal consistency audit

Audited together: all fifteen documents of revision 2. The question is not whether each
document reads well, but whether they agree with each other and whether their rules survive
being applied.

---

## 1. Control consistency

**Conflicting rules.** `CONTROL_FRAMEWORK.md` opens with a table that treats same-session,
cross-session and parallel-fixture controls as alternatives of equal standing.
`BUG_BOUNTY_RESEARCH_OS.md` rule 4 still carries the phrase "same-session comparison" from
revision 1, and `EVIDENCE_ENGINEERING.md` uses "same session" as a condition in its
`confirmed` definition.

**Practical consequence.** Three documents disagree about what makes a control valid, so a
reader can satisfy one and fail another. Worse, both documents conflate *session* with
*identity*: one identity may hold several sessions, and two sessions may belong to the same
identity. A test that changes the session but not the identity is not an identity-level
control, and treating it as one produces exactly the false finding from 2026-12-30.

**Corrected rule - one standard, four conditions.** A control is valid if and only if:

1. **Isolation** - exactly one variable differs between the arms.
2. **State-equivalence** - every other property is identical or proven irrelevant: identity
   attributes, permission configuration as *stored*, resource state, session context, and
   any time-dependent state.
3. **Channel-equivalence** - both arms are measured the same way, at the same layer.
4. **Attribution** - the observed difference cannot be explained by validation errors, rate
   limiting, routing, caching, or a server-side default.

Session identity is one *mechanism* for achieving condition 2, not a requirement. A
cross-session control satisfies the standard if the session context is provably equivalent.
A parallel fixture satisfies it if the fixtures are identical in every field but the variable.

**Identity versus session, stated once:** identity is the principal the server authorises.
Session is a bearer artefact for that principal. Controls are defined over identity and
resource state; sessions are an implementation detail of how the arms are executed.

**Confidence labels, restated so they follow the standard:**

| label | conditions |
|---|---|
| confirmed | valid control, reproduced twice independently, no surviving alternative explanation |
| strongly supported | valid control, one reproduction, alternatives identified and addressed |
| partially validated | control present but state-equivalence not fully provable, or single observation |
| hypothesis only | not tested |
| refuted | tested with a valid control and the claim does not hold |

**Documents affected:** `BUG_BOUNTY_RESEARCH_OS.md`, `CONTROL_FRAMEWORK.md`,
`EVIDENCE_ENGINEERING.md`, `RESEARCH_CHECKLIST.md`, `FALSE_POSITIVE_ELIMINATION.md`.

---

## 2. Surface discovery

**Conflicting rules.** `CAPABILITY_ROUTER.md` says "enumerate documented operations: OpenAPI
spec, because the spec is authoritative and complete". `CRITICAL_REVIEW.md` finding 4 says the
spec is a floor, not a ceiling, and that sixteen routes existed outside it.

**Practical consequence.** A reader following the router would treat the spec as the surface
and never look at the UI's own traffic. That is the exact omission that hid the internal
routes on 2026-12-30.

**Corrected model - three sets, not one.**

- **Documented surface** - operations in the published specification. Authoritative for what
  it contains; silent about what it omits.
- **Discovered surface** - documented surface plus routes observed in the application's own
  traffic, its bundles, and any client. A route observed in traffic exists whether or not it
  is documented.
- **Authorised surface** - the intersection of discovered surface with the program's scope
  text. A discovered route on an excluded host is not testable.

A route is testable only when it is in all three. The router must say "documented surface",
never "the surface".

**Documents affected:** `CAPABILITY_ROUTER.md`, `COVERAGE_MODEL.md`, `CRITICAL_REVIEW.md`,
`BUG_BOUNTY_RESEARCH_OS.md`.

---

## 3. Hypothesis prioritisation

**Conflicting rules.** `HYPOTHESIS_ENGINE.md` presents `priority = impact x probability x
gain / cost` with 1-5 scores. The same document then says a failed test must not eliminate a
class, without saying how the score interacts with that. And nothing in the formula accounts
for the risk of the test itself.

**Practical consequence.** A three-factor product of subjective 1-5 scores produces numbers
like "impact 4, probability 3, gain 2 = 24", which looks calibrated and is not. It also lets a
high-scoring but destructive test float to the top, which is a safety failure, not a
prioritisation one.

**Corrected rule - ordinal, and gated before it is scored.**

- Treat the score as a **ranking heuristic**, not a probability. Never report it as a number
  with more than one significant figure, and never aggregate scores across runs.
- Order by **dominance** where possible: if experiment A scores at least as high as B on
  every axis and costs less, A goes first. No arithmetic needed.
- Only when no dominance exists, rank by impact, then by information gain, then by
  probability - in that order, because impact and gain are more reliably judged than
  probability.
- **Gates, applied before scoring, not as discounts:**
  - *Side-effect risk* - if the test would modify or destroy data outside fixtures you own,
    it is gated behind explicit authorisation and does not compete on score.
  - *Scope risk* - if the route or method is not clearly inside the authorised surface, the
    test is gated until the scope question is settled.
  - *Detection risk* - if the test would likely trigger rate limiting or account action, it is
    gated behind a rate and volume plan.
- A gated test is not a low-priority test. It is a test that is not being considered yet.

**Documents affected:** `HYPOTHESIS_ENGINE.md`, `COVERAGE_MODEL.md`, `RESEARCH_CHECKLIST.md`.

---

## 4. Coverage generalisation

**Conflicting rules.** `COVERAGE_MODEL.md` allows one governing check per family to cover
siblings, but does not state what evidence makes that inference legitimate. It also warns
against inferring from URL similarity while implicitly inviting exactly that by grouping by
object family.

**Practical consequence.** "These are all flag operations, so one check covers them" is the
most common way a coverage ledger becomes fiction.

**Corrected rule - four conditions before a sibling counts as covered.**

1. **Same decision point.** The sibling's request reaches the same authorisation check - same
   resource type in the policy grammar, same handler family, same path shape.
2. **Same deny signature.** At least one sibling, sampled independently, returns the same
   deny shape: same status, same code, same named action.
3. **Two representatives per family**, not one, chosen to differ in method (a read and a
   write) or in resource (a project object and an environment object).
4. **No shape difference.** If the sibling's request differs structurally - two ids, a key
   instead of an id, no parent resource in the path, bulk - it is an outlier and is *not*
   covered, regardless of family.

URL similarity alone is never sufficient. A path that looks like its sibling may route to a
different handler; only the deny signature and the path shape support the inference.

**Outliers remain untested until individually tested**, and the ledger records them as
`untested-outlier`, never as `covered-by-family`.

**Documents affected:** `COVERAGE_MODEL.md`, `AUTHORIZATION_RESEARCH.md`, `RESEARCH_CHECKLIST.md`.

---

## 5. SSRF and timing evidence

**Conflicting rules.** Revision 2 added timing and differential channels for SSRF without
saying what they can and cannot establish. `VULNERABILITY_METHODOLOGIES.md` then lists them
alongside in-band as though they carried similar evidential weight.

**Practical consequence.** A status or timing difference between a resolvable and an
unresolvable host is consistent with SSRF, and equally consistent with a DNS resolver being
slow, a proxy returning early, a WAF blocking one form, or a connection timeout being handled
differently. Treating that as SSRF is the classic false positive in the class.

**Corrected rule - minimum evidence per label, per channel.**

| evidence | maximum label | why |
|---|---|---|
| response body contains a unique token that only your controlled host serves | confirmed | the server demonstrably fetched and returned it |
| a side effect on your controlled host (an inbound request) | confirmed | out-of-band, direct |
| response length or content differs consistently between a real and a fake host, with the difference stable across repeats | strongly supported | consistent with fetching, alternatives not fully excluded |
| status differs between a resolvable and an unresolvable host | partially validated | many non-SSRF explanations survive |
| timing differs | partially validated at most, never confirmed | weakest signal in the class |

Timing and status differences alone are **never** reported as SSRF. They are recorded as
"consistent with server-side fetching", with the alternatives listed.

**Documents affected:** `VULNERABILITY_METHODOLOGIES.md`, `CAPABILITY_GAPS.md`,
`EVIDENCE_ENGINEERING.md`.

---

## 6. Contradictory evidence

**Conflicting rules.** `HYPOTHESIS_ENGINE.md` says a hypothesis is dead when the list of
contrary observations "grows longer than the evidence for it" - a count.

**Practical consequence.** Counting treats a cached 403 seen once in a broken session as
equal to a reproduced, controlled denial. It kills good hypotheses and keeps bad ones.

**Corrected rule - weight, do not count.** Each observation carries:

- **independence** - does it come from a separate execution, session, or method?
- **reliability** - was the measurement channel sound, was the control valid?
- **reproducibility** - did it repeat?
- **alternative explanations** - how many survive?

A hypothesis is refuted when *weighted* contrary evidence exceeds weighted supporting
evidence and no cheap experiment would change the balance. A single high-weight, controlled,
reproduced observation outranks ten uncontrolled ones. The register records the weights'
reasoning, not a tally.

**Documents affected:** `HYPOTHESIS_ENGINE.md`, `EVIDENCE_ENGINEERING.md`.

---

## 7. Technical methodology accuracy

Each of these was checked against how the class actually behaves in modern applications.

**IDOR.** The revision implied "not yours" versus "not found" is separable by a random-id
control. Frequently the API returns the same 404 for both, which proves *absence of an
enumeration oracle*, not absence of a bug. Corrected: when the two are indistinguishable, the
finding must be proven by the owner-arm success plus the other-identity failure, with the
random-id row recorded as "no oracle" rather than as evidence either way.

**JWT.** The revision listed "algorithm confusion" without noting that `alg: none` is now
rare. The live cases are: signature verified but claims not enforced; `kid` used in a path or
query without sanitisation; a public key accepted as an HMAC secret; JWKS fetched from a
user-influenced URL; audience and issuer unchecked; long-lived tokens that survive a password
change. Corrected accordingly.

**XSS.** The revision treated browser confirmation as the standard. It did not distinguish
reflected from stored from DOM, and it did not say that CSP is a *mitigation*: an injection
blocked by CSP is still an injection, and its severity depends on the deployment's CSP.
Corrected: each variant gets its own confirmation path, and CSP status is recorded as a
mitigating factor rather than as proof of safety.

**XXE.** The revision assumed XML parsing is reachable. In practice JSON-only APIs are
frequent and the test is whether the parser accepts an XML content type at all. Also, most
modern parsers disable external entities by default, so a negative result is often a
configuration default rather than a defence. Corrected: test the content-type switch first,
and record "parser hardened" as a mitigation, not as absence of the flaw.

**Authentication.** The revision covered session artefacts but omitted: token binding to
device or IP, password-reset token scope, remember-me tokens, session fixation on login, and
MFA bypass by direct navigation. Added.

**File upload.** The revision omitted the retrieval path, which is where the finding usually
lives: the file may upload safely and still be served with a content type that executes, or
be served from a path that bypasses the CDN's protections. Added: always test retrieval.

**The three-way distinction, stated once:**

- **Vulnerability** - a violation of a security assumption that the product does not intend.
- **Mitigation** - a control that reduces exploitability of a real flaw: CSP, WAF, rate
  limits, hardened parser defaults. Its presence does not make the flaw a non-finding.
- **Accepted design** - behaviour the product documents and intends. Not a finding, however
  surprising it looks.

**Documents affected:** `VULNERABILITY_METHODOLOGIES.md`, `FALSE_POSITIVE_ELIMINATION.md`.

---

## 8. Checklist consistency

**Conflicting rules.** `RESEARCH_CHECKLIST.md` requires "the same-session control exists"
as a mandatory item, which now contradicts the unified standard. It also treats a missing
vendor document as a failure rather than a limitation.

**Corrected rules:**

- Replace "same-session control exists" with "a control exists that satisfies the four
  conditions in the unified standard".
- A missing vendor document is recorded as a **limitation** with its effect on the confidence
  label, not as a blocking failure. Undocumented behaviour is common; the response is a lower
  confidence label, not a stopped investigation.
- Every mandatory item in the checklist must cite the document that defines it.

**Documents affected:** `RESEARCH_CHECKLIST.md`.

---

## Summary of changes made in 2.1

| # | change | documents |
|---|---|---|
| 1 | unified four-condition control standard; identity vs session | CONTROL_FRAMEWORK, BUG_BOUNTY_RESEARCH_OS, EVIDENCE_ENGINEERING, RESEARCH_CHECKLIST |
| 2 | three-surface model (documented / discovered / authorised) | CAPABILITY_ROUTER, COVERAGE_MODEL, BUG_BOUNTY_RESEARCH_OS |
| 3 | ordinal prioritisation with pre-scoring gates | HYPOTHESIS_ENGINE, COVERAGE_MODEL, RESEARCH_CHECKLIST |
| 4 | four conditions before family coverage; outliers excluded | COVERAGE_MODEL, AUTHORIZATION_RESEARCH |
| 5 | evidence-weight table for SSRF; timing never confirms | VULNERABILITY_METHODOLOGIES, CAPABILITY_GAPS |
| 6 | weighted contradictory evidence, not counted | HYPOTHESIS_ENGINE, EVIDENCE_ENGINEERING |
| 7 | corrections to IDOR, JWT, XSS, XXE, auth, upload; vulnerability vs mitigation vs design | VULNERABILITY_METHODOLOGIES, FALSE_POSITIVE_ELIMINATION |
| 8 | checklist items cite their defining document; missing docs are limitations | RESEARCH_CHECKLIST |

No rule was removed silently. Where a rule was replaced, the replacement is stricter or more
precise than the original, with the exception of the two-attempt rule and the mandatory
same-session rule, both of which were wrong and are explained above.
