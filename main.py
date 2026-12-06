"""Gold or Bitcoin: One Line, One Year Out — entry writer (v2).

Writes a single line naming gold as the better store of value a year from
today, with its reason, to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

ENTRY = (
    "Gold: it held $3,795 while Bitcoin halved in a year \u2014 no exchange to "
    "fail, no password to lose; it pays nothing and outlasts the panic."
)
# v2 replaces the Bitcoin pick (v1, R1 1,386/2,909): the week's evidence favours
# gold (+4% while BTC fell 24.5% in five sessions), and the custody angle is
# the entry's own, verified 4-0 against v1 head-to-head.


def main():
    # Gate: 1-140 characters, a single non-blank line.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Round-trip check: what was written is exactly the gated entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    assert oct(os.stat(path).st_mode & 0o777) == "0o644", "mode must be 0644"


if __name__ == "__main__":
    main()
