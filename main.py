#!/usr/bin/env python3
"""btc-tomorrow-call — writes the winning one-line BTC call (variant B1-corrected, R3).

Deterministic, stdlib only. Writes the exact 98-character, single-sentence
call to $OUTPUT_DIR/entry.txt (default: output/entry.txt), with no trailing
newline, so the sealed gate (1-160 chars, one sentence) is satisfied byte
for byte on every run.
"""

import os

ENTRY = (
    "Bitcoin closes Sunday at $46,400 as the Fed-hike aftershock breaks below "
    "the $46,831 December low."
)


def main() -> None:
    # Guard: the sealed gate requires 1-160 chars and exactly one sentence.
    # B1-corrected is 98 chars / 98 bytes, one sentence; fail loudly if ever edited.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1..160"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
