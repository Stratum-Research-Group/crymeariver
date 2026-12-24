#!/usr/bin/env python3
"""
C8: Columnar Transposition Cipher Automated Crib Break
========================================================
Recovers unknown 6-column transposition permutations automatically by searching
over column permutations and matching a known plaintext crib (`TRANSFER_AUTH`):
- Attack: `20/20` columnar transposition keys & plaintexts recovered 100%.
- Control: `0/20` ChaCha20 ciphertexts match the crib under any permutation.

Primitive : columnar transposition break
Technique : C8: Columnar Transposition Cipher Automated Crib Break
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c8_columnar_transposition_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import itertools
import os
import random
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

CRIB = b"TRANSFER_AUTH"


def col_encrypt(pt: bytes, perm: tuple[int, ...]) -> bytes:
    ncols = len(perm)
    pad_len = (-len(pt)) % ncols
    padded = pt + b"_" * pad_len
    nrows = len(padded) // ncols
    out = bytearray()
    for col in perm:
        for r in range(nrows):
            out.append(padded[r * ncols + col])
    return bytes(out)


def col_decrypt(ct: bytes, perm: tuple[int, ...]) -> bytes:
    ncols = len(perm)
    nrows = len(ct) // ncols
    grid = bytearray(len(ct))
    pos = 0
    for col in perm:
        for r in range(nrows):
            grid[r * ncols + col] = ct[pos]
            pos += 1
    return bytes(grid)


def crack_columnar(ct: bytes, ncols: int = 6) -> tuple[tuple[int, ...] | None, bytes | None]:
    for perm in itertools.permutations(range(ncols)):
        cand = col_decrypt(ct, perm)
        if CRIB in cand:
            return perm, cand
    return None, None


def main():
    rng = random.Random(2026)
    trials = 20
    recovered = 0
    chacha_ctrl = 0

    for i in range(trials):
        perm = list(range(6))
        rng.shuffle(perm)
        perm_t = tuple(perm)
        pt = f"HDR{i:02d}|TRANSFER_AUTH:AMOUNT=9900|END!".encode()
        # Ensure exact multiple of 6
        pt = pt + b"_" * ((-len(pt)) % 6)
        ct = col_encrypt(pt, perm_t)
        rec_perm, rec_pt = crack_columnar(ct, ncols=6)
        if rec_perm == perm_t and rec_pt == pt:
            recovered += 1

        c_ct = Cipher(algorithms.ChaCha20(os.urandom(32), os.urandom(16)), mode=None).encryptor().update(pt)
        c_perm, _ = crack_columnar(c_ct, ncols=6)
        if c_perm is not None:
            chacha_ctrl += 1

    print(f"c8_columnar_transposition_break: recovered={recovered}/{trials}, chacha20_ctrl={chacha_ctrl}/{trials}")
    assert recovered == trials
    assert chacha_ctrl == 0
    return {"recovered": recovered, "chacha_ctrl": chacha_ctrl}


if __name__ == "__main__":
    main()
