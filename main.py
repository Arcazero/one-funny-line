#!/usr/bin/env python3
"""One Funny Line — make.fun entry.

Reads the single original one-liner from line.txt (kept beside this
script), validates it against the bounty gate (1-200 characters, one
line, not only whitespace), and writes it to /output/entry.txt: the
line plus one trailing newline, byte-identical to line.txt.
"""

import os
import sys

# Resolve line.txt against this script's own directory, not the process
# working directory: the grader runs the program with a different cwd,
# and a bare relative path would fail to find the file there.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LINE_PATH = os.path.join(SCRIPT_DIR, "line.txt")


def load_line() -> str:
    """Read and validate the line from line.txt next to this script."""
    with open(LINE_PATH, "r", encoding="utf-8", newline="") as f:
        text = f.read()
    if not text.endswith("\n"):
        raise ValueError("line.txt must end with exactly one trailing newline")
    line = text[:-1]
    if not line.strip():
        raise ValueError("line is empty or only whitespace")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > 200:
        raise ValueError("line is over 200 characters")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("line holds a control character")
    if text != line + "\n":
        raise ValueError("line.txt must be exactly one line plus one newline")
    return line


def main() -> None:
    line = load_line()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Prove the output is byte-identical to line.txt before reporting success.
    with open(path, "rb") as f:
        written = f.read()
    with open(LINE_PATH, "rb") as f:
        source = f.read()
    if written != source:
        raise ValueError("output is not byte-identical to line.txt")
    print(line)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
