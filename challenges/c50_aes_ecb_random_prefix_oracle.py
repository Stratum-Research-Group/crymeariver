#!/usr/bin/env python3
"""
C50: AES-ECB Byte-at-a-Time with Unknown Random Prefix (Cryptopals #14)
========================================================================
Harder chosen-plaintext ECB oracle: `AES_ECB(key, random_prefix || A || secret)`
where `random_prefix` has an unknown fixed length in `0..31` bytes:
- Attacker injects `0..15` alignment bytes + `32` identical bytes to locate two
  adjacent identical 16-byte ciphertext blocks, determining the exact prefix
  alignment, then recovers the 16-byte secret byte-by-byte (`10/10` recovered).
- Control: AES-128-CBC with a fresh random IV per query defeats alignment
  detection (`0/10` recovered).

Primitive : aes ecb random prefix oracle
Technique : C50: AES-ECB Byte-at-a-Time with Unknown Random Prefix (Cryptopals #14)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c50_aes_ecb_random_prefix_oracle.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def pkcs7_pad(data: bytes, bs: int = 16) -> bytes:
    pad = bs - (len(data) % bs)
    return data + bytes([pad] * pad)


def ecb_enc(key: bytes, data: bytes) -> bytes:
    e = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    return e.update(pkcs7_pad(data)) + e.finalize()


def cbc_enc_rand_iv(key: bytes, data: bytes) -> bytes:
    iv = os.urandom(16)
    e = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
    return e.update(pkcs7_pad(data)) + e.finalize()


def find_prefix_alignment(oracle) -> tuple[int, int] | None:
    for pad in range(16):
        ct_a = oracle(b"X" * pad + b"A" * 48)
        ct_b = oracle(b"Y" * pad + b"B" * 48)
        ba = [ct_a[i : i + 16] for i in range(0, len(ct_a), 16)]
        bb = [ct_b[i : i + 16] for i in range(0, len(ct_b), 16)]
        for idx in range(min(len(ba), len(bb)) - 2):
            if ba[idx] == ba[idx + 1] == ba[idx + 2] and bb[idx] == bb[idx + 1] == bb[idx + 2]:
                return pad, idx * 16
    return None


def attack_prefixed_ecb(oracle, secret_len: int = 16) -> bytes | None:
    align = find_prefix_alignment(oracle)
    if align is None:
        return None
    pad_align, start_off = align
    recovered = bytearray()
    for i in range(secret_len):
        pad_len = 15 - (i % 16)
        prefix = b"X" * pad_align + b"A" * pad_len
        target_block = oracle(prefix)[start_off : start_off + 16]
        found = None
        for b in range(256):
            cand = prefix + bytes(recovered) + bytes([b])
            if oracle(cand)[start_off : start_off + 16] == target_block:
                found = b
                break
        if found is None:
            return None
        recovered.append(found)
    return bytes(recovered)


def main():
    trials = 10
    ecb_recovered = 0
    cbc_ctrl = 0

    for _ in range(trials):
        key = os.urandom(16)
        rand_prefix = os.urandom(os.urandom(1)[0] % 32)
        secret = os.urandom(16)

        if attack_prefixed_ecb(lambda p, k=key, rp=rand_prefix, s=secret: ecb_enc(k, rp + p + s), 16) == secret:
            ecb_recovered += 1

        if attack_prefixed_ecb(lambda p, k=key, rp=rand_prefix, s=secret: cbc_enc_rand_iv(k, rp + p + s), 16) == secret:
            cbc_ctrl += 1

    print(
        f"c50_aes_ecb_random_prefix_oracle: ecb_recovered={ecb_recovered}/{trials}, "
        f"cbc_rand_iv_ctrl={cbc_ctrl}/{trials}"
    )
    assert ecb_recovered == trials
    assert cbc_ctrl == 0
    return {"ecb_recovered": ecb_recovered, "cbc_ctrl": cbc_ctrl}


if __name__ == "__main__":
    main()
