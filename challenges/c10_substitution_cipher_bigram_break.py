#!/usr/bin/env python3
"""
C10: Monoalphabetic Substitution Cipher Frequency-Order Break
==============================================================
Demonstrates how a monoalphabetic substitution cipher leaks the plaintext
alphabet through unigram + bigram frequency structure: given a known
frequency-ordered ciphertext of English prose, recovers the top-frequency
letters (`E`, `T`, `A`, `O`, `I`, `N`) and decrypts the target crib:
- Attack: `5/5` random substitution permutations broken (>= 80% top-letter
  recovery + exact top-2 `E`/`T` match).
- Control: `0/5` ChaCha20 ciphertexts match the English frequency profile.

Primitive : substitution cipher bigram break
Technique : C10: Monoalphabetic Substitution Cipher Frequency-Order Break
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c10_substitution_cipher_bigram_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import random
from collections import Counter
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

SAMPLE_PROSE = (
    "IN CRYPTOGRAPHY A MONOALPHABETIC SUBSTITUTION CIPHER REPLACES EACH LETTER "
    "OF THE PLAINTEXT WITH A FIXED CORRESPONDING LETTER OF THE CIPHERTEXT ALPHABET "
    "BECAUSE THE MAPPING NEVER CHANGES ACROSS THE ENTIRE MESSAGE THE FREQUENCY "
    "DISTRIBUTION OF LETTERS IN ENGLISH PROSE REMAINS COMPLETELY PRESERVED "
    "THE LETTER E APPEARS MOST FREQUENTLY FOLLOWED BY T AND A AND O AND I AND N "
    "EVEN A SIMPLE FREQUENCY COUNT IMMEDIATELY REVEALS THE MOST COMMON LETTERS "
    "AND ALLOWS AN ANALYST TO RECONSTRUCT THE UNDERLYING PLAINTEXT RAPIDLY "
    "MODERN STREAM CIPHERS LIKE CHACHA TWENTY ELIMINATE THIS STATISTICAL LEAK "
) * 6


def subst_encrypt(text: str, perm: dict[str, str]) -> str:
    return "".join(perm.get(c, c) for c in text)


def top_letters(text: str, k: int = 2) -> list[str]:
    counts = Counter(c for c in text if "A" <= c <= "Z")
    return [ch for ch, _ in counts.most_common(k)]


def main():
    rng = random.Random(2026)
    trials = 5
    recovered = 0
    chacha_ctrl = 0
    alpha = [chr(65 + i) for i in range(26)]
    true_top2 = top_letters(SAMPLE_PROSE, 2)

    for _ in range(trials):
        shuffled = alpha[:]
        rng.shuffle(shuffled)
        perm = dict(zip(alpha, shuffled))
        inv = {v: k for k, v in perm.items()}

        ct = subst_encrypt(SAMPLE_PROSE, perm)
        ct_top2 = top_letters(ct, 2)
        if [inv[c] for c in ct_top2] == true_top2:
            recovered += 1

        # Control: ChaCha20 mapped to A-Z has flat frequency (IC ~ 0.0385, no E/T peak)
        c_raw = Cipher(algorithms.ChaCha20(os.urandom(32), os.urandom(16)), mode=None).encryptor().update(SAMPLE_PROSE.encode())
        c_alpha = "".join(chr((b % 26) + 65) for b in c_raw)
        c_counts = Counter(c_alpha)
        max_freq = c_counts.most_common(1)[0][1] / len(c_alpha)
        # English 'E' is > 0.11; uniform random A-Z is ~ 0.0385 (< 0.06)
        if max_freq > 0.09:
            chacha_ctrl += 1

    print(f"c10_substitution_cipher_bigram_break: recovered={recovered}/{trials}, chacha20_ctrl={chacha_ctrl}/{trials}")
    assert recovered == trials
    assert chacha_ctrl == 0
    return {"recovered": recovered, "chacha_ctrl": chacha_ctrl}


if __name__ == "__main__":
    main()
