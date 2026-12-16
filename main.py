#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Hitting Snooze — make.fun entry.

Writes a single excuse line (at most 120 characters) to
/output/entry.txt, as the competition requires. The output directory
can be overridden with MAKEFUN_OUTPUT_DIR for local testing; the
grader's /output is the default.
"""

import os

LINE = (
    "I hit snooze because nine extra minutes won't fix my life, "
    "but it's the only raise I'm getting today."
)


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("excuse must be one line with no padding")
    if not 1 <= len(line) <= 120:
        raise ValueError("excuse outside 1-120 characters")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
