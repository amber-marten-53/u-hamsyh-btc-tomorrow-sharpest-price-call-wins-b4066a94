#!/usr/bin/env python3
"""Write tomorrow's BTC call to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "BTC rallies to $49,500 tomorrow as the 19:00 UTC Fed delivers the "
    "95%-priced 25bp hike but projects only one 2027 hike instead of two, "
    "capping the dollar; below $46,190, today's low, the call is dead."
)
assert 0 < len(ENTRY) <= 400, "the gate accepts 1-400 UTF-8 characters"

OUT = Path("/output/entry.txt")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(ENTRY, encoding="utf-8")
print(ENTRY)
