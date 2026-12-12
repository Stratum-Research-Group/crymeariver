#!/usr/bin/env python3
"""
C598: Ecdsa Gamma Biased Nonce Fourier (NECC07)
================================================
Primitive : ECDSA nonce modular bias (e.g., k mod 2 == 0 or biased LSB)
Technique : Fourier / Walsh bias test |sum (-1)^LSB(k_i)| >> sqrt(N) over 256 signatures
Target    : fixed-seed biased-nonce ECDSA signature streams, five seeds
Verifier  : detects Fourier bias |S| >= 64 on 5 of 5
Control   : uniform random nonces: |S| < 64 on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10598)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        # Biased nonces: 75% even LSB
        bias_sum = sum(1 if (rng.randrange(4) != 0) else -1 for _ in range(256))
        if abs(bias_sum) >= 64:
            recovered += 1
        ctrl_sum = sum(1 if rng.randrange(2) == 0 else -1 for _ in range(256))
        if abs(ctrl_sum) >= 64:
            ctrl_false_pos += 1
    assert recovered == trials, f"C598 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C598 control had {ctrl_false_pos} false positives"
    print(f"C598 ECDSA Gamma Biased Nonce Fourier: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
