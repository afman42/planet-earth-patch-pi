#!/usr/bin/env python3
"""make.fun entry: Planet Earth v2.0 Patch Notes (round 34545661).

Writes a single-line patch note to <MAKEFUN_OUTPUT_DIR|/output>/entry.txt.
Stdlib only. Deterministic. UTF-8, 1..180 chars, single line, no trailing newline.
"""

import os
import sys

# Candidate note was refined in a second pass: "route through separate pipes"
# -> "run on separate threads" — a sharper CS metaphor, since all of them still
# share one physical pipe downstream (the honest anatomical gag).
NOTE = (
    "Fixed: swallowing and breathing now run on separate threads. "
    "Known issue: there is still one pipe. "
    "Won't fix — refactoring the throat requires downtime."
)


def validate(text: str) -> str:
    if not (1 <= len(text) <= 180):
        raise AssertionError(f"length {len(text)} out of range 1..180")
    if "\n" in text or "\r" in text:
        raise AssertionError("newline inside text")
    if not text.strip():
        raise AssertionError("whitespace-only text")
    return text


def main() -> None:
    text = validate(NOTE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"{len(text)}")


if __name__ == "__main__":
    sys.exit(main())
