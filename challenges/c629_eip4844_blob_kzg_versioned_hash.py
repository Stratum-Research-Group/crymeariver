#!/usr/bin/env python3
"""
C629: EIP-4844 Blob KZG Versioned Hash Binding Attack
=====================================================
Computes EIP-4844 versioned_hash = 0x01 || sha256(kzg_commitment)[1:],
showing that omitting the versioned-hash check allows commitment substitution
while verifying the 0x01-prefixed SHA-256 digest rejects it.

Primitive : eip4844 blob kzg versioned hash
Technique : C629: EIP-4844 Blob KZG Versioned Hash Binding Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c629_eip4844_blob_kzg_versioned_hash.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

KIND = "attack"

import hashlib
import hmac
import secrets


def eip4844_versioned_hash(commitment: bytes) -> bytes:
    return b"\x01" + hashlib.sha256(commitment).digest()[1:]


def vulnerable_verify_kzg_blob(commitment: bytes, versioned_hash: bytes, eval_ok: bool) -> bool:
    """Vulnerable: trusts the KZG opening proof without checking versioned_hash."""
    _ = versioned_hash
    return len(commitment) == 48 and eval_ok


def strict_verify_kzg_blob(commitment: bytes, versioned_hash: bytes, eval_ok: bool) -> bool:
    """Mitigated: enforces 0x01 || SHA-256(commitment)[1:] == versioned_hash."""
    if len(commitment) != 48 or len(versioned_hash) != 32:
        return False
    if not hmac.compare_digest(eip4844_versioned_hash(commitment), versioned_hash):
        return False
    return eval_ok


def main() -> None:
    rng = secrets.SystemRandom()
    recovered = 0
    ctrl = 0
    for _ in range(5):
        c_good = rng.randbytes(48)
        vh = eip4844_versioned_hash(c_good)
        c_evil = rng.randbytes(48)
        while c_evil == c_good:
            c_evil = rng.randbytes(48)

        if vulnerable_verify_kzg_blob(c_evil, vh, eval_ok=True):
            recovered += 1
        if strict_verify_kzg_blob(c_evil, vh, eval_ok=True):
            ctrl += 1

    assert recovered == 5, f"expected 5/5, got {recovered}"
    assert ctrl == 0, f"negative control failed: {ctrl}/5"
    print(f"C629 EIP-4844 Blob KZG Versioned Hash Binding: recovered={recovered}/5, ctrl={ctrl}/5 PASS")


if __name__ == "__main__":
    main()
