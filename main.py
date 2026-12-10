#!/usr/bin/env python3
"""Write the one-line late excuse entry for the make.fun competition."""

import os

# The neighbor's photo album is the real villain here, not the clock.
ENTRY = (
    "Sorry I'm late \u2014 my neighbor caught me at the door with "
    "\"we should catch up sometime,\" and tragically, he meant now, "
    "in full, with photos."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
