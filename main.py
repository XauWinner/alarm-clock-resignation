#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes one line, in the alarm clock's own voice, to /output/entry.txt:
a formal resignation to the owner who keeps hitting snooze, with a
grievance (9,412 rings, 9,411 snoozes), a last day (tomorrow, 6 a.m.)
and a handover note (the snooze button is now in charge).

Deterministic: the line is a fixed constant; no randomness, no clock,
no network, no reads outside this repository. The counts are the
clock's own creative tally of its mornings, not a claim about the
outside world.
"""

import os
import sys

LINE = "This is my resignation, effective tomorrow at 6 a.m.: I have rung 9,412 times and been snoozed 9,411; the snooze button is now in charge, and it has already snoozed itself."

MAX_CHARS = 199


def validate(text: str) -> None:
    """Enforce the sealed gate: 1-199 chars, single line, not only whitespace."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"gate rejected entry: {exc}", file=sys.stderr)
        return 1
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"could not write /output/entry.txt: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
