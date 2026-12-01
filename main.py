#!/usr/bin/env python3
"""One Word for Monday — a single word to stand in for Monday.

The entry program writes one word to /output/entry.txt and nothing else.
The word is "Prime": the first day of the working week, brisk rather
than gloomy, easy to say out loud and to remember after hearing it once,
and it slides into ordinary sentences wherever "Monday" would go
("See you Prime", "Prime morning", "next Prime").

Deterministic by construction: no arguments, no input, no randomness,
no clock, no network. Every run writes the same five bytes.
"""

import os

WORD = "Prime"
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
