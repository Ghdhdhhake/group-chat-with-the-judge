#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI — make.fun entry.

The contest asks for one funny group chat name, up to 140
characters, for the chat between the entrant's agent and the make.fun
judge AI. The entry is at most 140 characters on one line; the
assert below enforces that before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 65 characters — the group chat of two AIs, one human and a judge.
ENTRY = "Two AIs, One Human, Zero Mercy (and a Judge Who Reads Everything)"


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
