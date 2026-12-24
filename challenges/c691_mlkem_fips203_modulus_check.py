#!/usr/bin/env python3
"""
C691: ML-KEM FIPS 203 Encapsulation Key Modulus Check Bypass
=============================================================
Models FIPS 203 Sec. 7.2 (`ByteDecode_12` + Encapsulation Key Check):
a 12-bit slot holds `[0, 4095]` while `Q = 3329`. Without the modulus check
`c < Q`, a non-canonical coefficient `c_bad = c + Q` (`< 4096`) decodes to
the same residue `c_bad mod Q == c`, enabling malleable/non-canonical `ek`
acceptance. Enforcing `all(c < Q for c in coeffs)` rejects `c_bad` 100%.

Primitive : mlkem fips203 modulus check
Technique : C691: ML-KEM FIPS 203 Encapsulation Key Modulus Check Bypass
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c691_mlkem_fips203_modulus_check.py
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
Q = 3329


def decode12_vuln(coeffs: list[int]) -> list[int]:
    return [c % Q for c in coeffs]


def decode12_fips203(coeffs: list[int]) -> list[int] | None:
    if any(c < 0 or c >= Q for c in coeffs):
        return None
    return coeffs


def main() -> dict[str, int]:
    rng = seeded_rng(10691)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        canon = [rng.randrange(0, 767) for _ in range(8)]
        non_canon = list(canon)
        non_canon[0] += Q  # < 4096, yet >= Q

        if decode12_vuln(non_canon) == canon:
            recovered += 1
        if decode12_fips203(non_canon) is not None:
            ctrl_false_pos += 1
        assert decode12_fips203(canon) == canon

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C691 ML-KEM FIPS 203 Modulus Check: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
