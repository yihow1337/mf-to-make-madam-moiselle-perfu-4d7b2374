#!/usr/bin/env python3
"""make.fun entry: an 'inspired by' DIY recipe for Madam Moiselle perfume.

The recipe lives in entry.txt beside this file, so the bytes handed to the
scorer are the bytes a reader can review in the repository. Reading is the
only input, so every run writes identical bytes.

The formula is a 50-drop pyramid -- 15 top, 15 heart, 20 base -- carried in
10 ml of perfumer's alcohol, i.e. about 20% aromatics: eau de parfum strength.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")

GATE_MAX_CHARS = 280


def recipe() -> str:
    """Return the recipe text, free of any trailing newline the editor left."""
    with open(SOURCE, encoding="utf-8") as handle:
        text = handle.read().rstrip("\n")
    if not 1 <= len(text) <= GATE_MAX_CHARS or not text.strip():
        raise SystemExit("entry.txt fails the gate: %d chars" % len(text))
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = recipe()
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(
        "wrote %s (%d chars, %d bytes)" % (target, len(text), len(text.encode())),
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
