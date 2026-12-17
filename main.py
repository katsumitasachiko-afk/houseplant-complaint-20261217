#!/usr/bin/env python3
"""Entry writer for "Houseplant's One-Line Complaint: Comedy Sprint".

Writes the competition entry as one line to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt), creating the directory when needed.
Deterministic: standard library only, no clock, no randomness, so every
run produces a byte-identical file.

Entry (verbatim, 125 chars, one line):
Day 7: called your mother. She sided with me. Two leaves down, soil like a parking lot. Water me before Sunday or she visits.

Length gate: 1-160 chars UTF-8, single line. This entry is 125 chars.
"""

import os
from pathlib import Path

ENTRY = (
    "Day 7: called your mother. She sided with me. Two leaves down, "
    "soil like a parking lot. Water me before Sunday or she visits."
)

# Length assertion against the 160-char gate (entry text without newline)
assert 1 <= len(ENTRY) <= 160, f"ENTRY length {len(ENTRY)} outside 1-160 gate"
assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"

DEFAULT_OUTPUT_DIR = "/output"


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return Path(out_dir) / "entry.txt"


def main() -> None:
    path = output_path()
    # Create parent directories robustly, including all intermediate parents
    path.parent.mkdir(parents=True, exist_ok=True)
    # Explicit UTF-8 encoding, LF newline, no BOM; strip guard ensures no accidental whitespace
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY.strip() + "\n")


if __name__ == "__main__":
    main()
