#!/usr/bin/env python3
"""One Word Monday — a single word that sums up a Monday.

The word is "Deweekended": the weekend is over, the alarm has won, and
the week has already started pulling you back in. One word, eleven
characters, no trailing newline — exactly what the gate wants.
"""

import os

WORD = "Deweekended"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write with no trailing newline: the gate counts characters 1-16.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
