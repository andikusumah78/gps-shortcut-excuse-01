#!/usr/bin/env python3
"""The GPS Swears It Was a Shortcut - make.fun entry.

Writes the GPS's one-line excuse for sending the driver down the
wrong road to /output/entry.txt. Pure standard library, deterministic,
and byte-identical on repeated runs.
"""

import os

LINE = (
    "The map swore that road was a shortcut. It was printed in 2009, "
    "before the lake moved in, and I never argue with paper."
)


def validate_line(line: str) -> str:
    """Validate the entry line: a single line of 1-200 characters."""
    text = line.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text != line:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    return text


def main() -> None:
    entry = validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
