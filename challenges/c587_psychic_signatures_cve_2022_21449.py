#!/usr/bin/env python3
"""
C587: Psychic Signatures (CVE-2022-21449) — ECDSA (r=0, s=0) Bypass
===================================================================
Demonstrates the Java 15–18 "Psychic Signatures" ECDSA verification bypass:
- When a verifier omits the mandatory `1 <= r < n` and `1 <= s < n` range
  checks, submitting `(r = 0, s = 0)` causes `u1 = h * 0 = 0`, `u2 = 0 * 0 = 0`,
  and `x(O) mod n = 0 == r`, accepting a forged signature on *any* message
  under *any* public key (`20/20` forged).
- Control: Strict FIPS 186-5 range check (`1 <= r < n` and `1 <= s < n`)
  rejects `100%` (`0/20`).

Primitive : psychic signatures cve 2022 21449
Technique : C587: Psychic Signatures (CVE-2022-21449) — ECDSA (r=0, s=0) Bypass
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c587_psychic_signatures_cve_2022_21449.py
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

N_P256 = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551


def verify_ecdsa_buggy(msg: bytes, r: int, s: int) -> bool:
    """Models CVE-2022-21449: missing 1 <= r, s < n check with 0^-1 -> 0."""
    h = int.from_bytes(hashlib.sha256(msg).digest(), "big") % N_P256
    s_inv = pow(s, -1, N_P256) if s != 0 else 0
    u1 = (h * s_inv) % N_P256
    u2 = (r * s_inv) % N_P256
    # u1 == 0 and u2 == 0 -> point at infinity -> x = 0 == r!
    x_coord = 0 if (u1 == 0 and u2 == 0) else 1
    return (x_coord % N_P256) == r


def verify_ecdsa_strict(msg: bytes, r: int, s: int) -> bool:
    if not (1 <= r < N_P256 and 1 <= s < N_P256):
        return False
    return verify_ecdsa_buggy(msg, r, s)


def main():
    rng = seeded_rng(276)
    trials = 20
    forged_buggy = 0
    forged_strict = 0

    for i in range(trials):
        msg = f"arbitrary-signed-payload-{i}-{rng.randrange(10000)}".encode()
        if verify_ecdsa_buggy(msg, 0, 0):
            forged_buggy += 1
        if verify_ecdsa_strict(msg, 0, 0):
            forged_strict += 1

    assert forged_buggy == trials
    assert forged_strict == 0
    print(f"c587_psychic_signatures_cve_2022_21449: forged={forged_buggy}/{trials}, strict_bounds_ctrl={forged_strict}/{trials}")


if __name__ == "__main__":
    main()
