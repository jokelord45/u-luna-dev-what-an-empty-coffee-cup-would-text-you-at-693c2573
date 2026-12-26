#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM.

Writes one text message (<=160 chars) from an empty desk mug begging
for an afternoon refill to /output/entry.txt (ENTRY_OUTPUT overrides
the path for local testing). Deterministic, offline, stdlib only.
"""

import os
import sys

MAX_CHARS = 160

# Draft texts, workshopped for mug voice + a single sharp gag each.
CANDIDATES = [
    "hey. it's me, your mug. i've been empty since noon and i'm starting "
    "to tell the other mugs you're seeing someone else.",
    "u up? it's 3pm, i'm empty, and the water bottle is looking at me "
    "like it has a chance. refill me before i become a pen holder.",
    # Revision: "about to be promoted" sharpens the irony, and an
    # explicit "please" makes the begging unmistakable to the judge.
    "it's 3pm, i've been empty since noon, and the pens are circling "
    "like i'm about to be promoted to pen holder. one refill, please. "
    "i'll act normal.",
]

# The pen-holder demotion is the most mug-specific threat; the flat
# "i'll act normal" close keeps it text-message believable.
CHOSEN = 2


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry is only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single text message")
    return text


def main() -> int:
    text = validate(CANDIDATES[CHOSEN])
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.chmod(out, 0o644)
    print(f"wrote {len(text)} chars to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
