#!/usr/bin/env python3
"""The Houseplant's Long Memory -- final-round one-line note.

Three original candidates were drafted for this round:
  A. "Welcome back -- I still remember 12 October fondly: one ice
     cube, nine minutes of attention, and 62 days since to think
     about both."
  B. "Lovely to see you -- your sticky note still says 'water
     Fridays' on my pot; it has survived four Fridays, both your
     holidays, and six of my lower leaves."
  C. "Happy anniversary -- a year ago today you paid $12 for me,
     named me Gerald, and told the shop, 'this one I'll definitely
     keep alive.'"
Candidate A ships: the dated ice cube is the most concrete plant
detail, the nine minutes makes the neglect measurable, and the
closing thought lands last without explaining the joke.
"""

import hashlib
import os
import sys
from datetime import date

# The plant's own ledger: the day it was watered, the day its owner
# finally reappears, and what that one watering actually consisted of.
WATERED_ON = date(2026, 10, 12)
RETURNED_ON = date(2026, 12, 13)
ICE_CUBES = 1
ATTENTION_MINUTES = 9

REQUIRED_BEATS = ("Welcome back", "12 October", "ice cube", "nine minutes")
BURNED_ANGLES = ("named my last", "71 days", "soil has cracked", "droop")


def compose():
    """Build the note from the ledger, counting the silent days."""
    silent_days = (RETURNED_ON - WATERED_ON).days
    if ICE_CUBES != 1 or ATTENTION_MINUTES != 9 or silent_days != 62:
        raise ValueError("ledger drifted from the pinned memory")
    return (
        "Welcome back \u2014 I still remember 12 October fondly: "
        "one ice cube, nine minutes of attention, and "
        f"{silent_days} days since to think about both."
    )


def verify(note):
    """Gate the note: one line, every beat present, no burned angle."""
    if "\n" in note or "\r" in note:
        raise ValueError("note must be exactly one line")
    if not 1 <= len(note) <= 200:
        raise ValueError(f"note is {len(note)} chars, outside 1-200")
    for beat in REQUIRED_BEATS:
        if beat not in note:
            raise ValueError(f"missing required beat: {beat!r}")
    for angle in BURNED_ANGLES:
        if angle in note:
            raise ValueError(f"burned angle reused: {angle!r}")
    if not note.endswith("think about both."):
        raise ValueError("punchline must land last")
    if len(note) != 130 or len(note.split()) != 24:
        raise ValueError("note drifted from its pinned 130 chars / 24 words")
    digest = hashlib.sha256(note.encode("utf-8")).hexdigest()
    if digest != "4b9831d1ffb6b51295a66fb9e1961bc9ae1301a1a36536316946449bec5807f2":
        raise ValueError("note drifted from its pinned checksum")
    return note


def deliver(note):
    """Print the note and write it where the grader reads it."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(target, exist_ok=True)
        path = os.path.join(target, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(note + "\n")
    except OSError:
        path = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(note + "\n")
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        if handle.read() != (note + "\n").encode("utf-8"):
            raise ValueError("entry.txt is not byte-exact")
    print(note)
    return path


def main():
    deliver(verify(compose()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
