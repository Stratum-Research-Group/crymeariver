#!/usr/bin/env python3
"""
C159: CRC32 Linearity / Unkeyed Integrity Forgery
=================================================
CRC32 is an affine GF(2)-linear checksum, not a cryptographic MAC:
- Given any original message `m1` and any arbitrary modified message `m2`,
  appending a 4-byte GF(2)-computed patch `patch` to `m2` makes
  `crc32(m2 || patch) == crc32(m1)` (`20/20` forged).
- Control: SHA-256 resists the same 4-byte patch forgery (`0/20`).

Primitive : crc32 linearity forgery
Technique : C159: CRC32 Linearity / Unkeyed Integrity Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c159_crc32_linearity_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import struct
import zlib

# Reflected CRC32 polynomial 0xEDB88320
POLY_REV = 0xEDB88320


def crc32_patch_4bytes(prefix: bytes, target_crc: int) -> bytes:
    """Compute 4 bytes `p` such that zlib.crc32(prefix + p) == target_crc."""
    cur = zlib.crc32(prefix) ^ 0xFFFFFFFF
    want = target_crc ^ 0xFFFFFFFF
    # Step backwards 32 bits in reflected CRC32
    val = want
    for _ in range(32):
        if val & 0x80000000:
            val = ((val ^ POLY_REV) << 1) | 1
        else:
            val <<= 1
        val &= 0xFFFFFFFF
    patch_int = val ^ cur
    return struct.pack("<I", patch_int)


def main():
    trials = 20
    forged = 0
    sha256_ctrl = 0

    for i in range(trials):
        orig = f"pay=10&to=alice&nonce={i:02d}".encode()
        evil = f"pay=999999&to=mallory&nonce={i:02d}".encode()
        target = zlib.crc32(orig)

        patch = crc32_patch_4bytes(evil, target)
        if zlib.crc32(evil + patch) == target:
            forged += 1

        # Control: SHA-256
        if hashlib.sha256(evil + patch).digest() == hashlib.sha256(orig).digest():
            sha256_ctrl += 1

    print(
        f"c159_crc32_linearity_forgery: crc32_forged={forged}/{trials}, "
        f"sha256_ctrl={sha256_ctrl}/{trials}"
    )
    assert forged == trials
    assert sha256_ctrl == 0
    return {"forged": forged, "sha256_ctrl": sha256_ctrl}


if __name__ == "__main__":
    main()
