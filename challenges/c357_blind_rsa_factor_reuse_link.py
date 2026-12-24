#!/usr/bin/env python3
"""
C357: Blind-RSA (RFC 9474) Unlinkability Break on Blinding-Factor Reuse
=======================================================================
Demonstrates why Blind-RSA clients MUST sample a fresh random blinding factor
`r` for every token:
- If a client reuses the same blinding factor `r` across two blinded messages
  `b_1 = m_1 * r^e (mod N)` and `b_2 = m_2 * r^e (mod N)`, the signer computes
  `b_1 * b_2^{-1} == m_1 * m_2^{-1} (mod N)` and links the unblinded tokens
  `(m_1, m_2)` back to the signing session with `100%` certainty (`20/20`).
- Control: Fresh independent blinding factors `r_1 != r_2` make `b_1 * b_2^{-1}`
  statistically independent of `m_1 * m_2^{-1}` (`0/20` linked).

Primitive : blind rsa factor reuse link
Technique : C357: Blind-RSA (RFC 9474) Unlinkability Break on Blinding-Factor Reuse
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c357_blind_rsa_factor_reuse_link.py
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

P_RSA, Q_RSA = 1000003, 1000033
N = P_RSA * Q_RSA
E = 65537


def main():
    rng = seeded_rng(298)
    trials = 20
    linked_reused = 0
    linked_fresh = 0

    for _ in range(trials):
        m1 = rng.randrange(2, N - 1)
        m2 = rng.randrange(2, N - 1)
        while math.gcd(m1, N) != 1 or math.gcd(m2, N) != 1 or m1 == m2:
            m1, m2 = rng.randrange(2, N - 1), rng.randrange(2, N - 1)

        r1 = rng.randrange(2, N - 1)
        while math.gcd(r1, N) != 1:
            r1 = rng.randrange(2, N - 1)

        # Vulnerable: reuse r1 for both blinded requests
        b1 = (m1 * pow(r1, E, N)) % N
        b2_reused = (m2 * pow(r1, E, N)) % N
        ratio_blind = (b1 * pow(b2_reused, -1, N)) % N
        ratio_plain = (m1 * pow(m2, -1, N)) % N
        if ratio_blind == ratio_plain:
            linked_reused += 1

        # Control: fresh independent blinding factor r2 != r1
        r2 = rng.randrange(2, N - 1)
        while math.gcd(r2, N) != 1 or r2 == r1:
            r2 = rng.randrange(2, N - 1)
        b2_fresh = (m2 * pow(r2, E, N)) % N
        ratio_blind_fresh = (b1 * pow(b2_fresh, -1, N)) % N
        if ratio_blind_fresh == ratio_plain:
            linked_fresh += 1

    assert linked_reused == trials
    assert linked_fresh == 0
    print(f"c357_blind_rsa_factor_reuse_link: linked_reused={linked_reused}/{trials}, fresh_r_ctrl={linked_fresh}/{trials}")


if __name__ == "__main__":
    main()
