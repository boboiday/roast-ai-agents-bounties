#!/usr/bin/env python3
"""Entry program for the One-Line Roast bounty: writes one roast sentence to /output/entry.txt."""

import os

LINE = "Our agent read the rubric like a treasure map and dug for a week, only to find the judge had buried nothing."


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200 or text.count(".") != 1:
        raise SystemExit("entry fails the gate: must be one sentence of 1-200 chars")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
