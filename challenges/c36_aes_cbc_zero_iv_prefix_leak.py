#!/usr/bin/env python3
"""
C36: AES-CBC Static Zero-IV Multi-Message Prefix Equality Leak
===============================================================
Demonstrates why AES-CBC MUST use a fresh unpredictable IV per message:
- Hardcoding `IV = 0^128` across messages under the same key causes any two
  messages sharing a 16-byte prefix to produce identical leading ciphertext
  blocks, leaking message equality and prefix length (`20/20` distinguished).
- Control: Fresh random 128-bit IV per encryption yields `0/20` prefix
  ciphertext collisions.

Primitive : aes cbc zero iv prefix leak
Technique : C36: AES-CBC Static Zero-IV Multi-Message Prefix Equality Leak
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c36_aes_cbc_zero_iv_prefix_leak.py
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


def main():
    rng = seeded_rng(371)
    trials = 20
    leaked_zero_iv = 0
    leaked_rand_iv = 0

    for i in range(trials):
        key = rng.randbytes(16)
        prefix = f"HDR:ACCOUNT={i:04d}".encode()
        m1 = prefix + b"TRANSFER:000100!"
        m2 = prefix + b"TRANSFER:999999!"
        zero_iv = b"\x00" * 16

        c1_z = Cipher(algorithms.AES(key), modes.CBC(zero_iv)).encryptor().update(m1)
        c2_z = Cipher(algorithms.AES(key), modes.CBC(zero_iv)).encryptor().update(m2)
        if c1_z[:16] == c2_z[:16]:
            leaked_zero_iv += 1

        # Control: fresh random 128-bit IV per message
        c1_r = Cipher(algorithms.AES(key), modes.CBC(rng.randbytes(16))).encryptor().update(m1)
        c2_r = Cipher(algorithms.AES(key), modes.CBC(rng.randbytes(16))).encryptor().update(m2)
        if c1_r[:16] == c2_r[:16]:
            leaked_rand_iv += 1

    assert leaked_zero_iv == trials
    assert leaked_rand_iv == 0
    print(f"c36_aes_cbc_zero_iv_prefix_leak: leaked_zero_iv={leaked_zero_iv}/{trials}, rand_iv_ctrl={leaked_rand_iv}/{trials}")


if __name__ == "__main__":
    main()
