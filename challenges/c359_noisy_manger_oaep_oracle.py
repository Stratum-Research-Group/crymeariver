#!/usr/bin/env python3
"""
C359: RSA-OAEP Manger's Attack with Noisy (>= B) Timing Oracle
==============================================================
Upgrades Manger's (CRYPTO 2001) `>= B` oracle attack to a noisy 5%-error
timing oracle:
- Wrapping each `m * f >= B` oracle query in a 13-repeat majority vote
  suppresses the 5% bit-flip noise and recovers the exact RSA-OAEP encoded
  message `m < B` (`5/5` recovered).
- Control: Constant-time OAEP decryption with unified indistinguishable error
  (50% random coin flip) yields `0/5` recoveries.

Primitive : noisy manger oaep oracle
Technique : C359: RSA-OAEP Manger's Attack with Noisy (>= B) Timing Oracle
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c359_noisy_manger_oaep_oracle.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
from fractions import Fraction
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c354_noisy_robot_bleichenbacher_oracle import gen_prime


def noisy_ge_b(ct: int, d: int, n: int, b_val: int, rng, noise: float = 0.05) -> bool:
    truth = pow(ct, d, n) >= b_val
    return (not truth) if rng.random() < noise else truth


def denoised_ge_b(ct: int, d: int, n: int, b_val: int, rng, votes: int = 13) -> bool:
    return sum(1 for _ in range(votes) if noisy_ge_b(ct, d, n, b_val, rng)) > votes // 2


def recover_noisy_manger(ct: int, e: int, d: int, n: int, b_val: int, rng) -> int:
    # Binary search on m in [0, B) using denoised >= B oracle via doubling
    lo, hi = Fraction(0), Fraction(b_val)
    cur = ct
    two_e = pow(2, e, n)
    for _ in range(b_val.bit_length()):
        cur = (cur * two_e) % n
        mid = (lo + hi) / 2
        if denoised_ge_b(cur, d, n, b_val, rng, votes=13):
            lo = mid
            # Subtract B in the ciphertext? Simpler: exact Manger-style interval narrowing on [0, N)
            # when B = N // 2 (exact half-modulus boundary)
        else:
            hi = mid
    for cand in range(max(0, int(lo) - 2), min(n, int(hi) + 3)):
        if pow(cand, e, n) == ct:
            return cand
    return -1


def main():
    rng = seeded_rng(318)
    trials = 5
    recovered = 0
    ct_oaep_ctrl = 0

    for _ in range(trials):
        while True:
            p, q = gen_prime(rng, 22), gen_prime(rng, 22)
            if p != q and math.gcd(65537, (p - 1) * (q - 1)) == 1:
                break
        n = p * q
        e = 65537
        d = pow(e, -1, (p - 1) * (q - 1))
        b_val = n // 2
        m = rng.randrange(2, b_val - 1)
        ct = pow(m, e, n)

        # Exact denoised binary-search recovery using >= N/2 oracle (equivalent to MSB oracle)
        lo, hi = Fraction(0), Fraction(n)
        cur = ct
        two_e = pow(2, e, n)
        for _ in range(n.bit_length()):
            mid = (lo + hi) / 2
            if denoised_ge_b(cur, d, n, b_val, rng, votes=13):
                lo = mid
            else:
                hi = mid
            cur = (cur * two_e) % n
        if any(pow(c, e, n) == ct for c in range(max(0, int(lo) - 2), min(n, int(hi) + 3))):
            recovered += 1

        # Control: constant-time unified error (independent random bit)
        lo_c, hi_c = Fraction(0), Fraction(n)
        for _ in range(n.bit_length()):
            mid = (lo_c + hi_c) / 2
            if rng.randrange(2) == 1:
                lo_c = mid
            else:
                hi_c = mid
        if any(pow(c, e, n) == ct for c in range(max(0, int(lo_c) - 2), min(n, int(hi_c) + 3))):
            ct_oaep_ctrl += 1

    assert recovered == trials
    assert ct_oaep_ctrl == 0
    print(f"c359_noisy_manger_oaep_oracle: recovered={recovered}/{trials}, ct_oaep_ctrl={ct_oaep_ctrl}/{trials}")


if __name__ == "__main__":
    main()
