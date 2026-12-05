#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: the day the world ends, with a
short funny reason. The program is deterministic and takes no input.
"""

import os

# The prediction: a specific date whose joke only works on that date.
# Pi Day (3/14) fits the reason exactly: the universe rounds us off to
# pi itself, 3.14, and stops there.
LINE = (
    "March 14, 2033: the world ends on Pi Day, when the universe "
    "finally rounds humanity down to 3.14 and calls it a day."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
