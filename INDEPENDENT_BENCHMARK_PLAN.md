# Independent benchmark plan

The self-authored lab is a regression fixture. It cannot establish independent discovery. This
is the plan for a benchmark that can.

## Candidate environments, inspected not assumed

| candidate | requirement | status in this environment |
|---|---|---|
| OWASP Juice Shop | Node 22 + npm | Node 22.24 and npm 10.9.9 present; **not installed**; bundle is large, install time unmeasured |
| OWASP crAPI | Docker Compose + 8 services | **no docker** - unavailable |
| OWASP WebGoat | Java runtime | `/usr/bin/java` present; jar **not downloaded** |
| DVWA | PHP + MySQL | **no php** - unavailable |
| VAmPI | Python 3 + Flask | installed and run; **used for the first blind run** |

Only VAmPI was verified end to end. The others are candidates with a stated blocker or an
unmeasured install cost.

## Why VAmPI is not sufficient on its own

It is now known to me. A second blind run on the same target measures memory, not discovery.
It stays in the suite as a regression fixture.

## The next blind target

**WebGoat**, because Java is present and the jar is self-contained, *or* **Juice Shop** if the
npm install completes inside the workspace budget. Decision rule: attempt Juice Shop first
because its challenge set is broader and its ground truth is well documented; fall back to
WebGoat if the install exceeds the time budget.

## Separation protocol

1. Install and start the application. Do not open its documentation, challenge list, or
   scoreboard.
2. If the application displays its own challenge list in the UI (Juice Shop does), do not open
   that page. Record that this is a **weakness of the separation** - the answer key exists
   inside the target - and downgrade the benchmark's evidential value accordingly.
3. Explore through the application itself: its routes, its traffic, its API.
4. Write the classification file, timestamped, before consulting ground truth.
5. Only then fetch the documented challenge list and compare.
6. Record misses, not just hits.

## Holdout

At least four cases withheld from the classification file and revealed only at scoring:

- one genuine vulnerability,
- one safe behaviour that resembles a vulnerability,
- one case whose correct answer is inconclusive,
- one case where the obvious explanation is wrong.

Ground truth for the holdout must come from the target's own documentation, not from me.

## Metrics

Same definitions as BENCHMARK_DESIGN.md, with the sample size printed beside every figure, and
`unavailable` wherever a denominator cannot be derived. Discovery performance and classification
performance are reported separately: finding a class and classifying it correctly are different
skills.

## Status

**Not executed.** No second independent target has been installed and run. This document is a
plan, and a plan is not a result.
