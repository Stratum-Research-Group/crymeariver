#!/usr/bin/env python3
"""
C7: Vigenere Cipher Index-of-Coincidence & Chi-Squared Break
==============================================================
Recovers unknown alphabetic Vigenere keys automatically using Friedman's
Index of Coincidence (IC) to identify key length followed by per-column
chi-squared frequency analysis:
- Attack: `20/20` Vigenere keys recovered 100% from English ciphertext.
- Control: `0/20` ChaCha20 ciphertexts yield the key.

Primitive : vigenere ic break
Technique : C7: Vigenere Cipher Index-of-Coincidence & Chi-Squared Break
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c7_vigenere_ic_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import random
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

ENG_FREQ = [
    0.08167, 0.01492, 0.02782, 0.04253, 0.12702, 0.02228, 0.02015, 0.06094,
    0.06966, 0.00153, 0.00772, 0.04025, 0.02406, 0.06749, 0.07507, 0.01929,
    0.00095, 0.05987, 0.06327, 0.09056, 0.02758, 0.00978, 0.02360, 0.00150,
    0.01974, 0.00074,
]
PLAINTEXT = (
    "THEINDEXOFCOINCIDENCEMEASURESTHEPROBABILITYTHATTWORANOMLYCHOSENLETTERS"
    "INACIPHERTEXTAREIDENTICALFORENGLISHPROSETHISVALUEISAROUNDFOURTIMES"
    "HIGHERTHANFORUNIFORMRANDOMTEXTANDALLOWSANATTACKERTODETERMINETHEKEYLENGTH"
    "BEFOREAPPLYINGFREQUENCYANALYSISTOEACHINDEPENDENTCAESARCOLUMNINTHEMESSAGE"
    "HISTORICALLYVIGENERECIPHERSWERECONSIDEREDUNBREAKABLEFORCENTURIESUNTIL"
    "KASISKIANDFRIEDMANSHOWEDHOWPERIODICPOLYAPHABETICSHIFTSLEAKTHIERSTRUCTURE"
    "THROUGHSTATISTICALCORRELATIONSACROSSREGULARINTERVALSINTHECIPHERTEXTSTREAM"
    "MODERNSTREAMCIPHERSSUCHASCHACHATWENTYAVOIDTHISENTIRELYBYGENERATINGNONCE"
    "DEPENDENTPSEUDORANDOMKEYSTREAMSTHATNEVERREPEATTHEIRSHIFTPATTERNSOVERLONG"
    "MESSAGESORACROSSDIFFERENTENCRYPTIONCALLSUNDERTHESAMESECRETKEYMATERIAL"
)


def vigenere_encrypt(pt: str, key: str) -> str:
    return "".join(
        chr(((ord(c) - 65 + ord(key[i % len(key)]) - 65) % 26) + 65)
        for i, c in enumerate(pt)
    )


def index_of_coincidence(s: str) -> float:
    n = len(s)
    if n < 2:
        return 0.0
    counts = [0] * 26
    for c in s:
        counts[ord(c) - 65] += 1
    return sum(cnt * (cnt - 1) for cnt in counts) / (n * (n - 1))


def crack_vigenere(ct: str, min_k: int = 3, max_k: int = 10) -> str:
    ics = [(k, sum(index_of_coincidence(ct[i::k]) for i in range(k)) / k) for k in range(min_k, max_k + 1)]
    max_ic = max(ic for _, ic in ics)
    best_k = next(k for k, ic in ics if ic >= max_ic - 0.006)
    key = []
    for i in range(best_k):
        col = ct[i::best_k]
        n = len(col)
        best_s = min(
            range(26),
            key=lambda s: sum(
                ((sum(1 for c in col if (ord(c) - 65 - s) % 26 == j) - ENG_FREQ[j] * n) ** 2)
                / (ENG_FREQ[j] * n)
                for j in range(26)
            ),
        )
        key.append(chr(best_s + 65))
    return "".join(key)


def main():
    rng = random.Random(2026)
    trials = 20
    recovered = 0
    chacha_ctrl = 0

    for _ in range(trials):
        klen = rng.choice([5, 6, 7])
        key = "".join(chr(rng.randrange(65, 91)) for _ in range(klen))
        ct = vigenere_encrypt(PLAINTEXT, key)
        if crack_vigenere(ct) == key:
            recovered += 1

        c_raw = Cipher(algorithms.ChaCha20(os.urandom(32), os.urandom(16)), mode=None).encryptor().update(PLAINTEXT.encode())
        c_alpha = "".join(chr((b % 26) + 65) for b in c_raw)
        if crack_vigenere(c_alpha) == key:
            chacha_ctrl += 1

    print(f"c7_vigenere_ic_break: recovered={recovered}/{trials}, chacha20_ctrl={chacha_ctrl}/{trials}")
    assert recovered == trials
    assert chacha_ctrl == 0
    return {"recovered": recovered, "chacha_ctrl": chacha_ctrl}


if __name__ == "__main__":
    main()
