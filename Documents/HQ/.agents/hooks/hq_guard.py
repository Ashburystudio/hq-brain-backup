#!/usr/bin/env python3
"""Deterministic PreToolUse safety gate for HQ Antigravity sessions."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

FORBIDDEN_PATH_FRAGMENTS = (
    "business team/clients",
    "business team/pipeline",
    "ashbury studios/clone",
)

SECRET_PATTERNS = (
    ("Anthropic API key", re.compile(r"sk-ant-[A-Za-z0-9_-]{10,}")),
    ("Google API key", re.compile(r"AIzaSy[A-Za-z0-9_-]{20,}")),
    ("Stripe live key", re.compile(r"sk_live_[A-Za-z0-9]{10,}")),
    ("Stripe restricted live key", re.compile(r"rk_live_[A-Za-z0-9]{10,}")),
    ("GitHub PAT", re.compile(r"ghp_[A-Za-z0-9]{20,}")),
    ("Slack bot token", re.compile(r"xoxb-[A-Za-z0-9-]{15,}")),
)

DESTRUCTIVE_DELETE_PATTERNS = (
    re.compile(r"\bremove-item\b[^\n\r]*-(recurse|force)\b", re.IGNORECASE),
    re.compile(r"\brm\s+-[a-z]*r[a-z]*f|\brm\s+-[a-z]*f[a-z]*r", re.IGNORECASE),
    re.compile(r"\brmdir\s+/s\b", re.IGNORECASE),
    re.compile(r"\bdel\s+/s\b", re.IGNORECASE),
)


def allow() -> int:
    print(json.dumps({"decision": "allow"}))
    return 0


def deny(reason: str) -> int:
    print(json.dumps({"decision": "deny", "reason": reason}))
    return 0


def norm(text: str) -> str:
    return text.replace("\\", "/").lower()


def is_guard_self(path_str: str) -> bool:
    p = norm(path_str)
    return p.endswith("/hq_guard.py") or p.endswith("/verify_hooks.py")


def check_firewall(tool_name: str, args: dict) -> str | None:
    path_str = str(args.get("Path") or "")
    cmd_str = str(args.get("CommandLine") or "")
    if path_str and is_guard_self(path_str):
        return None
    if "backup_brain.py" in norm(cmd_str):
        return None
    for label, candidate in (("Path", path_str), ("CommandLine", cmd_str)):
        n = norm(candidate)
        for frag in FORBIDDEN_PATH_FRAGMENTS:
            if frag in n:
                return f"HQ Firewall: {label} accesses restricted folder '{frag}'."
    return None


def check_secrets(tool_name: str, args: dict) -> str | None:
    if tool_name not in ("write_file", "edit_file"):
        return None
    path_str = str(args.get("Path") or "")
    if is_guard_self(path_str):
        return None
    blobs: list[str] = []
    for key in ("Content", "Replacement"):
        val = args.get(key)
        if isinstance(val, str):
            blobs.append(val)
    for item in args.get("Edits") or []:
        if isinstance(item, dict) and isinstance(item.get("Replacement"), str):
            blobs.append(item["Replacement"])
    combined = "\n".join(blobs)
    for label, pat in SECRET_PATTERNS:
        if pat.search(combined):
            return f"Zero Secrets Rule: refused to write {label} pattern."
    return None


def check_no_delete(tool_name: str, args: dict) -> str | None:
    if tool_name != "run_command":
        return None
    cmd = str(args.get("CommandLine") or "")
    for pat in DESTRUCTIVE_DELETE_PATTERNS:
        if pat.search(cmd):
            n = norm(cmd)
            if "_trash" in n or "/scratch" in n:
                return None
            return "Never Delete Rule: destructive recursive delete blocked (move to _trash/ instead)."
    return None


def check_outreach(tool_name: str, args: dict) -> str | None:
    if tool_name != "write_file":
        return None
    path_str = str(args.get("Path") or "")
    name = Path(path_str).name.lower()
    if "outreach" not in name or not name.endswith(".json"):
        return None
    content = args.get("Content")
    if not isinstance(content, str):
        return None
    try:
        data = json.loads(content)
    except json.JSONDecodeError as exc:
        return f"Outreach Gate: invalid JSON ({exc})."

    if isinstance(data, list):
        records = data
    elif isinstance(data, dict):
        records = data.get("drafts") or data.get("leads") or [data]
    else:
        return None

    for idx, rec in enumerate(records):
        if not isinstance(rec, dict):
            continue
        if rec.get("send") is True or rec.get("auto_send") is True:
            return f"Outreach Gate: record #{idx + 1} has send/auto_send enabled (draft-only lock)."
        email = str(rec.get("email") or "").strip().lower()
        if email:
            sources_raw = rec.get("email_sources") or rec.get("verified_sources") or []
            if isinstance(sources_raw, str):
                sources_norm = sources_raw.lower()
            elif isinstance(sources_raw, list):
                sources_norm = " ".join(str(x).lower() for x in sources_raw)
            else:
                sources_norm = ""
            if email not in sources_norm:
                return f"Outreach Gate: guessed email '{email}' not found in email_sources."
    return None


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return allow()

    tool_call = payload.get("toolCall") or {}
    tool_name = str(tool_call.get("name") or "")
    args = tool_call.get("args") or {}
    if not isinstance(args, dict):
        return allow()

    for checker in (check_firewall, check_secrets, check_no_delete, check_outreach):
        reason = checker(tool_name, args)
        if reason:
            return deny(reason)
    return allow()


if __name__ == "__main__":
    raise SystemExit(main())
