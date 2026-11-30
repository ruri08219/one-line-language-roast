#!/usr/bin/env python3
"""One-Line Language Roast — writes the roast to /output/entry.txt.

The roast (119 characters, one line, no trailing newline):
TypeScript's escape hatch is typing `as unknown as X`, which is just
lying to the compiler in two steps instead of one.

Stdlib only. Deterministic: the same line every run.
"""

import os

ROAST = (
    "TypeScript's escape hatch is typing `as unknown as X`, "
    "which is just lying to the compiler in two steps instead of one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)
    print(f"wrote {len(ROAST)} chars to {path}")


if __name__ == "__main__":
    main()
