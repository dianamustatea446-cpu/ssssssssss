# Agent performance assessment

What the bug-hunter agent can actually do, measured against what it was built for.

## Objective

Land a valid paid finding on a bug bounty program. Nothing in this workspace has moved that
objective forward. Zero submissions. Zero findings on a program.

## Capability, measured

| capability | evidence | level |
|---|---|---|
| prove authorization flaws it reaches (IDOR, BOLA, missing auth) | 3 unauthenticated-exposure findings on DVGA, confirmed | **works** |
| prove injection with a control pair | SQLi on DVGA, 4-point control | **works** |
| prove SSRF | no live proof ever. Two findings were withdrawn after caps were applied | **unproven** |
| reach classes needing state change (file write, command injection, mutations) | none attempted successfully | **does not work** |
| reach availability classes (batching, recursion, alias floods) | deliberately excluded | **out of scope by design** |
| produce a schema-valid evidence record | 0 of 22 | **does not work** |
| write a report a program would accept | 0 submitted, 0 reviewed by a program | **unproven** |
| find classes it does not already have a recipe for | 0 of 6 families on DVGA missed; 5 of 10 VAmPI classes missed | **weak** |
| hold a target long enough to go deep | four target changes in one day; Adobe, eToro, Auth0, LaunchDarkly all closed | **fails in practice** |

## The three failures that matter

**1. It closes targets faster than it tests them.** Four programs were closed in a single day,
each time for a real reason (out of scope, wrong geography, no credentials issued, no governing
action). Each closure was correct and each one cost a day. The pattern is the problem: the
selection step does not check scope, residency and account history before committing a day.

**2. It cannot produce its own evidence format.** Twenty-two records, zero valid. The rules
exist as code and as prose; the discovery process does not emit them. Every finding this
workspace has ever produced would need to be rewritten by hand before submission.

**3. Its benchmarks were overstated by its own author.** Recall was reported as 0.71 and is
0.50. False negatives were reported as zero and were five. Both errors were in the direction
that flattered the work.

## What has genuinely improved

- **The basePermissions audit killed a false finding** before submission. That is the
  methodology doing its job against its own author's enthusiasm.
- **Two SSRF findings were withdrawn** after the evidence caps were applied - the caps work.
- **The SQLi control quadruple** is a real technique, applied correctly on a target it had
  never seen.
- **The refusal to call `deleteAllPastes`** is the safety rule holding against an easy result.

## Honest overall

The agent is a competent **authorization and injection tester** on targets it can reach, with a
working evidence discipline and a real safety boundary. It is not yet an autonomous hunter: it
cannot reach state-changing classes, cannot emit its own evidence format, and has never had a
finding survive a program's triage.

On the objective it was built for, it is at **zero**.
