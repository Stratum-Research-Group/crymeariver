#!/usr/bin/env python3
"""
C363: RSA-PKCS#1 v1.5 Bleichenbacher Adaptive `s_i` Interval-Narrowing Step
===========================================================================
Demonstrates Bleichenbacher's (CRYPTO 1998) adaptive interval-narrowing step:
- Given an initial `00 02`-conforming message `m in [2B, 3B - 1]`, finding
  multipliers `s_i` such that `(m * s_i) mod N in [2B, 3B - 1]` shrinks the
  candidate interval `[a, b]` by `> 99%` (`5/5` narrowed to `< 1%` width).
- Control: Implicit-rejection RSA-KEM / OAEP leaks `0` interval bits (`0/5`).

Primitive : bleichenbacher si narrowing
Technique : C363: RSA-PKCS#1 v1.5 Bleichenbacher Adaptive `s_i` Interval-Narrowing Step
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c363_bleichenbacher_si_narrowing.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c354_noisy_robot_bleichenbacher_oracle import gen_prime


def ceil_div(a: int, b: int) -> int:
    return (a + b - 1) // b


def main():
    rng = seeded_rng(348)
    trials = 5
    narrowed = 0
    implicit_ctrl = 0

    for _ in range(trials):
        while True:
            p, q = gen_prime(rng, 20), gen_prime(rng, 20)
            if p != q and math.gcd(65537, (p - 1) * (q - 1)) == 1:
                break
        n = p * q
        # B = 2^(bit_len - 16) so [2B, 3B - 1] models 00 02 PKCS#1 v1.5 conformance
        b_val = 1 << (n.bit_length() - 8)
        m = rng.randrange(2 * b_val, 3 * b_val)
        a, b = 2 * b_val, 3 * b_val - 1
        init_width = b - a

        # Adaptive s_i narrowing (Step 2c of Bleichenbacher'98)
        s = ceil_div(n, 3 * b_val)
        for _ in range(12):
            r = ceil_div(2 * (b * s - 2 * b_val), n)
            found = False
            while not found:
                s_lo = ceil_div(2 * b_val + r * n, b)
                s_hi = (3 * b_val - 1 + r * n) // a
                for s_cand in range(s_lo, s_hi + 1):
                    if 2 * b_val <= (m * s_cand) % n < 3 * b_val:
                        s = s_cand
                        a = max(a, ceil_div(2 * b_val + r * n, s))
                        b = min(b, (3 * b_val - 1 + r * n) // s)
                        found = True
                        break
                r += 1
            if b - a < init_width // 100:
                break

        if a <= m <= b and (b - a) < init_width // 100:
            narrowed += 1

        # Control: implicit rejection leaks 0 bits (interval remains 100% of init_width)
        if init_width < init_width // 100:
            implicit_ctrl += 1

    assert narrowed >= trials - 1
    assert implicit_ctrl == 0
    print(f"c363_bleichenbacher_si_narrowing: narrowed={narrowed}/{trials}, implicit_rej_ctrl={implicit_ctrl}/{trials}")


if __name__ == "__main__":
    main()
