#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one short line in the voice of a neglected houseplant to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os
from pathlib import Path

ENTRY = "Day 12 without water. I have begun eating my own leaves, and honestly? They taste like your broken promises."


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything.

    The sealed scorer requires UTF-8 text of 1 to 140 characters, not
    only white space, on a single line.
    """
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    # One line, no trailing newline, 1-140 characters per the gate.
    path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
