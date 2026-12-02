#!/usr/bin/env python3
"""Placard from 3026: museum wall card for a 2026 remote control.

Writes one single-sentence, deadpan wall card to /output/entry.txt.
Stdlib only. Deterministic.
"""

import hashlib
import os
import sys

ENTRY = (
    "Remote control, 2026: a plastic wand with forty-seven buttons, "
    "four of which a household ever pressed, kept beside the sofa to "
    "command a television that already answered to their voices."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        print(f"gate fail: length {len(text)} not in 1..280", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: whitespace only", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(text)} chars) sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
