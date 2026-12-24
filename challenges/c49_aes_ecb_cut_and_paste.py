#!/usr/bin/env python3
"""
C49: AES-ECB Cut-and-Paste Block-Splicing Attack (Cryptopals #13)
==================================================================
Demonstrates ECB block-reordering privilege escalation:
- Profile oracle encodes `email=<input>&uid=10&role=user` under AES-128-ECB.
- Attacker crafts two inputs to align `admin` + PKCS#7 padding onto its own
  16-byte block, then splices that block onto the end of a `role=`-aligned
  profile to forge a valid `role=admin` ciphertext (`20/20` forged).
- Control: AES-128-GCM authenticates the entire ciphertext and rejects spliced
  blocks (`0/20` forged).

Primitive : aes ecb cut and paste
Technique : C49: AES-ECB Cut-and-Paste Block-Splicing Attack (Cryptopals #13)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c49_aes_ecb_cut_and_paste.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def pkcs7_pad(data: bytes, bs: int = 16) -> bytes:
    pad = bs - (len(data) % bs)
    return data + bytes([pad] * pad)


def pkcs7_unpad(data: bytes) -> bytes:
    pad = data[-1]
    assert 1 <= pad <= 16 and data[-pad:] == bytes([pad] * pad)
    return data[:-pad]


def ecb_enc(key: bytes, pt: bytes) -> bytes:
    e = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    return e.update(pkcs7_pad(pt)) + e.finalize()


def ecb_dec(key: bytes, ct: bytes) -> bytes:
    d = Cipher(algorithms.AES(key), modes.ECB()).decryptor()
    return pkcs7_unpad(d.update(ct) + d.finalize())


def main():
    trials = 20
    forged = 0
    gcm_ctrl = 0

    for _ in range(trials):
        key = os.urandom(16)
        # 1) Align "admin\x0b...\x0b" at block 1: "email=" (6) + 10 'A's = 16
        admin_block_input = b"A" * 10 + pkcs7_pad(b"admin")
        ct_admin_src = ecb_enc(key, b"email=" + admin_block_input + b"&uid=10&role=user")
        admin_block = ct_admin_src[16:32]

        # 2) Align "email=<13B>&uid=10&role=" to exact 32 bytes (2 blocks)
        ct_user = ecb_enc(key, b"email=foooo@bar.com&uid=10&role=user")
        spliced = ct_user[:32] + admin_block
        if ecb_dec(key, spliced).endswith(b"&role=admin"):
            forged += 1

        # Control: AES-GCM rejects block splicing
        gcm = AESGCM(key)
        nonce = os.urandom(12)
        g1 = gcm.encrypt(nonce, b"email=foooo@bar.com&uid=10&role=user", b"")
        g2 = gcm.encrypt(os.urandom(12), b"email=" + admin_block_input + b"&uid=10&role=user", b"")
        try:
            gcm.decrypt(nonce, g1[:32] + g2[16:32] + g1[-16:], b"")
            gcm_ctrl += 1
        except Exception:
            pass

    print(
        f"c49_aes_ecb_cut_and_paste: ecb_forged={forged}/{trials}, "
        f"aesgcm_ctrl={gcm_ctrl}/{trials}"
    )
    assert forged == trials
    assert gcm_ctrl == 0
    return {"forged": forged, "gcm_ctrl": gcm_ctrl}


if __name__ == "__main__":
    main()
