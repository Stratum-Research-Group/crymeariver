#!/usr/bin/env python3
"""
C752 [MODEL]: CROSS Syndrome-Decoding Signature Salt & Seed-Tree Domain-Separation Guard.
Verifies per-signature unique 128-bit salt binding and round-index domain separation
in Fiat-Shamir GGM seed-tree derivation for code-based signatures.
"""

import hashlib

KIND = "model"


def derive_cross_round_seed(master_seed: bytes, salt: bytes, round_idx: int) -> bytes:
    if len(salt) < 16 or len(master_seed) < 16:
        raise ValueError("CROSS requires >= 128-bit salt and master seed")
    return hashlib.sha3_256(b"CROSS-v2|" + salt + round_idx.to_bytes(4, "big") + master_seed).digest()


def main() -> None:
    mseed = b"\x42" * 16
    s1 = derive_cross_round_seed(mseed, b"\x01" * 16, 0)
    s2 = derive_cross_round_seed(mseed, b"\x02" * 16, 0)
    s3 = derive_cross_round_seed(mseed, b"\x01" * 16, 1)
    assert s1 != s2, "Distinct per-signature salts must produce distinct round seeds"
    assert s1 != s3, "Distinct round indices must be domain-separated"

    short_rejected = False
    try:
        derive_cross_round_seed(mseed, b"short", 0)
    except ValueError:
        short_rejected = True
    assert short_rejected
    print("C752 CROSS Salt & Seed-Tree Domain Separation: verified PASS")


if __name__ == "__main__":
    main()
