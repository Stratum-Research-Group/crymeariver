#!/usr/bin/env python3
"""
C162: Frozen Heart — Fiat-Shamir Weak Transcript Forgery in Schnorr ZK Proofs
=============================================================================
Demonstrates the Trail of Bits "Frozen Heart" vulnerability in Fiat-Shamir
non-interactive zero-knowledge proofs:
- When the prover omits the commitment `R` from the Fiat-Shamir challenge hash
  (`c = H(pk || stmt)` instead of `H(ctx || pk || R || stmt)`), an attacker who
  does NOT know the secret witness `x` picks a random response `z`, computes
  `R = g^z * pk^{-c} mod p`, and forges a valid ZK proof (`20/20`).
- Control: Full domain-separated transcript binding `c = H(ctx || pk || R || stmt)`
  blocks forgery completely (`0/20`).

Primitive : frozen heart fiat shamir
Technique : C162: Frozen Heart — Fiat-Shamir Weak Transcript Forgery in Schnorr ZK Proofs
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c162_frozen_heart_fiat_shamir.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# 128-bit safe prime group (p = 2q + 1)
P = 340282366920938463463374607431768211297
Q = (P - 1) // 2
G = 4


def h_weak(pk: int, stmt: bytes) -> int:
    return int.from_bytes(hashlib.sha256(pk.to_bytes(16, "big") + stmt).digest(), "big") % Q


def h_strong(pk: int, r_comm: int, stmt: bytes) -> int:
    return int.from_bytes(
        hashlib.sha256(b"FS-ZK-v1|" + pk.to_bytes(16, "big") + r_comm.to_bytes(16, "big") + stmt).digest(),
        "big",
    ) % Q


def verify_weak(pk: int, stmt: bytes, r_comm: int, z: int) -> bool:
    c = h_weak(pk, stmt)
    return pow(G, z, P) == (r_comm * pow(pk, c, P)) % P


def verify_strong(pk: int, stmt: bytes, r_comm: int, z: int) -> bool:
    c = h_strong(pk, r_comm, stmt)
    return pow(G, z, P) == (r_comm * pow(pk, c, P)) % P


def main():
    rng = seeded_rng(251)
    trials = 20
    forged_weak = 0
    forged_strong = 0

    for i in range(trials):
        x_secret = rng.randrange(2, Q - 1)
        pk = pow(G, x_secret, P)
        stmt = f"false-statement-{i}".encode()

        # Frozen Heart forgery without knowing x_secret:
        c = h_weak(pk, stmt)
        z = rng.randrange(2, Q - 1)
        r_forged = (pow(G, z, P) * pow(pow(pk, c, P), -1, P)) % P
        if verify_weak(pk, stmt, r_forged, z):
            forged_weak += 1

        # Same forged (r_forged, z) fails under full transcript binding:
        if verify_strong(pk, stmt, r_forged, z):
            forged_strong += 1

    assert forged_weak == trials
    assert forged_strong == 0
    print(f"c162_frozen_heart_fiat_shamir: forged={forged_weak}/{trials}, bound_transcript_ctrl={forged_strong}/{trials}")


if __name__ == "__main__":
    main()
