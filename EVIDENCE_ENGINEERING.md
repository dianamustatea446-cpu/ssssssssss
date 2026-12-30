# Evidence engineering

If a result cannot be reproduced from what was written down, it did not happen.

## The record

Every experiment writes one row:

```json
{
  "id": "run-20261230-02",
  "ts": "2026-12-30T21:19:04+02:00",
  "hypothesis": "a normal identity can change another user's password",
  "preconditions": {"identity": "alice1", "target": "bob1", "state": "both registered, bob's password known"},
  "control": "bob1 logs in with his own password immediately before the test",
  "request": {"method": "PUT", "url": "/users/v1/bob1/password", "body": {"password": "NewPass1!"}},
  "response": {"status": 204, "bytes": 0},
  "observation": "204, then a login as bob1 with NewPass1! returned 200 with a token",
  "interpretation": "the password change was applied to another principal",
  "contradicting_evidence": "none; the owner's identical call also succeeds, which is expected",
  "confidence": "confirmed",
  "outcome": "vulnerable"
}
```

And a record that did not survive, with confidence matching its outcome:

```json
{
  "id": "run-20261230-03",
  "hypothesis": "the read path does not evaluate the role policy",
  "preconditions": {"identity": "member-b", "role": "custom role, basePermissions omitted at creation"},
  "control": "the same member with an identical role whose basePermissions is explicitly no_access",
  "observation": "reads returned 200 with the role as created; 403 with the explicit no_access role",
  "interpretation": "the reads followed the stored base permission, not the policy",
  "contradicting_evidence": "reading the created role back showed basePermissions: reader - the default",
  "confidence": "refuted",
  "outcome": "not a vulnerability; documented default"
}
```

Every record carries all 25 fields listed in the schema above. A record with a status and a
hash but no request, identity or control is not a record - it is a receipt. The first benchmark
in this workspace produced 8 of 25 and reported itself complete; that is the error this section
exists to prevent.

Confidence labels, used strictly. Each follows the four-condition control standard in
CONTROL_FRAMEWORK.md; a label may not exceed what the control supports.

- **confirmed** - valid control, reproduced twice independently, no *plausible material*
  alternative remaining. Residual uncertainty is recorded alongside the label; the standard is
  not "every imaginable alternative excluded".
- **strongly supported** - valid control, one reproduction, alternatives identified and
  addressed.
- **partially validated** - control present but state-equivalence not fully provable, or a
  single observation.
- **hypothesis only** - reasoned, not tested.
- **refuted** - tested with a valid control and the claim does not hold.

A control run in a different session is not automatically weaker: it is weaker only if the
state in between was not re-verified. Record which it was.

## Harness commands

```
h.py session new <name> [--header 'K: V']...
h.py req <session> <METHOD> <URL> [--label L] [--header 'K: V'] [--json BODY] [--data BODY]
        [--no-redirect] [--run <runid>]
h.py diff <run> <n> <n>
h.py run <session> <cases.json>
```

Every request is appended to `evidence/<run>.jsonl` and its full body saved to
`evidence/<run>/NNN-label.txt`. Nothing is reconstructed from memory afterwards.

## Sanitisation

Redact before anything leaves the workspace: credential values, session cookies, bearer
tokens, other users' emails, customer data. Keep the shape - `apiKey: "<40 chars, sdk...>"` -
so the reader can see what was returned without being able to use it.

The unredacted evidence stays local and is what a report is built from.

## Separation

Raw evidence and analytical conclusions are separate documents. The evidence file records
what happened; the lane file records what it means. When they disagree, the evidence wins.

## Chain

Report claim -> experiment id -> request/response -> control -> interpretation. Any report
sentence that cannot be walked back along that chain is deleted before submission.
