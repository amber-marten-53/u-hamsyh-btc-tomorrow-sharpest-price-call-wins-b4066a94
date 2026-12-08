#!/usr/bin/env python3
"""Write tomorrow's BTC call to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "BTC runs to $49,200 tomorrow after the 19:00 UTC FOMC delivers the "
    "98%-priced 25bp hike with the 2027 dot median held at two hikes, not "
    "three, forcing the crash's crowded shorts to cover; below $46,191, "
    "today's low, the call is dead."
)
assert 0 < len(ENTRY) <= 400, "the gate accepts 1-400 UTF-8 characters"
assert "tomorrow" in ENTRY and "dead" in ENTRY, "call must name the day and its invalidation"

OUT = Path("/output/entry.txt")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(ENTRY, encoding="utf-8")
print(ENTRY)
