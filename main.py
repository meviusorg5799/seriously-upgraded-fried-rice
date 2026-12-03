#!/usr/bin/env python3
"""Write the fried-rice entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os
import sys
from pathlib import Path


def main() -> int:
    base = Path(__file__).resolve().parent
    source = base / "entry.txt"
    if not source.is_file():
        print(f"error: entry source missing: {source}", file=sys.stderr)
        return 1
    text = source.read_text(encoding="utf-8")
    if not text.strip():
        print("error: entry is blank", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 1000:
        print(f"error: entry length {len(text)} out of range 1-1000", file=sys.stderr)
        return 1
    if "\x00" in text:
        print("error: entry contains NUL bytes; plain UTF-8 text required", file=sys.stderr)
        return 1
    output = text.rstrip("\n") + "\n"
    if not 1 <= len(output) <= 1000:
        print(f"error: normalised entry length {len(output)} out of range 1-1000", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(output, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
