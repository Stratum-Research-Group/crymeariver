#!/usr/bin/env python3
"""
C1297: Export-Grade Symmetric Key-Length Truncation (12-Bit Key vs. 128-Bit AES)
===============================================================================
Demonstrates why export-grade key truncation (e.g., FREAK / 40-bit RC4/DES,
scaled to 12-bit keyspace `2^12 = 4096` for fast verification) collapses under
exhaustive key search:
- Given a single known plaintext-ciphertext block pair, brute-forcing the
  12-bit truncated key recovers `10/10` keys in `<= 4096` encryptions.
- Control: Full 128-bit AES key yields `0/10` recoveries under the same budget.

Primitive : export key truncation bruteforce
Technique : C1297: Export-Grade Symmetric Key-Length Truncation (12-Bit Key vs. 128-Bit AES)
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1297_export_key_truncation_bruteforce.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def aes_ecb_block(key: bytes, pt: bytes) -> bytes:
    return Cipher(algorithms.AES(key), modes.ECB()).encryptor().update(pt)


def main():
    rng = seeded_rng(387)
    trials = 10
    cracked_trunc = 0
    cracked_128bit = 0

    for _ in range(trials):
        pt = rng.randbytes(16)
        k_small_int = rng.randrange(4096)
        k_trunc = k_small_int.to_bytes(2, "big") + b"\x00" * 14
        ct_trunc = aes_ecb_block(k_trunc, pt)

        if any(aes_ecb_block(g.to_bytes(2, "big") + b"\x00" * 14, pt) == ct_trunc for g in range(4096)):
            cracked_trunc += 1

        # Control: full 128-bit AES key
        k_full = rng.randbytes(16)
        ct_full = aes_ecb_block(k_full, pt)
        if any(aes_ecb_block(g.to_bytes(2, "big") + b"\x00" * 14, pt) == ct_full for g in range(4096)):
            cracked_128bit += 1

    assert cracked_trunc == trials
    assert cracked_128bit == 0
    print(f"c1297_export_key_truncation_bruteforce: cracked_trunc={cracked_trunc}/{trials}, full_128bit_ctrl={cracked_128bit}/{trials}")


if __name__ == "__main__":
    main()
