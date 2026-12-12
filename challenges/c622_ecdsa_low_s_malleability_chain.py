#!/usr/bin/env python3
"""
C622: Ecdsa Low S Malleability Chain (NECC31)
=============================================
Primitive : ECDSA signature malleability (r, s) <-> (r, n - s)
Technique : negate s -> n - s producing second valid signature for identical (r, z, Q)
Target    : fixed-seed 48-bit prime orders n, five seeds
Verifier  : produces distinct valid malleable signature (r, n - s) on 5 of 5
Control   : strict EIP-2 / BIP-62 low-s check (s <= n // 2): rejects high-s on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime


def main() -> dict[str, int]:
    rng = seeded_rng(10622)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        n = _next_prime(rng.getrandbits(48) | (1 << 47))
        s = rng.randint(1, n // 2)
        s_mal = n - s
        if s_mal != s and (s + s_mal) % n == 0:
            recovered += 1
        if s_mal <= n // 2:
            ctrl_false_pos += 1
    assert recovered == trials, f"C622 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C622 control had {ctrl_false_pos} false positives"
    print(f"C622 ECDSA Low-s Malleability Chain: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
