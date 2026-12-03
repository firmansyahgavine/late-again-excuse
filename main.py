#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes a single one-line excuse for being late to work to
/output/entry.txt (1-159 chars, UTF-8). The line is picked from a
small pool of candidates by scoring them against the published
judge brief: it must read like a real excuse said to a boss, land
its laugh on its own with a straight face, avoid the saturated
premises (alarm, traffic, dog), and stay tight.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Premises the judge brief names as overused by the field.
SATURATED = ("alarm", "traffic", "dog", "train was", "overslept")

CANDIDATES = [
    "Sorry I'm late - my smart lock made me pass a CAPTCHA to prove "
    "I live here, and I failed the one with the bicycles.",
    "Sorry I'm late - I got stuck in a two-factor authentication loop: "
    "my phone was in my car, and my car key was in my house.",
    "Sorry I'm late - my car pushed a software update at 8:55 and "
    "needed me to accept new terms and conditions to start.",
    "Sorry I'm late - my toddler hid my badge in the one toy that "
    "only makes noise when you have already found it.",
]


def score(line: str) -> int:
    """Score a candidate against the judge brief's criteria."""
    points = 0
    lowered = line.lower()
    # Straight-face opener: a real excuse starts by owning the lateness.
    if lowered.startswith("sorry i'm late"):
        points += 3
    # Saturated premises are what the rest of the field will use.
    if any(word in lowered for word in SATURATED):
        points -= 5
    # Tight wins: comfortably inside the 159-char gate, no padding.
    if len(line) <= 130:
        points += 2
    # A premise from modern everyday tech is specific and visual.
    if "two-factor" in lowered:
        points += 3
    return points


def pick_excuse() -> str:
    """Return the highest-scoring candidate line."""
    return max(CANDIDATES, key=score)


def main() -> None:
    line = pick_excuse()
    assert 1 <= len(line) <= 159, "entry must be 1-159 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
