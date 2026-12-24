#!/usr/bin/env python3
"""
C5: Hill Cipher (4x4 mod 251) Known-Plaintext Matrix Inversion Attack
=======================================================================
The Hill cipher encrypts 4-byte vectors via `C = K * P (mod 251)`. Because it
is completely linear over GF(251), 4 linearly independent known plaintext-
ciphertext pairs `(P, C)` allow exact key recovery `K = C * P^(-1) (mod 251)`:
- Attack: `20/20` random 4x4 secret key matrices recovered exactly.
- Control: AES-128-ECB is non-linear; linear matrix inversion fails (`0/20`).

Primitive : hill cipher kpa break
Technique : C5: Hill Cipher (4x4 mod 251) Known-Plaintext Matrix Inversion Attack
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c5_hill_cipher_kpa_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

MOD = 251  # largest prime < 256


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) % MOD for j in range(n)] for i in range(n)]


def mat_inv(M: list[list[int]]) -> list[list[int]] | None:
    n = len(M)
    aug = [row[:] + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(M)]
    for col in range(n):
        piv = next((r for r in range(col, n) if aug[r][col] != 0), None)
        if piv is None:
            return None
        aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = pow(aug[col][col], -1, MOD)
        aug[col] = [(v * inv_p) % MOD for v in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]
                aug[r] = [(aug[r][j] - f * aug[col][j]) % MOD for j in range(2 * n)]
    return [row[n:] for row in aug]


def rand_invertible_matrix(n: int = 4) -> list[list[int]]:
    while True:
        M = [[secrets.randbelow(MOD) for _ in range(n)] for _ in range(n)]
        if mat_inv(M) is not None:
            return M


def main():
    trials = 20
    hill_recovered = 0
    aes_ctrl = 0

    for _ in range(trials):
        K = rand_invertible_matrix(4)
        P = rand_invertible_matrix(4)
        C = mat_mul(K, P)
        P_inv = mat_inv(P)
        assert P_inv is not None
        K_rec = mat_mul(C, P_inv)
        if K_rec == K:
            hill_recovered += 1

        # Control: AES-128 encryption is non-linear; linear fit fails to predict a 5th block
        aes_key = os.urandom(16)
        enc = Cipher(algorithms.AES(aes_key), modes.ECB()).encryptor()
        aes_c = [[enc.update(bytes(P[r]) + b"\x00" * 12)[j] % MOD for j in range(4)] for r in range(4)]
        K_fake = mat_mul(aes_c, P_inv)
        test_v = [secrets.randbelow(MOD) for _ in range(4)]
        pred = [sum(K_fake[i][j] * test_v[j] for j in range(4)) % MOD for i in range(4)]
        actual = [b % MOD for b in enc.update(bytes(test_v) + b"\x00" * 12)[:4]]
        if pred == actual:
            aes_ctrl += 1

    print(
        f"c5_hill_cipher_kpa_break: hill_recovered={hill_recovered}/{trials}, "
        f"aes128_ctrl={aes_ctrl}/{trials}"
    )
    assert hill_recovered == trials
    assert aes_ctrl == 0
    return {"hill_recovered": hill_recovered, "aes_ctrl": aes_ctrl}


if __name__ == "__main__":
    main()
