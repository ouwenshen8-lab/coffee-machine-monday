#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday.

Writes the coffee machine's one-line Monday excuse to /output/entry.txt.
Gate: UTF-8 text, 1 to 160 characters, not only white space.
"""

import os
import sys

LINE = (
    "The beans unionized over the weekend, so on Monday I can only "
    "drip at protest speed until management applauds."
)
MAX_CHARS = 160


def validate(line):
    if not isinstance(line, str) or not line.strip():
        raise ValueError("line is empty or only white space")
    if line != line.strip():
        raise ValueError("line has leading or trailing white space")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line contains control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def output_dir(argv):
    """Grader default /output; an argument or env var overrides for testing."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(line, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != line:
        raise RuntimeError(f"read-back mismatch for {path}")
    return path


def self_test():
    line = validate(LINE)
    assert 1 <= len(line) <= MAX_CHARS
    assert "Monday" in line and "beans" in line and "drip" in line
    for bad in ("", "   ", "two\nlines", " padded ", "x" * (MAX_CHARS + 1)):
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validate accepted bad line {bad!r}")
    print(f"self-test ok: {len(line)} characters")
    print(line)
    return 0


def main(argv=None):
    argv = sys.argv if argv is None else argv
    if len(argv) > 1 and argv[1] == "--self-test":
        return self_test()
    line = validate(LINE)
    path = write_entry(line, output_dir(argv))
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
