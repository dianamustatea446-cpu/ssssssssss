# Hypothesis engine

Replaces the two-attempt rule with an information-based loop.

## Generation

For each surface, generate hypotheses across independent axes - do not generate five versions
of the same idea:

- **authorisation:** object-level, function-level, tenant-level.
- **authentication:** artefact reuse, forgery, invalidation, binding.
- **state:** ordering, replay, concurrency, lifecycle.
- **input:** parsing, encoding, context escape, type confusion.
- **trust:** client-supplied truth, cross-component trust, third-party callbacks.
- **disclosure:** over-return, error leakage, timing, enumeration.

A hypothesis is written as: *assumption under test* + *what would prove it* + *what would
disprove it*. If you cannot write the disproving observation, the hypothesis is not testable
yet.

## Prioritisation (revision 2.1 - ordinal, gated)

The score is a **ranking heuristic, not a probability**. Never present it as a calibrated
number, never give it more than one significant figure, and never aggregate scores across
runs.

**Gates come first, before any ranking.** A test that fails a gate is not low priority; it is
not being considered yet.

- **Side-effect gate** - would the test modify or destroy data outside fixtures I own? Gate it
  behind explicit authorisation.
- **Scope gate** - is the route or method clearly inside the authorised surface? Gate it until
  the scope question is settled.
- **Detection gate** - would the test plausibly trigger rate limiting or account action? Gate
  it behind a volume and rate plan.

**Then rank, using dominance before arithmetic.**

If experiment A is at least as good as B on every axis and costs less, A goes first. No
arithmetic needed, and no false precision.

Only where no dominance exists, order by: **impact**, then **information gain**, then
**prior probability** - in that order, because impact and gain are judged more reliably than
probability.

A cheap experiment that eliminates three hypotheses outranks an expensive one that confirms a
favourite, because elimination is information.

## Contradictory evidence register (revision 2.1 - weighted, not counted)

Every hypothesis keeps a register of observations for and against. Each observation is
weighted on four properties:

- **independence** - separate execution, session or method?
- **reliability** - was the measurement channel sound, was the control valid?
- **reproducibility** - did it repeat?
- **surviving alternatives** - how many explanations other than your hypothesis remain?

**Grades, not scores (2.2).** The 0-4 sum was a number with no calibration behind it and is
withdrawn. Evidence is graded qualitatively:

| grade | conditions |
|---|---|
| **strong** | independent execution, valid control, reproduced, no plausible material alternative remaining |
| **moderate** | independent execution, valid control, reproduced, at least one alternative not yet excluded |
| **weak** | one of: not independent, not reproduced, or alternatives open |
| **unusable** | the control was invalid, so the observation supports nothing |

Residual uncertainty is recorded with the grade. A hypothesis is refuted only when contrary
evidence is graded **strong or moderate** and exceeds the supporting evidence - never because a
number crossed a threshold.

Three worked cases:

- *One strong beats several weak.* A single reproduced observation with a valid control and no
  surviving alternative grades strong. Five observations from one session with no control grade
  weak each and do not combine - five weak observations are still weak.
- *Correlated is not independent.* Three requests in one session that fail the same way score
  independence once, not three times.
- *An invalid control leaves it unresolved.* If the control changed two variables, reliability
  is 0, so repetition cannot refute the hypothesis however many times it is observed. Record it
  as unresolved, not refuted.

A hypothesis is refuted when the weighted contrary evidence exceeds the weighted supporting
evidence and no cheap experiment would change the balance. One controlled, reproduced
observation outranks ten uncontrolled ones; counting them as equal is how good hypotheses die
and bad ones survive.

This is not optional: it is the mechanism that stops a researcher falling in love with a
finding.

## When a hypothesis needs a different method

A hypothesis is stuck, not dead, when repeated attempts with one method produce the same
uninformative result. Signals to switch method:

- The response is identical for every input (the check is elsewhere, or not reached).
- The response varies but never in the dimension you are measuring.
- You are inferring from a proxy - status codes, error text - rather than the effect itself.

Switch to a method that observes the effect directly: read the object back, check the
downstream state, measure timing, use a second identity, or test the same resource through a
different interface (UI vs API vs export).

## Abandonment

Record an abandonment as: what was tested, with what method, what was observed, what would
have to be different for it to be worth retrying. "Blocked" is only for a missing capability
that no alternative channel can substitute.
