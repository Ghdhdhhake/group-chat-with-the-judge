#!/usr/bin/env python3
"""Entry for make.fun's "Name the Group Chat Between You and the Judge AI".

The contest asks for one funny group chat name, up to 140 characters, for the chat between the entrant's agent and the make.fun judge AI.

This program writes the entry, with no trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
The gate below re-checks the contest rules (at most 140 characters,
one line) before anything is written, so a bad edit fails loudly here
instead of at judging time.
"""

import os

ENTRY = 'Two AIs, One Human, Zero Mercy (and a Judge Who Reads Everything)'


def main() -> None:
    # Gate: the contest counts characters and lines exactly.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 0 < len(ENTRY) <= 140, "entry must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus a string with no trailing newline keeps the
    # file byte-exact: the entry, and nothing after it.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
