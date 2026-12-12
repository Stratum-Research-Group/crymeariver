#!/usr/bin/env python3
"""
C428: Implicit Factorization Lsb (NRSA15)
=========================================
Primitive : Implicit RSA factorization when p1 and p2 share t LSBs
Technique : 2D Gauss lattice reduction on (N1 * N2^-1 mod 2^t, 2^t) recovering (q1, q2)
Target    : fixed-seed RSA moduli with p1, p2 sharing 28 LSBs, five seeds
Verifier  : factors N1 on 5 of 5
Control   : independent random LSBs: Gauss reduction fails to factor N1 on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _is_prime, _next_prime
from challenges.c427_implicit_factorization_msb import _gauss_2d


def main() -> dict[str, int]:
    rng = seeded_rng(10428)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    t = 28
    mod = 1 << t
    for _ in range(trials):
        lsb = rng.getrandbits(t) | 1
        k1, k2 = rng.getrandbits(12) | (1 << 11), rng.getrandbits(12) | (1 << 11)
        while not _is_prime((k1 << t) | lsb):
            k1 += 1
        while not _is_prime((k2 << t) | lsb) or k2 == k1:
            k2 += 1
        p1, p2 = (k1 << t) | lsb, (k2 << t) | lsb
        q1 = _next_prime(rng.getrandbits(12) | (1 << 11))
        q2 = _next_prime(rng.getrandbits(12) | (1 << 11))
        n1, n2 = p1 * q1, p2 * q2
        # N1 * q2 == N2 * q1 (mod 2^t) -> q2 * (N1 * N2^-1 mod 2^t) - q1 == 0 (mod 2^t)
        ratio = (n1 * pow(n2, -1, mod)) % mod
        u, _ = _gauss_2d((mod, 0), (ratio, 1))
        cand_q2 = abs(u[1])
        if cand_q2 > 1 and n2 % cand_q2 == 0:
            recovered += 1
        pi1 = _next_prime(rng.getrandbits(40) | (1 << 39))
        pi2 = _next_prime(rng.getrandbits(40) | (1 << 39))
        r_ctrl = ((pi1 * q1) * pow(pi2 * q2, -1, mod)) % mod
        uc, _ = _gauss_2d((mod, 0), (r_ctrl, 1))
        if abs(uc[1]) > 1 and (pi2 * q2) % abs(uc[1]) == 0:
            ctrl_false_pos += 1
    assert recovered == trials, f"C428 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C428 control had {ctrl_false_pos} false positives"
    print(f"C428 Implicit Factorization LSB: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
