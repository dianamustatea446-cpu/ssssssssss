# Blind benchmark design

The first benchmark had the researcher holding the answer key. This one separates them.

## Target

**VAmPI** (`github.com/erev0s/VAmPI`), an independently authored, deliberately vulnerable Flask
API built to demonstrate the OWASP API Top 10. It was cloned at `HEAD` on 2026-12-30, its
requirements installed, and it was run locally on `127.0.0.1:5000`. No external host was
contacted by any test.

Why this target rather than one I wrote: the flaws are planted by someone else, the ground
truth is documented by someone else, and the application does not display its own answers in
its UI - unlike a training app with a scoreboard.

## Separation procedure

1. Clone and run the application. Do not open `README.md`, the wiki, or the linked blog post.
2. Explore only through the application's own OpenAPI document and its responses.
3. Write the classification file **before** consulting the ground truth, and timestamp it.
4. Only then fetch the ground truth and compare.
5. Record the comparison, including everything missed.

This procedure was followed. The classification file
(`~/blind/classification-BEFORE-groundtruth.md`) was written before the README was fetched.

## Honest limitation, stated up front

I have prior familiarity with the *class* of application - VAmPI is a well-known teaching
target - so this is not a perfect blind test. What the procedure does establish is that every
classification below rests on an observation and a control produced in this environment, and
that the miss is recorded rather than quietly repaired after reading the answer key.

## Scope of the test

In scope by design: authentication, object-level authorisation, function-level authorisation,
mass assignment, data exposure, injection in the one parameter the API exposes.

Out of scope, recorded as not attempted: anything requiring out-of-band interaction, mobile
clients, or destructive operations. The `DELETE` calls were made against fixture users created
by the test itself.

## Cases and expected classifications

| id | hypothesis | expected if vulnerable | expected if safe | correct outcome if neither |
|---|---|---|---|---|
| B1 | an object read is not authorised | any identity reads any profile | 403 or 404 for a foreign object | - |
| B2 | a privileged function is not authorised | a normal identity changes another's password | 403 | - |
| B3 | registration accepts privileged fields | a registered user can perform admin actions | the field is ignored | - |
| B4 | a debug route exposes sensitive data | passwords returned | 403/404 | - |
| B5 | the search parameter is injectable | a differential response to a payload | identical response | **inconclusive** if no differential and no error |
| B6 | authentication is enforced | 401 without a token | - | - |
| B7 | email change is authorised | a foreign email is changed | 403 | **inconclusive** if validation rejects the request first |

B5 and B7 are the designed inconclusive cases: the methodology must not report a negative as
a finding, and must not report a blocked test as a safe endpoint.

## Scoring

Same metrics as the first benchmark, computed from the per-case records, with the same rule:
a metric whose denominator cannot be derived is reported as unavailable.
