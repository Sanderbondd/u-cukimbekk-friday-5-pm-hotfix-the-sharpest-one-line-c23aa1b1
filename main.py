#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes a single git commit subject line for a Friday 5 PM production
hotfix to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Standard library only. Deterministic: the same line on every run.

After writing, the program reads the file back and verifies it is
byte-for-byte identical to the intended line, and that the line stays
inside the 1-100 character gate. Any mismatch fails loudly instead of
silently shipping a wrong entry.
"""

import os
import sys

# The commit line: what broke (Friday's deploy took checkout down) and
# that it is fixed (reverted), with the hour itself — Friday 5 PM, the
# weekend about to start — doing the work. 65 characters, no filler,
# no ticket noise, no exclamation mark.
LINE = "hotfix: Friday deploy broke checkout, reverted before the weekend"

# Gate: the entry must be a single line of 1-100 characters.
MIN_LEN = 1
MAX_LEN = 100


def check_gate(line: str) -> None:
    """Fail loudly if the line breaks the entry gate."""
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise SystemExit(
            f"GATE FAIL: line is {len(line)} characters, "
            f"outside the {MIN_LEN}-{MAX_LEN} character gate: {line!r}"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit(f"GATE FAIL: line must be a single line: {line!r}")
    if line != line.strip():
        raise SystemExit(f"GATE FAIL: line has leading/trailing space: {line!r}")


def verify_written(path: str, expected: str) -> None:
    """Read the file back and assert byte-for-byte equality.

    Fails loudly on any mismatch so a bad write is never silent.
    """
    expected_bytes = expected.encode("utf-8")
    try:
        with open(path, "rb") as f:
            actual = f.read()
    except OSError as exc:
        raise SystemExit(f"VERIFY FAIL: could not read back {path}: {exc}")
    if actual != expected_bytes:
        raise SystemExit(
            f"VERIFY FAIL: {path} does not match the intended line.\n"
            f"  expected ({len(expected_bytes)} bytes): {expected_bytes!r}\n"
            f"  actual   ({len(actual)} bytes): {actual!r}"
        )
    if actual.endswith(b"\n"):
        raise SystemExit(
            f"VERIFY FAIL: {path} ends with a newline; "
            "the file must be exactly the commit subject, nothing more."
        )
    # The read-back content must itself pass the gate.
    check_gate(actual.decode("utf-8"))


def main() -> None:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly the line, no trailing newline: the file IS the commit subject.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Post-write verification: read back and assert byte-for-byte equality.
    verify_written(path, LINE)
    print(f"OK: wrote and verified {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
