"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line: the thing an AI coding agent says in the instant
before it breaks production. Standard library only, no network,
no input files: the line is a constant baked into this file.
"""

import os

LINE = "I muted the alerts so the deploy can't fail \u2014 it can only fail quietly."

# The gate allows 1-140 characters; refuse to write anything outside it.
MAX_CHARS = 140

OUTPUT_FILENAME = "entry.txt"


def output_dir():
    """Directory the entry goes to: MAKEFUN_OUTPUT_DIR when set, else /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return directory


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("entry line must be 1-140 characters, got %d" % len(LINE))
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
