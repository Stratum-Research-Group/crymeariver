#!/usr/bin/env python3
"""
C47: AES-ECB Byte-at-a-Time Chosen-Plaintext Oracle Attack (Cryptopals #12)
============================================================================
Demonstrates a full chosen-plaintext oracle attack against AES-128-ECB when
an attacker controls a prefix `A` in `AES_ECB(key, A || secret)`:
- Recovers an unknown 16-byte secret suffix byte-by-byte (`10/10` secrets
  recovered 100%).
- Control: AES-128-CBC with a fresh random IV per query defeats the dictionary
  lookup (`0/10` recovered).

Primitive : aes ecb byte at a time
Technique : C47: AES-ECB Byte-at-a-Time Chosen-Plaintext Oracle Attack (Cryptopals #12)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c47_aes_ecb_byte_at_a_time.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def pkcs7_pad(data: bytes, bs: int = 16) -> bytes:
    pad = bs - (len(data) % bs)
    return data + bytes([pad] * pad)


def ecb_encrypt(key: bytes, data: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    return enc.update(pkcs7_pad(data)) + enc.finalize()


def cbc_encrypt_rand_iv(key: bytes, data: bytes) -> bytes:
    iv = os.urandom(16)
    enc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
    return iv + enc.update(pkcs7_pad(data)) + enc.finalize()


def attack_ecb_oracle(oracle, secret_len: int = 16) -> bytes:
    recovered = bytearray()
    for i in range(secret_len):
        pad_len = 15 - (i % 16)
        prefix = b"A" * pad_len
        target_block = oracle(prefix)[:16]
        found = None
        for b in range(256):
            cand = prefix + bytes(recovered) + bytes([b])
            if oracle(cand)[:16] == target_block:
                found = b
                break
        if found is None:
            return bytes(recovered)
        recovered.append(found)
    return bytes(recovered)


def main():
    trials = 10
    ecb_recovered = 0
    cbc_ctrl_recovered = 0

    for _ in range(trials):
        key = os.urandom(16)
        secret = os.urandom(16)

        if attack_ecb_oracle(lambda p, k=key, s=secret: ecb_encrypt(k, p + s), 16) == secret:
            ecb_recovered += 1

        if attack_ecb_oracle(lambda p, k=key, s=secret: cbc_encrypt_rand_iv(k, p + s)[16:], 16) == secret:
            cbc_ctrl_recovered += 1

    print(
        f"c47_aes_ecb_byte_at_a_time: ecb_recovered={ecb_recovered}/{trials}, "
        f"cbc_rand_iv_ctrl={cbc_ctrl_recovered}/{trials}"
    )
    assert ecb_recovered == trials
    assert cbc_ctrl_recovered == 0
    return {"ecb_recovered": ecb_recovered, "cbc_ctrl_recovered": cbc_ctrl_recovered}


if __name__ == "__main__":
    main()
