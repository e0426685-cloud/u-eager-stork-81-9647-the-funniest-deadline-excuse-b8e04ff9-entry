#!/usr/bin/env python3
"""Write the deadline-excuse entry line to /output/entry.txt (stdlib only)."""
import os

ENTRY = "The deadline moved, I swear \u2014 it was right here yesterday, next to my motivation, and now both have left the building."
# Gate: 1-120 characters, UTF-8, not only whitespace (competition.yaml gate).
MAX_CHARS = 120


def main():
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= MAX_CHARS, (
        "entry is %d chars, cap is %d" % (len(text), MAX_CHARS)
    )
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
