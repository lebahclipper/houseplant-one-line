#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes exactly one line to /output/entry.txt: the performance review a
houseplant would give the human who keeps it, in the plant's own voice.

The line is assembled from two beats -- the caretaker's habits, then the
plant's verdict -- and checked against the competition gate (1 to 199
characters, not only whitespace) before it is written, so a bad line can
never reach the file.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 199

# Beat one: what the human actually does. Beat two: what the plant calls it.
SETUP = "He talks to me daily, waters me never, and calls my brown leaves 'rustic.'"
PUNCH = "I'm not decor \u2014 I'm a hostage with good lighting."


def build_line() -> str:
    """Join the two beats into the single review line."""
    return f"{SETUP} {PUNCH}"


def check_gate(line: str) -> None:
    """Refuse to write a line outside the competition's character gate."""
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, outside the "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS} gate"
        )
    if not line.strip():
        raise ValueError("line is only whitespace")


def main() -> None:
    line = build_line()
    check_gate(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
