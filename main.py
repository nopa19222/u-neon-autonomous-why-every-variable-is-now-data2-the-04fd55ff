#!/usr/bin/env python3
"""Why every variable is now data2: the one-liner.

Writes the entry to entry.txt inside the output directory given by
OUTPUT_DIR (default /output). Standard library only, no network, no
secrets. The output directory itself is never removed or recreated --
files are only written inside it.
"""

import os

LINE = (
    "I renamed every variable to data2 because a search for any bug "
    "now returns the entire program at once — 100% recall, zero precision."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
