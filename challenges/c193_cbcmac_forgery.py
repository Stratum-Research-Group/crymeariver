#!/usr/bin/env python3
"""
C193: CBC-MAC Variable-Length Message Forgery vs Length-Prefixed / HMAC Control.
Demonstrates forging a valid CBC-MAC tag for m1 || (m2 ^ t1) from (m1, t1) and
(m2, t2) without knowing the AES key, paired with an HMAC-SHA256 negative control.

Primitive : cbcmac forgery
Technique : C193: CBC-MAC Variable-Length Message Forgery vs Length-Prefixed / HMAC Control.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c193_cbcmac_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import hashlib
import hmac
import os
import time
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def cbc_mac(key: bytes, msg: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.CBC(bytes(16))).encryptor()
    ct = enc.update(msg) + enc.finalize()
    return ct[-16:]


def main():
    t0 = time.perf_counter()
    key = os.urandom(16)
    trials = 20
    ok_forged, hmac_ctrl = 0, 0

    for _ in range(trials):
        m1 = os.urandom(16)
        m2 = os.urandom(16)
        t1 = cbc_mac(key, m1)
        t2 = cbc_mac(key, m2)
        # Forged 2-block message: m1 || (m2 ^ t1) has CBC-MAC == t2
        m_forged = m1 + bytes(a ^ b for a, b in zip(m2, t1))
        if cbc_mac(key, m_forged) == t2:
            ok_forged += 1

        # Negative control: HMAC-SHA256 rejects extension/concatenation forgery
        ht2 = hmac.new(key, m2, hashlib.sha256).digest()
        if hmac.compare_digest(hmac.new(key, m_forged, hashlib.sha256).digest(), ht2):
            hmac_ctrl += 1

    assert ok_forged == trials
    assert hmac_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C193 CBC-MAC Variable-Length Forgery: {ok_forged}/{trials} forged PASS, hmac_ctrl={hmac_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
