#!/usr/bin/env python3
"""Write the meeting excuse entry to /output/entry.txt (or $OUTPUT_PATH)."""
import os

ENTRY = "Sorry! I was in this meeting in my dream — we finished early, and nobody said 'synergy.'"

assert 1 <= len(ENTRY) + 1 <= 160, len(ENTRY)


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
