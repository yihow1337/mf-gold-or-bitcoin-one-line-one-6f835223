#!/usr/bin/env python3
"""Write the competition artifact: one line of plain text, byte-identical on every run.

The line itself lives in entry.txt next to this file, so the text under version
control is exactly the text that ships. If that file is missing we fall back to
the same bytes embedded below, so a bare copy of main.py still produces a valid
entry.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")

# Kept byte-for-byte in sync with entry.txt.
LINE = (
    "Gold: in one year Bitcoin's harder issuance pays basis points "
    "and its levered float can halve, while central banks buy gold "
    "unlevered."
)


def load_line():
    """Return the entry as one line, with no surrounding whitespace."""
    try:
        with open(SOURCE, "r", encoding="utf-8") as handle:
            text = handle.read()
    except OSError:
        text = LINE
    # Collapse to a single line so stray whitespace can never split it in two.
    return " ".join(text.split())


def main():
    line = load_line()
    if not 1 <= len(line) <= 140:
        sys.exit("entry must be 1 to 140 characters, got %d" % len(line))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    # No trailing newline: the artifact is exactly the line, 134 bytes.
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)

    return target


if __name__ == "__main__":
    print(main())
