# Capability router

Maps a research objective to the capability that actually gets it done, and says when each
is the wrong choice.

## Three surfaces (revision 2.1)

- **Documented** - operations in the published specification. Authoritative for its contents,
  silent about its omissions.
- **Discovered** - documented plus routes seen in the application's own traffic, bundles and
  clients. A route seen in traffic exists whether or not it is documented.
- **Authorised** - discovered intersected with the program's scope text.

A route is testable only when it is in all three. Never call the documented set "the surface".

## Routing table

| objective | use | not | why |
|---|---|---|---|
| understand a real user workflow | browser | HTTP | you need the UI's own sequencing and client-side state |
| reproduce a request precisely | harness | browser | the browser adds headers and ordering you cannot control |
| isolate two identities | browser profiles + harness sessions | one session with header swaps | cookie state collides otherwise |
| enumerate documented operations | OpenAPI spec | crawling | the spec is authoritative *for what it contains* - see the three surfaces below |
| discover undocumented operations | browser + JS bundle + resource timeline | guessing paths | the app knows its own routes |
| bulk compare responses | Python | eyes | volume and consistency |
| one-off probe | harness | a script | no need to build anything |
| preserve evidence | harness evidence log | chat history | it must survive context loss |
| confirm a visual or UI state | browser screenshot | HTTP | pixels are the evidence |
| parse a schema or spec | Python | manual reading | 400 operations do not fit in a head |
| check a claim in vendor docs | web fetch | memory | docs change |

## Underused, and worth more than they look

- **The resource timeline in the browser.** Route tables for single-page apps are frequently
  absent from the bundle and present in the network log. This found sixteen internal routes
  that static analysis missed.
- **Reading the object back.** After any write, GET the object and inspect what the server
  actually stored. Request bodies lie about defaults.
- **The OpenAPI spec as a test plan.** Diff the documented operations against the ledger to
  find what has never been touched.
- **A second organisation, created on day one.** Cross-tenant testing is impossible to
  retrofit, and building it late costs a day.
- **The action or permission list from the vendor's own docs.** It tells you which control
  is supposed to exist, which is what turns "this feels wrong" into a reportable defect.

## Hard limits, stated plainly

| limit | consequence |
|---|---|
| fixed egress country | jurisdiction-gated signups are untestable; do not fake residency |
| no out-of-band interaction channel | blind SSRF, XXE, blind XSS are out of reach |
| no intercepting proxy | no repeater/intruder; replay is scripted and slower |
| no mobile device or emulator | mobile-only surfaces are out of scope |
| no raw packet capture | no protocol-level or TLS analysis |
| bounded context per run | state must live in files, not in memory |
| discrete runs, not a daemon | no continuous fuzzing; cadence is scheduled |

## Selecting for a task

1. What evidence would settle the question?
2. Which capability produces that evidence most directly?
3. Is a second, independent method available to confirm it?
4. What must be preserved before the run ends?

If the answer to (2) is a capability in the limits table, the task is blocked - record it and
move on rather than approximating it badly.
