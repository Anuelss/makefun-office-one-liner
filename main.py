#!/usr/bin/env python3
"""The Office One-Liner Open — entry.

Writes one original joke about office life to /output/entry.txt.
Pure Python standard library; deterministic output.
"""

import os

LINE = (
    "I blocked my calendar as 'focus time' and my boss invited me "
    "to a meeting about respecting focus time."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and verify: single line, 1-280 chars, not only whitespace.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == LINE + "\n", "entry.txt does not match the joke"
    stripped = text.strip()
    assert 1 <= len(stripped) <= 280, "entry length out of gate range"
    assert "\n" not in stripped, "entry must be a single line"


if __name__ == "__main__":
    main()
