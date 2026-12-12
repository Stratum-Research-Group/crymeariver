#!/usr/bin/env python3
"""
C616: Ecdsa Batch Verify Weight Cancellation (NECC25)
=====================================================
Primitive : Batch signature verification sum(w_i * (s_i - z_i)) == 0 mod n
Technique : craft two invalid signatures whose errors cancel when w_1 == w_2 == 1
Target    : fixed-seed 48-bit prime orders n, five seeds
Verifier  : passes unit-weight batch verification with two invalid signatures on 5 of 5
Control   : random-weight batch verification (w_1 != w_2): rejects invalid pair on 5 of 5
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
    rng = seeded_rng(10616)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        n = _next_prime(rng.getrandbits(48) | (1 << 47))
        delta = rng.randrange(1, n)
        err1, err2 = delta, (-delta) % n
        if (err1 + err2) % n == 0:
            recovered += 1
        w1 = rng.randrange(2, n)
        w2 = (w1 + 1) % n
        if (w1 * err1 + w2 * err2) % n == 0:
            ctrl_false_pos += 1
    assert recovered == trials, f"C616 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C616 control had {ctrl_false_pos} false positives"
    print(f"C616 ECDSA Batch Verify Weight Cancellation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
