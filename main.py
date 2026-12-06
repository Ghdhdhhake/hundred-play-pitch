#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — make.fun entry.

The contest asks for one pitch for an original game idea, written in
exactly four lines: Name, Hook (one sentence on why it is fun), Core
loop (what the player does in the first 30 seconds) and Why replay
(what makes every run different and pulls you back). Entries stay
within 120 words or 800 characters and are plain text. The sealed
scorer only accepts 1 to 800 characters, so the assert below
enforces that cap before any file is written.

The pitch is "Shelf Life": a corner shop where every item expires in
real time and the customers are as impatient as the milk. The core
loop is a 30-second rush of restocking, repricing and rescuing
expiring goods; replayability comes from a new street, new regulars
and a new expiry disaster every run. Exactly four lines, 65 words,
358 characters, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: "Shelf Life" — a corner shop where everything expires.
# The expiry clock is the whole game: it makes the first 30 seconds
# urgent and makes every run rot differently.
ENTRY = """Name: Shelf Life
Hook: You run a corner shop where every item expires in real time, and the customers are as impatient as the milk.
Core loop: Restock, reprice and rescue the day's expiring stock before the 30-second rush empties your shelves.
Why replay: A new street, new regulars and a new expiry disaster every run, so no two shops ever rot the same way."""


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 800
    assert len(ENTRY.split()) <= 120
    assert ENTRY.count("\n") == 3
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
