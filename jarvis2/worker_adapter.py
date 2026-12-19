"""Adapter for existing jarvis_list_workers and dispatch interface."""
from context_router import select, resume

def profiles(snapshot):
    result = []
    for agent, caps in (("ollama", []), ("repo_readonly", ["repo_read"])):
        available = any(w.get("online") is True and w.get("effective_status") == "idle"
            and w.get("capabilities", {}).get("zero_extra_cost") is True
            and agent in w.get("executors", []) for w in snapshot.get("workers", []))
        result.append(dict(id=agent, available=available, zero_extra_cost=available,
                           capabilities=caps, fresh_session=False))
    return result

def plan_analysis(snapshot, record):
    candidates = profiles(snapshot)[:1]
    p = select("analysis", candidates, [])
    if p is None:
        return None
    handoff = resume(record, next(x for x in candidates if x["id"] == p["provider"]))
    return dict(agent=p["provider"], prompt=record["payload"], timeout_seconds=30,
                wait_seconds=25, session_mode=handoff["mode"])
