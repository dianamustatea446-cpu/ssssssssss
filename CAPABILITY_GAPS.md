# Capability gaps

Actual limitations, with what each one costs and what would close it. No aspirational items.

## Correction: classes are split by evidence channel, not blocked whole

The first version of this document wrote off four classes because one channel was missing.
That was wrong. Every class is a matrix of class x evidence channel, and most cells are
reachable today.

| class | in-band | differential | timing | out-of-band |
|---|---|---|---|---|
| SSRF | yes - fetch a URL whose body you receive | yes | yes | **no** |
| XXE | yes - entity into response or error | yes | - | **no** |
| XSS | yes - browser confirmation | yes | - | blind XSS: **no** |
| SQLi | yes - error and boolean | yes | yes | - |

Only the out-of-band column is missing, so only *blind-only* variants are out of reach.

## The one gap that still blocks a column

**Out-of-band interaction channel.**
Without a reachable endpoint that records inbound DNS or HTTP, no class can be tested in the
one channel where the target never replies to you. That is the highest-value remaining gap.
It is not a reason to skip a class; it is a reason to prefer the in-band variant of it.

**Mobile device or emulator.**
Mobile-only surfaces - the apps themselves, deep links, certificate pinning behaviour - are
out of reach. Programs whose only in-scope assets are mobile applications cannot be worked at
all. Not closeable in this environment.

**Intercepting proxy.**
Replay is scripted, which is slower and error-prone for exploratory work. The harness covers
repetition and comparison; it does not cover interactive mutation.
Partially closed by the harness.

## Gaps that slow work

**No scanner.** No automated detection of common classes at volume. This is mostly a
deliberate trade - scanners produce false positives that cost more than they save - but it
means broad sweeps are manual.

**No recon toolchain.** No passive DNS, no subdomain brute force, no fingerprinting at scale.
Asset discovery relies on the program's own asset list plus public sources.

**Fixed egress country.** Jurisdiction-gated signups cannot be tested honestly. The only
correct response is to skip them, not to fake residency.

**Bounded context per run.** Long investigations must externalise state into files. Any
insight not written down is lost at the next compaction.

**Discrete runs.** No daemon, no continuous fuzzing. Cadence is scheduled, which caps the
rate at which a program can be covered.

## Gaps that are about method, not tools

**Credential queues.** Several programs hand out test accounts manually, with multi-day
queues. Nothing closes this except asking early and having a second target ready.

**Free-tier object limits.** A plan that cannot create the object means the boundary cannot
be tested. Detecting this in the first ten minutes, rather than after a day, is the fix.

**Scope drift.** The most expensive failure observed. Reading the scope text before anything
else is free and was skipped. That is a discipline gap, not a capability gap.

## Priority

1. Out-of-band channel - closes the only fully-missing column.
2. Request replay with multi-session management - built, needs use.
3. Wordlists and payloads - acquired.
4. Second organisation on day one - a habit, costs ten minutes.
5. Scope-first reading - a habit, costs two minutes.
6. Read the created object back - a habit, and it is the one that would have saved 2026-12-30.
