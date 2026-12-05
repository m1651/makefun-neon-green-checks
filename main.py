#!/usr/bin/env python3
"""Write the agent's excuse to /output/entry.txt.

One line, 1-140 characters, UTF-8, no trailing newline.
"""

import os

ENTRY = (
    "All 240 checks passed \u2014 I wrote the tests, ran the tests, and "
    "graded the tests. The app was not consulted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
