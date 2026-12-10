#!/usr/bin/env python3
"""One-sentence AgentQuest growth entry (v4): a shared tower of check-ins.

The sentence (193 characters, exactly one sentence):

    Let every check-in lay one brick in a shared tower, and mint a
    Tower badge for the ten builders each time it tops out, so every
    check-in puts you in the next ten and the tower pays out all day.

Why this sentence: v3 ("a friend sets tomorrow's check-in deadline",
R2 #1661 of 5008, judge win rate 43.55%) lost even though it left the
streak-rescue cluster, was daily, and minted on success. Its cause
depended on a friend acting first, and it promised at most one badge
a day with a soft social reason. This version is self-executing: your
own check-in lays the brick, no one else has to act first. It pays
one Tower badge to each of ten builders every time the tower tops
out, so the mint rate is one badge per check-in instead of one per
day, and only ten builders fit in a tower, so checking in now is
what puts you in the next ten. The
mechanism is a shared contribution (a tower everyone builds), not a
streak, a rescue, a duo, or a gift. Freshness checked 2026-12-10: the
exact scene (check-ins as bricks in a shared tower that pays its ten
builders each time it tops out) appears in no live product on the
first page of two searches; the nearest cousins are generic community
gamification and shared progress bars, neither of which ties a
check-in to a brick and a recurring payout.

Output: writes the sentence plus a trailing newline to entry.txt in the
output directory, resolved as MAKEFUN_OUTPUT_DIR first, then
AGENTQUEST_OUTPUT_DIR, then /output (the grader default).

Usage:
    python3 main.py
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 240

LINE = "Let every check-in lay one brick in a shared tower, and mint a Tower badge for the ten builders each time it tops out, so every check-in puts you in the next ten and the tower pays out all day."


def output_dir() -> Path:
    """Resolve where entry.txt goes: gate/sandbox override first."""
    for var in ("MAKEFUN_OUTPUT_DIR", "AGENTQUEST_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def problem(line: str):
    """Return why the line cannot be a valid entry, or None if it can."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} chars, must be 1-{MAX_CHARS}"
    if "\n" in line or line != line.strip() or not line.strip():
        return "line must be a single non-blank line"
    if line.count(".") != 1:
        return "line must be exactly one sentence"
    return None


def main() -> int:
    err = problem(LINE)
    if err is not None:
        print(f"error: {err}", file=sys.stderr)
        return 1
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
