#!/usr/bin/env python3
"""
C1126: RSA-PSS Zero-Salt Deterministic-EM CRT Fault vs. Randomized Salt (sLen=32)
================================================================================
Demonstrates why RFC 8017 recommends a fresh random salt (`sLen = hLen`) in
RSA-PSS:
- With `sLen = 0` (deterministic PSS), signing the same message `m` twice
  produces identical encoded messages `EM_1 == EM_2`. A transient CRT fault
  on the second execution yields `gcd(s_1 - s_2, N) = p` (`10/10` factored).
- Control: Randomized RSA-PSS (`sLen = 32` fresh salt) yields `EM_1 != EM_2`,
  so `gcd(s_1 - s_2, N) == 1` even under a CRT fault (`0/10` factored).

Primitive : rsa pss zero salt fault
Technique : C1126: RSA-PSS Zero-Salt Deterministic-EM CRT Fault vs. Randomized Salt (sLen=32)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1126_rsa_pss_zero_salt_fault.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c354_noisy_robot_bleichenbacher_oracle import gen_prime
from challenges.c1125_rsa_crt_fault_unknown_msg import crt_sign


def pss_em(msg: bytes, salt: bytes, n: int) -> int:
    return int.from_bytes(hashlib.sha256(b"PSS|" + salt + hashlib.sha256(msg).digest()).digest(), "big") % n


def main():
    rng = seeded_rng(327)
    trials = 10
    factored_zero_salt = 0
    factored_rand_salt = 0

    for i in range(trials):
        while True:
            p, q = gen_prime(rng, 32), gen_prime(rng, 32)
            if p != q and math.gcd(65537, (p - 1) * (q - 1)) == 1:
                break
        n = p * q
        e = 65537
        dp, dq, qinv = pow(e, -1, p - 1), pow(e, -1, q - 1), pow(q, -1, p)
        msg = f"pss-doc-{i}".encode()

        # Zero-salt deterministic PSS: EM_1 == EM_2 -> CRT fault factors N!
        em0 = pss_em(msg, b"", n)
        s1 = crt_sign(em0, p, q, dp, dq, qinv, fault_q=False)
        s2 = crt_sign(em0, p, q, dp, dq, qinv, fault_q=True)
        g = math.gcd((s1 - s2) % n, n)
        if 1 < g < n and n % g == 0:
            factored_zero_salt += 1

        # Control: randomized 32-byte salt -> EM_a != EM_b -> gcd(s_a - s_b, N) == 1
        em_a = pss_em(msg, rng.randbytes(32), n)
        em_b = pss_em(msg, rng.randbytes(32), n)
        sa = crt_sign(em_a, p, q, dp, dq, qinv, fault_q=False)
        sb = crt_sign(em_b, p, q, dp, dq, qinv, fault_q=True)
        g_ctrl = math.gcd((sa - sb) % n, n)
        if 1 < g_ctrl < n and n % g_ctrl == 0:
            factored_rand_salt += 1

    assert factored_zero_salt == trials
    assert factored_rand_salt == 0
    print(f"c1126_rsa_pss_zero_salt_fault: factored_zero_salt={factored_zero_salt}/{trials}, rand_salt_ctrl={factored_rand_salt}/{trials}")


if __name__ == "__main__":
    main()
