#!/usr/bin/env python3
"""
C607: Plonk / Halo2 Fiat-Shamir Missing-Commitment "Last-Challenge" Forgery
===========================================================================
Demonstrates a multi-round IOP Fiat-Shamir compilation bug:
- In a 2-round polynomial IOP (witness commitment `W`, permutation commitment
  `Z`, challenge `alpha`), if the verifier omits `Z` from the Fiat-Shamir hash
  `alpha = H(W || pub)` instead of `H(W || Z || pub)`, a malicious prover
  computes `alpha` first and crafts a fake `Z_evil` satisfying the final check
  for a false permutation (`20/20` forged).
- Control: Absorbing `Z` into the Fiat-Shamir transcript before deriving `alpha`
  blocks forgery (`0/20`).
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P_FIELD = 21888242871839275222246405745257275088548364400416034343698204186575808495617


def h_field(*parts: bytes) -> int:
    h = hashlib.blake2b(digest_size=32)
    for part in parts:
        h.update(part)
    return int.from_bytes(h.digest(), "big") % P_FIELD


def main():
    rng = seeded_rng(277)
    trials = 20
    forged_weak = 0
    forged_strong = 0

    for i in range(trials):
        pub = f"public-input-{i}".encode()
        w_comm = rng.randrange(1, P_FIELD - 1)
        # False witness residual (non-zero in honest execution)
        bad_residual = rng.randrange(1, P_FIELD - 1)

        # Weak FS: alpha does NOT depend on z_comm -> prover picks z_evil = -bad_residual * alpha^{-1}
        alpha_weak = h_field(b"PLONK-WEAK|", w_comm.to_bytes(32, "big"), pub) or 1
        z_evil = (-bad_residual * pow(alpha_weak, -1, P_FIELD)) % P_FIELD
        if (bad_residual + alpha_weak * z_evil) % P_FIELD == 0:
            forged_weak += 1

        # Strong FS: alpha absorbs z_comm before evaluation -> z_evil no longer cancels bad_residual
        alpha_strong = h_field(b"PLONK-STRONG|", w_comm.to_bytes(32, "big"), z_evil.to_bytes(32, "big"), pub) or 1
        if (bad_residual + alpha_strong * z_evil) % P_FIELD == 0:
            forged_strong += 1

    assert forged_weak == trials
    assert forged_strong == 0
    print(f"c852_plonk_fiat_shamir_last_challenge: forged_weak={forged_weak}/{trials}, bound_z_ctrl={forged_strong}/{trials}")


if __name__ == "__main__":
    main()
