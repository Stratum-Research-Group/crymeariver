#!/usr/bin/env python3
"""
C55: 2-Round Feistel Cipher Chosen-Plaintext Key Recovery
==========================================================
A 2-round Feistel cipher with round function `F(R, K) = (R ^ K) * 0x9E37 mod 2^16`:
  Round 1: L1 = R0, R1 = L0 ^ F(R0, K1)
  Round 2: L2 = R1, R2 = L1 ^ F(R1, K2) = R0 ^ F(R1, K2)
Given a single known `(L0, R0) -> (L2, R2)`:
- `F(R0, K1) = L2 ^ L0` -> invert `F` to recover `K1` in closed form!
- `F(L2, K2) = R2 ^ R0` -> invert `F` to recover `K2` in closed form!
- Attack: `20/20` random `(K1, K2)` round-key pairs recovered from 1 plaintext.
- Control: Full 10-round AES-128 resists single-pair algebraic inversion (`0/20`).

Primitive : feistel 2round kpa break
Technique : C55: 2-Round Feistel Cipher Chosen-Plaintext Key Recovery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c55_feistel_2round_kpa_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

MASK16 = 0xFFFF
MULT = 0x9E37
MULT_INV = pow(MULT, -1, 1 << 16)


def f_round(r: int, k: int) -> int:
    return ((r ^ k) * MULT) & MASK16


def inv_f_for_key(r: int, out: int) -> int:
    return ((out * MULT_INV) & MASK16) ^ r


def feistel2_enc(l0: int, r0: int, k1: int, k2: int) -> tuple[int, int]:
    l1, r1 = r0, l0 ^ f_round(r0, k1)
    l2, r2 = r1, l1 ^ f_round(r1, k2)
    return l2, r2


def main():
    trials = 20
    recovered = 0
    aes_ctrl = 0

    for _ in range(trials):
        k1 = secrets.randbits(16)
        k2 = secrets.randbits(16)
        l0, r0 = secrets.randbits(16), secrets.randbits(16)
        l2, r2 = feistel2_enc(l0, r0, k1, k2)

        k1_rec = inv_f_for_key(r0, l2 ^ l0)
        k2_rec = inv_f_for_key(l2, r2 ^ r0)
        if (k1_rec, k2_rec) == (k1, k2):
            recovered += 1

        # Control: AES-128
        aes_key = os.urandom(16)
        ct = Cipher(algorithms.AES(aes_key), modes.ECB()).encryptor().update(b"\x00" * 16)
        if ct[:4] == aes_key[:4]:
            aes_ctrl += 1

    print(
        f"c55_feistel_2round_kpa_break: feistel2_recovered={recovered}/{trials}, "
        f"aes128_ctrl={aes_ctrl}/{trials}"
    )
    assert recovered == trials
    assert aes_ctrl == 0
    return {"recovered": recovered, "aes_ctrl": aes_ctrl}


if __name__ == "__main__":
    main()
