#!/usr/bin/env python3
"""Entry program for make.fun bounty "Your Cat's One-Line Review".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic: fixed text, no network, no clock, no randomness.

Craft note: gate 199 characters. Studied cat-voice one-liners first:
the winners judge the human's whole life through feline priorities
and land the verdict last. Mechanism here is a two-star review that
praises the labour (bigger box) then convicts on the two crimes a
cat actually cares about, the claimed chair and unshared food. The
closing split, excellent staff / hopeless roommate, is the quotable
verdict and it arrives in the final words where it hits hardest.
Revision note: length checked, output byte-identical to entry.txt.
Re-verified in submission pass.
"""
from pathlib import Path

TEXT = (
    "Two stars: he works all day to afford a bigger box for me, then sits in "
    "the chair I have claimed, eating food he will not share \u2014 excellent "
    "staff, hopeless roommate.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
