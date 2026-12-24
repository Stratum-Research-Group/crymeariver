#!/usr/bin/env python3
"""
C238: Cbc Mac Variable Length Extension (NMAC07)
================================================
Primitive : Raw AES-128 CBC-MAC over variable-length messages
Technique : forge M1 || (M2[0] ^ T1) || M2[1:] having identical CBC-MAC tag T2
Target    : fixed-seed AES-128 keys, five seeds
Verifier  : forges variable-length message with valid CBC-MAC on 5 of 5
Control   : length-prefixed CBC-MAC: forged message rejected on 5 of 5
"""

KIND = "attack"
SCALE = "library"
import os
import sys

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _cbc_mac(key: bytes, msg: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.CBC(bytes(16))).encryptor()
    ct = enc.update(msg) + enc.finalize()
    return ct[-16:]


def main() -> dict[str, int]:
    rng = seeded_rng(10238)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        m1 = bytes(rng.randrange(256) for _ in range(16))
        m2 = bytes(rng.randrange(256) for _ in range(16))
        t1 = _cbc_mac(key, m1)
        t2 = _cbc_mac(key, m2)
        forged = m1 + bytes(a ^ b for a, b in zip(m2, t1))
        if _cbc_mac(key, forged) == t2:
            recovered += 1
        # Control: length-prefixed CBC-MAC rejects the 32-byte forged message
        t2_lp = _cbc_mac(key, len(m2).to_bytes(16, "big") + m2)
        if _cbc_mac(key, len(forged).to_bytes(16, "big") + forged) == t2_lp:
            ctrl_false_pos += 1
    assert recovered == trials, f"C238 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C238 control had {ctrl_false_pos} false positives"
    print(f"C238 CBC-MAC Variable-Length Extension: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
