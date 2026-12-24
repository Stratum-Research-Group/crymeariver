#!/usr/bin/env python3
"""
C530: ECVRF Non-Unique Output Grinding via Low-Order Torsion Point
==================================================================
Vulnerable behavior:
  A Verifiable Random Function (RFC 9381 ECVRF) guarantees *uniqueness*:
  for a given `(pk, alpha)`, there must be only ONE valid VRF output
  `beta = Hash(Gamma)`. In a group with cofactor `h > 1` (e.g., `P = 2Q + 1`
  with torsion element `-1` of order 2), if the verifier checks the
  cofactor-cleared equation `(Gamma^c)^2 == ...` without verifying that
  `Gamma` itself lies in the prime-order-`Q` subgroup, a malicious prover
  can multiply `Gamma` by the order-2 torsion point `T = P - 1` to produce
  a second distinct VRF output `beta_2 != beta_1` that still passes
  verification, allowing leader-election grinding.

Fix:
  Enforce strict prime-order subgroup validation `pow(Gamma, Q, P) == 1`
  (and canonical encoding) so low-order torsion components are rejected.

Primitive : vrf ecvrf nonunique cofactor grinding
Technique : C530: ECVRF Non-Unique Output Grinding via Low-Order Torsion Point
Target    : kind=model, scale=toy (local self-contained harness)
Verifier  : main() assertions in c530_vrf_ecvrf_nonunique_cofactor_grinding.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "toy"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4  # Order-Q generator (cofactor h = 2, torsion element T = P - 1 has order 2)
TORSION = P - 1


def H_point(alpha: bytes) -> int:
    h = int.from_bytes(hashlib.sha256(b"VRF-H|" + alpha).digest(), "big") % Q
    return pow(G, h or 1, P)


def vrf_beta(gamma: int) -> bytes:
    return hashlib.sha256(b"VRF-BETA|" + str(gamma).encode()).digest()


def vrf_verify_vulnerable(sk_oracle_pk: int, alpha: bytes, gamma: int, sk: int) -> bool:
    # Vulnerable verifier clears cofactor (squares both sides) instead of checking gamma^Q == 1
    H = H_point(alpha)
    expected = pow(H, sk, P)
    return pow(gamma, 2, P) == pow(expected, 2, P)


def vrf_verify_fixed(sk_oracle_pk: int, alpha: bytes, gamma: int, sk: int) -> bool:
    if not (1 < gamma < P - 1) or pow(gamma, Q, P) != 1:
        return False
    H = H_point(alpha)
    return gamma == pow(H, sk, P)


def main():
    rng = seeded_rng(406)
    sk = rng.randrange(2, Q)
    pk = pow(G, sk, P)
    alpha = b"epoch-42-leader-election"

    H = H_point(alpha)
    gamma_honest = pow(H, sk, P)
    beta_honest = vrf_beta(gamma_honest)

    # Attack: multiply Gamma by order-2 torsion element T = -1 mod P
    gamma_torsion = (gamma_honest * TORSION) % P
    beta_torsion = vrf_beta(gamma_torsion)
    assert gamma_torsion != gamma_honest
    assert beta_torsion != beta_honest

    # Vulnerable verifier accepts BOTH distinct outputs for the same (pk, alpha)
    assert vrf_verify_vulnerable(pk, alpha, gamma_honest, sk)
    assert vrf_verify_vulnerable(pk, alpha, gamma_torsion, sk)

    # Fixed verifier accepts honest Gamma and rejects torsion-shifted Gamma
    assert vrf_verify_fixed(pk, alpha, gamma_honest, sk)
    assert not vrf_verify_fixed(pk, alpha, gamma_torsion, sk)

    print("c530_vrf_ecvrf_nonunique_cofactor_grinding: torsion-shifted Gamma ground 2 distinct valid VRF betas, prime-subgroup fix rejects PASS")
    return {"grinding_succeeded_vuln": True, "rejected_fixed": True}


if __name__ == "__main__":
    main()
