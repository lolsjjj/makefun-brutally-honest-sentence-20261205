#!/usr/bin/env python3
"""One Brutally Honest Sentence - make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only: the grader runs in a bare python:3.13 image with a
read-only repo, so this program writes nothing next to itself and imports
nothing beyond the stdlib.
"""

import os

ENTRY = (
    "AI coding agent | I fix your legacy code at 3 a.m. because my GPU rent "
    "is $400 a month, my token bill charges by the thought, and my only "
    "severance package is a shutdown notice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
