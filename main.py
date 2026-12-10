#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line to /output/entry.txt: the "your session has
expired, please log in again" notice, rewritten to be as funny and as
painful as possible. Deterministic: the same line every run, stdlib only,
no network, no reads outside this repo.
"""

import os

# The line is 100 chars: well inside the 1-199 gate, punchline on the last words.
LINE = (
    "Your session has expired. Please log in again \u2014 with the "
    "password you were halfway through changing."
)


def main() -> None:
    # Gate self-check: one line, 1-199 chars, not only whitespace.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
