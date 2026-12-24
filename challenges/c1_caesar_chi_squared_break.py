#!/usr/bin/env python3
"""
C1: Caesar / Byte-Shift Cipher Automated Chi-Squared Break
============================================================
Recovers arbitrary unknown byte-shift keys `k in 0..255` (`C_i = (P_i + k) mod 256`)
without any known plaintext using English letter-frequency scoring:
- Attack: `20/20` random shift keys recovered 100%.
- Control: ChaCha20 ciphertext yields `0/20` key recoveries.

Primitive : caesar chi squared break
Technique : C1: Caesar / Byte-Shift Cipher Automated Chi-Squared Break
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1_caesar_chi_squared_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

ENGLISH_FREQ = b" etaoinshrdlcumwfgypbvkjxqz"
PROSE = (
    b"frequency analysis breaks monoalphabetic shift ciphers effortlessly because "
    b"spaces and common english vowels dominate every ordinary sentence."
)


def score_english(bs: bytes) -> float:
    return sum(2.0 if c in ENGLISH_FREQ[:13] else (1.0 if c in ENGLISH_FREQ else -3.0) for c in bs)


def crack_shift(ct: bytes) -> int:
    return max(range(256), key=lambda k: score_english(bytes((c - k) & 0xFF for c in ct)))


def main():
    trials = 20
    recovered = 0
    chacha_ctrl = 0

    for _ in range(trials):
        k = secrets.randbelow(256)
        ct = bytes((b + k) & 0xFF for b in PROSE)
        if crack_shift(ct) == k:
            recovered += 1

        c_ct = Cipher(algorithms.ChaCha20(os.urandom(32), os.urandom(16)), mode=None).encryptor().update(PROSE)
        k_guess = crack_shift(c_ct)
        if bytes((b - k_guess) & 0xFF for b in c_ct) == PROSE:
            chacha_ctrl += 1

    print(
        f"c1_caesar_chi_squared_break: shift_recovered={recovered}/{trials}, "
        f"chacha20_ctrl={chacha_ctrl}/{trials}"
    )
    assert recovered == trials
    assert chacha_ctrl == 0
    return {"recovered": recovered, "chacha_ctrl": chacha_ctrl}


if __name__ == "__main__":
    main()
