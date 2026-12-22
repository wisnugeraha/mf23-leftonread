#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Writes one sentence to /output/entry.txt.
For local testing, set OUTPUT_DIR or pass an output directory as argv[1].
"""

import os
import sys

LINE = (
    "Sorry, I read it with both arms full of groceries, answered out loud "
    "to my fridge, and only just realised the fridge never passed it on."
)


def main() -> None:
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
