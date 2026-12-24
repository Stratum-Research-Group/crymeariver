#!/usr/bin/env python3
"""
C228: CBC-MAC Attacker-Controlled IV Forgery (Cryptopals #49)
=============================================================
When a CBC-MAC protocol accepts an attacker-controlled IV alongside the message:
- Given valid `(msg, iv, mac)` where `msg = P1 || P2`, the attacker modifies
  the first block `P1' = P1 ^ delta` and sets `IV' = IV ^ delta`.
- Since `P1' ^ IV' == P1 ^ IV`, the CBC-MAC output is identical, forging a
  valid MAC on a modified transaction (`20/20` forged).
- Control: HMAC-SHA256 rejects the modified transaction (`0/20` forged).

Primitive : cbc mac iv forgery
Technique : C228: CBC-MAC Attacker-Controlled IV Forgery (Cryptopals #49)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c228_cbc_mac_iv_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import hashlib
import hmac
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def cbc_mac(key: bytes, iv: bytes, msg: bytes) -> bytes:
    assert len(msg) % 16 == 0
    e = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
    ct = e.update(msg) + e.finalize()
    return ct[-16:]


def xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def main():
    trials = 20
    forged = 0
    hmac_ctrl = 0
    p1_orig = b"from=alice&to=bo"
    p1_evil = b"from=alice&to=ev"
    p2 = b"b&amount=1000000"
    delta = xor_bytes(p1_orig, p1_evil)

    for _ in range(trials):
        key = os.urandom(16)
        iv = os.urandom(16)
        mac = cbc_mac(key, iv, p1_orig + p2)

        # Forgery: flip P1 and IV by same delta -> identical CBC-MAC
        iv_forged = xor_bytes(iv, delta)
        if hmac.compare_digest(cbc_mac(key, iv_forged, p1_evil + p2), mac):
            forged += 1

        # Control: HMAC-SHA256
        h_orig = hmac.new(key, p1_orig + p2, hashlib.sha256).digest()
        h_evil = hmac.new(key, p1_evil + p2, hashlib.sha256).digest()
        if hmac.compare_digest(h_orig, h_evil):
            hmac_ctrl += 1

    print(
        f"c228_cbc_mac_iv_forgery: cbcmac_forged={forged}/{trials}, "
        f"hmac_ctrl={hmac_ctrl}/{trials}"
    )
    assert forged == trials
    assert hmac_ctrl == 0
    return {"forged": forged, "hmac_ctrl": hmac_ctrl}


if __name__ == "__main__":
    main()
