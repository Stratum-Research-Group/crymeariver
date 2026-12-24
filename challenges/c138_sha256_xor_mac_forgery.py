#!/usr/bin/env python3
"""
C138: Naive XOR-of-Block-Hashes MAC Forgery
===========================================
Demonstrates why defining a MAC as `T = XOR_i H(K || B_i)` is catastrophically
malleable: reordering blocks or appending duplicate block pairs `(X, X)` leaves
the XOR tag completely unchanged without knowing K:
- Attack: `20/20` forged messages with swapped blocks + injected duplicates
  produce identical tags under XOR-MAC.
- Control: `0/20` forged messages verify under HMAC-SHA256.

Primitive : sha256 xor mac forgery
Technique : C138: Naive XOR-of-Block-Hashes MAC Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c138_sha256_xor_mac_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import os


def xor_mac(key: bytes, blocks: list[bytes]) -> bytes:
    acc = bytearray(32)
    for b in blocks:
        d = hashlib.sha256(key + b).digest()
        for i in range(32):
            acc[i] ^= d[i]
    return bytes(acc)


def main():
    trials = 20
    forged = 0
    hmac_ctrl = 0

    for _ in range(trials):
        key = os.urandom(32)
        b0 = os.urandom(16)
        b1 = os.urandom(16)
        dup = os.urandom(16)

        orig_blocks = [b0, b1]
        forged_blocks = [b1, b0, dup, dup]

        t_orig = xor_mac(key, orig_blocks)
        t_forged = xor_mac(key, forged_blocks)
        if hmac.compare_digest(t_orig, t_forged):
            forged += 1

        h_orig = hmac.new(key, b"".join(orig_blocks), hashlib.sha256).digest()
        h_forged = hmac.new(key, b"".join(forged_blocks), hashlib.sha256).digest()
        if hmac.compare_digest(h_orig, h_forged):
            hmac_ctrl += 1

    print(f"c138_sha256_xor_mac_forgery: forged={forged}/{trials}, hmac_ctrl={hmac_ctrl}/{trials}")
    assert forged == trials
    assert hmac_ctrl == 0
    return {"forged": forged, "hmac_ctrl": hmac_ctrl}


if __name__ == "__main__":
    main()
