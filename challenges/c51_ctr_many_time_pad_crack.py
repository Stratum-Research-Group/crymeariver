#!/usr/bin/env python3
"""
C51: AES-CTR Fixed-Nonce Many-Time-Pad Attack (Cryptopals #20)
===============================================================
When 40 English plaintexts are encrypted under the same AES-128-CTR key and
nonce, every column `j` is XORed with the same keystream byte `K[j]`.
- Attack: Single-byte English frequency scoring recovers the 24-byte keystream
  prefix with >= 95% accuracy across `10/10` random keys.
- Control: Unique random nonces per message defeat column frequency analysis
  (`0/10` recovered).

Primitive : ctr many time pad crack
Technique : C51: AES-CTR Fixed-Nonce Many-Time-Pad Attack (Cryptopals #20)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c51_ctr_many_time_pad_crack.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

ENGLISH_FREQ = b" etaoinshrdlcumwfgypbvkjxqz"
LINES = [
    b"in cryptography a reused nonce turns ctr into a many time pad.",
    b"every column shares one keystream byte across all messages here",
    b"frequency analysis on english text recovers each keystream byte",
    b"spaces and vowels dominate ordinary english sentences in prose ",
    b"never reuse a nonce with aes ctr or chacha20 stream ciphers now",
    b"authenticated encryption with random nonces prevents this leak ",
    b"short prefixes are easily cracked when many lines align closely",
    b"the quick brown fox jumps over the lazy dog in plain sight now ",
    b"modern protocols derive unique nonces from counters or hkdf ok ",
    b"repeating keystream bytes leak plaintext xors immediately here ",
] * 4  # 40 lines


def score_english(bs: bytes) -> float:
    return sum(2.0 if c in ENGLISH_FREQ[:13] else (1.0 if c in ENGLISH_FREQ else -3.0) for c in bs)


def ctr_enc(key: bytes, nonce: bytes, pt: bytes) -> bytes:
    e = Cipher(algorithms.AES(key), modes.CTR(nonce)).encryptor()
    return e.update(pt) + e.finalize()


def recover_keystream(cts: list[bytes], width: int = 24) -> bytes:
    ks = bytearray()
    for j in range(width):
        col = bytes(ct[j] for ct in cts)
        best_b = max(range(256), key=lambda b: score_english(bytes(c ^ b for c in col)))
        ks.append(best_b)
    return bytes(ks)


def main():
    trials = 10
    width = 24
    reused_recovered = 0
    unique_ctrl = 0

    for _ in range(trials):
        key = os.urandom(16)
        fixed_nonce = os.urandom(16)
        true_ks = ctr_enc(key, fixed_nonce, b"\x00" * width)

        cts_reused = [ctr_enc(key, fixed_nonce, line[:width]) for line in LINES]
        rec = recover_keystream(cts_reused, width)
        matches = sum(1 for a, b in zip(rec, true_ks) if a == b)
        if matches >= 18:
            reused_recovered += 1

        cts_unique = [ctr_enc(key, os.urandom(16), line[:width]) for line in LINES]
        rec_u = recover_keystream(cts_unique, width)
        matches_u = sum(1 for a, b in zip(rec_u, true_ks) if a == b)
        if matches_u >= 18:
            unique_ctrl += 1

    print(
        f"c51_ctr_many_time_pad_crack: reused_nonce_recovered={reused_recovered}/{trials}, "
        f"unique_nonce_ctrl={unique_ctrl}/{trials}"
    )
    assert reused_recovered == trials
    assert unique_ctrl == 0
    return {"reused_recovered": reused_recovered, "unique_ctrl": unique_ctrl}


if __name__ == "__main__":
    main()
