# Business logic research

Logic bugs do not live in a single request. They live between requests, and they are found by
understanding what the workflow is supposed to guarantee.

## Start from the invariant

For every multi-step flow, write the invariant the business relies on. Examples:

- "A price is fixed at the moment of checkout."
- "Only the reviewer may approve a change."
- "A member cannot grant themselves a permission they do not hold."
- "A resource can be transferred only by its current owner."
- "A discount code applies once per account."

The vulnerability is a request sequence that breaks the invariant while every individual
request looks legitimate.

## Workflows worth mapping

- Signup and invitation acceptance.
- Role and permission assignment.
- Object creation, sharing, transfer, and deletion.
- Approval and review flows.
- Billing, plan change, upgrade and downgrade.
- Export and import.
- Bulk operations.
- Anything with a state machine: draft, pending, approved, published, archived.

## Test patterns

| pattern | how to probe |
|---|---|
| state skip | jump straight to a later step without the earlier one |
| state replay | repeat a completed step, or replay an old token |
| cross-account step | run step 1 as A and step 2 as B |
| role confusion | perform the approval as the requester |
| stale object | hold an object reference across a state change, then act on it |
| duplicate operation | send the same operation twice, concurrently |
| client-supplied truth | change a price, quantity, role or id the client should not control |
| interface mismatch | do through the API what the UI prevents |

## Approval and review flows deserve their own pass

They are a security control with a business consequence, so a bypass is worth more than a
read gap. Test: can the author approve their own change? Can a member without the review
permission approve? Does a wildcard permission silently include the bypass action?

**Wildcard warning:** a test role with `actions: ["*"]` includes the bypass action itself.
A bypass observed under a wildcard role proves nothing. List actions explicitly, always.

## Concurrency

Only where the invariant is check-then-act. Use a small number of simultaneous requests - two
to five - and count effects. Never a flood: the goal is to prove the window, not to stress
the service.

## What is not a logic bug

- An unusual but consistent state the product documents.
- A UI-only restriction that the API also enforces.
- A sequence that requires the victim to cooperate in a way the threat model excludes.
- A behaviour that only appears because a test role had a permission you did not intend.
