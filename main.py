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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
