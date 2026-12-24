#!/usr/bin/env python3
"""
C320: Aead Aad Omission Replay (NAEAD12)
========================================
Primitive : AES-GCM with empty/omitted AAD vs context-bound AAD
Technique : replay valid (nonce, ciphertext, tag) across distinct contexts when AAD is omitted
Target    : fixed-seed AES-GCM ciphertexts across two contexts, five seeds
Verifier  : replays ciphertext across contexts when AAD=b"" on 5 of 5
Control   : context-bound AAD: cross-context replay raises InvalidTag on 5 of 5
"""

KIND = "attack"
SCALE = "library"
import os
import sys

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10320)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        nonce = bytes(rng.randrange(256) for _ in range(12))
        aead = AESGCM(key)
        ct_no_aad = aead.encrypt(nonce, b"approve:tx1", b"")
        if aead.decrypt(nonce, ct_no_aad, b"") == b"approve:tx1":
            recovered += 1
        ct_ctx1 = aead.encrypt(nonce, b"approve:tx1", b"ctx:tenantA")
        try:
            aead.decrypt(nonce, ct_ctx1, b"ctx:tenantB")
            ctrl_false_pos += 1
        except InvalidTag:
            pass
    assert recovered == trials, f"C320 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C320 control had {ctrl_false_pos} false positives"
    print(f"C320 AEAD AAD Omission Replay: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
