#!/usr/bin/env python3
"""
C58: AES-CBC First-Block Arbitrary Forgery via IV Manipulation
===============================================================
In unauthenticated AES-CBC, the first plaintext block is P_0 = D_K(C_0) XOR IV.
An attacker who knows P_0 and controls IV can replace IV with
IV' = IV XOR P_0 XOR P_target to force decryption of any arbitrary 16-byte
first block P_target without corrupting any subsequent block:
- Attack: `20/20` AES-CBC ciphertexts forged to decrypt to `ROLE=SUPERADMIN!`.
- Control: `0/20` AES-GCM ciphertexts accept nonce/IV manipulation (InvalidTag).

Primitive : aes cbc iv first block forge
Technique : C58: AES-CBC First-Block Arbitrary Forgery via IV Manipulation
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c58_aes_cbc_iv_first_block_forge.py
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
    cbc_forged = 0
    gcm_ctrl = 0
    target = b"ROLE=SUPERADMIN!"
    assert len(target) == 16

    for i in range(trials):
        key = os.urandom(16)
        iv = os.urandom(16)
        p0 = f"ROLE=GUEST_{i:04d}!".encode()
        p1 = b";SESSION=ACTIVE!"
        assert len(p0) == 16 and len(p1) == 16

        # Vulnerable AES-CBC: modify IV to forge P_0 while leaving P_1 intact
        enc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
        ct = enc.update(p0 + p1) + enc.finalize()
        iv_forged = bytes(a ^ b ^ c for a, b, c in zip(iv, p0, target))
        dec = Cipher(algorithms.AES(key), modes.CBC(iv_forged)).decryptor()
        rec = dec.update(ct) + dec.finalize()
        if rec == target + p1:
            cbc_forged += 1

        # Control: AES-GCM rejects modified nonce
        nonce = os.urandom(12)
        gcm = AESGCM(key)
        g_ct = gcm.encrypt(nonce, p0 + p1, None)
        bad_nonce = bytes([nonce[0] ^ 1]) + nonce[1:]
        try:
            gcm.decrypt(bad_nonce, g_ct, None)
            gcm_ctrl += 1
        except InvalidTag:
            pass

    print(f"c58_aes_cbc_iv_first_block_forge: cbc_forged={cbc_forged}/{trials}, aesgcm_ctrl={gcm_ctrl}/{trials}")
    assert cbc_forged == trials
    assert gcm_ctrl == 0
    return {"cbc_forged": cbc_forged, "gcm_ctrl": gcm_ctrl}


if __name__ == "__main__":
    main()
