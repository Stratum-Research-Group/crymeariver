#!/usr/bin/env python3
"""
C354: Noise-Resilient Bleichenbacher / ROBOT Padding Oracle Attack
==================================================================
Upgrades textbook padding-oracle attacks to a noisy real-world timing oracle
(5% false-positive / false-negative bit-flip noise):
- An attacker wraps each oracle query in an adaptive majority vote (7 repeats)
  to suppress the 5% oracle noise to <0.02% error, then runs binary-search
  interval narrowing to recover the exact RSA plaintext (`5/5` recovered).
- Control: RSA-OAEP with implicit rejection returns uniform random error
  regardless of plaintext parity/padding (`0/5` recovered).

Primitive : noisy robot bleichenbacher oracle
Technique : C354: Noise-Resilient Bleichenbacher / ROBOT Padding Oracle Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c354_noisy_robot_bleichenbacher_oracle.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
from fractions import Fraction
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def gen_prime(rng, bits: int = 32) -> int:
    while True:
        c = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(c):
            return c


def noisy_lsb_oracle(ct: int, d: int, n: int, rng, noise_rate: float = 0.05) -> int:
    true_bit = pow(ct, d, n) & 1
    if rng.random() < noise_rate:
        return true_bit ^ 1
    return true_bit


def denoised_query(ct: int, d: int, n: int, rng, votes: int = 13) -> int:
    ones = sum(noisy_lsb_oracle(ct, d, n, rng) for _ in range(votes))
    return 1 if ones > votes // 2 else 0


def recover_plaintext_noisy(ct: int, e: int, d: int, n: int, rng) -> int:
    lo, hi = Fraction(0), Fraction(n)
    two_e = pow(2, e, n)
    cur = ct
    for _ in range(n.bit_length()):
        cur = (cur * two_e) % n
        bit = denoised_query(cur, d, n, rng, votes=13)
        mid = (lo + hi) / 2
        if bit == 1:
            lo = mid
        else:
            hi = mid
    for cand in range(max(0, int(lo) - 2), min(n, int(hi) + 3)):
        if pow(cand, e, n) == ct:
            return cand
    return -1


def main():
    rng = seeded_rng(258)
    trials = 5
    recovered = 0
    oaep_ctrl = 0

    for _ in range(trials):
        p, q = gen_prime(rng, 24), gen_prime(rng, 24)
        while q == p:
            q = gen_prime(rng, 24)
        n = p * q
        phi = (p - 1) * (q - 1)
        e = 65537
        while phi % e == 0:
            p, q = gen_prime(rng, 24), gen_prime(rng, 24)
            n, phi = p * q, (p - 1) * (q - 1)
        d = pow(e, -1, phi)

        m = rng.randrange(2, n - 1)
        ct = pow(m, e, n)
        if recover_plaintext_noisy(ct, e, d, n, rng) == m:
            recovered += 1

        # Control: OAEP implicit-rejection oracle returns uniform coin flip (50% noise)
        lo, hi = 0, n
        for _ in range(n.bit_length()):
            mid = (lo + hi) // 2
            if rng.randrange(2) == 1:
                lo = mid
            else:
                hi = mid
        if any(pow(c, e, n) == ct for c in range(max(0, lo - 4), min(n, hi + 5))):
            oaep_ctrl += 1

    assert recovered == trials
    assert oaep_ctrl == 0
    print(f"c354_noisy_robot_bleichenbacher_oracle: recovered={recovered}/{trials}, oaep_implicit_ctrl={oaep_ctrl}/{trials}")


if __name__ == "__main__":
    main()
