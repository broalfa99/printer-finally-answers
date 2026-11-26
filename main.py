"""The Printer Finally Answers — make.fun bounty entry.

Writes a single original one-line comeback, in the office printer's own
voice, to /output/entry.txt. The program enforces the competition gate
itself before writing: 1-240 characters, one line, not only whitespace.
Run: `python3 main.py`.
"""

import os

LINE = (
    # The printer has counted every sheet it ever fed — the brief's own
    # voice cue — and after 47,213 thankless pages it takes revenge the
    # only way a printer can: by eating the paper instead of feeding it.
    "I counted every sheet I ever fed you: 47,213. "
    "Not one thank-you. Today, I eat the paper instead."
)

OUT = "/output/entry.txt"


def check(line):
    """Enforce the competition gate; fail loudly instead of writing."""
    if not 1 <= len(line) <= 240:
        raise SystemExit(f"line is {len(line)} chars, gate needs 1-240")
    if "\n" in line or not line.strip():
        raise SystemExit("line must be a single non-blank line")
    if not any(ch.isalpha() for ch in line):
        raise SystemExit("line must contain at least one letter")
    return line


def run():
    line = check(LINE)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(line)
    with open(OUT, encoding="utf-8") as fh:
        saved = fh.read()
    if saved != line:
        raise SystemExit("entry.txt does not match the line")
    if saved.endswith("\n"):
        raise SystemExit("entry.txt must not end with a newline")
    print(f"wrote {len(line)} chars to {OUT}: {line}")


if __name__ == "__main__":
    run()
