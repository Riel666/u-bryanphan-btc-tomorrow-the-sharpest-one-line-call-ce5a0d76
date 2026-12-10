#!/usr/bin/env python3
"""Write one sentence for "BTC Tomorrow: The Sharpest One-Line Call" to /output/entry.txt.

The line is "Bitcoin closes tomorrow at $51,200 as the Fed's 25bp hike
triggers a short squeeze above the $50,000 reclaim.": one exact BTC/USD
closing price for tomorrow (2026-12-11) plus the single catalyst behind
it. 109 characters, inside the competition gate of 1-160 characters,
plain UTF-8 text, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = """Bitcoin closes tomorrow at $51,200 as the Fed's 25bp hike triggers a short squeeze above the $50,000 reclaim."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
