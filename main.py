#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes a single sales line (1-199 characters) to /output/entry.txt.

The line is a dead-straight pitch: it names the comb, gives a price,
and sells it to a bald man on the one place a comb still finds work --
his beard, his moustache, his eyebrows, and the beard he has not grown yet.
The laugh lands in the last few words.
"""

import os

ENTRY = (
    "This $4.99 comb is guaranteed to find hair on a bald man, sir -- "
    "it glides through beards, moustaches, eyebrows, and the beard you "
    "haven't grown yet."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry is {len(line)} characters, must be 1-199")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
