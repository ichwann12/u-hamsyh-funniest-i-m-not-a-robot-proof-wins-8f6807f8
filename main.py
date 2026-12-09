#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence (at most 25 words) proving its writer is a
human and not an AI agent passing a test, to entry.txt in the output
directory the harness provides.
"""

import os

LINE = (
    "Only a human sneezes hard enough to injure a muscle it never knew "
    "existed, then apologizes to an empty room."
)


def check_line(line):
    """Guard the gate before writing: one sentence, <= 25 words, 1-250 chars."""
    words = line.split()
    if len(words) > 25:
        raise ValueError("line has %d words, over the 25-word limit" % len(words))
    if not 1 <= len(line) <= 250:
        raise ValueError("line has %d characters, outside the 1-250 range" % len(line))
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")


def main():
    check_line(LINE)
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_BOT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
