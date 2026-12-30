# Critical review of the first methodology

Written against the ten documents produced on 2026-12-30. The point is to find what is wrong
with them, not to defend them.

## Findings, ordered by how much damage the flaw does

### 1. "Mandatory same-session control" is wrong as stated. **Severity: high.**

The rule said every claim needs a control in the same session. Two problems.

First, the control itself can change state. Detaching a role, deleting an object, or
completing a workflow to produce the control leaves the system in a different state, and the
"control" then measures a different system. That is exactly the error that produced a false
finding on 2026-12-30: the control was "member with no role at all", which is a different
state from "member with a role whose base permission is no_access". The comparison looked
rigorous and proved nothing.

Second, some controls are legitimately cross-session: an object created yesterday, a state
that only exists after a real user action, a permission change that takes time to propagate.

**Corrected rule:** a control must be *state-equivalent* to the test except for one variable.
If the only available control differs in more than one way, it is not a control - build a
parallel identical fixture instead (two identical objects, one under test) or declare the
experiment uncontrolled and label the confidence accordingly.

### 2. The two-attempt stop rule is crude and creates false negatives. **Severity: high.**

"Two runs on one idea with no movement means change the idea" is a reasonable heuristic
against stubbornness, but as a rule it abandons genuinely promising surfaces early. Some
authorization bugs need the fourth configuration of a role before the right one is found.

**Corrected rule:** stop when the next experiment is expected to produce no new information.
Score each candidate experiment by expected information gain - does it distinguish between
live hypotheses? - and stop when the best available experiment scores zero. Attempts are not
the unit; information is.

### 3. The 3% informational threshold is a submission policy, not a research rule.
**Severity: medium.**

As a discovery rule it is actively harmful: it discourages investigating classes that
typically produce low-severity findings, which are often the only way a new account builds
the reputation that makes higher-severity reports worth triaging. And the probability itself
is a subjective estimate that cannot be checked, so a strict threshold mostly encodes
pessimism.

**Corrected rule:** discovery has no threshold. Submission has one, it is set by the account
owner, and it is a business decision about a submission slot rather than a judgement about
the research.

### 4. "Treat the OpenAPI spec as the operation list" is incomplete. **Severity: medium.**

The spec documents the public API. It does not document the application's own UI backend.
On 2026-12-30 the spec listed 419 operations and the browser's resource timeline revealed
sixteen routes the spec did not mention at all - and those were the ones that took a project
key with no organisation in the path.

**Corrected rule:** the spec is a floor. The complete surface is the union of the spec, the
UI's own traffic, the JS bundles, and the mobile/API clients if reachable.

### 5. "XXE requires OOB" is technically wrong. **Severity: medium.**

In-band XXE - external entity expanding into a reflected response, or into an error message
- needs no out-of-band channel at all. Only blind XXE does. The same error appears with SSRF:
response-based SSRF (the server's reply contains the fetched content) and timing-based SSRF
need no callback.

**Corrected rule:** every class is split by *evidence channel* - in-band, differential,
timing, out-of-band - and only the classes with no in-band variant are genuinely blocked.

### 6. "Capability missing means class blocked" is too coarse. **Severity: medium.**

It caused the methodology to write off four classes that are partly reachable. The corrected
framing is a matrix: class x evidence channel, with the reachable cells named.

### 7. "Every documented operation must be tested" is wasteful and wrong. **Severity: low.**

419 operations is not a plan, it is an inventory. What matters is whether each *governing
check* has been proved once, and whether the outliers - operations whose path shape differs -
have been tested individually.

### 8. Evidence, inference and claim were not separated sharply enough. **Severity: low.**

The documents used "confirmed" for things that were one observation plus a story. The fix is
three explicit layers, below.

## What survived the review

- Scope before anything. Unchanged, and non-negotiable.
- One variable per experiment. Correct, and the fix in finding 1 makes it enforceable.
- Read the object back after writing it. This is the single most valuable rule in the set.
- The kill pass before writing. Unchanged.
- Severity follows demonstrated impact. Unchanged.
- The ledger as the definition of "done". Unchanged, with the coverage model corrected.

## The three layers

| layer | definition | example |
|---|---|---|
| **observation** | what the wire showed, reproducible | `GET /environments` returned 200 with `apiKey` present |
| **inference** | what follows if the observation is interpreted a certain way | the read path does not consult the role policy |
| **claim** | what would go in a report, with its scope of truth | a member with no effective permission reads another project's SDK key |

A report may only contain claims whose supporting inference is itself supported by an
observation plus a valid control. Anything else is written as a question, not a finding.
