#!/usr/bin/env python3
"""
C26: AES-CTR Unauthenticated Bit-Flipping Attack (Cryptopals #26)
==================================================================
Demonstrates in-place ciphertext malleability on unauthenticated AES-128-CTR:
- Flips `user=0;admin=0` to `user=0;admin=1` by XORing the ciphertext byte at
  the known offset with `ord('0') ^ ord('1')` (`20/20` forged).
- Control: AES-128-GCM rejects the flipped ciphertext (`0/20` forged).

Primitive : aes ctr bitflip privilege
Technique : C26: AES-CTR Unauthenticated Bit-Flipping Attack (Cryptopals #26)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c26_aes_ctr_bitflip_privilege.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def main():
    trials = 20
    ctr_forged = 0
    gcm_ctrl = 0
    pt = b"comment=hello;admin=0;end=1"
    idx = pt.index(b"0")
    delta = ord("0") ^ ord("1")

    for _ in range(trials):
        key = os.urandom(16)
        nonce16 = os.urandom(16)
        enc = Cipher(algorithms.AES(key), modes.CTR(nonce16)).encryptor()
        ct = bytearray(enc.update(pt) + enc.finalize())
        ct[idx] ^= delta

        dec = Cipher(algorithms.AES(key), modes.CTR(nonce16)).decryptor()
        if b";admin=1;" in (dec.update(bytes(ct)) + dec.finalize()):
            ctr_forged += 1

        # Control: AES-GCM
        nonce12 = os.urandom(12)
        gcm = AESGCM(key)
        g_ct = bytearray(gcm.encrypt(nonce12, pt, b""))
        g_ct[idx] ^= delta
        try:
            gcm.decrypt(nonce12, bytes(g_ct), b"")
            gcm_ctrl += 1
        except Exception:
            pass

    print(
        f"c26_aes_ctr_bitflip_privilege: ctr_forged={ctr_forged}/{trials}, "
        f"aesgcm_ctrl={gcm_ctrl}/{trials}"
    )
    assert ctr_forged == trials
    assert gcm_ctrl == 0
    return {"ctr_forged": ctr_forged, "gcm_ctrl": gcm_ctrl}


if __name__ == "__main__":
    main()
