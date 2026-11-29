#!/usr/bin/env python3
"""news-image-20261128 ROUND 2 entrypoint (Python 3.13, standard library only).

Copies the entry image shipped beside this file to the grader's output
directory, so both runs write the same bytes.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def copy_matches(path, expected):
    """Return True when the file at path holds exactly the expected bytes."""
    try:
        with open(path, "rb") as f:
            return f.read() == expected
    except OSError:
        return False



def main():
    with open(SRC, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes (max {MAX_BYTES})", file=sys.stderr)
        return 1
    if data[:8] != PNG_MAGIC:
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    os.makedirs(OUT, exist_ok=True)
    out_path = os.path.join(OUT, "entry.png")
    with open(out_path, "wb") as f:
        f.write(data)
    if not copy_matches(out_path, data):
        print("entry.png copy failed verification", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
