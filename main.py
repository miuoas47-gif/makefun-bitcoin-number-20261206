#!/usr/bin/env python3
"""Call the Bitcoin number (make.fun, program/v1).

Writes one forecast to /output/entry.txt: a definite Bitcoin price for
00:00 UTC on 8 December 2026, plus one sentence of causal reasoning.
No arguments, no network, no randomness: the output is fixed text, so
every run produces byte-identical output and exits 0.
"""

import os
import sys

ENTRY = (
    "Bitcoin: $91,400 at 00:00 UTC on 8 December 2026, because US spot "
    "ETFs have taken in roughly $300M a day for a week, absorbing supply "
    "above the $90,000 support level while traders price in a December "
    "Fed rate cut."
)


def main() -> int:
    # The gate requires 1-280 characters of UTF-8 text; refuse to emit
    # anything outside it rather than silently writing an invalid entry.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside 1-280")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
