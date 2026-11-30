#!/usr/bin/env python3
"""Write one programmer joke to /output/entry.txt.

The joke: the test suite swears everything is fine, production disagrees,
and production is the one keeping the logs. One line, under 140 chars.
"""

import os
import stat

JOKE = "All 412 tests passed in CI. Production disagreed \u2014 and production keeps the logs."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
