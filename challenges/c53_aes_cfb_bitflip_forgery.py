#!/usr/bin/env python3
"""
C53: AES-128-CFB Unauthenticated Bit-Flipping Forgery
======================================================
In CFB mode, block 0 is decrypted as `P_0 = C_0 ^ E_K(IV)`, so flipping a byte
in `C_0` flips the exact same bit in `P_0`:
- Attack: Flips `admin=0;` to `admin=1;` in block 0 (`20/20` forged).
- Control: AES-128-GCM rejects the flipped ciphertext (`0/20` forged).

Primitive : aes cfb bitflip forgery
Technique : C53: AES-128-CFB Unauthenticated Bit-Flipping Forgery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c53_aes_cfb_bitflip_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

try:
    from cryptography.hazmat.decrepit.ciphers.modes import CFB
except ImportError:
    from cryptography.hazmat.primitives.ciphers.modes import CFB


def main():
    trials = 20
    cfb_forged = 0
    gcm_ctrl = 0
    pt = b"usr=bob;admin=0;"
    idx = pt.index(b"0")
    delta = ord("0") ^ ord("1")

    for _ in range(trials):
        key = os.urandom(16)
        iv = os.urandom(16)
        enc = Cipher(algorithms.AES(key), CFB(iv)).encryptor()
        ct = bytearray(enc.update(pt) + enc.finalize())
        ct[idx] ^= delta

        dec = Cipher(algorithms.AES(key), CFB(iv)).decryptor()
        if b"admin=1;" in (dec.update(bytes(ct)) + dec.finalize()):
            cfb_forged += 1

        # Control: AES-GCM
        nonce = os.urandom(12)
        gcm = AESGCM(key)
        g_ct = bytearray(gcm.encrypt(nonce, pt, b""))
        g_ct[idx] ^= delta
        try:
            gcm.decrypt(nonce, bytes(g_ct), b"")
            gcm_ctrl += 1
        except Exception:
            pass

    print(
        f"c53_aes_cfb_bitflip_forgery: cfb_forged={cfb_forged}/{trials}, "
        f"aesgcm_ctrl={gcm_ctrl}/{trials}"
    )
    assert cfb_forged == trials
    assert gcm_ctrl == 0
    return {"cfb_forged": cfb_forged, "gcm_ctrl": gcm_ctrl}


if __name__ == "__main__":
    main()
