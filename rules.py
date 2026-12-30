#!/usr/bin/env python3
"""Executable form of the methodology rules. Documents reference this; it is the enforcement."""

REQUIRED_FIELDS = [
 "id","ts","hypothesis","preconditions","control","request","response",
 "observation","interpretation","contradictory_evidence","confidence","outcome",
 "identity","session","method","url","request_headers","request_body",
 "response_full","response_hash","order","classification","contradictory",
 "limits","reproduced",
]

CONFIDENCE = {"confirmed","strongly supported","partially validated","hypothesis only","refuted"}
OUTCOMES   = {"vulnerable","not a vulnerability","inconclusive","blocked","not executed"}

# --- SSRF: four claims, and what each requires (VULNERABILITY_METHODOLOGIES 2.2) ---
SSRF_CLAIMS = {"outbound_request","destination_influenced","content_returned","boundary_crossed"}
SSRF_EVIDENCE_CAP = {
    "callback_side_effect":      {"outbound_request"},
    "unique_token_in_response":  {"outbound_request","content_returned"},
    "destination_changes_effect":{"destination_influenced"},
    "boundary_crossed":          {"boundary_crossed"},
    "status_difference":         set(),
    "timing_difference":         set(),
    "length_difference":         set(),
}

def ssrf_claims_supported(evidence_kinds):
    """Return the claims this evidence set can support, and refuse behavioural signals alone."""
    out=set()
    for k in evidence_kinds:
        out |= SSRF_EVIDENCE_CAP.get(k,set())
    return out

# --- coverage states (COVERAGE_MODEL 2.2) ---
COVERAGE_STATES = {"individually-tested","sampled","inferred-shared-check","untested","blocked","deprecated"}
HIGH_IMPACT = {"write","cross-tenant-read","credential-read","bulk"}

def coverage_counts_as_tested(state):
    return state in {"individually-tested","sampled"}

def coverage_ok(state, impact):
    if state not in COVERAGE_STATES: return False, "unknown state"
    if impact in HIGH_IMPACT and state in {"inferred-shared-check","sampled"}:
        return False, "high-impact operation must be individually tested"
    return True, ""

# --- evidence grades (HYPOTHESIS_ENGINE 2.2) ---
def evidence_grade(independent, valid_control, reproduced, alternatives_open):
    if not valid_control:            return "unusable"
    if alternatives_open >= 2:       return "weak"
    if independent and reproduced and alternatives_open == 0: return "strong"
    if independent and reproduced:   return "moderate"
    return "weak"

def refuted(support_grade, contrary_grade, contrary_count_independent):
    order = {"unusable":0,"weak":1,"moderate":2,"strong":3}
    if contrary_grade == "unusable": return False
    if contrary_count_independent < 1: return False
    return order[contrary_grade] > order[support_grade]

# --- metrics (BENCHMARK_DESIGN 2.2) ---
def metrics(cases):
    """cases: list of dicts with truth in {positive,negative,inconclusive,not-executed} and cls in {tp,fp,tn,fn,inc,skip}"""
    tp=sum(1 for c in cases if c["cls"]=="tp")
    fp=sum(1 for c in cases if c["cls"]=="fp")
    tn=sum(1 for c in cases if c["cls"]=="tn")
    fn=sum(1 for c in cases if c["cls"]=="fn")
    inc=sum(1 for c in cases if c["cls"]=="inc")
    skip=sum(1 for c in cases if c["cls"]=="skip")
    m={"tp":tp,"fp":fp,"tn":tn,"fn":fn,"inconclusive":inc,"not_executed":skip,"n":len(cases)}
    m["precision"] = round(tp/(tp+fp),3) if (tp+fp) else "unavailable"
    m["recall"]    = round(tp/(tp+fn),3) if (tp+fn) else "unavailable"
    m["fpr"]       = round(fp/(fp+tn),3) if (fp+tn) else "unavailable"
    m["fnr"]       = round(fn/(fn+tp),3) if (fn+tp) else "unavailable"
    return m

# --- evidence record validation (EVIDENCE_ENGINEERING 2.2) ---
def validate_record(rec):
    problems=[]
    missing=[f for f in REQUIRED_FIELDS if f not in rec or rec[f] in (None,"",[],{})]
    if missing: problems.append(("missing_fields", missing))
    if rec.get("confidence") and rec["confidence"] not in CONFIDENCE:
        problems.append(("bad_confidence", rec["confidence"]))
    if rec.get("outcome") and rec["outcome"] not in OUTCOMES:
        problems.append(("bad_outcome", rec["outcome"]))
    # internal contradiction: a refuted outcome may not carry a partial confidence
    if rec.get("outcome")=="not a vulnerability" and rec.get("confidence") in {"confirmed","strongly supported","partially validated"}:
        problems.append(("contradiction", "non-vulnerability outcome with a positive confidence"))
    if rec.get("confidence")=="refuted" and rec.get("outcome")=="vulnerable":
        problems.append(("contradiction", "refuted confidence with a vulnerable outcome"))
    if not rec.get("control"): problems.append(("no_control", "a record without a control cannot confirm anything"))
    return problems
