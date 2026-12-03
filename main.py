#!/usr/bin/env python3
"""Write the competition entry line to entry.txt.

Entry for make.fun competition u-kangdanker-the-one-line-laugh-off-2ad8b2c9
("The One-Line Laugh-Off"). Writes a single funny line of text to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the variable
is unset). Python 3.13 standard library only.
"""

import os
import sys

LINE = (
    "At 11:47 p.m., the self-checkout accused me of stealing my own "
    "bananas; I apologized to a machine and paid twice, in cash, like a "
    "criminal."
)


def main() -> int:
    # Gate self-check: the sealed scorer requires 1-200 chars of UTF-8
    # text, not only whitespace. Fail loudly instead of writing a bad entry.
    if not (1 <= len(LINE) <= 200):
        print(f"ERROR: entry is {len(LINE)} chars, outside the 1-200 gate",
              file=sys.stderr)
        return 1
    if not LINE.strip():
        print("ERROR: entry is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
