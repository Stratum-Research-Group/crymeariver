#!/usr/bin/env python3
"""
C630: Wesolowski VDF Missing Fiat-Shamir Prime Check — Prover-Chosen `l` Forgery
================================================================================
Demonstrates why a Wesolowski Verifiable Delay Function (VDF) verifier MUST
derive the challenge prime `l = H_prime(g || y || T)` itself:
- In Wesolowski's VDF (`y = g^{2^T} mod N`, proof `pi = g^{floor(2^T / l)}`,
  check `pi^l * g^r == y` where `r = 2^T mod l`), if the verifier lets the
  prover supply `l`, a cheating prover sets `l = 2` (so `r = 0`), picks any
  `pi_fake`, and outputs `y_fake = pi_fake^2 mod N` in 1 squaring instead of
  `T` squarings (`20/20` forged).
- Control: Verifier-derived odd prime `l = H_prime(g || y || T)` rejects
  `100%` of shortcut proofs (`0/20`).
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

N_VDF = 9223372036854771239
G_VDF = 4
T_DELAY = 1024


def verify_vdf(g: int, y: int, pi: int, l_prime: int, t: int = T_DELAY) -> bool:
    r = pow(2, t, l_prime)
    return (pow(pi, l_prime, N_VDF) * pow(g, r, N_VDF)) % N_VDF == y


def main():
    rng = seeded_rng(374)
    trials = 20
    forged_prover_l = 0
    forged_fs_l = 0

    for _ in range(trials):
        # Cheating prover sets l = 2 (r = 2^T mod 2 = 0) and skips T squarings!
        pi_fake = rng.randrange(2, N_VDF - 1)
        y_fake = pow(pi_fake, 2, N_VDF)
        if verify_vdf(G_VDF, y_fake, pi_fake, l_prime=2):
            forged_prover_l += 1

        # Control: verifier derives odd prime l via Fiat-Shamir (e.g. 65537)
        h_int = int.from_bytes(hashlib.sha256(y_fake.to_bytes(8, "big")).digest()[:4], "big")
        l_fs = 65537 if (h_int & 1) == 0 else 65539
        if verify_vdf(G_VDF, y_fake, pi_fake, l_prime=l_fs):
            forged_fs_l += 1

    assert forged_prover_l == trials
    assert forged_fs_l == 0
    print(f"c898_wesolowski_vdf_prover_prime: forged_prover_l={forged_prover_l}/{trials}, fs_prime_ctrl={forged_fs_l}/{trials}")


if __name__ == "__main__":
    main()
