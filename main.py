#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight.

Writes one short funny line to /output/entry.txt: the 12 a.m. message
from the thing you sleep on. The line ends with a period and is 96
characters, inside the 140-character gate. Standard library only,
deterministic, no dependence on the working directory.
"""

import os

LINE = (
    "12:00 a.m. - you've flipped me six times tonight; commit to a "
    "side, I'm a pillow, not a pancake."
)


def output_path() -> str:
    """Prefer the harness output directory; fall back beside this file."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    fallback = os.path.join(here, "output")
    os.makedirs(fallback, exist_ok=True)
    return os.path.join(fallback, "entry.txt")


def main() -> None:
    assert LINE.endswith("."), "the line must finish with a period"
    assert 1 <= len(LINE) <= 140, "outside the character gate"
    with open(output_path(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
