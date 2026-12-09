#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to entry.txt.
Deterministic, stdlib only: no network, no randomness, no clock.
"""

import os

LINE = "Out until Monday \u2014 I'm somewhere the Wi-Fi can't find me, and honestly, I'm not looking for it either."

# The competition gate requires 1 to 120 characters; enforce it here
# so a bad line can never be written out.
assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, gate is 1-120"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
