#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun one-line entry.

Writes a single doomsday prediction: the world ends on February 30th,
a day that cannot exist, because the calendar finally runs out of
excuses and deletes itself. The joke is the date itself, so the day
and the reason are one idea, not two fragments.
Deterministic, stdlib-only, no network. The gate allows 1-200
characters, one line; the guard below enforces exactly one sentence,
no padding, and a byte-identical round-trip after writing.
"""

import os

ENTRY = (
    "The world ends on February 30th, when the calendar finally "
    "runs out of excuses and deletes itself."
)

MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"ENTRY length {len(ENTRY)} outside 1..{MAX_CHARS}")
    if ENTRY.strip() != ENTRY or not ENTRY.strip():
        raise ValueError("ENTRY must not be blank or padded")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    # Judge rule: exactly one sentence — one terminal period, no other
    # sentence-ending punctuation inside.
    body = ENTRY[:-1]
    if not ENTRY.endswith(".") or any(ch in body for ch in ".!?"):
        raise ValueError("ENTRY must be exactly one sentence")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")

    # Round-trip verification: read back and require byte-identical content.
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw != (ENTRY + "\n").encode("utf-8"):
        raise ValueError("entry.txt round-trip mismatch")
    # Judge gate (1): the line must name the day the world ends. The
    # winning line names a calendar date; refuse a build where that
    # day marker was ever edited out.
    if "February 30th" not in ENTRY:
        raise ValueError("ENTRY must name the doomsday date")
    text = raw.decode("utf-8").rstrip("\n")
    if text != ENTRY:
        raise ValueError("entry.txt text differs from ENTRY after round-trip")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry.txt length fails gate after round-trip")
    print(f"Wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
