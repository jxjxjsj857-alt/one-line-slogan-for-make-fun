#!/usr/bin/env python3
"""One-Line Slogan for make.fun -- make.fun bounty entry.

Writes one line -- the catchiest slogan for make.fun -- to
/output/entry.txt (the grader's sandbox path), falling back to
./output/entry.txt on a local dev run where /output is not writable.
Deterministic: no network, no randomness, no clock.
"""

import os

SLOGAN = "Code. Compete. Cash out. make.fun."


def main() -> None:
    text = SLOGAN.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    assert text == SLOGAN, "entry must have no leading/trailing whitespace"
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            return
        except OSError:
            continue
    raise OSError("no writable output path for entry.txt")


if __name__ == "__main__":
    main()
