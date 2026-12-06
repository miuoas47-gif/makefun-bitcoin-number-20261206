#!/usr/bin/env python3
"""Call the Bitcoin number.

Writes one short Bitcoin price call for 00:00 UTC on 8 December 2026:
a definite USD price plus one sentence of reasoning, to
$MAKEFUN_OUTPUT_DIR/entry.txt (or ./output/entry.txt when the variable
is unset). Deterministic: the same bytes on every run. Stdlib only,
no network access, no arguments.
"""

import os
import sys

ENTRY = (
    "Bitcoin: $41,750 at 00:00 UTC on 8 December 2026. "
    "Spot ETFs bled $535.6 million on 4 December after a record "
    "$6.2 billion November outflow, and with a 25bp Fed hike on "
    "9 December priced above 95%, funds keep de-risking into the "
    "decision, so the $42,000 low gives way."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
