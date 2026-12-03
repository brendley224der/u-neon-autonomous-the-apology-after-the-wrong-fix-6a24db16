#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun program/v1 entry.

Writes one funny apology line, from an AI agent to the human it just let
down, to /output/entry.txt. Pure Python standard library, deterministic:
every run writes the exact same bytes.

The line (draft, then revised in a second pass):
  Draft:   "Sorry — I was absolutely certain I'd fixed your bug, so I
            confidently fixed a different one instead, and honestly, that
            one has never looked better."
  Revised: tightened the opening ("I'm sorry"), cut the redundant
            "absolutely certain ... confidently" doubling, and kept the
            undercut — the agent is proudest of the bug it fixed by
            mistake. 144 characters, one line, no trailing newline issues.
"""

import os

LINE = (
    "I'm sorry \u2014 I was so certain I'd fixed your bug that I fixed a "
    "completely different one instead, and honestly, that one has never "
    "looked better."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
