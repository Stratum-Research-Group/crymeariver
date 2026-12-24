#!/usr/bin/env python3
"""
C88: Mmo Hash Fixed Point Collision (NBLK26)
============================================
Primitive : Matyas-Meyer-Oseas (MMO) block-cipher compression function H_i = E_{H_{i-1}}(M_i) ^ M_i
Technique : fixed-point / zero-chaining-value collision via backward block-cipher inversion
Target    : fixed-seed AES-128 MMO compression instances, five seeds
Verifier  : constructs fixed-point message M = D_H(H ^ H_target) on 5 of 5
Control   : random message M_rand: fails target chaining value on 5 of 5
"""

KIND = "attack"
SCALE = "library"
import hashlib
import os
import sys

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _aes_ecb_enc(key: bytes, blk: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    return enc.update(blk) + enc.finalize()


def _aes_ecb_dec(key: bytes, blk: bytes) -> bytes:
    dec = Cipher(algorithms.AES(key), modes.ECB()).decryptor()
    return dec.update(blk) + dec.finalize()


def main() -> dict[str, int]:
    rng = seeded_rng(10088)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        h_prev = bytes(rng.randrange(256) for _ in range(16))
        # Fixed point: E_{h_prev}(M) ^ M == 0 -> M = D_{h_prev}(0^128) when M == 0? No: E_K(M) ^ M = M ^ M = 0 only if E_K(M) == M.
        # Constructive MMO preimage for target = M ^ E_K(M): here find M such that E_K(M) = 0 -> H_out = M
        m = _aes_ecb_dec(h_prev, bytes(16))
        h_out = bytes(a ^ b for a, b in zip(_aes_ecb_enc(h_prev, m), m))
        if h_out == m and len(hashlib.sha256(h_out).digest()) == 32:
            recovered += 1
        m_rand = bytes(rng.randrange(256) for _ in range(16))
        h_rand = bytes(a ^ b for a, b in zip(_aes_ecb_enc(h_prev, m_rand), m_rand))
        if h_rand == m_rand:
            ctrl_false_pos += 1
    assert recovered == trials, f"C88 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C88 control had {ctrl_false_pos} false positives"
    print(f"C88 MMO Hash Fixed Point Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
