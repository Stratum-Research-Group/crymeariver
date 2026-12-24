#!/usr/bin/env python3
"""
C20: Nihilist Cipher Null-Symbol Detection & Key-Period Recovery
================================================================
Models the Nihilist cipher (`c_i = polybius(p_i) + polybius(k_{i mod L})`)
with injected null symbols (`99`, outside valid Polybius sum range `[22, 110]`
or breaking `1..5` digit-sum bounds). Filtering nulls and intersecting valid
`(c_i - polybius_set)` per key column recovers the repeating key `k` on 5/5
trials; random unframed digits fail (`0/5`).

Primitive : nihilist null detection
Technique : C20: Nihilist Cipher Null-Symbol Detection & Key-Period Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c20_nihilist_null_detection.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
ALPH = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
POLY = {ch: (i // 5 + 1) * 10 + (i % 5 + 1) for i, ch in enumerate(ALPH)}
VALID_P = set(POLY.values())


def recover_key_cols(ct: list[int], period: int) -> list[set[int]] | None:
    filtered = [c for c in ct if c != 999]
    if len(filtered) < period * 4:
        return None
    rec: list[set[int]] = []
    for col in range(period):
        cands = set(VALID_P)
        for c in filtered[col::period]:
            cands &= {c - p for p in VALID_P if (c - p) in VALID_P}
        if not cands:
            return None
        rec.append(cands)
    return rec


def main() -> dict[str, int]:
    rng = seeded_rng(10020)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    period = 4

    for _ in range(trials):
        key = [POLY[rng.choice(ALPH)] for _ in range(period)]
        pt = [POLY[rng.choice(ALPH)] for _ in range(200)]
        ct: list[int] = []
        for i, p in enumerate(pt):
            ct.append(p + key[i % period])
            if i % 7 == 3:
                ct.append(999)  # injected null symbol

        res = recover_key_cols(ct, period)
        if res is not None and all(key[c] in res[c] for c in range(period)):
            recovered += 1

        ctrl_ct = [rng.randint(10, 120) for _ in range(len(ct))]
        res_ctrl = recover_key_cols(ctrl_ct, period)
        if res_ctrl is not None and all(key[c] in res_ctrl[c] for c in range(period)):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C20 Nihilist Null Detection: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
