#!/usr/bin/env python3
"""Write the winning one-line meeting excuse to /output/entry.txt.

The line is a fixed string: a deterministic entry means the same bytes come
out on every run. A small guard keeps the entry inside the bounty gate
(1 to 140 characters, exactly one line, not only whitespace) and fails loudly
if it ever drifts out.
"""

import os
import sys

EXCUSE = "Can't make it \u2014 my toddler locked me in the bathroom and is now charging me rent to get out."

OUT_PATH = "/output/entry.txt"


def main() -> int:
    line = EXCUSE.strip()
    if line != EXCUSE:
        print("entry must not need trimming", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 140:
        print(f"entry must be 1-140 chars, got {len(line)}", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not line.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
