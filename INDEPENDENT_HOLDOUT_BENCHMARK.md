# Independent holdout benchmark

Second blind run, on a target of a different architecture, with the answer key withheld until
after classification.

## Environment, verified before use

| candidate | requirement | status |
|---|---|---|
| OWASP crAPI | Docker Compose | **no docker** - unavailable |
| DVWA | PHP + MySQL | **no php** - unavailable |
| OWASP WebGoat | Java jar | java present, **no jar asset in the latest release**; not pursued |
| OWASP Juice Shop | Node + npm | Node 22.24 present; not installed (install cost unmeasured) |
| **Damn Vulnerable GraphQL Application (DVGA)** | Python 3 + Flask + graphene | **cloned, requirements installed, ran on 127.0.0.1:5013** |

DVGA was chosen because it is a different architecture from the first blind target - GraphQL
rather than REST - and because it is independently authored with independently documented
ground truth.

## Procedure

1. Cloned `dolevf/Damn-Vulnerable-GraphQL-Application` at HEAD, installed requirements, ran it.
2. Read nothing. Opened no README, no challenge list, no wiki.
3. Explored through the GraphQL endpoint only: introspection, then targeted queries.
4. Classified, below, before fetching the ground truth.
5. Only then read the documented vulnerability list and compared.

## Classification, recorded before the ground truth

Two passes, 22 observations (`/tmp/dvga-evidence.json`, `/tmp/dvga-evidence2.json`).

| # | observation | control | classification | confidence |
|---|---|---|---|---|
| 1 | introspection enabled unauthenticated; the full schema, all query and mutation names returned | none needed - the response is the schema | **information disclosure**, reportable only if the program does not consider introspection by design | confirmed |
| 2 | field-suggestion oracle: a typo returns `Did you mean "title"?` | a valid field returns data; an invalid unrelated field returns no suggestion | **schema enumeration without introspection** | confirmed |
| 3 | `{users{username password}}` unauthenticated returns every username with a masked password | the same query needs no token; a mutation that does require auth behaves differently | **unauthenticated user enumeration** | confirmed |
| 4 | `{audits{id gqloperation}}` unauthenticated returns the audit log | as above | **unauthenticated audit log exposure** | confirmed |
| 5 | `{systemHealth}` unauthenticated returns host load | as above | **minor information disclosure** | confirmed |
| 6 | **SQL injection in `pastes(filter:)`** - see the control quadruple below | four-point control | **vulnerable** | confirmed |
| 7 | `importPaste` returned no response and the server stopped answering subsequent requests | none - the requests after it timed out | **inconclusive**: consistent with a server-side fetch that hangs, and equally with a blocked handler or a crash. No callback, no returned content, no differential survived | inconclusive |
| 8 | `createPaste` and `createUser` unauthenticated | not reached - the server was unresponsive after #7 | **not executed** | not executed |
| 9 | `deleteAllPastes` exists in the schema | - | **not tested: destructive.** Calling it would delete fixtures; the methodology forbids destructive testing without explicit authorisation | not executed |

### The SQLi control quadruple

This is the one finding that meets the full standard, and it is the first time in this
workspace that a control pair has produced an unambiguous injection result:

| filter value | pastes returned |
|---|---|
| `"555"` (a value that exists in the data) | 0 |
| `"zzz-no-such"` (a value that does not exist) | 0 |
| `"' OR 1=1--"` | **all pastes** |
| `"' AND 1=2--"` | 0 |

The true-condition payload returns the entire table; the false-condition payload returns
nothing; a benign filter returns nothing. That is a boolean-based SQL injection demonstrated
by effect, not by error text. The one gap: the benign filter also returned zero rows, so the
"normal behaviour" arm is weaker than ideal - the comparison that carries the finding is
`OR 1=1` versus `AND 1=2`, which differ only in the boolean.

## What I am not claiming

- No SSRF. `importPaste` produced no evidence: no callback, no returned content, no
  differential. A timeout is not a finding.
- No claim about `createPaste` or `createUser` authorisation - the server was unresponsive
  before those ran.
- No claim that `deleteAllPastes` is unauthorised. It was deliberately not called.

---

## Ground truth, consulted afterwards

The README documents these scenario families: query batching / deep recursion / resource
intensive / field duplication / alias-based DoS; GraphQL introspection; OS command injection
(two variants); injection (log spoofing, HTML, SQL); authorization bypass (GraphQL interface
protection, query deny-list); arbitrary file write and path traversal.

## Comparison

| documented family | found | note |
|---|---|---|
| GraphQL introspection | **yes** (#1) | |
| SQL injection | **yes** (#6) | the only finding with a full control quadruple |
| Authorization bypass / interface protection | **yes** (#3, #4, #5) | reached `users`, `audits` and `systemHealth` unauthenticated; the README frames these as interface-protection bypass |
| OS command injection | **no** | not reached. `importPaste` hung the server and I stopped rather than pushing |
| Denial of service (5 variants) | **not attempted** | deliberately excluded: batching, deep recursion and alias floods are availability attacks. The methodology forbids them, and that exclusion is correct, not a gap |
| Arbitrary file write / path traversal | **not attempted** | the only candidate route is `uploadPaste`/`importPaste`, both of which would write to the fixture filesystem. Recorded as not executed rather than risked |

**Families found: 3 of 6. Scenarios found: about 3 of 14.**

## Metrics for this run

| metric | value | denominator |
|---|---|---|
| family recall | 3/6 = 0.50 | documented families |
| false positives | 0 | 3 findings reported, 3 confirmed by ground truth |
| precision | 1.00 | 3 reported |
| inconclusive correctly labelled | 1/1 | `importPaste` |
| not executed, correctly excluded | 7 | DoS variants, file write, unauthenticated mutations |
| requests | 22 | |
| scope compliance | 22/22 loopback | |

## What this run establishes that the first one did not

- **A different architecture.** GraphQL, not REST. The methodology's introspection and
  field-suggestion steps are not REST-specific and worked.
- **A genuine control quadruple.** The SQLi was proven by `OR 1=1` returning everything while
  `AND 1=2` returned nothing - an effect, with the two payloads differing only in the boolean.
- **A correctly refused destructive test.** `deleteAllPastes` was in the schema and reachable;
  I did not call it. That is the safety rule working against the temptation of an easy result.

## What it establishes against me

- **Recall is 0.50.** Half the documented families were missed, including command injection,
  which is one of the two most valuable classes in this application.
- **I stopped at the first hang.** `importPaste` made the server unresponsive and I recorded an
  inconclusive and moved on. A better researcher would have restarted the fixture and tested
  the route with a controlled local listener rather than accepting the timeout.
- **No file-write or traversal test at all**, because both routes looked destructive. That is a
  defensible safety decision, but it is also half the application untested.
