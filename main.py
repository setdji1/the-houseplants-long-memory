#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun bounty entry.

Writes a single line: the note a neglected houseplant leaves for the
person who forgot to water it. Polite on the surface, cutting underneath.
"""

import os

LINE = "Don't worry about me \u2014 the cracks in my soil are just my way of keeping count."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
