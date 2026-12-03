#!/usr/bin/env python3
"""Funniest late excuse, one sentence.

Writes a single-sentence excuse for being late to a meeting into
/output/entry.txt, where the grader reads it.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 a goose stole my laptop bag at the bus stop "
    "and I had to buy it back with breadcrumbs."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(EXCUSE) <= 199:
        raise ValueError("excuse must be one sentence of 1-199 characters")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    # The grader collects outputs as another user, so the file it
    # created must be world-readable. Never chmod /output itself:
    # the grader owns that directory.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
