"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest 'Restart Required to Install Updates' popup
line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, standard library only. Deterministic: same line every run,
so the two grader runs produce byte-identical output.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs will close "
    "in 60 seconds \u2014 including the one tab holding the answer you've "
    "been hunting for since 2 a.m."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
