# Research checklist

Every item cites the document that owns the rule. If an item here disagrees with its owner, the
owner wins and this file is wrong.

## Before the first request

- [ ] Program, platform and engagement id recorded. (BUG_BOUNTY_RESEARCH_OS)
- [ ] Scope text read in full; the in-scope asset line quoted into the lane file. (OS rule 1)
- [ ] Exclusions listed: hosts, vulnerability classes, prohibited actions. (OS rule 1)
- [ ] Rate limits and testing restrictions noted. (OS rule 1)
- [ ] No residency or identity claim made falsely to reach a signup. (OS rule 1, CAPABILITY_GAPS)
- [ ] Documented surface (spec), discovered surface (app traffic, bundles), authorised surface
      (scope) computed and intersected. (CAPABILITY_ROUTER)
- [ ] Prior work on this program checked: lane file, ledger, disclosure history.
      (RESEARCH_MEMORY_INDEX)

## Setting up

- [ ] Two independent identities created and verified. (AUTHORIZATION_RESEARCH)
- [ ] A second organisation created on day one if the program allows it. (AUTHORIZATION_RESEARCH)
- [ ] Roles and permissions written down as a model before any test. (AUTHORIZATION_RESEARCH)
- [ ] Operations imported with states; outliers flagged separately. (COVERAGE_MODEL)
- [ ] Fixtures named uniquely, never a shared default name. (AUTHORIZATION_RESEARCH)

## Per hypothesis

- [ ] The security assumption is written in one sentence. (HYPOTHESIS_ENGINE)
- [ ] The supporting and the refuting observation are both named in advance. (HYPOTHESIS_ENGINE)
- [ ] Side-effect, scope and detection gates considered before ranking. (HYPOTHESIS_ENGINE)
- [ ] A valid control defined: isolation, state-equivalence, channel-equivalence, attribution.
      (CONTROL_FRAMEWORK)
- [ ] Exactly one variable differs between the arms. (CONTROL_FRAMEWORK)
- [ ] Identity and session recorded as separate dimensions. (CONTROL_FRAMEWORK)
- [ ] The result recorded with a confidence label that does not exceed the control.
      (EVIDENCE_ENGINEERING)

## Before writing anything up

- [ ] The kill pass has been run. (FALSE_POSITIVE_ELIMINATION)
- [ ] Any created object was read back and its stored configuration inspected.
      (AUTHORIZATION_RESEARCH)
- [ ] The vendor's documentation was read for the exact mechanism. If none exists, that is
      recorded as a limitation affecting the confidence label - not a failure, and not proof
      the flaw is absent. (FALSE_POSITIVE_ELIMINATION)
- [ ] Disclosed reports searched for the same root cause. (OS rule 8)
- [ ] The finding is classified as vulnerability, mitigation, or accepted design.
      (FALSE_POSITIVE_ELIMINATION)
- [ ] Impact stated at what was demonstrated, with a "what is not claimed" section.
- [ ] A submission probability estimated honestly. (OS rule 10)

## Before submitting

- [ ] The words are reviewed by the person whose account it goes out from. (OS rule 10)
- [ ] Evidence sanitised: credentials, cookies, third-party data removed. (EVIDENCE_ENGINEERING)
- [ ] Fixtures cleaned up, or their persistence documented.

## After

- [ ] Ledger updated with the new state. (COVERAGE_MODEL)
- [ ] Lane file records the run. (RESEARCH_MEMORY_INDEX)
- [ ] Rejections recorded with the reason, and the pattern added to the negative taxonomy.
      (FALSE_POSITIVE_ELIMINATION)
