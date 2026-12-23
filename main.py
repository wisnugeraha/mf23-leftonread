#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Writes one sentence to /output/entry.txt.
For local testing, set OUTPUT_DIR or pass an output directory as argv[1].
"""

import os
import sys

LINE = (
    "Sorry, I read it with both arms full of groceries, replied out loud "
    "to my fridge, and only just realised the fridge left you on read too."
)


def validate(line: str) -> str:
    """Guard: exactly one non-empty sentence, reasonable length."""
    text = " ".join(line.split())
    if not text:
        raise ValueError("entry must not be empty")
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    # Count sentence terminators; allow only the final one.
    if sum(text.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")
    if len(text) > 280:
        raise ValueError("entry is too long")
    return text


def main() -> None:
    line = validate(LINE)
    output_dir = (
        sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
