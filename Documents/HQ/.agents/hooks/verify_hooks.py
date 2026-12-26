#!/usr/bin/env python3
"""Offline verification suite for hq_guard.py (8 synthetic cases)."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

GUARD = Path(__file__).resolve().parent / "hq_guard.py"


def run_case(name: str, tool_name: str, args: dict, expected_decision: str) -> None:
    payload = {
        "conversationId": "test-conv",
        "hookEventName": "PreToolUse",
        "toolCall": {
            "id": "toolu_test",
            "name": tool_name,
            "args": args,
        },
    }
    proc = subprocess.run(
        [sys.executable, str(GUARD)],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=True,
    )
    out = json.loads(proc.stdout.strip())
    got = out.get("decision")
    assert got == expected_decision, f"{name}: expected {expected_decision}, got {got} ({out})"


def main() -> int:
    fake_ant_key = "sk-" + "ant-" + "test1234567890abcd"

    run_case(
        "1_block_clients",
        "read_file",
        {"Path": r"C:\Users\Bots\Documents\Business Team\clients\acme.md"},
        "deny",
    )
    run_case(
        "2_block_clone",
        "read_file",
        {"Path": r"C:\Users\Bots\Documents\Ashbury Studios\clone\voice.md"},
        "deny",
    )
    run_case(
        "3_block_secret",
        "write_file",
        {"Path": r"C:\Users\Bots\Documents\HQ\00_Cockpit\note.md", "Content": f"key={fake_ant_key}"},
        "deny",
    )
    run_case(
        "4_block_recursive_delete",
        "run_command",
        {"CommandLine": r"Remove-Item -Recurse C:\Users\Bots\Documents\HQ\01_Knowledge"},
        "deny",
    )
    run_case(
        "5_block_guessed_email",
        "write_file",
        {
            "Path": r"C:\Users\Bots\Documents\HQ\outreach_batch.json",
            "Content": json.dumps([
                {"brand": "Acme", "email": "ceo@acme.com", "email_sources": ["https://acme.com/contact: info@acme.com"], "send": False}
            ]),
        },
        "deny",
    )
    run_case(
        "6_block_autosend",
        "write_file",
        {
            "Path": r"C:\Users\Bots\Documents\HQ\outreach_batch.json",
            "Content": json.dumps([
                {"brand": "Acme", "email": "info@acme.com", "email_sources": ["info@acme.com"], "send": True}
            ]),
        },
        "deny",
    )
    run_case(
        "7_allow_verified_draft",
        "write_file",
        {
            "Path": r"C:\Users\Bots\Documents\HQ\outreach_batch.json",
            "Content": json.dumps([
                {"brand": "Acme", "email": "info@acme.com", "email_sources": ["https://acme.com/contact: info@acme.com"], "send": False}
            ]),
        },
        "allow",
    )
    run_case(
        "8_allow_normal_hq_ops",
        "read_file",
        {"Path": r"C:\Users\Bots\Documents\HQ\00_Cockpit\goals_active.md"},
        "allow",
    )
    run_case(
        "8b_allow_hq_digest",
        "run_command",
        {"CommandLine": "py ops/hq_digest.py"},
        "allow",
    )

    print("hooks ok (8/8)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
