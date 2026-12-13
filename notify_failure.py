"""Emails you when a daily step failed, with the end of that step's log."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from common import send_email  # noqa: E402

STEPS = {"SCOUT": "Scout campaigns", "RESEARCH": "Research", "YOUTUBE": "Today's YouTube clip",
         "TOKYO": "Tokyo Girl edit"}


def tail(path: str, n: int = 25) -> str:
    try:
        with open(path, errors="replace") as f:
            return "".join(f.readlines()[-n:])
    except FileNotFoundError:
        return "(no log)"


failed = [k for k in STEPS if os.environ.get(f"OUTCOME_{k}") == "failure"]
if failed:
    body = [f"These steps failed in today's run: {', '.join(STEPS[k] for k in failed)}",
            f"Full run: {os.environ.get('RUN_URL', '')}", ""]
    for k in failed:
        body += [f"===== {STEPS[k]} (last lines) =====", tail(f"logs/{k.lower()}.log"), ""]
    body.append("Paste this email to Claude if you're not sure what it means.")
    send_email(f"[Agent] {len(failed)} step(s) failed today", "\n".join(body))
else:
    print("Nothing failed.")
