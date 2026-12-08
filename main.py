#!/usr/bin/env python3
"""One-liner about data2: hand entry.txt to the make.fun output folder."""

import os
import sys


def load_line():
    folder = os.path.dirname(os.path.realpath(__file__))
    with open(os.path.join(folder, "entry.txt"), encoding="utf-8") as f:
        line = f.read()
    if not line.strip():
        raise ValueError("entry.txt is empty")
    return line


def save_line(line):
    target_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


def main():
    save_line(load_line())
    return 0


if __name__ == "__main__":
    sys.exit(main())
