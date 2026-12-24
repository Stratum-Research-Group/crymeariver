#!/usr/bin/env python3
"""
C33: AES-ECB Known-Block Dictionary Attack on Status Tokens
============================================================
When AES-ECB encrypts low-entropy fixed-vocabulary 16-byte status blocks
(`STATUS=APPROVED!`, `STATUS=DENIED___`, `STATUS=PENDING__`, `STATUS=LOCKED___`),
a passive eavesdropper with a 4-entry known-ciphertext codebook decodes every
observed token without the key:
- Attack: `20/20` AES-ECB status tokens decoded via codebook lookup.
- Control: `0/20` AES-GCM status tokens match the codebook (randomized nonces).

Primitive : aes ecb known block dictionary
Technique : C33: AES-ECB Known-Block Dictionary Attack on Status Tokens
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c33_aes_ecb_known_block_dictionary.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import random
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

VOCAB = [
    b"STATUS=APPROVED!",
    b"STATUS=DENIED___",
    b"STATUS=PENDING__",
    b"STATUS=LOCKED___",
]


def ecb_enc(key: bytes, b16: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    return enc.update(b16) + enc.finalize()


def main():
    rng = random.Random(2026)
    trials = 20
    decoded = 0
    gcm_ctrl = 0

    key = os.urandom(16)
    codebook = {ecb_enc(key, v): v for v in VOCAB}
    gcm = AESGCM(key)
    gcm_book = {gcm.encrypt(os.urandom(12), v, None): v for v in VOCAB}

    for _ in range(trials):
        secret = rng.choice(VOCAB)
        ct = ecb_enc(key, secret)
        if codebook.get(ct) == secret:
            decoded += 1

        g_ct = gcm.encrypt(os.urandom(12), secret, None)
        if gcm_book.get(g_ct) == secret:
            gcm_ctrl += 1

    print(f"c33_aes_ecb_known_block_dictionary: decoded={decoded}/{trials}, aesgcm_ctrl={gcm_ctrl}/{trials}")
    assert decoded == trials
    assert gcm_ctrl == 0
    return {"decoded": decoded, "gcm_ctrl": gcm_ctrl}


if __name__ == "__main__":
    main()
