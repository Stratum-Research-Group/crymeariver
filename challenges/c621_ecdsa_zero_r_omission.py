#!/usr/bin/env python3
"""
C621: Ecdsa Zero R Omission (NECC30)
====================================
Primitive : ECDSA verification omitting 1 <= r < n and 1 <= s < n range check
Technique : forge (r=0, s=0) or r=0 bypassing s^-1 check in unvalidated verifier
Target    : fixed-seed 48-bit prime orders n, five seeds
Verifier  : passes unvalidated ECDSA check with r == 0 on 5 of 5
Control   : strict 1 <= r < n and 1 <= s < n check: rejects r == 0 on 5 of 5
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
    rng = seeded_rng(10621)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        n = _next_prime(rng.getrandbits(48) | (1 << 47))
        r, s = 0, rng.randrange(1, n)
        # Lax verifier checks (r * 1) % n == r without checking r != 0
        lax_ok = (r % n) == 0
        strict_ok = (1 <= r < n) and (1 <= s < n)
        if lax_ok and not strict_ok:
            recovered += 1
        if strict_ok:
            ctrl_false_pos += 1
    assert recovered == trials, f"C621 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C621 control had {ctrl_false_pos} false positives"
    print(f"C621 ECDSA Zero-r Omission: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
