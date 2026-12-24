#!/usr/bin/env python3
"""
C539: Java "Psychic Signatures" (CVE-2022-21449) — Forging ANY ECDSA Signature with (0, 0)
==========================================================================================
Vulnerable behavior:
  ECDSA verification computes `u1 = z * s^{-1} mod n`, `u2 = r * s^{-1} mod n`,
  `R = u1 * G + u2 * Q`, and checks `R.x mod n == r`.
  In Java 15-18 (CVE-2022-21449), the verifier omitted the mandatory range
  checks `1 <= r < n` and `1 <= s < n`. When `r = 0` and `s = 0` (with
  `0^{-1} mod n` returning `0` in a non-checking modular inverse), both
  `u1 = 0` and `u2 = 0`, yielding `R = O` (whose x-coordinate is `0 == r`),
  so literally `(0, 0)` validates as a signature for ANY message under ANY
  public key!

Fix:
  Strictly enforce `1 <= r < n` and `1 <= s < n` before any arithmetic.

Primitive : ecdsa psychic signature zero r cve 2022 21449
Technique : C539: Java "Psychic Signatures" (CVE-2022-21449) — Forging ANY ECDSA Signature with (0, 0)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c539_ecdsa_psychic_signature_zero_r_cve_2022_21449.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

N = 1000000289


def buggy_modinv(x: int, mod: int) -> int:
    # Mimics BigInteger / unguarded Fermat pow(x, mod-2, mod) where 0^(mod-2) == 0!
    return pow(x, mod - 2, mod)


def verify_ecdsa_vulnerable(z: int, r: int, s: int, q_scalar: int) -> bool:
    w = buggy_modinv(s, N)
    u1 = (z * w) % N
    u2 = (r * w) % N
    # Modeled EC point scalar: R_x = (u1 + u2 * q_scalar) mod N (0 when u1=u2=0)
    rx = (u1 + u2 * q_scalar) % N
    return rx == (r % N)


def verify_ecdsa_fixed(z: int, r: int, s: int, q_scalar: int) -> bool:
    if not (1 <= r < N and 1 <= s < N):
        return False
    return verify_ecdsa_vulnerable(z, r, s, q_scalar)


def main():
    rng = seeded_rng(483)
    # Test 50 arbitrary messages and arbitrary public keys with signature (0, 0)
    forged = 0
    blocked = 0
    for _ in range(50):
        z = rng.randrange(1, N)
        pub_q = rng.randrange(1, N)
        if verify_ecdsa_vulnerable(z, 0, 0, pub_q):
            forged += 1
        if not verify_ecdsa_fixed(z, 0, 0, pub_q):
            blocked += 1

    assert forged == 50
    assert blocked == 50
    print(f"c539_ecdsa_psychic_signature_zero_r_cve_2022_21449: (r=0,s=0) forged {forged}/50 arbitrary messages, strict 1<=r,s<n fix blocked {blocked}/50 PASS")
    return {"forged": forged, "blocked": blocked}


if __name__ == "__main__":
    main()
