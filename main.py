#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes the review one cat would file on its human's life choices:
the career, the hours, the money -- all judged by feline standards.
"""

import os

LINE = (
    "My human works all day to buy my salmon and eats noodles himself: "
    "five stars for loyalty, two for the life choices."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-199 non-blank chars.
    assert 1 <= len(LINE) <= 199 and LINE.strip(), "entry line violates gate"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
