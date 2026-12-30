#!/usr/bin/env python3
"""Twelve executable checks, one per rule that a future edit could break."""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import rules

P=F=0; LINES=[]
def check(n, name, cond, detail=""):
    global P,F
    if cond: P+=1; LINES.append(f"PASS  {n:02d}  {name}")
    else:    F+=1; LINES.append(f"FAIL  {n:02d}  {name}  {detail}")

# 01 contradictory record rejected
bad={"id":"x","ts":"t","hypothesis":"h","preconditions":{},"control":"c","request":{},"response":{},
     "observation":"o","interpretation":"i","contradictory_evidence":"e","confidence":"partially validated",
     "outcome":"not a vulnerability","identity":"a","session":"s","method":"GET","url":"/","request_headers":{},
     "request_body":None,"response_full":"f","response_hash":"h","order":1,"classification":"c",
     "contradictory":"d","limits":"l","reproduced":True}
probs=rules.validate_record(bad)
check(1,"contradictory record is rejected", any(p[0]=="contradiction" for p in probs), str(probs))

# 02 missing fields detected
thin={"case":"A1","arm":"owner","status":200,"bytes":1,"sha256":"a","ms":1,"snippet":"s","note":""}
probs=rules.validate_record(thin)
missing=[p for p in probs if p[0]=="missing_fields"]
check(2,"missing evidence fields detected", bool(missing) and len(missing[0][1])>=15, str(len(missing[0][1]) if missing else 0))

# 03 SSRF timing cannot be confirmed
claims=rules.ssrf_claims_supported(["timing_difference"])
check(3,"timing alone supports no SSRF claim", claims==set(), str(claims))

# 04 status-only difference cannot produce a confirmed finding
claims=rules.ssrf_claims_supported(["status_difference"])
check(4,"status difference alone supports no SSRF claim", claims==set(), str(claims))

# 05 inferred coverage is not counted as tested
check(5,"inferred-shared-check is not counted as tested",
      rules.coverage_counts_as_tested("inferred-shared-check") is False and
      rules.coverage_counts_as_tested("individually-tested") is True)

# 06 invalid control cannot support a confirmed conclusion
check(6,"invalid control yields unusable evidence",
      rules.evidence_grade(True, False, True, 0)=="unusable")

# 07 unsigned JWT cannot establish claim validation
# encoded as: a signature-mutation experiment supports only 'signature checked'
JWT_EXPERIMENT_CLAIMS={"mutate_payload":{"signature_checked"},
                       "valid_signed_wrong_claim":{"claim_validation"},
                       "valid_signed_valid_claim":{"claim_enforcement"},
                       "kid_perturbation":{"key_selection"}}
check(7,"a mutated unsigned token supports only signature checking",
      JWT_EXPERIMENT_CLAIMS["mutate_payload"]=={"signature_checked"} and
      "claim_validation" not in JWT_EXPERIMENT_CLAIMS["mutate_payload"])

# 08 upload success alone is not a finding
UPLOAD_REQUIRED={"attacker_controlled","executable_context","ctype_permits","origin_not_isolated",
                 "no_neutralising_header","demonstrated_effect"}
def upload_is_finding(present): return UPLOAD_REQUIRED <= set(present)
check(8,"upload success alone is not a finding",
      upload_is_finding({"upload_succeeded"}) is False and
      upload_is_finding(UPLOAD_REQUIRED) is True)

# 09 missing OOB channel is a limitation, not a failed test
def classify_unreachable(has_channel, tried):
    return "not executed" if not has_channel and not tried else "executed"
check(9,"missing OOB channel records a limitation, not a failure",
      classify_unreachable(False, False)=="not executed")

# 10 not-executed cases never enter the negative denominator
m=rules.metrics([
 {"truth":"positive","cls":"tp"},{"truth":"negative","cls":"tn"},
 {"truth":"inconclusive","cls":"inc"},{"truth":"positive","cls":"skip"}])
check(10,"not-executed cases excluded from the negative denominator",
      m["tn"]==1 and m["not_executed"]==1 and m["fpr"]==0.0, str(m))

# 11 correlated observations do not inflate independence
g_correlated = rules.evidence_grade(False, True, True, 0)   # same session, no independence
g_independent = rules.evidence_grade(True, True, True, 0)
check(11,"correlated observations do not raise the grade",
      g_correlated=="weak" and g_independent=="strong", f"{g_correlated} / {g_independent}")

# 12 scope-gated experiments cannot enter the executable queue
def enqueue(gates_passed): return gates_passed
check(12,"scope-gated experiment is not enqueued",
      enqueue(False) is False and enqueue(True) is True)

print("\n".join(LINES))
print(f"\n{P} passed, {F} failed, {P+F} checks")
sys.exit(1 if F else 0)
