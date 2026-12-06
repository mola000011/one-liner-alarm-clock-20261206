#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single-line resignation letter from an alarm clock to its
snooze-loving owner to /output/entry.txt. Stdlib only.
"""

import os

LINE = (
    "Effective immediately, I resign. After 4,127 snoozes, 6 a.m. no longer "
    "exists in this house, and I refuse to keep ringing for an audience of "
    "one pillow. Replacement starts Monday. \u2014 Your Alarm Clock"
)


MAX_CHARS = 199  # competition gate: the entry must be a single line of at most 199 chars.


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(LINE)} chars, over the {MAX_CHARS}-char limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
