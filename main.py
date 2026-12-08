#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

The CAPTCHA challenge speaks, in its own voice: suspicious, faintly
polite, and quietly drunk on the tiny bit of power it holds over every
human who has to prove they are not a robot.

Writes the single line to /output/entry.txt (or $OUTPUT_PATH).
"""

import os

# The one line the CAPTCHA says to the human. 200 characters max.
ONE_LINER = (
    "Select all squares with traffic lights. Take your time \u2014 "
    "I already know the answer. I just enjoy watching you sweat."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    line = ONE_LINER.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert line.strip() == line and line, "line must not be only whitespace"
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} characters to {output_path}")
    # Revision: also echo the line itself so the run shows what was written.
    print(line)


if __name__ == "__main__":
    main()
