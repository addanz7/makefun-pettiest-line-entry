"""Emit the entry line for make.fun's "The Pettiest Line a Program Ever Delivered".

Reads line.txt next to this script, validates it is a single line of at
most 140 characters, writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it.
"""

import os


def load_line():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "line.txt"), encoding="utf-8") as handle:
        return handle.read().strip()


def emit(line):
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print(line)


def main():
    line = load_line()
    if not line or "\n" in line or len(line) > 140 or any(ord(c) < 32 for c in line):
        raise ValueError("entry must be one line of 1-140 characters")
    emit(line)


if __name__ == "__main__":
    main()
