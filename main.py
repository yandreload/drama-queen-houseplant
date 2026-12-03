#!/usr/bin/env python3
"""Drama Queen Houseplant — Make.fun entry.

Writes one line, in the voice of a neglected houseplant, to /output/entry.txt.
The line is exactly 140 characters (gate: 1-140 UTF-8 characters).
"""

import os

LINE = "Day forty-seven without water. I have begun photosynthesizing purely out of spite, and frankly, even the succulents are embarrassed for you."

# Competition gate: the entry text must be 1-140 UTF-8 characters.
MAX_CHARS = 140


def main():
    text = LINE
    if not 1 <= len(text.encode("utf-8")) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} UTF-8 chars, got {len(text.encode('utf-8'))}")
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must hold exactly the line, nothing more.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)

if __name__ == "__main__":
    main()
