# Authorization research

Authorization is the highest-yield class available with two accounts and HTTP control. It is
also the class where it is easiest to fool yourself.

## Build the model first

For every object: who creates it, who can read it, who can modify it, who can delete it, and
what the rule is expressed in. Write the expected answer down before testing. A finding is a
gap between the written expectation and the observed behaviour.

Record for each object: resource type, identifier form (opaque id, key, slug, composite),
owner relationship, visibility settings, and the endpoint that returns it.

## The matrix

Rows are operations. Columns are identities. Each cell holds the observed result and the
control that makes it meaningful.

| operation | owner | member (granted) | member (not granted) | second org | anonymous |
|---|---|---|---|---|---|
| read object | 200 | 200 | ? | ? | ? |
| write object | 200 | ? | ? | ? | ? |

Fill it by experiment, one variable at a time. An empty cell is an untested surface, not a
negative.

## The three controls that decide everything

1. **Granted control.** The operation must succeed for the identity that legitimately holds
   the permission. Without it, a 403 might mean the endpoint is broken.
2. **Same-role control.** The failing identity must be identical to a succeeding one except
   for the single permission under test. This is the control that most often exposes a false
   finding.
3. **Existence control.** A request for an id that exists nowhere separates "not authorised"
   from "not found". If both look the same, the API is not leaking, and an apparent silence
   is not a bug.

## The default-value trap

Any object created with an omitted field may receive a permissive default. Before concluding
that a permission was bypassed, read the created object back and inspect every field that
governs access. A role created without an explicit base permission may be created with a
read-everything base; a token may silently drop a field it does not support.

Rule: **never infer the effective configuration from the request body. Read the object.**

## Identity types to test separately

- Session-authenticated user.
- Personal access token.
- Service token with an inline role.
- Service token bound to a custom role.
- OAuth client.
- Invited-but-unaccepted member.
- Deactivated member.
- Member of a second organisation.

Different authentication mechanisms frequently reach different code paths with different
checks. A control that holds for a session may not hold for a token.

## Boundary ladder

Test in this order, cheapest first:

1. **Within a project** - same object, different role.
2. **Across projects** - same organisation, resource the role does not name.
3. **Across environments** - environment-scoped credentials reaching a sibling environment.
4. **Across organisations** - the real boundary, and the one that pays.

If the API derives the organisation from the credential on every route, cross-tenant is
structurally closed. Prove that early rather than after a week: it changes the whole plan.

## Proof standards

A cross-tenant claim needs: a uniquely named object in the other organisation (never a shared
default name), a request from the first organisation that returns it, and a comparison
against a nonexistent id. Seeded default objects with identical keys in every new account are
the classic false positive.
