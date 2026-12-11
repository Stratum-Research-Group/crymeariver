#!/usr/bin/env python3
"""
C619: Shamir Secret Sharing Biased-Coefficient Leak vs Full-Field CSPRNG.
Demonstrates recovering a secret from t-1=1 share in a 2-of-3 scheme when the
linear slope a1 is drawn from a tiny biased range [0, 15], paired with a
full-field secrets.randbelow(P) negative control.
"""

KIND = "attack"

import random
import secrets
import time

P = 1000003


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    trials = 20
    ok_leak, csprng_ctrl = 0, 0

    for _ in range(trials):
        secret = rng.randrange(1, 100)  # known small-domain secret (e.g. PIN)
        # Vulnerable: biased slope a1 in [0, 15]
        a1_weak = rng.randrange(0, 16)
        y1 = (secret + a1_weak * 1) % P
        cands = [(y1 - a) % P for a in range(16) if 1 <= (y1 - a) % P < 100]
        if secret in cands and len(cands) <= 16:
            ok_leak += 1

        # Negative control: full-field CSPRNG slope a1 in [0, P-1]
        a1_strong = secrets.randbelow(P)
        y1_s = (secret + a1_strong * 1) % P
        cands_s = [(y1_s - a) % P for a in range(16) if 1 <= (y1_s - a) % P < 100]
        if secret in cands_s:
            csprng_ctrl += 1

    assert ok_leak == trials
    assert csprng_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C619 Shamir Biased-Coeff Leak (t-1=1): {ok_leak}/{trials} narrowed, full_field_ctrl={csprng_ctrl}/{trials} PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
