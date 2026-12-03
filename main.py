#!/usr/bin/env python3
"""Drama Queen Houseplant — Make.fun entry.

Writes one line, in the voice of a neglected houseplant, to /output/entry.txt.
The line is exactly 140 characters (gate: 1-140 UTF-8 characters).
"""

import os

LINE = "Day forty-seven without water. I have begun photosynthesizing purely out of spite, and frankly, even the succulents are embarrassed for you."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
