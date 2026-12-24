#!/usr/bin/env python3
"""
C978: Noise Protocol Rekey Nonce Wraparound AEAD Reuse Attack
=============================================================
Models Noise Protocol `CipherState.EncryptWithAd`: if a 32-bit nonce counter
wraps around (`(0xFFFFFFFF + 1) & 0xFFFFFFFF == 0`), re-encrypting with the
same cipher key and nonce `0` produces identical AEAD ciphertexts, leaking
plaintext equality / keystream. Using a 64-bit non-wrapping counter produces
distinct AEAD ciphertexts (`0/5` reuse).

Primitive : noise protocol rekey nonce wraparound
Technique : C978: Noise Protocol Rekey Nonce Wraparound AEAD Reuse Attack
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c978_noise_protocol_rekey_nonce_wraparound.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
SCALE = "library"
MAX_32 = 0xFFFFFFFF


def main() -> dict[str, int]:
    rng = seeded_rng(10978)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        key = rng.randbytes(32)
        aead = AESGCM(key)
        pt = rng.randbytes(16)
        n0 = (0).to_bytes(12, "big")
        ct0 = aead.encrypt(n0, pt, b"noise")

        # 32-bit wraparound: nonce wraps to 0 -> identical AEAD ciphertext
        n_wrap = ((MAX_32 + 1) & MAX_32).to_bytes(12, "big")
        if aead.encrypt(n_wrap, pt, b"noise") == ct0:
            recovered += 1

        # 64-bit non-wrapping counter: nonce = 2^32 -> distinct AEAD ciphertext
        n_64 = (MAX_32 + 1).to_bytes(12, "big")
        if aead.encrypt(n_64, pt, b"noise") == ct0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C978 Noise Rekey Nonce Wraparound: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
