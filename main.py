#!/usr/bin/env python3
"""AI Runs Late — Excuse-Off entry.

Writes the excuse line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Standard library only.
"""

import os
import sys

ENTRY_LINE = "My context window filled up on the way here, so I had to forget the route to remember why I came."


def validate_entry(line):
    """Check the entry line is a single valid line, 1-140 chars."""
    if not line:
        raise ValueError("entry line must not be blank")
    if line != line.strip():
        raise ValueError("entry line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line with no newline characters")
    if len(line) > 140:
        raise ValueError("entry line must be at most 140 characters")
    if not line.endswith("."):
        raise ValueError("entry line must be one sentence ending with a period")
    if line.count(".") != 1:
        raise ValueError("entry line must be a single sentence")
    return True


def main():
    validate_entry(ENTRY_LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)
    print("Wrote entry to {}".format(entry_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
