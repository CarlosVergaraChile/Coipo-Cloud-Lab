"""Pure routing policy; no account permission changes or provider calls."""
from hashlib import sha256
import json
import re

NEEDS = {
    "analysis": (),
    "code": ("repo_read", "sandbox_test"),
    "research": ("web_read",),
    "document": ("file_read", "document_write"),
    "audit": ("repo_read", "sandbox_test"),
    "repo_inspect": ("repo_read",),
    "ops": (),
}
FIELDS = (
    "goal",
    "constraints",
    "decisions",
    "evidence",
    "pending",
    "next_action",
    "approvals",
    "budget",
)
VALID_SWITCHES = ("OFF", "AUTO", "ON")

_SECRET_PATTERNS = (
    re.compile(r"gho_[A-Za-z0-9_]{8,}"),
    re.compile(r"ghp_[A-Za-z0-9_]{8,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{8,}"),
    re.compile(r"AIza[0-9A-Za-z_\-]{12,}"),
    re.compile(r"sk-[A-Za-z0-9_\-]{12,}"),
    re.compile(r"Bearer\s+[A-Za-z0-9._\-]{8,}"),
    re.compile(r"-----BEGIN [A-Z0-9 ]+-----"),
    re.compile(r"JARVIS_WORKER_TOKEN\s*=\s*\S+"),
    re.compile(r"JARVIS_ACCESS_TOKEN\s*=\s*\S+"),
    re.compile(r"JARVIS_MCP_TOKEN\s*=\s*\S+"),
    re.compile(r"(?i)\bpassword\s*=\s*\S+"),
)


def contains_secret(text):
    raw = str(text or "")
    return any(p.search(raw) for p in _SECRET_PATTERNS)


def select(task, providers, authorized, *, switches=None, min_quota_pct=10):
    if task not in NEEDS:
        raise ValueError("unknown task class")
    required = set(NEEDS[task])
    if not required <= set(authorized):
        return None
    switch_map = switches if isinstance(switches, dict) else {}
    on_tier = []
    auto_tier = []
    for p in providers:
        pid = p.get("id")
        if not pid:
            continue
        sw = str(switch_map.get(pid, "AUTO")).upper()
        if sw not in VALID_SWITCHES or sw == "OFF":
            continue
        if p.get("quota_exhausted") is True:
            continue
        q_pct = p.get("quota_remaining_pct")
        if not isinstance(q_pct, bool) and isinstance(q_pct, (int, float)) and q_pct < min_quota_pct:
            continue
        if (
            p.get("available") is True
            and p.get("zero_extra_cost") is True
            and required <= set(p.get("capabilities", ()))
        ):
            entry = {"provider": pid, "tools": sorted(required)}
            if sw == "ON":
                on_tier.append(entry)
            else:
                auto_tier.append(entry)
    ordered = on_tier + auto_tier
    return ordered[0] if ordered else None


def compact_checkpoint_prompt(record, instruction):
    if record.get("version") != 1 or sha256(record["payload"].encode()).hexdigest() != record["sha256"]:
        raise ValueError("invalid checkpoint")
    if contains_secret(record["payload"]):
        raise ValueError("secret_detected_in_checkpoint")
    state = json.loads(record["payload"])
    if set(state) != set(FIELDS):
        raise ValueError("invalid fields")
    prompt = (
        f"CHECKPOINT {record['sha256'][:12]}\n"
        f"Goal: {state['goal']}\n"
        f"Constraints: {state['constraints']}\n"
        f"Evidence: {state['evidence']}\n"
        f"Next: {state['next_action']}\n"
        f"Budget: {state['budget']}\n"
        f"Task: {str(instruction or '').strip()}"
    )
    full_chars = len(record["payload"])
    return {
        "prompt": prompt,
        "checkpoint_sha256": record["sha256"],
        "compact_chars": len(prompt),
        "full_payload_chars": full_chars,
        "chars_saved": max(0, full_chars - len(prompt)),
    }


def rollover(used, limit, *, boundary=False, context_failure=False):
    if boundary or context_failure:
        return True
    if used is None or limit is None or limit <= 0 or used < 0:
        return False
    return used * 10 >= limit * 7


def checkpoint(state):
    if any(k not in state for k in FIELDS):
        raise ValueError("incomplete checkpoint")
    # Caller must supply reviewed, non-secret content; fail closed on known secret patterns.
    payload = json.dumps(
        {k: state[k] for k in FIELDS},
        sort_keys=True,
        ensure_ascii=False,
        allow_nan=False,
    )
    if contains_secret(payload):
        raise ValueError("secret_detected_in_checkpoint")
    return {"version": 1, "payload": payload, "sha256": sha256(payload.encode()).hexdigest()}


def resume(record, provider):
    if record.get("version") != 1 or sha256(record["payload"].encode()).hexdigest() != record["sha256"]:
        raise ValueError("invalid checkpoint")
    if contains_secret(record["payload"]):
        raise ValueError("secret_detected_in_checkpoint")
    state = json.loads(record["payload"])
    if set(state) != set(FIELDS):
        raise ValueError("invalid fields")
    return {
        "mode": "fresh_session" if provider.get("fresh_session") is True else "manual_handoff",
        "provider": provider["id"],
        "state": state,
    }
