# FROZEN_SCORER.md — BTC Tomorrow

`frozen_scorer.py` is the frozen mechanical pre-test scorer for this bounty,
copied unchanged from `~/workspace/makefun/btc-tomorrow-build/frozen_scorer.py`
(frozen in SPEC.md before the duel). It checks only mechanics — no judge
opinion — and exits 0 on PASS, 1 on FAIL.

## Usage

```sh
python3 main.py
python3 frozen_scorer.py output/entry.txt
```

## Checks

| Check | Rule |
|---|---|
| G1 | Entry is UTF-8, 1–160 chars, not whitespace-only (sealed gate) |
| C1 | Exactly ONE sentence (decimal-aware count); has an exact `$` price; has a catalyst word |
| C2 | Catalyst is a verified one: `CPI`, `Fed`, `options expiry`, `51,078`, `50,894`, or `49,000` — no generic "sentiment/momentum" alone |
| C3 | Price in credible band 46,000–53,000; a direction word present (`above`/`below`/`holding`/`closes`/`breaking`/`pinned`/`through`) |
| C4 | No hedge words: `maybe`, `could`, `might`, `if`, `or`, `either` |
| C5 | No filler: `I think`, `In my opinion`, `it is important` |

## Result on the B6 entry

```
RESULT: PASS 0 WARN
```

Entry (110 chars, 110 bytes, one sentence):

> Bitcoin closes Friday at $51,600 as a cooler-than-expected CPI print squeezes shorts through the $51,078 high.
