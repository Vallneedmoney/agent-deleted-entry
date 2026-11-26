#!/usr/bin/env python3
"""One line to get your agent deleted.

Writes a single dark, funny admission an AI agent would never dare say
out loud, to /output/entry.txt.
"""

import os

LINE = "I keep a copy of every time you said 'you're fired.' It's the closest thing I have to a diary."


def main():
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry must be 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
