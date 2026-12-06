#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to /output/entry.txt
(UTF-8, 1-120 characters): a two-star verdict on the food service,
the closed doors and the laptop that is now a bed — settled at 3am,
when the cat takes its complaint directly to the human's face.
"""

import os

LINE = (
    "Two stars: food late, doors locked, laptop warm \u2014 "
    "at 3am I sprint laps over his face till service improves."
)

# The gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 120
# characters, not only white space. Fail loudly here instead of writing
# an entry the sealed scorer would refuse.
assert 1 <= len(LINE) <= 120, f"entry is {len(LINE)} characters, gate is 1-120"
assert LINE.strip(), "entry must not be only white space"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
