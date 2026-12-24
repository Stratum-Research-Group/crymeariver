#!/usr/bin/env python3
"""
C27: AES-ECB Ciphertext Block-Reordering Forgery
=================================================
Demonstrates how AES-ECB allows an attacker without the key to reorder 16-byte
ciphertext blocks (e.g., swapping `from=alice;to=bob` records into `from=bob;to=alice`)
so the decrypted structured payload authenticates as a forged transfer:
- Attack: `20/20` AES-ECB ciphertexts reordered to invert sender/receiver.
- Control: `0/20` AES-GCM ciphertexts accept reordered blocks (InvalidTag).

Primitive : ecb block reordering
Technique : C27: AES-ECB Ciphertext Block-Reordering Forgery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c27_ecb_block_reordering.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def main():
    trials = 20
    ecb_forged = 0
    gcm_ctrl = 0

    for i in range(trials):
        key = os.urandom(16)
        b0 = f"SENDER:ALICE_{i:02d}!".encode()
        b1 = f"RECVER:BOB____{i:02d}".encode()
        assert len(b0) == 16 and len(b1) == 16
        pt = b0 + b1

        # Vulnerable AES-ECB
        enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
        ct = enc.update(pt) + enc.finalize()
        reordered = ct[16:32] + ct[0:16]
        dec = Cipher(algorithms.AES(key), modes.ECB()).decryptor()
        forged_pt = dec.update(reordered) + dec.finalize()
        if forged_pt == b1 + b0:
            ecb_forged += 1

        # Control: AES-GCM rejects reordered ciphertext blocks
        nonce = os.urandom(12)
        gcm = AESGCM(key)
        g_ct = gcm.encrypt(nonce, pt, None)
        g_reordered = g_ct[16:32] + g_ct[0:16] + g_ct[32:]
        try:
            gcm.decrypt(nonce, g_reordered, None)
            gcm_ctrl += 1
        except InvalidTag:
            pass

    print(f"c27_ecb_block_reordering: ecb_forged={ecb_forged}/{trials}, aesgcm_ctrl={gcm_ctrl}/{trials}")
    assert ecb_forged == trials
    assert gcm_ctrl == 0
    return {"ecb_forged": ecb_forged, "gcm_ctrl": gcm_ctrl}


if __name__ == "__main__":
    main()
