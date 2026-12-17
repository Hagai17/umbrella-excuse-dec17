"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes exactly one line, in the umbrella's own voice, to the entry file
(/output/entry.txt by default, overridable with ENTRY_OUTPUT).
"""

import os
from pathlib import Path

LINE = (
    "You left me dripping in that café after the wind flipped me "
    "inside out — I folded under pressure, literally, and the "
    "barista adopted me."
)


def validate(line: str) -> None:
    """Enforce the gate: one non-blank line of 1-280 characters."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, need 1-280")
    if line != line.strip() or not line.strip():
        raise ValueError("line must not be blank or padded")
    if any(mark in line for mark in ("\n", "\r")):
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
