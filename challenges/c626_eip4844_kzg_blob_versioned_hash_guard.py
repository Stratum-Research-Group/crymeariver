#!/usr/bin/env python3
"""
C626: EIP-4844 KZG Blob Versioned-Hash Binding Guard
====================================================
In EIP-4844, a blob's versioned_hash must equal 0x01 || SHA-256(commitment)[1:].
If a verifier checks a KZG evaluation proof against a supplied commitment C'
without binding C' to versioned_hash, an attacker can substitute any polynomial.

Primitive : eip4844 kzg blob versioned hash guard
Technique : C626: EIP-4844 KZG Blob Versioned-Hash Binding Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c626_eip4844_kzg_blob_versioned_hash_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

KIND = "attack"

import hashlib
import hmac
import secrets

P = 2000003
G = 2


def compute_versioned_hash(commitment: bytes) -> bytes:
    return b"\x01" + hashlib.sha256(commitment).digest()[1:]


def kzg_commit(coeffs: list[int], tau: int) -> bytes:
    val = sum(c * pow(tau, i, P - 1) for i, c in enumerate(coeffs)) % (P - 1)
    return pow(G, val, P).to_bytes(48, "big")


def vulnerable_verify_blob(commitment: bytes, versioned_hash: bytes, claimed_eval: int, expected_eval: int) -> bool:
    """Vulnerable: checks evaluation without binding commitment to versioned_hash."""
    _ = versioned_hash
    return len(commitment) == 48 and claimed_eval == expected_eval


def strict_verify_blob(commitment: bytes, versioned_hash: bytes, claimed_eval: int, expected_eval: int) -> bool:
    """Mitigated: enforces EIP-4844 versioned_hash == 0x01 || SHA-256(C)[1:]."""
    if len(commitment) != 48 or len(versioned_hash) != 32:
        return False
    if not hmac.compare_digest(compute_versioned_hash(commitment), versioned_hash):
        return False
    return claimed_eval == expected_eval


def main() -> None:
    rng = secrets.SystemRandom()
    tau = 1337
    recovered = 0
    ctrl = 0
    for _ in range(5):
        honest_coeffs = [rng.randrange(1, 1000) for _ in range(4)]
        honest_comm = kzg_commit(honest_coeffs, tau)
        vh = compute_versioned_hash(honest_comm)

        # Attacker substitutes a different polynomial commitment with matching eval
        forged_coeffs = [rng.randrange(1, 1000) for _ in range(4)]
        while forged_coeffs == honest_coeffs:
            forged_coeffs = [rng.randrange(1, 1000) for _ in range(4)]
        forged_comm = kzg_commit(forged_coeffs, tau)

        if vulnerable_verify_blob(forged_comm, vh, 42, 42):
            recovered += 1
        if strict_verify_blob(forged_comm, vh, 42, 42):
            ctrl += 1

    assert recovered == 5, f"expected 5/5, got {recovered}"
    assert ctrl == 0, f"negative control failed: {ctrl}/5"
    print(f"C626 EIP-4844 KZG Blob Versioned-Hash Guard: recovered={recovered}/5, ctrl={ctrl}/5 PASS")


if __name__ == "__main__":
    main()
