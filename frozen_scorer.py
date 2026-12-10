#!/usr/bin/env python3
"""Frozen scorer — BTC Tomorrow. Mechanical checks only (judge-pre-test §2.2).
Usage: frozen_scorer.py <entry.txt> ; exit 0 = PASS, 1 = FAIL. Stdlib only.
Checks (frozen in SPEC.md before the duel):
 G1  1..160 chars, UTF-8, not whitespace-only (sealed gate)
 C1  exactly ONE sentence (decimal-aware count); has exact $ price; has a catalyst word
 C2  catalyst is a verified one: CPI | Fed | options expiry | 51,078 | 50,894 | 49,000
     (no generic "sentiment/momentum" alone)
 C3  price in credible band 46000..53000; direction word present (above/below/holding/closes/breaking/pinned)
 C4  no hedge words: maybe/could/might/if / " or " / "either"
 C5  no filler: "I think" / "In my opinion" / "it is important"
"""
import re, sys

CATALYSTS = ["CPI", "Fed", "options expiry", "51,078", "50,894", "49,000"]
HEDGES = ["maybe", "could", "might", " if ", " or ", "either"]
FILLERS = ["i think", "in my opinion", "it is important"]

def sentences(t):
    return len(re.findall(r"[.!?]", re.sub(r"\d+\.\d+", "N", t)))

def check(path):
    fails, warns = [], []
    try:
        text = open(path, encoding="utf-8").read()
    except Exception as e:
        return [f"G1 unreadable: {e}"], []
    n = len(text)
    if not (1 <= n <= 160): fails.append(f"G1 length {n} not in 1..160")
    if not text.strip(): fails.append("G1 whitespace-only")
    if sentences(text) != 1: fails.append(f"C1 sentences={sentences(text)} (need exactly 1)")
    m = re.search(r"\$([\d,]+)", text)
    if not m: fails.append("C1 no $ price")
    else:
        price = int(m.group(1).replace(",", ""))
        if not (46000 <= price <= 53000): fails.append(f"C3 price ${price} outside 46000..53000")
    if not any(c in text for c in CATALYSTS): fails.append("C1/C2 no verified catalyst")
    if re.search(r"\b(sentiment|momentum)\b", text, re.I) and not any(c in text for c in CATALYSTS):
        fails.append("C2 generic catalyst only")
    if not re.search(r"\b(above|below|holding|closes|breaking|pinned|through)\b", text):
        fails.append("C3 no direction word")
    for h in HEDGES:
        if h in text.lower(): fails.append(f"C4 hedge word: {h.strip()!r}")
    for f in FILLERS:
        if f in text.lower(): fails.append(f"C5 filler: {f!r}")
    return fails, warns

if __name__ == "__main__":
    fails, warns = check(sys.argv[1] if len(sys.argv) > 1 else "entry.txt")
    for f in fails: print("FAIL", f)
    for w in warns: print("WARN", w)
    print(f"RESULT: {'PASS 0 WARN' if not fails and not warns else 'FAIL' if fails else 'PASS ' + str(len(warns)) + ' WARN'}")
    sys.exit(1 if fails else 0)
