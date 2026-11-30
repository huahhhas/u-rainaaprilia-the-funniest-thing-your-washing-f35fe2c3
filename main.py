#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one short first-person line in the washing machine's voice to
$MAKEFUN_OUTPUT_DIR/entry.txt (no trailing newline) and prints it.
"""
import os
import sys

LINE = "I know all your secrets \u2014 I've rinsed them twice and they still won't come out. Your 'whites' haven't been white since 2019."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)
    return 0

if __name__ == "__main__":
    sys.exit(main())
