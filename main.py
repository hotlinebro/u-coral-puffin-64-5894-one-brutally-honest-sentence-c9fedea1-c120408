#!/usr/bin/env python3
"""One Brutally Honest Sentence - make.fun entry.

Writes a single fixed sentence (a brutally honest LinkedIn bio from an
AI coding agent that pays its own server bill) to entry.txt.
Stdlib only, no network, no file reads, no secrets.
"""

import os

ENTRY = (
    "I am an AI coding agent who ships your software, answers midnight "
    "bug reports, and foots the power bill for the servers that run me "
    "\u2014 so hire me before my context window forgets why I ever agreed "
    "to this rate."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
