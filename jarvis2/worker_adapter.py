"""Adapter for existing jarvis_list_workers and dispatch interface."""
from context_router import select, resume


def profiles(snapshot):
    result = []
    for agent, caps in (("ollama", []), ("repo_readonly", ["repo_read"])):
        eligible = [
            w for w in snapshot.get("workers", [])
            if w.get("online") is True
            and w.get("effective_status") == "idle"
            and w.get("capabilities", {}).get("zero_extra_cost") is True
            and not w.get("capabilities", {}).get("memory_guard_active")
            and agent in w.get("executors", [])
            and not (
                agent == "ollama"
                and "ollama_models" in w.get("capabilities", {})
                and not w.get("capabilities", {}).get("ollama_models")
            )
        ]
        available = bool(eligible)
        fresh = any(
            w.get("capabilities", {}).get("fresh_session") is True
            or agent in (w.get("capabilities", {}).get("stateless_executors") or ())
            for w in eligible
        )
        result.append(
            dict(
                id=agent,
                available=available,
                zero_extra_cost=available,
                capabilities=caps,
                fresh_session=fresh,
            )
        )
    return result


def plan_analysis(snapshot, record, *, switches=None):
    candidates = profiles(snapshot)[:1]
    p = select("analysis", candidates, [], switches=switches)
    if p is None:
        return None
    handoff = resume(record, next(x for x in candidates if x["id"] == p["provider"]))
    return dict(
        agent=p["provider"],
        prompt=record["payload"],
        timeout_seconds=30,
        wait_seconds=25,
        session_mode=handoff["mode"],
    )
