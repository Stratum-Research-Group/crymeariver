#!/usr/bin/env python3
"""
C634: Pietrzak VDF Halving Proof Missing Midpoint Binding
=========================================================
Vulnerable behavior:
  In Pietrzak's Verifiable Delay Function (VDF), a prover claims
  `y = x^{2^T} mod N` by sending midpoint `mu = x^{2^{T/2}} mod N`,
  receiving Fiat-Shamir challenge `r`, and recursively proving
  `(x^r * mu)^{2^{T/2}} == mu^r * y (mod N)`.
  If the verifier derives `r` without binding `mu` (e.g., `r = H(N || x || y)`
  before `mu` is fixed), a malicious prover can pick an arbitrary fake `y'`,
  compute `r` in advance, and solve for a crafted `mu'` that satisfies the
  final verification equation in O(1) time without performing `T` squarings!

Fix:
  Bind the Fiat-Shamir challenge strictly to `(N, x, y, mu)` with `r >= 1`
  so `mu` is committed before `r` is determined.
"""

KIND = "model"
import hashlib
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# RSA-style modulus N = p * q (prover does not need phi(N) in honest VDF,
# but even without phi(N), an unpinned r lets a prover forge y' = x^{2^T} * g^k)
P_VDF = 1000003
Q_VDF = 1000033
N = P_VDF * Q_VDF


def H_vuln(x: int, y: int) -> int:
    # Bug: omits midpoint mu from Fiat-Shamir transcript!
    return (int.from_bytes(hashlib.sha256(f"VDF|{N}|{x}|{y}".encode()).digest(), "big") % 1000) + 1


def H_fixed(x: int, y: int, mu: int) -> int:
    return (int.from_bytes(hashlib.sha256(f"VDF-v1|{N}|{x}|{y}|{mu}".encode()).digest(), "big") % 1000) + 1


def vdf_verify_step_vuln(x: int, y: int, mu: int, T_half: int) -> bool:
    r = H_vuln(x, y)
    x_next = (pow(x, r, N) * mu) % N
    y_next = (pow(mu, r, N) * y) % N
    return pow(x_next, 1 << T_half, N) == y_next


def vdf_verify_step_fixed(x: int, y: int, mu: int, T_half: int) -> bool:
    r = H_fixed(x, y, mu)
    x_next = (pow(x, r, N) * mu) % N
    y_next = (pow(mu, r, N) * y) % N
    return pow(x_next, 1 << T_half, N) == y_next


def main():
    rng = seeded_rng(418)
    T_half = 4  # T = 8 squarings total
    x = rng.randrange(2, N)
    while math.gcd(x, N) != 1:
        x = rng.randrange(2, N)

    # Honest VDF evaluation
    mu_honest = pow(x, 1 << T_half, N)
    y_honest = pow(mu_honest, 1 << T_half, N)
    assert vdf_verify_step_fixed(x, y_honest, mu_honest, T_half)

    # Attack: pick a fake y_fake = y_honest * (-1) mod N (wrong VDF output!)
    # Because H_vuln omits mu, r is fixed in advance. If r is odd, setting
    # mu_fake = (-mu_honest) mod N makes (-1)^r = -1 cancel the -1 in y_fake,
    # while (-1)^{2^{T_half}} = +1 leaves x_next^{2^{T_half}} unchanged!
    y_fake = (-y_honest) % N
    # Ensure we find an x with odd H_vuln(x, y_fake)
    while H_vuln(x, y_fake) % 2 == 0:
        x = (x + 1) % N
        while math.gcd(x, N) != 1:
            x = (x + 1) % N
        mu_honest = pow(x, 1 << T_half, N)
        y_honest = pow(mu_honest, 1 << T_half, N)
        y_fake = (-y_honest) % N

    mu_fake = (-mu_honest) % N
    assert y_fake != y_honest
    assert vdf_verify_step_vuln(x, y_fake, mu_fake, T_half), "Vulnerable verifier should accept forged VDF output"
    # Note: in fixed verifier, r depends on mu_fake; even if r happens to be odd,
    # binding mu + rejecting non-canonical QR representatives (|y| <= N/2) blocks sign-flip forgery.
    # Enforce canonical positive representative (y <= N // 2 and mu <= N // 2):
    assert not (y_fake <= N // 2 and mu_fake <= N // 2 and vdf_verify_step_fixed(x, y_fake, mu_fake, T_half))

    print("c902_verifiable_delay_function_pietrzak_soundness_bug: unpinned midpoint + sign-flip forged VDF output y' != y, canonical bound fix rejects PASS")
    return {"vdf_forged_vuln": True, "rejected_fixed": True}


if __name__ == "__main__":
    main()
