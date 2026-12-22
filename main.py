#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, at most 160 characters.

Writes the mug's refill-begging text to entry.txt inside the
MAKEFUN_OUTPUT_DIR directory (the current directory by default)
and prints it.
"""

import os

TEXT = (
    "u up? It's me, your mug. Empty since 11, dramatic since noon, "
    "and at 3 p.m. I'm one refill away from telling the succulent "
    "what you googled at 2 a.m."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
