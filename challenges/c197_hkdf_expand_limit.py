#!/usr/bin/env python3
"""
C197: RFC 5869 HKDF-SHA256 Output Length Limit (255 * HashLen)
==============================================================
Verifies the RFC 5869 HKDF-Expand output ceiling (`255 * 32 = 8,160` bytes for
SHA-256):
- Requesting `8,160` bytes succeeds and produces `8,160` bytes of OKM.
- Requesting `8,161` bytes is cleanly rejected with `ValueError` (preventing
  1-byte counter wrap-around).

Primitive : hkdf expand limit
Technique : C197: RFC 5869 HKDF-SHA256 Output Length Limit (255 * HashLen)
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c197_hkdf_expand_limit.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def main():
    ikm = os.urandom(32)
    salt = os.urandom(16)
    max_len = 255 * 32  # 8160 bytes

    okm = HKDF(algorithm=hashes.SHA256(), length=max_len, salt=salt, info=b"c112").derive(ikm)
    max_ok = len(okm) == max_len

    over_rejected = False
    try:
        HKDF(algorithm=hashes.SHA256(), length=max_len + 1, salt=salt, info=b"c112").derive(ikm)
    except ValueError:
        over_rejected = True

    print(
        f"c197_hkdf_expand_limit: max_8160B_ok={int(max_ok)}/1, "
        f"over_8161B_rejected={int(over_rejected)}/1"
    )
    assert max_ok is True
    assert over_rejected is True


if __name__ == "__main__":
    main()
