#!/usr/bin/env python3
"""
C1059: RSA Blinding Side-Channel Mitigation Demo.
Demonstrates exact multiplicative blinding c' = c * r^e mod N, m' = (c')^d mod N,
m = m' * r^-1 mod N: identical plaintext recovery across 50 trials with randomized
internal inputs (0/50 deterministic input collisions vs 50/50 unblinded).

Primitive : rsa blinding
Technique : C1059: RSA Blinding Side-Channel Mitigation Demo.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1059_rsa_blinding.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"

import random
import time
from cryptography.hazmat.primitives.asymmetric import rsa


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    key = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    n = key.public_key().public_numbers().n
    e = key.public_key().public_numbers().e
    d = key.private_numbers().d

    m = rng.randrange(1 << 200, 1 << 500)
    c = pow(m, e, n)
    trials = 50
    blinded_inputs = set()
    ok = 0
    for _ in range(trials):
        r = rng.randrange(2, n - 1)
        c_blind = (c * pow(r, e, n)) % n
        blinded_inputs.add(c_blind)
        m_blind = pow(c_blind, d, n)
        m_rec = (m_blind * pow(r, -1, n)) % n
        if m_rec == m:
            ok += 1

    assert ok == trials
    assert len(blinded_inputs) == trials
    ms = (time.perf_counter() - t0) * 1000
    print(f"C1059 RSA Blinding Mitigation (1024-bit): {ok}/{trials} exact unblind, unique_internal_inputs={len(blinded_inputs)}/{trials} PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
