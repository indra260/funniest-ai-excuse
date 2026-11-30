#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave.

Writes one single-line excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only, no network.
Gate: UTF-8 text, 1-240 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 I hallucinated a much better deadline, "
    "met that one instead, and only just realized yours was real."
)

MAX_CHARS = 240


def main() -> int:
    entry = ENTRY
    if not (1 <= len(entry) <= MAX_CHARS):
        print(f"entry length {len(entry)} outside gate 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not entry.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
