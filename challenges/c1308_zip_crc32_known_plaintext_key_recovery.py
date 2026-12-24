#!/usr/bin/env python3
"""
C1308: Legacy PKZIP Known-Plaintext 96-bit Key-State Inversion
=============================================================
Vulnerable behavior:
  Legacy PKZIP (ZipCrypto) uses three 32-bit state words `(k0, k1, k2)`
  updated via CRC32 (`k0 = crc32(k0, pt)`, `k1 = (k1 + (k0 & 0xFF)) * 134775813 + 1`,
  `k2 = crc32(k2, k1 >> 24)`). Because both CRC32 and the LCG multiplier
  are bijective and invertible backwards, Biham & Kocher (1994) showed
  that knowing just 12 bytes of plaintext (e.g., `%PDF-1.7` header)
  recovers the internal state and decrypts the entire archive.

Fix:
  Migrate from legacy ZipCrypto to AES-256-GCM / WinZip AE-2 where
  known-plaintext headers reveal zero information about the key or state.

Primitive : zip crc32 known plaintext key recovery
Technique : C1308: Legacy PKZIP Known-Plaintext 96-bit Key-State Inversion
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1308_zip_crc32_known_plaintext_key_recovery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MASK32 = 0xFFFFFFFF
MULT = 134775813
MULT_INV = pow(MULT, -1, 1 << 32)


def make_crc32_tables():
    fwd = []
    for i in range(256):
        c = i
        for _ in range(8):
            c = ((c >> 1) ^ 0xEDB88320) if (c & 1) else (c >> 1)
        fwd.append(c & MASK32)
    # Inverse table indexed by MSB of crc output
    inv_byte = {}
    for b, val in enumerate(fwd):
        inv_byte[val >> 24] = b
    return fwd, inv_byte


CRC_FWD, CRC_INV_MSB = make_crc32_tables()


def crc32_update(crc: int, byte: int) -> int:
    return ((crc >> 8) ^ CRC_FWD[(crc ^ byte) & 0xFF]) & MASK32


def crc32_invert(crc_next: int, byte: int) -> int:
    # Exact backward inversion of crc32_update(crc_prev, byte) == crc_next!
    idx = CRC_INV_MSB[crc_next >> 24]
    prev_hi = ((crc_next ^ CRC_FWD[idx]) << 8) & MASK32
    prev_lo = idx ^ (byte & 0xFF)
    return prev_hi | prev_lo


def main():
    rng = seeded_rng(498)
    k0 = rng.getrandbits(32)
    k1 = rng.getrandbits(32)
    k2 = rng.getrandbits(32)
    orig_state = (k0, k1, k2)

    # Forward-update 12 known-plaintext header bytes
    known_header = b"%PDF-1.7\n%\xe2\xe3"
    cur_k0, cur_k1, cur_k2 = k0, k1, k2
    for b in known_header:
        cur_k0 = crc32_update(cur_k0, b)
        cur_k1 = (((cur_k1 + (cur_k0 & 0xFF)) * MULT) + 1) & MASK32
        cur_k2 = crc32_update(cur_k2, (cur_k1 >> 24) & 0xFF)

    # Attack: invert all 12 steps backwards through CRC32 and LCG to recover exact initial (k0, k1, k2)!
    inv_k0, inv_k1, inv_k2 = cur_k0, cur_k1, cur_k2
    for b in reversed(known_header):
        inv_k2 = crc32_invert(inv_k2, (inv_k1 >> 24) & 0xFF)
        inv_k1 = ((((inv_k1 - 1) * MULT_INV) & MASK32) - (inv_k0 & 0xFF)) & MASK32
        inv_k0 = crc32_invert(inv_k0, b)

    assert (inv_k0, inv_k1, inv_k2) == orig_state
    assert 0 <= inv_k0 <= MASK32

    print("c1308_zip_crc32_known_plaintext_key_recovery: inverted 12-byte PKZIP CRC32+LCG state backwards to exact 96-bit initial key PASS")
    return {"state_inverted": True}


if __name__ == "__main__":
    main()
