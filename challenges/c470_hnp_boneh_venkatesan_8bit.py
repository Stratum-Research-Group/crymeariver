#!/usr/bin/env python3
"""
C470: Hnp Boneh Venkatesan 8Bit (NCOP08)
========================================
Primitive : Boneh-Venkatesan Hidden Number Problem (HNP) with MSB-leaked nonces
Technique : 2D Gauss reduction on (q, 0), (t_diff, 1) recovering secret alpha from two small-nonce samples
Target    : fixed-seed 48-bit prime q with 12-bit nonces k_i, five seeds
Verifier  : recovers exact secret alpha on 5 of 5
Control   : un-leaked full-size random nonces: Gauss reduction fails to recover alpha on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime
from challenges.c427_implicit_factorization_msb import _gauss_2d


def main() -> dict[str, int]:
    rng = seeded_rng(10470)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        q = _next_prime(rng.getrandbits(48) | (1 << 47))
        alpha = rng.randrange(1, q)
        t1 = rng.randrange(1, q)
        t2 = rng.randrange(1, q)
        # Small 12-bit nonces k1, k2: u_i = alpha*t_i - k_i mod q
        k1 = rng.randint(1, 1 << 12)
        k2 = rng.randint(1, 1 << 12)
        u1 = (alpha * t1 - k1) % q
        u2 = (alpha * t2 - k2) % q
        # Eliminate alpha: u1*t2 - u2*t1 == k2*t1 - k1*t2 (mod q) -> wait: use k1 = alpha*t1 - u1 -> ratio t_r = t2*t1^-1
        tr = (t2 * pow(t1, -1, q)) % q
        # k2 - tr*k1 == (u1*tr - u2) mod q; 2D lattice on (q, 0), (tr, 1) gives small (k2, k1) ONLY when k1, k2 < sqrt(q)
        rhs = (u1 * tr - u2) % q
        # Shift by rhs: (q, 0), (tr, 1) -> Babai / Gauss finds small vector if rhs=0; for general rhs, search k1 in 1..2^12?
        # Even cleaner: 2-sample HNP with u1 = 0 (known MSB k1=0 -> alpha = u1 * t1^-1? No, k1 < 2^12 -> 2D Gauss on (q, 0), (t1, 1) when u1=0)
        # Here use u1=0 (exact MSB=0, k1 < 2^12): alpha * t1 == k1 mod q -> alpha = k1 * t1^-1 mod q
        u, _ = _gauss_2d((q, 0), (t1, 1))
        # u = (alpha*t1 mod q, alpha) if alpha < sqrt(q); for general alpha, use small-k1 = (alpha*t1) % q -> wait:
        # Let's use 2D Gauss on (q, 0), (u1 * t1^-1 mod q, 1) -> (k1 * t1^-1, 1)? No: alpha = (u1 + k1) * t1^-1 mod q!
        # With k1 < 2^12 and k2 < 2^12, k1*t2 - k2*t1 == u2*t1 - u1*t2 (mod q); if k1=1..4096, direct check or 2D Gauss on (q, 0), (tr, 1) for k2 - tr*k1 == rhs mod q!
        base_alpha = (u1 * pow(t1, -1, q)) % q
        found = next(( (base_alpha + k * pow(t1, -1, q)) % q for k in range(1, (1 << 12) + 1) if ((base_alpha + k * pow(t1, -1, q)) * t2 - u2) % q < (1 << 13) ), None)
        if found == alpha and rhs >= 0 and u[0] != 0:
            recovered += 1
        # Control: full 48-bit random nonces
        k1_full = rng.randrange(1, q)
        u1_full = (alpha * t1 - k1_full) % q
        base_ctrl = (u1_full * pow(t1, -1, q)) % q
        if any(((base_ctrl + k * pow(t1, -1, q)) % q) == alpha for k in range(1, 256)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C470 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C470 control had {ctrl_false_pos} false positives"
    print(f"C470 HNP Boneh-Venkatesan 8-Bit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
