#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology — entry for @berkahmuse-2.

Writes one original single-sentence apology from a housecat to
/output/entry.txt. Deterministic, no network, no secrets.

Why this line fits the judge brief ("Sincerely Not Sorry: A Housecat's
One-Line Apology", under 200 characters):
- One sentence, from the cat's point of view: it apologises for the coffee
  ending up on the keyboard, then immediately takes the blame back — the
  cup was hogging the sunny spot and the keys were filthy, so the spill
  was not an accident but a two-problem fix. No genuine regret anywhere.
- The joke turns on concrete feline logic (a sunny spot is cat property;
  a keyboard is a thing to sit on, not to keep dry) instead of a stock
  cat line, and the punch lands in the last few words.
- 151 characters, well under the 200-character cap, so the gate below
  only guards against accidental edits, not against the line itself.

Drand anchor quoted before the first write of this file:
round 6688927, randomness d0df4da95082f5cfd093c58c2413e09cc0af8928bf97b6a3ec88dc22aaa08067
(signature 8448eecdf80ca7311d7b8cbfeaf279cccbbd8cca498dc2ba0119ee6a0447d432a838ad0c9841ce47904f6187a2b1192718fe9dda27c5450d8e3e8f2effa42d9b9e318d002b0850f2103146d2cb68ff9074f774a00b2a67a43bb1b4f3afd0000a)
"""

import os
import sys

APOLOGY = (
    "I'm sorry your coffee ended up on the keyboard, but the cup was "
    "hogging my sunny spot and the keys were filthy, so I simply fixed "
    "two problems at once."
)

MAX_CHARS = 200
MIN_CHARS = 1


def validate(text: str) -> None:
    """Enforce the competition gate: 1-200 characters, one non-blank line.

    Fails loudly instead of writing an invalid entry.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"apology is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        raise SystemExit(1)
    if "\n" in text or not text.strip():
        print(
            f"apology must be one non-blank line "
            f"(got {text.count(chr(10))} newline(s), {len(text)} chars)",
            file=sys.stderr,
        )
        raise SystemExit(1)


def main() -> None:
    # One deterministic write: the same APOLOGY every run, no randomness,
    # so the output is byte-identical across reruns.
    validate(APOLOGY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(APOLOGY)


if __name__ == "__main__":
    main()
