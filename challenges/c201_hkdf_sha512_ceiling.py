#!/usr/bin/env python3
"""
C201: RFC 5869 HKDF-SHA512 vs HKDF-SHA256 & 16,320-Byte Ceiling
===============================================================
Verifies RFC 5869 HKDF-SHA512:
- `20/20` distinct derived keys compared to HKDF-SHA256 on identical inputs.
- Max output ceiling `255 * 64 = 16,320` bytes succeeds (`1/1`).
- Requesting `16,321` bytes is cleanly rejected with `ValueError` (`1/1`).

Primitive : hkdf sha512 ceiling
Technique : C201: RFC 5869 HKDF-SHA512 vs HKDF-SHA256 & 16,320-Byte Ceiling
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c201_hkdf_sha512_ceiling.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def main():
    trials = 20
    distinct = 0
    for _ in range(trials):
        ikm = os.urandom(32)
        salt = os.urandom(16)
        k256 = HKDF(algorithm=hashes.SHA256(), length=32, salt=salt, info=b"c140").derive(ikm)
        k512 = HKDF(algorithm=hashes.SHA512(), length=32, salt=salt, info=b"c140").derive(ikm)
        if k256 != k512:
            distinct += 1

    max_len = 255 * 64  # 16,320 bytes
    okm = HKDF(algorithm=hashes.SHA512(), length=max_len, salt=b"s", info=b"c140").derive(b"k" * 32)
    max_ok = len(okm) == max_len

    over_rejected = False
    try:
        HKDF(algorithm=hashes.SHA512(), length=max_len + 1, salt=b"s", info=b"c140").derive(b"k" * 32)
    except ValueError:
        over_rejected = True

    print(
        f"c201_hkdf_sha512_ceiling: distinct_from_sha256={distinct}/{trials}, "
        f"max_16320B_ok={int(max_ok)}/1, over_16321B_rejected={int(over_rejected)}/1"
    )
    assert distinct == trials
    assert max_ok is True
    assert over_rejected is True
    return {"distinct": distinct, "max_ok": max_ok, "over_rejected": over_rejected}


if __name__ == "__main__":
    main()
