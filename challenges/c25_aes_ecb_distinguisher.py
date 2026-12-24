#!/usr/bin/env python3
"""
C25: AES-ECB IND-CPA Distinguisher (Block-Repetition Leak).
Demonstrates 100% distinguishing advantage on repeated 16-byte plaintext blocks
under AES-ECB, paired with an AES-CBC (random IV) negative control.

Primitive : aes ecb distinguisher
Technique : C25: AES-ECB IND-CPA Distinguisher (Block-Repetition Leak).
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c25_aes_ecb_distinguisher.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import os
import time
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def main():
    t0 = time.perf_counter()
    key = os.urandom(16)
    trials = 50
    ecb_dist, cbc_ctrl = 0, 0
    repeated_pt = b"STRATUM_BLOCK_16" * 4  # 64 bytes = 4 identical blocks

    for _ in range(trials):
        enc_ecb = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
        ct_ecb = enc_ecb.update(repeated_pt) + enc_ecb.finalize()
        blocks_ecb = [ct_ecb[i : i + 16] for i in range(0, 64, 16)]
        if len(set(blocks_ecb)) == 1:
            ecb_dist += 1

        # Negative control: AES-CBC with fresh random IV produces distinct blocks
        iv = os.urandom(16)
        enc_cbc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
        ct_cbc = enc_cbc.update(repeated_pt) + enc_cbc.finalize()
        blocks_cbc = [ct_cbc[i : i + 16] for i in range(0, 64, 16)]
        if len(set(blocks_cbc)) < 4:
            cbc_ctrl += 1

    assert ecb_dist == trials
    assert cbc_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C25 AES-ECB IND-CPA Distinguisher: {ecb_dist}/{trials} distinguished, cbc_ctrl={cbc_ctrl}/{trials} PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
