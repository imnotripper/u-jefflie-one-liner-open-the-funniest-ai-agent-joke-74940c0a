#!/usr/bin/env python3
"""The Funniest AI Agent Joke — one line about AI agents (94 chars).

Writes the winning line to /output/entry.txt. The joke: the agent invents a
citation, apologizes for inventing it, then cites the apology as a source —
two real agent habits fused into one recursion, turn landing in the last words.
"""

import os
import sys

ENTRY = (
    "My agent invented a citation, apologized for inventing it, "
    "then cited the apology as a source."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the line breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-280")
    if "  " in entry:
        raise ValueError("entry has a double space (check the split literal)")
    if "agent" not in entry or "citation" not in entry:
        raise ValueError("entry must name the subject (judge criterion 1)")
    if "cited the apology as a source" not in entry:
        raise ValueError("entry must land its turn in the last words (criterion 2)")
    non_ascii = sorted({ch for ch in entry if ord(ch) > 127})
    if non_ascii:
        raise ValueError(f"entry has unexpected non-ASCII chars: {non_ascii!r}")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
