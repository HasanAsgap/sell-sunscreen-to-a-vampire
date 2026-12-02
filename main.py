#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — entrypoint.

Reads the single selling line from entry.txt at the repository root and
writes it byte-for-byte to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Gate: UTF-8 text, 1-199 characters, not whitespace-only, exactly one line.
Standard library only; deterministic.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    raw = (ROOT / "entry.txt").read_bytes()
    text = raw.decode("utf-8")
    text = text.replace("\r\n", "\n")
    # A single trailing newline is a file artifact, not part of the line:
    # drop it so the output stays exactly one line, byte-identical.
    if text.endswith("\n"):
        text = text[:-1]
    if any(ord(ch) < 0x20 and ch != "\t" for ch in text):
        print("entry.txt must not contain control characters",
              file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 199:
        print(f"entry.txt must be 1-199 characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt must not be empty or whitespace-only",
              file=sys.stderr)
        return 1
    if "\n" in text.rstrip("\n"):
        print("entry.txt must be exactly one line", file=sys.stderr)
        return 1
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_bytes(text.encode("utf-8"))
    print(f"wrote {len(text)} chars to {OUT_DIR / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
