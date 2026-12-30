# False positive elimination

Most "findings" are expected behaviour seen from an unusual angle. The job is to find that
out before a triager does.

## The four questions, in order

1. **Is there a control?** A 200 with no 403 beside it is an observation, not a finding.
2. **What is the same-role control?** If the failing and succeeding identities differ in more
   than the one thing under test, the experiment proves nothing.
3. **What does the vendor document say?** If the docs describe the behaviour, it is a
   documentation contradiction at best, and usually just the design.
4. **Would a triager's first sentence be "that's by design"?** If yes, the report is not ready.

## Taxonomy of "not a bug"

| category | example | tell |
|---|---|---|
| documented default | a role created without a base permission gets a permissive one | the created object shows the default explicitly |
| public by design | a client-side key that ships in page source | the vendor documents it as publishable |
| out of the policy system | account-level reads with no governing action in the action list | the vendor's own action reference has no such action |
| feature-gated | a route that 404s on a lower plan | the same route works on a higher tier |
| wrong control | comparing "role attached" with "no role at all" | the two states differ by more than one field |
| stale cache | a permission change that takes seconds to apply | the identical request flips after a delay |
| seeded fixture | identical object keys in every new account | the object's creation date is the account's creation date |
| client-side only | a UI that hides a button | the API call behind it also refuses |
| rate limit | a 429 read as a deny | the body names a rate limit |
| WAF | a generic block page | the same payload against a different path behaves differently |

## The kill pass

Before writing a report, spend one deliberate run trying to destroy the finding:

- Recreate the object and confirm the field values.
- Re-establish the control under the four conditions in CONTROL_FRAMEWORK.md. A same-session
  repeat is one way to satisfy state-equivalence; it is not the requirement.
- Read the vendor's docs for the exact mechanism.
- Search for the same behaviour in the program's disclosed reports.
- Ask what the vendor would have to have done wrong for this to be a bug, and whether that
  is plausible for a product of this maturity.

A finding that survives the kill pass is worth writing. One that does not has just saved a
submission slot.

## Writing the "not a bug" record

Negatives are assets. Record: what was tested, the evidence, the reason it is not a defect,
and the sentence a triager would use to reject it. A month of runs that nobody can audit is a
month wasted, and a negative that is written down is never re-run.
