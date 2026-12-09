#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short line -- the funniest excuse an AI assistant can give
for being late to work -- to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

Standard library only. No network, no input files, no secrets.
"""

import os
import sys

ENTRY = "My context window filled up on the way here, so I had to forget the route to remember why I came."

MAX_CHARS = 140


def validate_entry(text: str) -> None:
    """Guard: the entry must be a single non-blank line of 1-140 chars."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")


def main() -> int:
    validate_entry(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write exactly the line, with no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
