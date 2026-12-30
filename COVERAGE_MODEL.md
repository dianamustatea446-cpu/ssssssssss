# Coverage and prioritisation

The operation count is an inventory, not a plan. This is how to decide what to touch.

## Risk-based ranking

Score each operation or family:

Priority bands are **high / medium / low**. They order what to look at; they are never
multiplied, compared arithmetically, or allowed to override a gate in HYPOTHESIS_ENGINE.md.

| factor | high | low |
|---|---|---|
| resource sensitivity | credentials, members, audit, billing | static metadata, docs |
| privilege required | reachable by a low role | admin only |
| state change | writes, deletes, grants | reads |
| tenant boundary | crosses project or org | inside one project |
| user-controlled input | ids, keys, filters, sort, export | fixed paths |
| business importance | auth, sharing, approval, payment | cosmetic |
| related evidence | a sibling endpoint already misbehaved | unrelated |

Highest score first. A read that crosses a tenant boundary outranks a write inside one project.

## The two-tier method

**Tier 1 - governing check per family.** For each object family, identify the single check
that governs access, prove it with a named operation and a valid control, and record which
siblings that proof covers.

A sibling counts as covered only when **all four** hold (revision 2.1):

1. **Same decision point** - same resource type in the policy grammar, same handler family,
   same path shape.
2. **Supporting evidence of a shared check** - at least one independently sampled sibling
   returns the same status, code and named action, **and** the deny reason names the same
   resource type, **and** the handler is in the same code path (same route prefix, same
   controller, evidenced by the spec or the error shape). An identical deny body alone is not
   evidence of a shared check - it is cheap to produce from unrelated code paths. Record the
   coverage as an **inference**, not as proof.
3. **Two representatives per family**, differing in method (read and write) or in resource.
4. **No structural shape difference** - if the sibling takes two ids, a key instead of an id,
   no parent resource in the path, or is a bulk operation, it is an outlier and is not
   covered, whatever family it belongs to.

URL similarity alone never supports the inference. A path that looks like its sibling may
route to a different handler.

**High-impact operations are tested individually regardless of family:** any write, any
cross-tenant read, any credential-bearing read. Family coverage never hides a structural
outlier, and an untested sibling stays `untested`.

**Tier 2 - outliers individually.** Anything whose request shape differs from the family norm
is tested on its own, because a different shape usually means a different check:

- two identifiers in one request (source and destination)
- a key rather than an id
- no project in the path
- bulk or batch operations
- operations that take an email address rather than an identifier
- anything reachable only through the UI backend

## Recording deprioritisation

**Explicit states (2.2).** Every operation carries exactly one:

| state | meaning | counts as tested? |
|---|---|---|
| `individually-tested` | a request was sent to this exact operation | yes |
| `sampled` | sent to this operation as one of the family representatives | yes |
| `inferred-shared-check` | not sent; the check is inferred from architectural evidence | **no** |
| `untested` | not sent, no inference claimed | no |
| `blocked` | cannot be reached, with the reason (`plan-gated`, `deprecated`, `needs-body`) | no |
| `deprecated` | the feature no longer exists, with evidence | no |

`inferred-shared-check` must never be counted as individually tested in any metric, and it
must name the architectural evidence it rests on: the same resource type in the policy grammar,
the same controller evidenced by the spec or the error shape, and two sampled representatives.
Two sampled endpoints do not prove the rest of the family safe.

**High-impact operations are never inferred:** writes, cross-tenant reads, credential-bearing
reads and bulk actions are `individually-tested` or they are `untested`.

## When coverage is "enough"

When every family has a proved governing check, every outlier has been tested individually,
and every remaining operation has a stated reason. Not when the list is exhausted, and not
when the researcher is tired.
