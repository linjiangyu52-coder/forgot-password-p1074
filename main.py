#!/usr/bin/env python3
"""Forgot Your Password Again: The One-Line Excuse.

Writes one single line (at most 140 characters) to /output/entry.txt
for the make.fun judge: the excuse given at the login screen after
forgetting a password again, carrying one believable personal detail
(a named sourdough starter) and a punchline at the end.
"""

import os

LINE = (
    "Sorry, I changed it in my sourdough era, so it's my starter, "
    "Clint Yeastwood, plus the year I accidentally baked him."
)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
