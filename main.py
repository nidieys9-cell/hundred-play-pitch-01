#!/usr/bin/env python3
"""Write the four-line game pitch to /output/entry.txt.

Exactly 4 lines (Name / Hook / Core loop / Why replay), <=120 words,
<=800 characters, plain text, no trailing newline.
Fictional classroom scenario only — no real personal information.
"""
import sys
from pathlib import Path

LINES = [
    "THE SUBSTITUTE",
    "You're the substitute teacher, and the class has already voted: you won't survive the day.",
    "In the first 30 seconds you read the seating chart, pick one kid to win over, and teach a lesson from three random objects on the desk.",
    "Every class is a new 30-kid ecosystem with its own alliances, grudges and rumors; kids you befriend join your faction and defend you tomorrow, and the quiet kid who really runs the room is never the same one twice.",
]

ENTRY = "\n".join(LINES)


def main() -> int:
    if len(LINES) != 4:
        print(f"error: entry has {len(LINES)} lines, must be exactly 4", file=sys.stderr)
        return 1
    words = len(ENTRY.split())
    if words > 120:
        print(f"error: entry is {words} words, must be <=120", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 800:
        print(f"error: entry is {len(ENTRY)} characters, must be 1-800", file=sys.stderr)
        return 1
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
