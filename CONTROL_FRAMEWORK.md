# Control framework

A control is a comparison that isolates one variable. If it isolates more than one, it is an
anecdote.

## The standard (revision 2.1)

A control is valid if and only if all four hold:

1. **Isolation** - exactly one variable differs between the arms.
2. **State-equivalence** - every other property is identical or proven irrelevant: identity
   attributes, permission configuration *as stored*, resource state, session context, and
   time-dependent state.
3. **Channel-equivalence** - both arms are measured the same way, at the same layer.
4. **Attribution** - no plausible material alternative explanation remains given the available
   observations. This is a standard, not a proof of impossibility: record the residual
   uncertainty and let it cap the confidence label.

**Session identity is a mechanism, not a requirement.** A cross-session control satisfies the
standard if the session context is provably equivalent; a parallel fixture satisfies it if the
fixtures are identical in every field but the variable.

**Identity is not session.** Identity is the principal the server authorises; a session is a
bearer artefact for it. One identity can hold several sessions, and a test that changes only
the session is not an identity-level control.

The table below is a menu of mechanisms for satisfying condition 2. Choosing from it is not
the same as satisfying the standard.

## Types, and when each is valid

| control | valid when | invalid when |
|---|---|---|
| **same-session, same-identity** | testing whether a parameter changes behaviour | the change alters session state |
| **same-session, different identity** | testing object-level authorisation between two live accounts | the identities differ in more than the permission under test |
| **cross-session** | the state to compare cannot coexist in one session | the two sessions were created at different times with different configuration |
| **parallel fixture** | the control would otherwise destroy the test state | the two fixtures are not truly identical |
| **positive control** | you must show the operation can succeed at all | the succeeding identity holds extra permissions you did not account for |
| **negative control** | you must show the operation fails when it should | a failure that is a 404, a rate limit or a validation error is read as a deny |
| **nonexistent object** | separating "not authorised" from "not found" | the API returns the same shape for both, in which case it proves no leakage, not absence of a bug |
| **before/after state** | proving an effect actually happened | you did not snapshot the state before the action |

## The state-equivalence test

Before running any control, ask: **is the control identical to the test except for the one
variable?** List every difference. If there is more than one, the control is invalid.

Worked example of an invalid control: comparing a member with a custom role against a member
with no role at all. Differences: role presence, and the role's default base permission. Two
variables. The comparison cannot attribute the observed difference to either.

Valid version: two members, both with a custom role, identical in every field except the base
permission. One variable.

## Controls that would invalidate the experiment

Some controls require changing state in a way that destroys what you are measuring -
deleting the object, completing the workflow, rotating the credential, switching a security
setting. In those cases:

1. Snapshot the state first (read the object, capture the response).
2. Prefer a parallel fixture over mutation.
3. If mutation is unavoidable, perform it last, after the test, and record that the control
   ran against a later state.
4. Label the result "partially validated", never "confirmed".

## A control is insufficient when

- It was run in a different session, at a different time, without confirming the state was
  unchanged in between.
- The failing request could be failing for a different reason - validation, rate limiting,
  routing, a missing header - and that reason was not excluded.
- The succeeding request might be succeeding for a different reason - a cached response, a
  default object, a public resource.
- The two requests differ in any header, body field, ordering or timing that was not intended.
