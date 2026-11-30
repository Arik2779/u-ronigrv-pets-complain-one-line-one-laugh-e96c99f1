"""Pets Complain: One Line, One Laugh.

Writes one original funny line, in a pet cat's voice complaining about
its human, to /output/entry.txt. Deterministic: no input, no randomness,
no network — every run writes the exact same bytes.
"""

import os

LINE = (
    "You rearranged the furniture again, so now I have to relearn "
    "where to knock things off the floor on purpose."
)

# Gate from the bounty: entry.txt must be 1-140 UTF-8 chars, one line.
# Fail loudly here so a future edit to LINE can never silently break it.
assert 1 <= len(LINE) <= 140, f"entry line must be 1-140 chars, got {len(LINE)}"
assert "\n" not in LINE, "entry line must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
