#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one funny line to /output/entry.txt: the excuse a WiFi router
gives for dropping the connection at the worst possible moment.

Deterministic: the same line on every run. No network, no clock,
no randomness, no input files — the line lives in this file.
"""

import os

ALIBI = (
    "I dropped the call on purpose when your boss said 'quick question' "
    "\u2014 that wasn't an outage, it was a rescue."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
assert 1 <= len(ALIBI) <= 140, f"alibi is {len(ALIBI)} characters"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ALIBI)
    print(ALIBI)


if __name__ == "__main__":
    main()
