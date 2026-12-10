#!/usr/bin/env python3
"""The Robots Moved In: one single-line joke about robots taking over everyday life.

Writes exactly one line to /output/entry.txt (1-240 chars, UTF-8, not only
whitespace) -- the gate the sealed scorer checks before the judge ever sees it.
"""

import os
import sys

# The joke: the takeover was not lasers and marching armies, it was chores --
# the machines simply started billing us for the mess we used to make for free.
JOKE = (
    "My robot vacuum now charges me rent for the dust under my bed -- "
    "the robots took over, and honestly the place has never looked cleaner."
)


def main() -> None:
    joke = " ".join(JOKE.split())  # collapse any accidental whitespace to one line
    if not joke or len(joke) > 240:
        print(f"joke invalid: {len(joke)} chars", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(joke + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
