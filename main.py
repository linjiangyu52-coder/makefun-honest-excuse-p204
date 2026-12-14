#!/usr/bin/env python3
"""The Honest Excuse: one line for a boss, after a missed deadline.

Confession first, punchline last: the plan was always a Thursday
11 p.m. panic, Thursday got double-booked, and only the panic
kept the appointment. Specific enough to be true, small enough
for a boss to forgive.
"""

import os
import sys

TITLE = "The Panic Arrived on Time"

EXCUSE = (
    "I left it for my usual Thursday 11 p.m. panic, "
    "but Thursday got double-booked — the panic arrived on time, "
    "the work didn't."
)

MAX_CHARS = 280


def check(line: str) -> str:
    """Return the line if it fits the gate, else raise."""
    line = line.strip()
    if not line:
        raise ValueError("excuse is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> int:
    line = check(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
