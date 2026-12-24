#!/usr/bin/env python3
"""
C32: AES-CBC Static-IV Common-Prefix Distinguisher
===================================================
When AES-CBC reuses a static IV across messages, any two messages sharing the
same 16-byte prefix produce identical first ciphertext blocks `C234[0] == C2[0]`,
breaking IND-CPA confidentiality:
- Attack: `20/20` static-IV CBC pairs with shared prefix distinguished.
- Control: `0/20` random-IV CBC pairs produce identical first ciphertext blocks.

Primitive : aes cbc iv reuse prefix leak
Technique : C32: AES-CBC Static-IV Common-Prefix Distinguisher
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c32_aes_cbc_iv_reuse_prefix_leak.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def cbc_enc(key: bytes, iv: bytes, pt: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
    return enc.update(pt) + enc.finalize()


def main():
    trials = 20
    distinguished = 0
    rand_iv_ctrl = 0

    for i in range(trials):
        key = os.urandom(16)
        static_iv = os.urandom(16)
        prefix = f"HDR:USER={i:05d}!!".encode()
        assert len(prefix) == 16
        m1 = prefix + b"ACTION=DEPOSIT!!"
        m2 = prefix + b"ACTION=WITHDRAW!"

        c1 = cbc_enc(key, static_iv, m1)
        c2 = cbc_enc(key, static_iv, m2)
        if c1[:16] == c2[:16]:
            distinguished += 1

        # Control: fresh random IV per encryption
        r1 = cbc_enc(key, os.urandom(16), m1)
        r2 = cbc_enc(key, os.urandom(16), m2)
        if r1[:16] == r2[:16]:
            rand_iv_ctrl += 1

    print(f"c32_aes_cbc_iv_reuse_prefix_leak: distinguished={distinguished}/{trials}, rand_iv_ctrl={rand_iv_ctrl}/{trials}")
    assert distinguished == trials
    assert rand_iv_ctrl == 0
    return {"distinguished": distinguished, "rand_iv_ctrl": rand_iv_ctrl}


if __name__ == "__main__":
    main()
