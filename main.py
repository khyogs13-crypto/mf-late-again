#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one funny, believable excuse for arriving late to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: the same line every run.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late \u2014 I let a lost tourist follow me because I was "
    "too polite to admit I had no idea where I was going either."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE.strip()
    if not text or len(text) > 140 or "\n" in text:
        print(f"excuse invalid: {len(text)} chars", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
