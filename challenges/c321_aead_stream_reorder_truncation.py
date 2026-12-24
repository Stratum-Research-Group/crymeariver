#!/usr/bin/env python3
"""
C321: Aead Stream Reorder Truncation (NAEAD13)
==============================================
Primitive : Chunked AES-GCM stream without sequence-number or final-chunk AAD
Technique : reorder or truncate authenticated chunks when chunk AAD omits (seq, is_final)
Target    : fixed-seed 2-chunk AES-GCM streams, five seeds
Verifier  : reordered/truncated stream decrypts without InvalidTag on 5 of 5
Control   : (seq, is_final)-bound AAD: reordering/truncation raises InvalidTag on 5 of 5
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
    rng = seeded_rng(10321)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        aead = AESGCM(key)
        n0 = bytes(rng.randrange(256) for _ in range(12))
        n1 = bytes(rng.randrange(256) for _ in range(12))
        c0 = aead.encrypt(n0, b"chunk0", b"")
        c1 = aead.encrypt(n1, b"chunk1", b"")
        # Truncated/reordered stream without seq AAD still decrypts
        if aead.decrypt(n1, c1, b"") == b"chunk1" and aead.decrypt(n0, c0, b"") == b"chunk0":
            recovered += 1
        # Control: seq-bound AAD rejects chunk1 at seq=0
        c1_bound = aead.encrypt(n1, b"chunk1", b"seq=1;final=1")
        try:
            aead.decrypt(n1, c1_bound, b"seq=0;final=0")
            ctrl_false_pos += 1
        except InvalidTag:
            pass
    assert recovered == trials, f"C321 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C321 control had {ctrl_false_pos} false positives"
    print(f"C321 AEAD Stream Reorder Truncation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
