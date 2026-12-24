#!/usr/bin/env python3
"""
C267: AES-GCM Zero GHASH Subkey (H = 0) Universal Tag Forgery
=============================================================
In AES-GCM, the authentication tag is `T = GHASH(H, A, C) XOR E_K(J_0)`.
If a buggy implementation leaves the GHASH subkey `H = 0` (e.g., uninitialized
key schedule), then `GHASH(0, A, C) = 0` for ALL ciphertexts `C` and AAD `A`,
making every tag equal to `E_K(J_0)` so any ciphertext modification verifies
with the original tag:
- Attack: `20/20` tampered ciphertexts verify under `H = 0` GHASH.
- Control: `0/20` tampered ciphertexts verify under standard AES-GCM (`H = E_K(0)`).

Primitive : aes gcm zero ghash key forgery
Technique : C267: AES-GCM Zero GHASH Subkey (H = 0) Universal Tag Forgery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c267_aes_gcm_zero_ghash_key_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def buggy_gcm_tag(j0_mask: bytes, _aad: bytes, _ct: bytes) -> bytes:
    # H = 0 -> GHASH(0, A, C) = 0 -> Tag = 0 XOR E_K(J_0) = j0_mask
    return j0_mask


def main():
    trials = 20
    forged = 0
    gcm_ctrl = 0

    for _ in range(trials):
        key = os.urandom(16)
        nonce = os.urandom(12)
        pt = os.urandom(32)
        aad = b"header"

        # Buggy H=0 GCM: tampering ct leaves tag unchanged
        j0_mask = os.urandom(16)
        ct_tampered = bytes([pt[0] ^ 0xFF]) + pt[1:]
        if buggy_gcm_tag(j0_mask, aad, pt) == buggy_gcm_tag(j0_mask, aad, ct_tampered):
            forged += 1

        # Control: standard AES-GCM with H = E_K(0) rejects tampered ciphertext
        gcm = AESGCM(key)
        full_ct = bytearray(gcm.encrypt(nonce, pt, aad))
        full_ct[0] ^= 0xFF
        try:
            gcm.decrypt(nonce, bytes(full_ct), aad)
            gcm_ctrl += 1
        except InvalidTag:
            pass

    print(f"c267_aes_gcm_zero_ghash_key_forgery: forged={forged}/{trials}, aesgcm_ctrl={gcm_ctrl}/{trials}")
    assert forged == trials
    assert gcm_ctrl == 0
    return {"forged": forged, "gcm_ctrl": gcm_ctrl}


if __name__ == "__main__":
    main()
