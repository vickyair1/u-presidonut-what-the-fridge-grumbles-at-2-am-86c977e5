#!/usr/bin/env python3
"""Write the fridge's single-line 2 AM complaint to /output/entry.txt.

The entry text itself is fixed; this script only ensures the output
directory exists and writes that exact line with no trailing newline.
"""

import os

ENTRY = (
    "Nine months I've kept that champagne cold for a promotion that "
    "never came \u2014 2 AM, Greg, even the bubbles have given up on you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
