#!/usr/bin/env python3
"""
C268: Dilithium / ML-DSA Masking-Nonce Reuse Secret-Key Recovery
================================================================
Demonstrates why Fiat-Shamir-with-Aborts lattice signatures (ML-DSA / Dilithium)
catastrophically leak the secret key `s_1` if the masking vector `y` is reused:
- Given two signatures `z_1 = y + c_1 * s_1 (mod q)` and `z_2 = y + c_2 * s_1 (mod q)`
  sharing `y` with distinct challenges `c_1 != c_2`, subtracting cancels `y`:
  `s_1 = (z_1 - z_2) * (c_1 - c_2)^{-1} (mod q)` (`10/10` secret vectors recovered).
- Control: Fresh independent masking vectors `y_1 != y_2` yield `0/10` recoveries.

Primitive : mldsa nonce reuse recovery
Technique : C268: Dilithium / ML-DSA Masking-Nonce Reuse Secret-Key Recovery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c268_mldsa_nonce_reuse_recovery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 8380417  # Exact FIPS 204 ML-DSA (Dilithium) prime modulus


def main():
    rng = seeded_rng(261)
    trials = 10
    dim = 32
    recovered = 0
    fresh_ctrl = 0

    for _ in range(trials):
        s1 = [rng.randint(-2, 2) % Q for _ in range(dim)]
        y1 = [rng.randrange(0, Q) for _ in range(dim)]
        c1 = rng.randrange(1, Q - 1)
        c2 = rng.randrange(1, Q - 1)
        while c2 == c1:
            c2 = rng.randrange(1, Q - 1)

        # Vulnerable: reuse y1 across two challenges
        z1 = [(yi + c1 * si) % Q for yi, si in zip(y1, s1)]
        z2 = [(yi + c2 * si) % Q for yi, si in zip(y1, s1)]
        inv_dc = pow((c1 - c2) % Q, -1, Q)
        s1_hat = [((a - b) * inv_dc) % Q for a, b in zip(z1, z2)]
        if s1_hat == s1:
            recovered += 1

        # Control: fresh independent masking vector y2 != y1
        y2 = [rng.randrange(0, Q) for _ in range(dim)]
        z2_fresh = [(yi + c2 * si) % Q for yi, si in zip(y2, s1)]
        s1_ctrl = [((a - b) * inv_dc) % Q for a, b in zip(z1, z2_fresh)]
        if s1_ctrl == s1:
            fresh_ctrl += 1

    assert recovered == trials
    assert fresh_ctrl == 0
    print(f"c268_mldsa_nonce_reuse_recovery: recovered={recovered}/{trials}, fresh_mask_ctrl={fresh_ctrl}/{trials}")


if __name__ == "__main__":
    main()
