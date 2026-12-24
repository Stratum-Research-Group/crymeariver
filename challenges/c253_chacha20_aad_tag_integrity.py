#!/usr/bin/env python3
"""
C253: ChaCha20-Poly1305 AAD Tampering & Tag-Corruption Rejection.
Verifies that single-bit AAD tampering or tag bit-flips are rejected 50/50
times under ChaCha20-Poly1305 while authentic ciphertexts decrypt cleanly.

Primitive : chacha20 aad tag integrity
Technique : C253: ChaCha20-Poly1305 AAD Tampering & Tag-Corruption Rejection.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c253_chacha20_aad_tag_integrity.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"

import os
import time
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305


def main():
    t0 = time.perf_counter()
    key = os.urandom(32)
    aead = ChaCha20Poly1305(key)
    trials = 50
    ok_valid, aad_bypass, tag_bypass = 0, 0, 0

    for i in range(trials):
        nonce = os.urandom(12)
        pt = f"payload-{i}".encode()
        aad = f"hdr-{i}".encode()
        ct = aead.encrypt(nonce, pt, aad)
        if aead.decrypt(nonce, ct, aad) == pt:
            ok_valid += 1

        # Tamper AAD
        bad_aad = bytes([aad[0] ^ 1]) + aad[1:]
        try:
            aead.decrypt(nonce, ct, bad_aad)
            aad_bypass += 1
        except Exception:
            pass

        # Tamper Poly1305 tag
        bad_ct = ct[:-1] + bytes([ct[-1] ^ 1])
        try:
            aead.decrypt(nonce, bad_ct, aad)
            tag_bypass += 1
        except Exception:
            pass

    assert ok_valid == trials
    assert aad_bypass == 0
    assert tag_bypass == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C253 ChaCha20-Poly1305 AAD/Tag Integrity: valid={ok_valid}/{trials}, aad_bypass={aad_bypass}/{trials}, tag_bypass={tag_bypass}/{trials} PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
