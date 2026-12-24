#!/usr/bin/env python3
"""
C37: Unauthenticated AES-ECB Session-Cookie Block-Splicing Privilege Escalation
================================================================================
Demonstrates block-splicing privilege escalation against unauthenticated
AES-ECB session cookies:
- Splicing a valid 16-byte ciphertext block (`role=admin      `) from a
  chosen-plaintext registration cookie into a regular user's cookie decrypts
  cleanly to an admin session (`20/20` forged).
- Control: AES-GCM authenticated cookies reject `100%` of spliced blocks (`0/20`).

Primitive : ecb cookie block splicing
Technique : C37: Unauthenticated AES-ECB Session-Cookie Block-Splicing Privilege Escalation
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c37_ecb_cookie_block_splicing.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(376)
    trials = 20
    forged_ecb = 0
    forged_gcm = 0

    for i in range(trials):
        key = rng.randbytes(16)
        def ecb_enc(pt, k=key):
            return Cipher(algorithms.AES(k), modes.ECB()).encryptor().update(pt)

        def ecb_dec(ct, k=key):
            return Cipher(algorithms.AES(k), modes.ECB()).decryptor().update(ct)

        user_cookie = f"uid={i:04d}&usr=bob ".encode() + b"role=user       "
        crafted_cookie = b"uid=9999&usr=eve" + b"role=admin      "
        c_user = ecb_enc(user_cookie)
        c_craft = ecb_enc(crafted_cookie)

        # Splice block 1 of crafted_cookie onto block 0 of user_cookie
        c_spliced = c_user[:16] + c_craft[16:]
        if b"role=admin" in ecb_dec(c_spliced):
            forged_ecb += 1

        # Control: AES-GCM rejects spliced ciphertext
        gcm = AESGCM(key)
        n1, n2 = rng.randbytes(12), rng.randbytes(12)
        g_user = gcm.encrypt(n1, user_cookie, None)
        g_craft = gcm.encrypt(n2, crafted_cookie, None)
        try:
            gcm.decrypt(n1, g_user[:16] + g_craft[16:], None)
            forged_gcm += 1
        except Exception:
            pass

    assert forged_ecb == trials
    assert forged_gcm == 0
    print(f"c37_ecb_cookie_block_splicing: forged_ecb={forged_ecb}/{trials}, aesgcm_ctrl={forged_gcm}/{trials}")


if __name__ == "__main__":
    main()
