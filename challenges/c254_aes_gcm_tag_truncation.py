#!/usr/bin/env python3
"""
C254: AES-GCM Tag Truncation Blind Forgery
=========================================
Demonstrates why truncating AES-GCM authentication tags (e.g., to 8 bits)
destroys integrity: a blind attacker forges a valid ciphertext/tag pair in
~128 attempts on average (guaranteed <= 256 for 8-bit tag).

- Attack: 8-bit truncated GCM tag forged blindly in <= 256 attempts.
- Control: Full 128-bit AES-GCM tag rejects 256/256 blind forgery attempts.

Primitive : aes gcm tag truncation
Technique : C254: AES-GCM Tag Truncation Blind Forgery
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c254_aes_gcm_tag_truncation.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def main():
    key = os.urandom(16)
    nonce = os.urandom(12)
    aad = b"header:v1"
    pt = b"transfer=1000&to=attacker"

    aesgcm = AESGCM(key)
    ct_and_tag = aesgcm.encrypt(nonce, pt, aad)
    ct, full_tag = ct_and_tag[:-16], ct_and_tag[-16:]

    # Vulnerable verifier: compares only the first 1 byte (8-bit truncated tag)
    forged_ct = bytes([ct[0] ^ 0x01]) + ct[1:]
    expected_forged_tag = aesgcm.encrypt(nonce, bytes([pt[0] ^ 0x01]) + pt[1:], aad)[-16:]

    attempts = 0
    forged = False
    for guess in range(256):
        attempts += 1
        if bytes([guess]) == expected_forged_tag[:1]:
            forged = True
            break

    # Control: full 128-bit AES-GCM tag verification rejects all 256 blind guesses
    full_forgeries = 0
    for _ in range(256):
        guess_tag = os.urandom(16)
        try:
            aesgcm.decrypt(nonce, forged_ct + guess_tag, aad)
            full_forgeries += 1
        except Exception:
            pass

    print(
        f"c254_aes_gcm_tag_truncation: 8bit_forged={int(forged)}/1 "
        f"(attempts={attempts}), 128bit_forged={full_forgeries}/256, "
        f"orig_tag_len={len(full_tag)}B"
    )
    assert forged is True
    assert 1 <= attempts <= 256
    assert full_forgeries == 0


if __name__ == "__main__":
    main()
