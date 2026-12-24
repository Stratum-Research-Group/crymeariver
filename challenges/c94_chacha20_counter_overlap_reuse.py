#!/usr/bin/env python3
"""
C94: ChaCha20 Overlapping Block-Counter Keystream Reuse
========================================================
In ChaCha20, the 16-byte nonce argument is `counter (4B LE) || nonce (12B)`.
Encrypting a 128-byte message at `counter=0` and a 64-byte message at
`counter=1` under the same `(key, nonce12)` causes block 1 of message 1 to
share the exact same 64-byte keystream as block 0 of message 2:
- Attack: `20/20` overlapping ChaCha20 blocks recovered via XOR with known P1.
- Control: `0/20` recovered when distinct 12-byte nonces are used.

Primitive : chacha20 counter overlap reuse
Technique : C94: ChaCha20 Overlapping Block-Counter Keystream Reuse
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c94_chacha20_counter_overlap_reuse.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms


def chacha_enc(key: bytes, counter: int, nonce12: bytes, pt: bytes) -> bytes:
    nonce16 = counter.to_bytes(4, "little") + nonce12
    return Cipher(algorithms.ChaCha20(key, nonce16), mode=None).encryptor().update(pt)


def main():
    trials = 20
    recovered = 0
    distinct_ctrl = 0

    for i in range(trials):
        key = os.urandom(32)
        n1 = os.urandom(12)
        n2 = os.urandom(12)
        p1 = (f"KNOWN_BLK0_{i:02d}_".encode().ljust(64, b"A")) + (f"KNOWN_BLK1_{i:02d}_".encode().ljust(64, b"B"))
        p2 = f"SECRET_OVERLAP_MSG_{i:02d}_".encode().ljust(64, b"X")

        # Vulnerable: counter=0 (blocks 0,1) overlaps counter=1 (block 1)
        c1 = chacha_enc(key, 0, n1, p1)
        c2 = chacha_enc(key, 1, n1, p2)
        rec_p2 = bytes(a ^ b ^ c for a, b, c in zip(c1[64:128], c2[:64], p1[64:128]))
        if rec_p2 == p2:
            recovered += 1

        # Control: distinct 12-byte nonce n2
        c2_ctrl = chacha_enc(key, 1, n2, p2)
        rec_ctrl = bytes(a ^ b ^ c for a, b, c in zip(c1[64:128], c2_ctrl[:64], p1[64:128]))
        if rec_ctrl == p2:
            distinct_ctrl += 1

    print(f"c94_chacha20_counter_overlap_reuse: recovered={recovered}/{trials}, distinct_nonce_ctrl={distinct_ctrl}/{trials}")
    assert recovered == trials
    assert distinct_ctrl == 0
    return {"recovered": recovered, "distinct_ctrl": distinct_ctrl}


if __name__ == "__main__":
    main()
