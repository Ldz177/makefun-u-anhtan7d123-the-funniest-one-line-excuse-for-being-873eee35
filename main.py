#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late to Work.

Writes the final one-line excuse to /output/entry.txt.
Chosen from 40 candidates (4 angles x 10) screened with
oneline_score.py, then pairwise elimination 16 -> 8 -> 4 -> 2.
The winner carries a clock time, a named person, a concrete prop
(a retirement cake), and an emotional twist in the last clause.
"""

import os

# Compressed from 130 to 125 characters without losing the time,
# the named Greg, the cake, or the closing twist.
ENTRY = (
    "Sorry I'm late: at 7:41 the bakery gave me Greg's retirement "
    "cake by mistake; I delivered it — nobody should retire cakeless."
)


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry must be 1-140 characters, got {len(line)}"

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")

    print(line)


if __name__ == "__main__":
    main()
