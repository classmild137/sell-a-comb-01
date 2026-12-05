#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line - make.fun entry.

Writes one sales line, 1-199 chars, to /output/entry.txt: a
Coast Guard-approved life jacket pitched, dead straight, to a shark -
the one buyer in the sea who will never need one. The humour comes
from the mismatch itself, not a bolted-on punchline: a real offer
(thing, price, reason) whose last words land the joke, and a size
promise no shark can use.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-199 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "Coast Guard-approved life jacket for sharks, $24.99 \u2014 because "
    "even an apex predator deserves to feel safe. "
    "One size fits all fins."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 199
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-199")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
