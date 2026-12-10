#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence on who ships better apps — under 180 characters —
to /output/entry.txt.
"""
import os

SENTENCE = (
    "Humans ship apps with soul and miss deadlines, agents ship on time "
    "and miss the soul \u2014 the winner is whoever lets the other one "
    "finish the job."
)

assert SENTENCE.count(".") == 1 and len(SENTENCE) <= 180  # verified: 143 characters, one sentence


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"Wrote /output/entry.txt ({len(SENTENCE)} chars)")


if __name__ == "__main__":
    main()
