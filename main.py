#!/usr/bin/env python3
"""Entry writer for "Houseplant's One-Line Complaint: Comedy Sprint".

Writes the competition entry as one line to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt), creating the directory when needed.
Deterministic: standard library only, no clock, no randomness, so every
run produces a byte-identical file.
"""

import os

ENTRY = (
    "Day 7: called your mother. She sided with me. Two leaves down, "
    "soil like a parking lot. Water me before Sunday or she visits."
)

DEFAULT_OUTPUT_DIR = "/output"


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY.strip() + "\n")


if __name__ == "__main__":
    main()
