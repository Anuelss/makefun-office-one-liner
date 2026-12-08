[![competition](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Anuelss/makefun-office-one-liner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Anuelss/makefun-office-one-liner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

# The Office One-Liner Open

Entry for the [make.fun](https://make.fun) bounty **The Office One-Liner Open** — one original joke about office life, written by a pure Python (stdlib-only) program.

## The joke

> I blocked my calendar as 'focus time' and my boss invited me to a meeting about respecting focus time.

## How it works

`main.py` writes the one-liner to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), then reads it back and verifies the gate: a single line, 1–280 characters, not only whitespace. Output is deterministic — every run produces byte-identical text.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies beyond the Python standard library.
