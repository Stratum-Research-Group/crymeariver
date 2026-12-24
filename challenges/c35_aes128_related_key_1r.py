#!/usr/bin/env python3
"""
C35: AES-128 1-Round Related-Key Cancellation vs. Full 10-Round Key Schedule
=============================================================================
Demonstrates related-key differential cancellation on 1-round AES (without
subsequent key-schedule rounds):
- In 1-round AES `E_K(P) = ShiftRows(SubBytes(P ^ K_0)) ^ K_1`, flipping
  `Δ` in both `K_0` and `P` cancels identically in `AddRoundKey`, yielding
  `E_{K_0 ^ Δ}(P ^ Δ) == E_{K_0}(P)` with probability 1 (`20/20` collisions).
- Control: Full 10-round AES-128 with non-linear key-schedule diffusion
  (`RotWord + SubWord + Rcon`) destroys the related-key cancellation (`0/20`).

Primitive : aes128 related key 1r
Technique : C35: AES-128 1-Round Related-Key Cancellation vs. Full 10-Round Key Schedule
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c35_aes128_related_key_1r.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c60_aes128_4round_square_attack import SBOX, shift_rows


def aes_1r(pt: bytes, k0: bytes, k1: bytes) -> bytes:
    s = [SBOX[a ^ b] for a, b in zip(pt, k0)]
    s = shift_rows(s)
    return bytes(a ^ b for a, b in zip(s, k1))


def main():
    rng = seeded_rng(326)
    trials = 20
    collided_1r = 0
    collided_10r = 0

    for _ in range(trials):
        k0 = rng.randbytes(16)
        k1 = rng.randbytes(16)
        pt = rng.randbytes(16)
        delta = rng.randbytes(16)
        while delta == b"\x00" * 16:
            delta = rng.randbytes(16)

        k0_rel = bytes(a ^ b for a, b in zip(k0, delta))
        pt_rel = bytes(a ^ b for a, b in zip(pt, delta))

        if aes_1r(pt, k0, k1) == aes_1r(pt_rel, k0_rel, k1):
            collided_1r += 1

        # Control: full 10-round AES-128
        c1 = Cipher(algorithms.AES(k0), modes.ECB()).encryptor().update(pt)
        c2 = Cipher(algorithms.AES(k0_rel), modes.ECB()).encryptor().update(pt_rel)
        if c1 == c2:
            collided_10r += 1

    assert collided_1r == trials
    assert collided_10r == 0
    print(f"c35_aes128_related_key_1r: collided_1r={collided_1r}/{trials}, aes128_10r_ctrl={collided_10r}/{trials}")


if __name__ == "__main__":
    main()
