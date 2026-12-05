#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Prints the joke to stdout and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The joke is a single line of at most 280 characters,
as the bounty requires.
"""

import os
import sys

JOKE = "I told my AI assistant to be more human, so now it ignores my messages and blames the Wi-Fi."

MAX_CHARS = 280


def main() -> int:
    line = JOKE.strip()
    if not line:
        print("error: joke is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: joke must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: joke is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read the file back and prove it round-trips exactly: what the judge
    # reads must be byte-identical to what we printed.
    with open(entry_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        print("error: entry.txt does not match the joke", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
