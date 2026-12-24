#!/usr/bin/env python3
"""
C9: Rail-Fence Transposition Cipher Automated Crib Break
==========================================================
Recovers unknown rail-fence depths (2..12) and full plaintexts automatically
by enumerating rail depths and matching a known crib (`AUTH_APPROVED`):
- Attack: `20/20` rail-fence ciphertexts broken 100%.
- Control: `0/20` ChaCha20 ciphertexts match the crib at any rail depth.

Primitive : rail fence cipher break
Technique : C9: Rail-Fence Transposition Cipher Automated Crib Break
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c9_rail_fence_cipher_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import random
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

CRIB = b"AUTH_APPROVED"


def rail_pattern(n: int, rails: int) -> list[int]:
    pat = []
    r, step = 0, 1
    for _ in range(n):
        pat.append(r)
        if r == 0:
            step = 1
        elif r == rails - 1:
            step = -1
        r += step
    return pat


def rail_encrypt(pt: bytes, rails: int) -> bytes:
    pat = rail_pattern(len(pt), rails)
    rows = [bytearray() for _ in range(rails)]
    for b, r in zip(pt, pat):
        rows[r].append(b)
    return b"".join(rows)


def rail_decrypt(ct: bytes, rails: int) -> bytes:
    n = len(ct)
    pat = rail_pattern(n, rails)
    counts = [pat.count(r) for r in range(rails)]
    rows = []
    pos = 0
    for c in counts:
        rows.append(list(ct[pos : pos + c]))
        pos += c
    idx = [0] * rails
    out = bytearray()
    for r in pat:
        out.append(rows[r][idx[r]])
        idx[r] += 1
    return bytes(out)


def crack_rail_fence(ct: bytes, max_rails: int = 12) -> tuple[int | None, bytes | None]:
    for rails in range(2, max_rails + 1):
        cand = rail_decrypt(ct, rails)
        if CRIB in cand:
            return rails, cand
    return None, None


def main():
    rng = random.Random(2026)
    trials = 20
    recovered = 0
    chacha_ctrl = 0

    for i in range(trials):
        rails = rng.randrange(3, 11)
        pt = f"TXN={i:03d}|AUTH_APPROVED|AMOUNT=42000|OK".encode()
        ct = rail_encrypt(pt, rails)
        rec_rails, rec_pt = crack_rail_fence(ct)
        if rec_rails == rails and rec_pt == pt:
            recovered += 1

        c_ct = Cipher(algorithms.ChaCha20(os.urandom(32), os.urandom(16)), mode=None).encryptor().update(pt)
        c_rails, _ = crack_rail_fence(c_ct)
        if c_rails is not None:
            chacha_ctrl += 1

    print(f"c9_rail_fence_cipher_break: recovered={recovered}/{trials}, chacha20_ctrl={chacha_ctrl}/{trials}")
    assert recovered == trials
    assert chacha_ctrl == 0
    return {"recovered": recovered, "chacha_ctrl": chacha_ctrl}


if __name__ == "__main__":
    main()
