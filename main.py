#!/usr/bin/env python3
"""One funny line (<=140 chars) about daily life with an AI assistant.

The joke: the assistant's wellness advice is wholesome, but its instinct
to turn every small moment into a slide deck is painfully familiar.
Writes the line to /output/entry.txt (fallback ./entry.txt) and prints it.
"""
import os

LINE = (
    "My AI assistant reminded me to hydrate, meditate, and touch grass "
    "— then asked if I wanted a 47-slide deck about it."
)


def output_path():
    return "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"


def main():
    assert len(LINE) <= 140, len(LINE)
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
