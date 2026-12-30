# Bug bounty research OS

Operating principles for authorized security research. This is a working document, not a
description of an installed product. It lives in a writable workspace directory because the
native playbook installation is not user-extensible.

## The cycle

```
UNDERSTAND -> MODEL -> HYPOTHESIZE -> PRIORITIZE -> EXPERIMENT
     ^                                                  |
     |                                                  v
  DOCUMENT <- IMPACT <- VALIDATE <- CHALLENGE <- COMPARE <- OBSERVE
```

A pass through the cycle that ends without new evidence is a signal to stop, not to loop.

## Ten rules that are not negotiable

1. **Scope before anything.** Read the program's scope text in full, including exclusions,
   before the first request. Quote the asset line that authorises the host. A finding on an
   out-of-scope host is worth zero, and a week of work can die on this alone.
2. **Understand before testing.** No payload is sent before the application's objects,
   roles and trust boundaries are written down. Random injection is not research.
3. **One variable per experiment.** Change one thing between the control and the test.
   Everything else - account, role, resource, method, headers - stays fixed.
4. **A control or it did not happen** - and the control must be state-equivalent. A valid
   control satisfies four conditions: one variable isolated, every other property identical or
   proven irrelevant, the same measurement channel, and no alternative explanation left. A 200
   means nothing without the 403 beside it, and a 403 from a different state proves nothing
   either. See CONTROL_FRAMEWORK.md.
5. **Try to kill your own finding.** Before writing anything up, spend real effort proving it
   is expected behaviour. The best outcome of that hour is often "it is by design", learned
   cheaply.
6. **Severity follows demonstrated impact.** Not the impact you can imagine. Not the class
   name. The thing you actually did.
7. **Evidence is written at the moment of the test**, not reconstructed later. Requests,
   responses, timestamps and the control go into the record while they are in front of you.
8. **Duplicates are the enemy of a well-worked program.** Check the disclosed reports and
   public write-ups before writing, not after.
9. **Stop on zero information, not on a count.** Abandon an idea when the best available
   experiment would produce no new information. Two uninformative runs is a signal to change
   method, not necessarily to change target. See HYPOTHESIS_ENGINE.md.
10. **Submission bar.** Nothing goes out that carries more than a small chance of being
    triaged informational or duplicate. A rejection costs a submission slot and credibility;
    a held report costs nothing. This is a *submission* rule and it is the account owner's to
    set - it must never be used as a rule about what is worth investigating.

## What "done" means for a program

Not "found something". Coverage: every operation the plan exposes has a written state -
clean with evidence, blocked with a reason, or candidate. A program is finished when the
ledger can be audited line by line, not when the researcher is tired.

## Division of labour

- **Reasoning** - hypotheses, experiment design, severity, report wording. Never delegated
  blindly; a finding is only as good as the person who understands it.
- **Execution** - requests, parsing, matrices, evidence capture. Delegated freely.
- **Bookkeeping** - the ledger, the lane file, the negative list. Must be automatic, because
  a month of runs that nobody can audit is a month wasted.

## Failure modes seen in practice

| failure | what it looks like | the fix |
|---|---|---|
| target churn | four programs in one day, each abandoned at the first wall | one program, a month, no switching |
| scope skim | a week spent on an asset the program excludes | read the scope text first, quote it |
| false control | comparing "role attached" with "no role at all" | compare the same role with one field changed |
| trusting the request | believing the body you sent rather than the object it produced | read the object back every time |
| eager reporting | filing a policy gap because it looked like a bug | run the false-positive pass first |
