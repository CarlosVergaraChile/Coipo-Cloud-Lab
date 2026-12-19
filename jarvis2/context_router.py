"""Pure routing policy; no account permission changes or provider calls."""
import json
from hashlib import sha256

NEEDS = {
    "analysis": (),
    "code": ("repo_read", "sandbox_test"),
    "research": ("web_read",),
    "document": ("file_read", "document_write"),
    "audit": ("repo_read", "sandbox_test"),
}
FIELDS = ("goal", "constraints", "decisions", "evidence", "pending", "next_action", "approvals", "budget")

def select(task, providers, authorized):
    if task not in NEEDS:
        raise ValueError("unknown task class")
    required = set(NEEDS[task])
    if not required <= set(authorized):
        return None
    for p in providers:
        if (p.get("available") is True and p.get("zero_extra_cost") is True
                and required <= set(p.get("capabilities", ()))):
            return {"provider": p["id"], "tools": sorted(required)}
    return None

def rollover(used, limit, *, boundary=False, context_failure=False):
    if boundary or context_failure:
        return True
    if used is None or limit is None or limit <= 0 or used < 0:
        return False
    return used * 10 >= limit * 7

def checkpoint(state):
    if any(k not in state for k in FIELDS):
        raise ValueError("incomplete checkpoint")
    # Caller must supply reviewed, non-secret content.
    payload = json.dumps({k: state[k] for k in FIELDS}, sort_keys=True, ensure_ascii=False, allow_nan=False)
    return {"version": 1, "payload": payload, "sha256": sha256(payload.encode()).hexdigest()}

def resume(record, provider):
    if record.get("version") != 1 or sha256(record["payload"].encode()).hexdigest() != record["sha256"]:
        raise ValueError("invalid checkpoint")
    state = json.loads(record["payload"])
    if set(state) != set(FIELDS):
        raise ValueError("invalid fields")
    return {"mode": "fresh_session" if provider.get("fresh_session") is True else "manual_handoff",
            "provider": provider["id"], "state": state}
