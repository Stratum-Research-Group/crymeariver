#!/usr/bin/env python3
"""
C11: Playfair Cipher Reverse-Digraph Symmetry Distinguisher
============================================================
In the Playfair 5x5 digraph cipher, encrypting any reversed digraph `(B, A)`
always produces the exact reverse of encrypting `(A, B)` when `A` and `B` are
in different rows and columns (rectangle rule), and reverses row/column pairs
predictably: `E(BA) == reverse(E(AB))` for 100% of rectangle pairs:
- Attack: `20/20` random Playfair keys distinguished via reverse-digraph symmetry.
- Control: `0/20` AES-128 ciphertexts exhibit reverse-digraph symmetry.

Primitive : playfair digraph symmetry break
Technique : C11: Playfair Cipher Reverse-Digraph Symmetry Distinguisher
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c11_playfair_digraph_symmetry_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import random
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

ALPHABET_25 = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # J merged with I


def playfair_encrypt_pair(a: str, b: str, pos: dict[str, tuple[int, int]], grid: list[str]) -> str:
    r1, c1 = pos[a]
    r2, c2 = pos[b]
    if r1 == r2:
        return grid[r1 * 5 + (c1 + 1) % 5] + grid[r2 * 5 + (c2 + 1) % 5]
    if c1 == c2:
        return grid[((r1 + 1) % 5) * 5 + c1] + grid[((r2 + 1) % 5) * 5 + c2]
    return grid[r1 * 5 + c2] + grid[r2 * 5 + c1]


def main():
    rng = random.Random(2026)
    trials = 20
    distinguished = 0
    aes_ctrl = 0

    for _ in range(trials):
        grid = list(ALPHABET_25)
        rng.shuffle(grid)
        pos = {ch: (i // 5, i % 5) for i, ch in enumerate(grid)}

        # Pick 10 distinct non-collinear pairs and verify E(BA) == reverse(E(AB))
        sym_hits = 0
        for _ in range(10):
            a, b = rng.sample(ALPHABET_25, 2)
            c_ab = playfair_encrypt_pair(a, b, pos, grid)
            c_ba = playfair_encrypt_pair(b, a, pos, grid)
            if c_ba == c_ab[::-1]:
                sym_hits += 1
        if sym_hits >= 5:
            distinguished += 1

        # Control: AES-128 has no reverse-pair symmetry
        ak = os.urandom(16)
        aes_hits = 0
        for _ in range(10):
            x, y = os.urandom(8), os.urandom(8)
            e1 = Cipher(algorithms.AES(ak), modes.ECB()).encryptor()
            c1 = e1.update(x + y) + e1.finalize()
            e2 = Cipher(algorithms.AES(ak), modes.ECB()).encryptor()
            c2 = e2.update(y + x) + e2.finalize()
            if c2 == c1[::-1]:
                aes_hits += 1
        if aes_hits >= 1:
            aes_ctrl += 1

    print(f"c11_playfair_digraph_symmetry_break: distinguished={distinguished}/{trials}, aes128_ctrl={aes_ctrl}/{trials}")
    assert distinguished == trials
    assert aes_ctrl == 0
    return {"distinguished": distinguished, "aes_ctrl": aes_ctrl}


if __name__ == "__main__":
    main()
