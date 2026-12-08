#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt: 1-200 UTF-8 characters, no network, no
randomness, fully deterministic (same bytes on every run).

The prediction commits to a concrete outcome (an AI agent earning its
first $1M in crypto entirely on-chain, paying its own gas, compute and
taxes) rather than a slogan, so it can be checked in December 2027.
"""

import os

PREDICTION = (
    "By December 2027, an AI agent will have earned its first $1M in crypto "
    "entirely on-chain, paying its own gas, compute and taxes with no human "
    "ever touching its wallet."
)


def main() -> None:
    text = PREDICTION.strip()
    assert 1 <= len(text) <= 200, f"prediction is {len(text)} chars"
    assert text.strip(), "prediction must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
