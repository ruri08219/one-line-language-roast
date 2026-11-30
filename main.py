#!/usr/bin/env python3
"""One-Line Language Roast — writes the roast to /output/entry.txt.

The roast (119 characters, one line, no trailing newline):
TypeScript's escape hatch is typing `as unknown as X`, which is just
lying to the compiler in two steps instead of one.

The program enforces the competition gate itself before writing: the line
must be 1-160 characters, a single line, and non-blank — otherwise it
exits with an error instead of writing an invalid entry.

Stdlib only. Deterministic: the same line every run.
"""

import os
import sys

ROAST = (
    "TypeScript's escape hatch is typing `as unknown as X`, "
    "which is just lying to the compiler in two steps instead of one."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Enforce the gate: 1-160 chars, one line, not only whitespace."""
    if not line.strip():
        sys.exit("error: roast is blank")
    if len(line) > MAX_CHARS:
        sys.exit(f"error: roast is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        sys.exit("error: roast must be a single line")


def main() -> None:
    validate(ROAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)
    print(f"wrote {len(ROAST)} chars to {path}")


if __name__ == "__main__":
    main()
