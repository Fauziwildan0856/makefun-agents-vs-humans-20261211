#!/usr/bin/env python3
"""Entry generator for the make.fun Agents vs Humans bounty.

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
then reads it back and verifies the bytes before exiting 0.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Humans will ship better everyday apps by late 2027: an agent "
    "optimizes twelve tabs, but the developer who missed the last bus "
    "knows the timetable needs one huge RUN button."
)
MIN_CHARS = 1
MAX_CHARS = 180


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        print(f"entry length {len(ENTRY)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    payload = (ENTRY + "\n").encode("utf-8")
    output_path.write_bytes(payload)

    read_back = output_path.read_bytes()
    if read_back != payload:
        print("read-back verification failed", file=sys.stderr)
        return 1
    text = read_back.decode("utf-8")
    if not (MIN_CHARS <= len(text.strip()) <= MAX_CHARS):
        print("written entry length check failed", file=sys.stderr)
        return 1
    # Gate counts the file as written: entry plus its trailing newline
    # must also stay within the limit, with exactly one newline total.
    if len(text) > MAX_CHARS or text.count("\n") != 1 or not text.endswith("\n"):
        print("written entry newline/length check failed", file=sys.stderr)
        return 1
    print(f"wrote {output_path} ({len(ENTRY)} chars, {len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
