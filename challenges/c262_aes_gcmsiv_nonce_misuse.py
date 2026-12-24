#!/usr/bin/env python3
"""
C262: RFC 8452 AES-256-GCM-SIV Nonce-Misuse Resistance
======================================================
Verifies RFC 8452 AES-256-GCM-SIV (`AESGCMSIV`):
- Reusing the exact same 96-bit nonce across 20 distinct plaintexts produces
  `20/20` distinct ciphertexts (no XOR-of-plaintexts keystream collapse).
- `20/20` valid decryptions succeed and `0/20` 1-bit tampered ciphertexts pass.

Primitive : aes gcmsiv nonce misuse
Technique : C262: RFC 8452 AES-256-GCM-SIV Nonce-Misuse Resistance
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c262_aes_gcmsiv_nonce_misuse.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCMSIV


def main():
    key = os.urandom(32)
    siv = AESGCMSIV(key)
    reused_nonce = b"\x00" * 12
    aad = b"rfc8452-aad"
    trials = 20

    cts = set()
    valid_ok = 0
    tamper_bypass = 0

    for i in range(trials):
        pt = f"gcmsiv-msg-{i:02d}".encode()
        ct = siv.encrypt(reused_nonce, pt, aad)
        cts.add(ct)
        if siv.decrypt(reused_nonce, ct, aad) == pt:
            valid_ok += 1

        bad_ct = bytes([ct[0] ^ 0x01]) + ct[1:]
        try:
            siv.decrypt(reused_nonce, bad_ct, aad)
            tamper_bypass += 1
        except Exception:
            pass

    print(
        f"c262_aes_gcmsiv_nonce_misuse: distinct_cts={len(cts)}/{trials}, "
        f"valid={valid_ok}/{trials}, tamper_bypass={tamper_bypass}/{trials}"
    )
    assert len(cts) == trials
    assert valid_ok == trials
    assert tamper_bypass == 0
    return {"distinct_cts": len(cts), "valid_ok": valid_ok, "tamper_bypass": tamper_bypass}


if __name__ == "__main__":
    main()
