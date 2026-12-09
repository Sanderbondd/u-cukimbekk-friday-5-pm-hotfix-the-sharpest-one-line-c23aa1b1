#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes a single git commit subject line for a Friday 5 PM production
hotfix to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Standard library only. Deterministic: the same line on every run.
"""

import os

# The commit line: what broke (Friday's deploy took checkout down) and
# that it is fixed (reverted), with the hour itself — Friday 5 PM, the
# weekend about to start — doing the work. 65 characters, no filler,
# no ticket noise, no exclamation mark.
LINE = "hotfix: Friday deploy broke checkout, reverted before the weekend"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly the line, no trailing newline: the file IS the commit subject.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
