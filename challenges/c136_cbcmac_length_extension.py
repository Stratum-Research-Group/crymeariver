#!/usr/bin/env python3
"""
C136: CBC-MAC Variable-Length Message Extension Forgery
=======================================================
Demonstrates the classic variable-length CBC-MAC forgery: given valid tags
T1 = CBC-MAC(K, M1) and T2 = CBC-MAC(K, M2), the forged message
M_forged = M1 || (M2_block0 XOR T1) || M2_rest has the exact same tag T2
without knowing K:
- Attack: `20/20` variable-length CBC-MAC forgeries verify under the secret key.
- Control: `0/20` forgeries verify under HMAC-SHA256.

Primitive : cbcmac length extension
Technique : C136: CBC-MAC Variable-Length Message Extension Forgery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c136_cbcmac_length_extension.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import hashlib
import hmac
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def cbc_mac(key: bytes, msg: bytes) -> bytes:
    assert len(msg) % 16 == 0 and len(msg) >= 16
    enc = Cipher(algorithms.AES(key), modes.CBC(b"\x00" * 16)).encryptor()
    ct = enc.update(msg) + enc.finalize()
    return ct[-16:]


def main():
    trials = 20
    forged = 0
    hmac_ctrl = 0

    for _ in range(trials):
        key = os.urandom(16)
        m1 = os.urandom(16)
        m2 = os.urandom(32)
        t1 = cbc_mac(key, m1)
        t2 = cbc_mac(key, m2)

        m_forged = m1 + bytes(a ^ b for a, b in zip(m2[:16], t1)) + m2[16:]
        if hmac.compare_digest(cbc_mac(key, m_forged), t2):
            forged += 1

        ht2 = hmac.new(key, m2, hashlib.sha256).digest()
        if hmac.compare_digest(hmac.new(key, m_forged, hashlib.sha256).digest(), ht2):
            hmac_ctrl += 1

    print(f"c136_cbcmac_length_extension: forged={forged}/{trials}, hmac_ctrl={hmac_ctrl}/{trials}")
    assert forged == trials
    assert hmac_ctrl == 0
    return {"forged": forged, "hmac_ctrl": hmac_ctrl}


if __name__ == "__main__":
    main()
