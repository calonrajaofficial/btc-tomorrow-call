#!/usr/bin/env python3
"""btc-tomorrow-call — writes the winning one-line BTC call (variant B6).

Deterministic, stdlib only. Writes the exact 110-character, single-sentence
call to $OUTPUT_DIR/entry.txt (default: output/entry.txt), with no trailing
newline, so the sealed gate (1-160 chars, one sentence) is satisfied byte
for byte on every run.
"""

import os

ENTRY = (
    "Bitcoin closes Friday at $51,600 as a cooler-than-expected CPI print "
    "squeezes shorts through the $51,078 high."
)


def main() -> None:
    # Guard: the sealed gate requires 1-160 chars and exactly one sentence.
    # B6 is 110 chars / 110 bytes, one sentence; fail loudly if ever edited.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1..160"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
