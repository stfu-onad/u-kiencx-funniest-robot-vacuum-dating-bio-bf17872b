#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Dating Bio entry.

Writes one dating-app bio, as written by a robot vacuum about
itself, to /output/entry.txt. The gate requires UTF-8 text of
1 to 160 characters, a single line, not only whitespace.

Angle: the vacuum sells itself the way a dating profile would —
crumbs, cables, stairs, mapping, docking — and the joke turns at
the end: it can never ghost, because it literally cannot leave
the house. "Low battery, high standards" is the flirty,
self-deprecating middle beat; the final clause is the punchline.
"""

import os

BIO = (
    "I eat crumbs, dodge cables, fear stairs — but I'll map your heart, "
    "dock with you nightly, and never ghost. Low battery, high standards — "
    "I can't leave."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(BIO) <= 160:
        raise ValueError(f"bio is {len(BIO)} chars, must be 1-160")
    if BIO != BIO.strip() or "\n" in BIO:
        raise ValueError("bio must be a single line with no surrounding whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
