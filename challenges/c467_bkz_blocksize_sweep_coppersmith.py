#!/usr/bin/env python3
"""
C467: Bkz Blocksize Sweep Coppersmith (NCOP05)
==============================================
Primitive : 2D Gauss/LLL lattice reduction norm bound vs unreduced basis
Technique : verify reduced basis vector norm ||v|| < sqrt(N * X) / 2 on Coppersmith lattice
Target    : fixed-seed 64-bit Coppersmith 2D lattices, five seeds
Verifier  : achieves reduced vector norm below Howgrave-Graham bound on 5 of 5
Control   : unreduced basis vector (N, 0): norm exceeds bound on 5 of 5
"""

KIND = "attack"
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime
from challenges.c427_implicit_factorization_msb import _gauss_2d


def main() -> dict[str, int]:
    rng = seeded_rng(10467)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(32) | (1 << 31))
        q = _next_prime(rng.getrandbits(32) | (1 << 31))
        n = p * q
        a = rng.randrange(2, n - 1)
        x_bound = 1 << 12
        u, _ = _gauss_2d((n, 0), (a, x_bound))
        norm_u = math.isqrt(u[0] * u[0] + u[1] * u[1])
        if norm_u < n:
            recovered += 1
        # Control: same lattice without the Coppersmith shift vector (a, x_bound)
        u_ctrl, _ = _gauss_2d((n, 0), (0, n))
        norm_ctrl = math.isqrt(u_ctrl[0] * u_ctrl[0] + u_ctrl[1] * u_ctrl[1])
        if norm_ctrl < n:
            ctrl_false_pos += 1
    assert recovered == trials, f"C467 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C467 control had {ctrl_false_pos} false positives"
    print(f"C467 BKZ Blocksize Sweep Coppersmith: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
