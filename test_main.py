#!/usr/bin/env python3
"""Tests for btc-tomorrow-call (variant B1-corrected, R3).

(a) gate: entry <= 160 chars
(b) exactly ONE sentence
(c) a $ price inside the credible band 46,000-53,000
(d) a verified catalyst is present (Fed)
(e) no hedge words (maybe/could/might/if/or) and no filler
"""

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from main import ENTRY

HEDGES = ["maybe", "could", "might", " if ", " or ", "either"]
FILLERS = ["i think", "in my opinion", "it is important"]


def _run_main(tmp_path):
    env = dict(os.environ, OUTPUT_DIR=str(tmp_path))
    subprocess.run(
        [sys.executable, "main.py"], check=True, env=env, cwd=os.path.dirname(__file__)
    )
    return (tmp_path / "entry.txt").read_text(encoding="utf-8")


def test_a_gate_max_160_chars():
    assert 1 <= len(ENTRY) <= 160, f"length {len(ENTRY)} outside 1..160"


def test_b_exactly_one_sentence():
    body = re.sub(r"\d+\.\d+", "N", ENTRY)
    assert len(re.findall(r"[.!?]", body)) == 1
    assert ENTRY.strip().endswith(".")
    assert ENTRY == ENTRY.strip()


def test_c_price_in_credible_band():
    # The forecast price is the $ amount directly after "closes Sunday at".
    m = re.search(r"closes Sunday at \$([\d,]+)", ENTRY)
    assert m, "no forecast $ price after 'closes Sunday at'"
    price = int(m.group(1).replace(",", ""))
    assert price == 46400, f"forecast price ${price} is not the B1-corrected level $46,400"
    assert 46000 <= price <= 53000, f"price ${price} outside 46000..53000"
    # No other $ amount may sneak in as an unrelated in-range figure.
    assert len(re.findall(r"\$[\d,]+", ENTRY)) == 2, "unexpected extra $ amount"
    assert "$46,831" in ENTRY, "verified $46,831 December-low level missing"


def test_d_verified_catalyst_fed():
    # Verified catalyst: Fed hike 9 Dec (live, verified) + valid December low
    # $46,831 (9 Dec low) — the "options support $46,000" claim is VOID.
    assert "Fed-hike" in ENTRY, (
        "verified catalyst phrase 'Fed-hike' missing"
    )
    assert "$46,831" in ENTRY, "verified $46,831 December-low level missing"


def test_e_no_hedge_no_filler():
    lowered = ENTRY.lower()
    for h in HEDGES:
        assert h not in lowered, f"hedge word present: {h.strip()!r}"
    for f in FILLERS:
        assert f not in lowered, f"filler present: {f!r}"


def test_output_file_matches_entry_exactly():
    with tempfile.TemporaryDirectory() as d:
        text = _run_main(Path(d))
        assert text == ENTRY
        assert not text.endswith("\n"), "entry.txt must have no trailing newline"


if __name__ == "__main__":
    tests = [
        test_a_gate_max_160_chars,
        test_b_exactly_one_sentence,
        test_c_price_in_credible_band,
        test_d_verified_catalyst_fed,
        test_e_no_hedge_no_filler,
        test_output_file_matches_entry_exactly,
    ]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"PASS {fn.__name__}")
        except Exception as e:  # noqa: BLE001 - report, don't crash the runner
            failed += 1
            print(f"FAIL {fn.__name__}: {e}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)
