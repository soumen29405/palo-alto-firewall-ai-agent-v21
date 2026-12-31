"""Standalone offline proposal, review and change simulation."""
from copy import deepcopy
def workflow(policy, change, decision="pending"):
    if not isinstance(policy,dict) or not isinstance(change,dict): raise ValueError("objects required")
    if set(change)!={"rule","action"} or not isinstance(change["rule"],str) or not change["rule"] or change["action"] not in ("allow","deny"): raise ValueError("invalid proposal")
    if decision not in ("pending","approve","reject"): raise ValueError("invalid decision")
    if not all(isinstance(k,str) and isinstance(v,dict) and v.get("action") in ("allow","deny") for k,v in policy.items()): raise ValueError("invalid policy")
    before=deepcopy(policy);after=deepcopy(before)
    if change["rule"] not in before: status="unknown_rule"
    elif decision=="pending": status="pending_review"
    elif decision=="reject": status="rejected"
    else:
        after[change["rule"]]["action"]=change["action"];status="simulated"
    return {"status":status,"before":before,"after":after,"restored":deepcopy(before)}
if __name__=="__main__":
    import json
    print(json.dumps(workflow({"demo":{"action":"allow"}},{"rule":"demo","action":"deny"},"approve"),indent=2))
