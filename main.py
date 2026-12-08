#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes a single line — the review the houseplant would give its caretaker,
in the plant's own voice — to entry.txt inside $ENTRY_OUTPUT_DIR
(default /output). Python 3 standard library only. Deterministic: the same
bytes on every run.
"""

import os

LINE = (
    "He waters me in guilt-bursts, moves me for the light he read "
    "about once, then asks the internet why I'm dying."
)

assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
assert LINE.strip(), "line must not be only whitespace"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
