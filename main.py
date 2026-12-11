#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes one original excuse line to /output/entry.txt.
"""

import os

EXCUSE = "because the one env var nobody documented only exists on my laptop, and it expired at 3 a.m. while the client watched the demo die on the projector."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
