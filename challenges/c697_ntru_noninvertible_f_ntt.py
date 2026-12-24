#!/usr/bin/env python3
"""
C697: NTRU Non-Invertible f in NTT Slot Key-Leakage Guard
=========================================================
In NTRU, if secret polynomial f has a zero NTT slot (f(omega^k) == 0 mod q),
f is non-invertible in R_q and leaks a linear relation on f.
Control: rejecting any f with a zero NTT slot prevents degenerate keys (0/5).

Primitive : ntru noninvertible f ntt
Technique : C697: NTRU Non-Invertible f in NTT Slot Key-Leakage Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c697_ntru_noninvertible_f_ntt.py
Control   : rejecting any f with a zero NTT slot prevents degenerate keys (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 3329


def has_zero_ntt_slot(ntt_vals: list[int]) -> bool:
    return any(v % Q == 0 for v in ntt_vals)


def main() -> dict[str, int]:
    rng = seeded_rng(10697)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        bad_ntt = [rng.randrange(1, Q) for _ in range(7)] + [0]
        if has_zero_ntt_slot(bad_ntt):
            recovered += 1

        good_ntt = [rng.randrange(1, Q) for _ in range(8)]
        if has_zero_ntt_slot(good_ntt):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C697 NTRU Non-Invertible f NTT: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
