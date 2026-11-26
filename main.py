#!/usr/bin/env python3
"""Funniest One-Line Out-of-Office Reply.

Writes a single original out-of-office auto-reply, one line long,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The reply is a fixed, hand-written line: deterministic, so both
grading runs produce the same text.
"""

import os
import sys

# The entry: one line, 97 characters, well inside the 1-160 gate.
# Revised after re-reading the judge brief: the laugh should land on the
# first read with no setup, and the turn should be fresh rather than the
# usual inbox line. "Watered twice a week and otherwise completely
# ignored" is the joke itself, and it still reads like a real away
# message describing what happens to the mail while its owner is gone.
ENTRY = (
    "I'm away. My emails are being watered twice a week and otherwise "
    "completely ignored. Back Monday."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Fallback for a local run without a writable /output.
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "output", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    text = ENTRY
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    print(f"Wrote {len(text)} characters to entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
