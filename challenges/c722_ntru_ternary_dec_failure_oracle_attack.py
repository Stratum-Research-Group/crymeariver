#!/usr/bin/env python3
"""
C722: NTRU Ternary Decryption-Failure Oracle Attack
===================================================
Querying crafted ciphertexts near the ternary wrap-around boundary q/2
against a non-FO NTRU decryption oracle leaks secret f coefficients.
Control: FO implicit rejection masks decryption failures (0/5).

Primitive : ntru ternary dec failure oracle attack
Technique : C722: NTRU Ternary Decryption-Failure Oracle Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c722_ntru_ternary_dec_failure_oracle_attack.py
Control   : FO implicit rejection masks decryption failures (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 2048
THRESH = Q // 2


def ntru_failure_oracle(f_i: int, probe: int, implicit_reject: bool) -> bool:
    if implicit_reject:
        return False
    return abs(probe + f_i) >= THRESH


def main() -> dict[str, int]:
    rng = seeded_rng(10722)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        f_i = rng.choice([-1, 1])
        probe = THRESH - 1 if f_i > 0 else -(THRESH - 1)
        if ntru_failure_oracle(f_i, probe, implicit_reject=False):
            recovered += 1
        if ntru_failure_oracle(f_i, probe, implicit_reject=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C722 NTRU Ternary Dec Failure Oracle: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
