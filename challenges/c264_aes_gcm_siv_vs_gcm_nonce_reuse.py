#!/usr/bin/env python3
"""
C264: AES-GCM Nonce-Reuse Keystream Recovery vs AES-GCM-SIV Resistance
======================================================================
Head-to-head comparison under identical nonce reuse:
- Attack (AES-GCM): Reusing a 96-bit nonce XORs away the CTR keystream,
  recovering P2 = C1 ^ C2 ^ P1 completely (`20/20`).
- Control (AES-GCM-SIV, RFC 8452): Derives the synthetic IV from the
  plaintext, so distinct plaintexts under the same nonce produce independent
  keystreams (`0/20` recovered).

Primitive : aes gcm siv vs gcm nonce reuse
Technique : C264: AES-GCM Nonce-Reuse Keystream Recovery vs AES-GCM-SIV Resistance
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c264_aes_gcm_siv_vs_gcm_nonce_reuse.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, AESGCMSIV


def main():
    trials = 20
    gcm_recovered = 0
    gcmsiv_ctrl = 0

    for i in range(trials):
        key = os.urandom(16)
        nonce = os.urandom(12)
        p1 = f"KNOWN_PLAINTEXT_BLOCK_A_{i:04d}____".encode()
        p2 = f"SECRET_PAYLOAD_VALUE_B_{i:04d}_____".encode()
        assert len(p1) == len(p2)

        # Vulnerable AES-GCM nonce reuse
        gcm = AESGCM(key)
        c1 = gcm.encrypt(nonce, p1, None)[:-16]
        c2 = gcm.encrypt(nonce, p2, None)[:-16]
        rec_p2 = bytes(a ^ b ^ c for a, b, c in zip(c1, c2, p1))
        if rec_p2 == p2:
            gcm_recovered += 1

        # Control: AES-GCM-SIV resists nonce reuse for distinct plaintexts
        siv = AESGCMSIV(key)
        s1 = siv.encrypt(nonce, p1, None)[:-16]
        s2 = siv.encrypt(nonce, p2, None)[:-16]
        rec_s2 = bytes(a ^ b ^ c for a, b, c in zip(s1, s2, p1))
        if rec_s2 == p2:
            gcmsiv_ctrl += 1

    print(
        f"c264_aes_gcm_siv_vs_gcm_nonce_reuse: gcm_recovered={gcm_recovered}/{trials}, "
        f"aesgcmsiv_ctrl={gcmsiv_ctrl}/{trials}"
    )
    assert gcm_recovered == trials
    assert gcmsiv_ctrl == 0
    return {"gcm_recovered": gcm_recovered, "gcmsiv_ctrl": gcmsiv_ctrl}


if __name__ == "__main__":
    main()
