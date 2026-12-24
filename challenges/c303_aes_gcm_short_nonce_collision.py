#!/usr/bin/env python3
"""
C303: AES-GCM Short (20-bit) Nonce Birthday Collision & Keystream Recovery
==========================================================================
When an implementation truncates random AES-GCM nonces to 20 bits (padded with
zeros to 96 bits), the birthday bound (~2^10 = 1024 messages) guarantees rapid
nonce collisions, exposing plaintext XOR directly:
- Attack: `10/10` 20-bit random-nonce streams collide within 4,000 messages and
  recover the colliding plaintext XOR.
- Control: `0/10` standard 96-bit random-nonce streams collide in the same budget.

Primitive : aes gcm short nonce collision
Technique : C303: AES-GCM Short (20-bit) Nonce Birthday Collision & Keystream Recovery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c303_aes_gcm_short_nonce_collision.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import random
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def main():
    rng = random.Random(2026)
    trials = 10
    collided = 0
    nonce96_ctrl = 0

    for _ in range(trials):
        key = os.urandom(16)
        gcm = AESGCM(key)

        # Vulnerable: 20-bit random nonce zero-padded to 96 bits
        seen = {}
        hit = False
        for i in range(4000):
            short_n = rng.getrandbits(20).to_bytes(4, "big") + b"\x00" * 8
            pt = f"MSG_{i:06d}_SECRET".encode()
            ct = gcm.encrypt(short_n, pt, None)[:-16]
            if short_n in seen:
                prev_pt, prev_ct = seen[short_n]
                rec_pt = bytes(a ^ b ^ c for a, b, c in zip(prev_ct, ct, prev_pt))
                if rec_pt == pt:
                    hit = True
                    break
            else:
                seen[short_n] = (pt, ct)
        if hit:
            collided += 1

        # Control: full 96-bit random nonces
        seen96 = set()
        hit96 = False
        for _ in range(4000):
            n96 = os.urandom(12)
            if n96 in seen96:
                hit96 = True
                break
            seen96.add(n96)
        if hit96:
            nonce96_ctrl += 1

    print(f"c303_aes_gcm_short_nonce_collision: collided={collided}/{trials} (20-bit), nonce96_ctrl={nonce96_ctrl}/{trials}")
    assert collided == trials
    assert nonce96_ctrl == 0
    return {"collided": collided, "nonce96_ctrl": nonce96_ctrl}


if __name__ == "__main__":
    main()
