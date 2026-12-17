#!/usr/bin/env python3
"""Write a three-step rescue for the edible top layer of scorched rice."""
from pathlib import Path

ENTRY = (
    "1. Off heat, don't stir: stirring drags smoke and char through good rice. "
    "2. Spoon only the pale top layer shallowly into a warm bowl, stopping well "
    "above the dark crust. 3. Lay bread on top, cover with a towel 5 minutes to "
    "absorb smoke, remove it, then fluff gently with a fork."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
