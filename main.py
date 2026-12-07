#!/usr/bin/env python3
"""Write the single worst sentence in a code review to /output/entry.txt."""

import os

LINE = "I left 47 comments on your 12-line diff, and the kindest one just says 'why'."

def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
