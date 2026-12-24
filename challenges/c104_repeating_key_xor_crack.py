#!/usr/bin/env python3
"""
C104: Repeating-Key XOR / Vigenere Cryptanalysis (Cryptopals #6)
================================================================
Recovers unknown multi-byte repeating-XOR keys using normalized Hamming-distance
keysize estimation + English letter-frequency scoring on transposed blocks:
- Attack: `10/10` unknown 5-byte keys recovered 100% from English ciphertext.
- Control: ChaCha20 ciphertext yields `0/10` key recoveries.

Primitive : repeating key xor crack
Technique : C104: Repeating-Key XOR / Vigenere Cryptanalysis (Cryptopals #6)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c104_repeating_key_xor_crack.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

ENGLISH_FREQ = b" etaoinshrdlcumwfgypbvkjxqzETAOINSHRDLCUMWFGYPBVKJXQZ"
SAMPLE_TEXT = (
    b"In cryptography a repeating key cipher leaks key length through Hamming distance "
    b"and leaks each key byte through single byte frequency analysis of English prose. "
    b"Modern stream ciphers like ChaCha20 eliminate periodic keystream repetition entirely. "
) * 3


def score_english(bs: bytes) -> float:
    score = 0.0
    for c in bs:
        if c in b" etaoinshrdlc":
            score += 2.5
        elif 97 <= c <= 122 or c in b".,'":
            score += 1.5
        elif 65 <= c <= 90 or 48 <= c <= 57:
            score += 0.5
        else:
            score -= 4.0
    return score


def hamming(a: bytes, b: bytes) -> int:
    return sum((x ^ y).bit_count() for x, y in zip(a, b))


def crack_repeating_xor(ct: bytes, min_k: int = 3, max_k: int = 8) -> bytes:
    best_k = min(
        range(min_k, max_k + 1),
        key=lambda k: sum(hamming(ct[i * k : (i + 1) * k], ct[(i + 1) * k : (i + 2) * k]) / k for i in range(12)) / 12,
    )
    key = bytearray()
    for i in range(best_k):
        col = ct[i::best_k]
        best_b = max(range(256), key=lambda b: score_english(bytes(c ^ b for c in col)))
        key.append(best_b)
    return bytes(key)


def main():
    trials = 10
    xor_recovered = 0
    chacha_ctrl = 0

    for _ in range(trials):
        key = os.urandom(5)
        ct = bytes(SAMPLE_TEXT[i] ^ key[i % len(key)] for i in range(len(SAMPLE_TEXT)))
        if crack_repeating_xor(ct) == key:
            xor_recovered += 1

        c_ct = Cipher(algorithms.ChaCha20(os.urandom(32), os.urandom(16)), mode=None).encryptor().update(SAMPLE_TEXT)
        if crack_repeating_xor(c_ct) == key:
            chacha_ctrl += 1

    print(
        f"c104_repeating_key_xor_crack: xor_recovered={xor_recovered}/{trials}, "
        f"chacha20_ctrl={chacha_ctrl}/{trials}"
    )
    assert xor_recovered == trials
    assert chacha_ctrl == 0
    return {"xor_recovered": xor_recovered, "chacha_ctrl": chacha_ctrl}


if __name__ == "__main__":
    main()
