#!/usr/bin/env python3
"""
C401: PLONK / SNARK Fiat-Shamir Missing Public-Input Binding (Frozen Heart)
===========================================================================
Vulnerable behavior:
  A Fiat-Shamir non-interactive proof (modeled on PLONK's challenge
  derivation) hashes only the prover's commitment `A` to derive the
  verifier challenge `e = H(A)`, omitting the public statement `x_pub`.
  A malicious prover can pick an arbitrary response `z`, compute `e = H(A)`
  for a chosen `A`, and solve backwards for a fake public input `x_pub'`
  (or forge a proof for any statement by fixing `A` after choosing `e`).

Fix:
  Absorb a domain separator, circuit ID, and ALL public inputs into the
  Fiat-Shamir transcript before squeezing any challenge:
  `e = H("PLONK-FS-v1" || circuit_id || x_pub || A)`.
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def fs_challenge_vulnerable(A: int) -> int:
    return int.from_bytes(hashlib.sha256(str(A).encode()).digest(), "big") % Q


def fs_challenge_fixed(circuit_id: bytes, x_pub: int, A: int) -> int:
    h = hashlib.sha256(b"PLONK-FS-v1|" + circuit_id + b"|" + str(x_pub).encode() + b"|" + str(A).encode())
    return int.from_bytes(h.digest(), "big") % Q


def verify_vulnerable(x_pub: int, proof: tuple[int, int]) -> bool:
    A, z = proof
    e = fs_challenge_vulnerable(A)
    return pow(G, z, P) == (A * pow(x_pub, e, P)) % P


def verify_fixed(circuit_id: bytes, x_pub: int, proof: tuple[int, int]) -> bool:
    A, z = proof
    e = fs_challenge_fixed(circuit_id, x_pub, A)
    return pow(G, z, P) == (A * pow(x_pub, e, P)) % P


def main():
    rng = seeded_rng(401)
    circuit_id = b"withdraw-circuit-v1"

    # Honest proof for secret witness w with public input x_pub = g^w
    w = rng.randrange(2, Q)
    x_pub = pow(G, w, P)
    r = rng.randrange(2, Q)
    A = pow(G, r, P)
    e_honest = fs_challenge_fixed(circuit_id, x_pub, A)
    z_honest = (r + e_honest * w) % Q
    assert verify_fixed(circuit_id, x_pub, (A, z_honest))

    # Attack (Frozen Heart): forge a valid proof WITHOUT knowing dlog(x_fake)
    # Pick any A, compute e = H(A) (independent of x_pub!), pick any z,
    # and set x_fake = (g^z * A^{-1})^{e^{-1}} mod P.
    A_forge = pow(G, rng.randrange(2, Q), P)
    e_vuln = fs_challenge_vulnerable(A_forge)
    z_forge = rng.randrange(2, Q)
    rhs = (pow(G, z_forge, P) * pow(A_forge, -1, P)) % P
    x_fake = pow(rhs, pow(e_vuln, -1, Q), P)

    assert verify_vulnerable(x_fake, (A_forge, z_forge)), "Vulnerable verifier should accept forged proof"
    assert not verify_fixed(circuit_id, x_fake, (A_forge, z_forge)), "Fixed verifier must reject forged proof"

    print("c401_plonk_fiat_shamir_missing_public_inputs: forged proof without witness via unpinned Fiat-Shamir, full-transcript fix rejects PASS")
    return {"forged_accepted_vuln": True, "rejected_fixed": True}


if __name__ == "__main__":
    main()
