#!/usr/bin/env python3
"""
C520: ECVRF Non-Unique Output Grinding via Cofactor Torsion vs. RFC 9381
========================================================================
Demonstrates why Verifiable Random Functions (VRFs) MUST enforce prime-order
uniqueness on the VRF point `Gamma`:
- In a group of order `8 * L`, if the VRF verifier uses cofactored verification
  without checking `Gamma^L == 1`, a malicious prover can multiply `Gamma` by
  any 8-torsion element `T_i` (`i = 0..7`) to grind 8 distinct VRF outputs
  `beta_i = H(Gamma * T_i)` for the SAME `(pk, alpha)` (`20/20` grinded).
- Control: RFC 9381 ECVRF enforces `Gamma^L == 1` (prime-order subgroup) and
  clears cofactor before hashing, guaranteeing a single unique output (`0/20`).

Primitive : ecvrf cofactor uniqueness
Technique : C520: ECVRF Non-Unique Output Grinding via Cofactor Torsion vs. RFC 9381
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c520_ecvrf_cofactor_uniqueness.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c586_ed25519_cofactor_malleability import L, P, find_generators


def main():
    rng = seeded_rng(290)
    g, t8 = find_generators()
    trials = 20
    grinded_cofactor = 0
    grinded_rfc9381 = 0

    for i in range(trials):
        sk = rng.randrange(2, L - 1)
        alpha = f"beacon-slot-{i}".encode()
        h_alpha = pow(g, int.from_bytes(hashlib.sha256(alpha).digest(), "big") % L, P)
        gamma_canon = pow(h_alpha, sk, P)

        # Malicious prover shifts Gamma by 8-torsion element T != 1
        gamma_evil = (gamma_canon * t8) % P
        beta_canon = hashlib.sha256(gamma_canon.to_bytes(8, "big")).digest()
        beta_evil = hashlib.sha256(gamma_evil.to_bytes(8, "big")).digest()

        # Cofactored check: (gamma_evil)^8 == (gamma_canon)^8 -> passes with DIFFERENT beta!
        if pow(gamma_evil, 8, P) == pow(gamma_canon, 8, P) and beta_evil != beta_canon:
            grinded_cofactor += 1

        # Control: RFC 9381 prime-order subgroup check rejects gamma_evil (gamma_evil^L != 1)
        if pow(gamma_evil, L, P) == 1 and beta_evil != beta_canon:
            grinded_rfc9381 += 1

    assert grinded_cofactor == trials
    assert grinded_rfc9381 == 0
    print(f"c520_ecvrf_cofactor_uniqueness: grinded={grinded_cofactor}/{trials}, rfc9381_ctrl={grinded_rfc9381}/{trials}")


if __name__ == "__main__":
    main()
