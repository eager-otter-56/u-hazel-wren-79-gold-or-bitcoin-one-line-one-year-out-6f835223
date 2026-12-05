#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — entry writer.

Writes the single-line entry to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output), gated to the competition's 1-140 characters.
"""
import os
import stat

ENTRY = "Bitcoin: it halved in a year, but the flush burned $1.8B of leverage out \u2014 fixed 21M supply beats gold's mined tons, quantum risk or not."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)

assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140"
assert "\n" not in ENTRY, "entry must be a single line"

# Read-back check: the file on disk must be exactly the gated entry.
with open(path, encoding="utf-8") as f:
    on_disk = f.read()
assert on_disk == ENTRY, "entry.txt on disk differs from ENTRY"
assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "entry.txt mode is not 0644"
