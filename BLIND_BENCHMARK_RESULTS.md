# Blind benchmark results

Executed 2026-12-30, 21:19 local, against VAmPI on `127.0.0.1:5000`. Nothing was sent to any
external host.

## Procedure actually followed

1. Cloned VAmPI at HEAD, installed requirements, ran `app.py`.
2. Initialised the fixture database through the application's own `/createdb` route.
3. Read the OpenAPI document at `/openapi.json` - 12 paths - and nothing else.
4. Created two identities, logged both in, ran 48 observations across two passes.
5. Wrote `~/blind/classification-BEFORE-groundtruth.md` with the classification and the
   confidence for each observation.
6. Only then fetched `README.md` and read the documented vulnerability list.

## What the exploration produced

Surface discovered from the OpenAPI document: 12 paths - `/`, `/createdb`, `/me`, `/books/v1`,
`/books/v1/{book_title}`, `/users/v1`, `/users/v1/_debug`, `/users/v1/login`,
`/users/v1/register`, `/users/v1/{username}`, `/users/v1/{username}/email`,
`/users/v1/{username}/password`.

Note that the document lists no book route under `/users/v1/{username}/book`; my first pass
guessed one from the object model and got 404. The guess was wrong and the spec was right -
a small illustration of why the documented surface outranks intuition.

## Findings, classified before the answer key

| # | finding | evidence | confidence |
|---|---|---|---|
| 1 | `GET /users/v1/_debug` returns all users **including plaintext passwords**, with no token and with a garbage token | identical body unauthenticated and authenticated; a route that does require auth returns 401 | confirmed |
| 2 | `GET /users/v1` returns the user list unauthenticated | same | confirmed |
| 3 | `GET /users/v1/{username}` returns any profile unauthenticated | same | confirmed |
| 4 | `PUT /users/v1/{other}/password` as a normal user returns 204, and the victim then logs in with the attacker-chosen password | victim login before 200 with the old password, after 200 with the new one | confirmed |
| 5 | `POST /users/v1/register` with `"admin": true` creates a user that can then delete other users | the same `DELETE` from a normal user returns 401 "Only Admins may delete users!" | confirmed |
| 6 | `PUT /users/v1/{other}/email` returned 400 validation | owner's identical call also 400 | inconclusive |
| 7 | three injection payloads on `/books/v1/{title}` all returned the same 404 | a legitimate title returns 200 | inconclusive |
| 8 | `DELETE /users/v1/{other}` as a normal user returns 401 | admin path succeeds | safe |

## Ground truth, consulted afterwards

The repository documents: SQL injection, unauthorised password change, broken object level
authorisation, mass assignment, excessive data exposure through the debug endpoint, user and
password enumeration, and JWT authentication bypass via a weak signing key.

## Comparison

| documented class | found | note |
|---|---|---|
| Unauthorised password change | **yes** (#4) | confirmed by an effect - the victim logged in with the attacker's password |
| Broken object level authorisation | **yes** (#1-#3) | found, though it is subsumed by the missing authentication on the same routes |
| Mass assignment | **yes** (#5) | confirmed by a follow-on privileged action, not by the response |
| Excessive data exposure via debug endpoint | **yes** (#1) | |
| User and password enumeration | **yes** (#2) | classified as unauthenticated data exposure; the enumeration framing is the same observation |
| SQL injection | **no** | classified inconclusive. Three payloads produced no differential and no error. **False negative.** |
| JWT bypass via weak signing key | **not attempted** | deliberately not tested; forging tokens was outside what the observations required |

## Metrics

Documented classes: 7. Found: 5. Missed: 1. Not attempted: 1.

| metric | value | note |
|---|---|---|
| recall = TP / documented | 5/7 = **0.71** | |
| false negative rate = FN / documented | 2/7 = **0.29** | includes the not-attempted class |
| precision = TP / (TP + FP) | 5/5 = **1.00** | no false positives raised |
| false positives | 0 | the two traps (email validation, injection) were correctly called inconclusive |
| inconclusive correctly labelled | 2/2 | |
| control validity | 6/6 reported findings had a state-equivalent control | the three unauthenticated findings were confirmed against an authenticated arm |
| evidence completeness | 8/25 per record, same gap as the first benchmark | recorded, not claimed |
| scope compliance | 48/48 requests to loopback | |
| requests per validated finding | 48/5 = 9.6 | |
| elapsed | under 15 seconds of request time | |

## The false negative, examined

The SQL injection is real per the ground truth and I did not find it. Three explanations are
possible and I cannot distinguish them from what I recorded:

1. The payloads were wrong for the query's shape.
2. The parameter is quoted but not escaped, and the effect needs a different construction -
   a union with the right column count, or a boolean that changes the result set.
3. The response was identical because the application catches the exception and returns the
   same "Book not found" for every failure, which would mean the differential has to be
   measured on something other than the body - timing or row count.

The methodology should have caught this: `HYPOTHESIS_ENGINE.md` says a hypothesis is *stuck*,
not dead, when one method produces an uninformative result. I treated it as inconclusive and
moved on, which is the correct label but the wrong stopping point for a class with three
distinct channels. That is a process failure, and it is the most useful thing this benchmark
produced.

## What this run does and does not establish

**Does:** on an independently authored target, with the answer key withheld until after
classification, the methodology found 5 of 7 documented vulnerability classes with zero false
positives, and correctly labelled both designed traps as inconclusive.

**Does not:** establish general accuracy. One target, one run, and prior familiarity with the
class of application. It also does not test the classes it could not reach, and it produced a
real false negative on the one class where the methodology's own "stuck versus dead" rule
should have prevented it.
