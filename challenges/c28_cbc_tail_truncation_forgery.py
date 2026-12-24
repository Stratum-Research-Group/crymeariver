#!/usr/bin/env python3
"""
C28: AES-CBC Unauthenticated Tail-Truncation Forgery
=====================================================
Demonstrates how unauthenticated AES-CBC allows an attacker to drop trailing
ciphertext blocks (e.g., removing `;role=user` or `;limit=100` clauses) while
the remaining prefix still decrypts cleanly without error:
- Attack: `20/20` truncated AES-CBC ciphertexts decrypt cleanly to the forged prefix.
- Control: `0/20` truncated AES-GCM ciphertexts pass authentication (InvalidTag).

Primitive : cbc tail truncation forgery
Technique : C28: AES-CBC Unauthenticated Tail-Truncation Forgery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c28_cbc_tail_truncation_forgery.py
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

    for i in range(trials):
        key = os.urandom(16)
        iv = os.urandom(16)
        prefix = f"CMD=PAY;ID={i:05d}".encode()
        suffix = b";LIMIT=100;USER!"
        assert len(prefix) == 16 and len(suffix) == 16
        pt = prefix + suffix

        # Vulnerable AES-CBC: dropping the last 16-byte block leaves valid prefix
        enc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
        ct = enc.update(pt) + enc.finalize()
        truncated_ct = ct[:16]
        dec = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
        rec = dec.update(truncated_ct) + dec.finalize()
        if rec == prefix:
            cbc_forged += 1

        # Control: AES-GCM rejects truncated ciphertext
        nonce = os.urandom(12)
        gcm = AESGCM(key)
        g_ct = gcm.encrypt(nonce, pt, None)
        g_trunc = g_ct[:16] + g_ct[-16:]
        try:
            gcm.decrypt(nonce, g_trunc, None)
            gcm_ctrl += 1
        except InvalidTag:
            pass

    print(f"c28_cbc_tail_truncation_forgery: cbc_forged={cbc_forged}/{trials}, aesgcm_ctrl={gcm_ctrl}/{trials}")
    assert cbc_forged == trials
    assert gcm_ctrl == 0
    return {"cbc_forged": cbc_forged, "gcm_ctrl": gcm_ctrl}


if __name__ == "__main__":
    main()
