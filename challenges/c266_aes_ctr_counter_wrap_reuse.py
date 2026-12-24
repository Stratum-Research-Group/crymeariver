#!/usr/bin/env python3
"""
C266: AES-CTR Small-Counter (8-bit) Wraparound Keystream Reuse
==============================================================
When an AES-CTR implementation restricts its block counter to a narrow width
(here 8 bits -> 256 blocks), encrypting more than 256 blocks wraps the counter
back to 0 and repeats the exact same keystream, leaking `P_0 XOR P_256`:
- Attack: `10/10` wrapped AES-CTR streams recover `P_256` from known `P_0`.
- Control: `0/10` full 128-bit AES-CTR streams repeat keystream after 256 blocks.

Primitive : aes ctr counter wrap reuse
Technique : C266: AES-CTR Small-Counter (8-bit) Wraparound Keystream Reuse
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c266_aes_ctr_counter_wrap_reuse.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def aes_ecb_block(key: bytes, block16: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    return enc.update(block16) + enc.finalize()


def main():
    trials = 10
    wrapped_recovered = 0
    ctr128_ctrl = 0

    for i in range(trials):
        key = os.urandom(16)
        nonce15 = os.urandom(15)
        p0 = f"BLOCK_000_KNOWN_{i}".encode()[:16].ljust(16, b"_")
        p256 = b"BLOCK_256_SECRET"

        # Vulnerable 8-bit counter wraps: block 0 and block 256 share counter=0
        ks0 = aes_ecb_block(key, nonce15 + bytes([0 & 0xFF]))
        ks256 = aes_ecb_block(key, nonce15 + bytes([256 & 0xFF]))
        c0 = bytes(a ^ b for a, b in zip(p0, ks0))
        c256 = bytes(a ^ b for a, b in zip(p256, ks256))
        rec_p256 = bytes(a ^ b ^ c for a, b, c in zip(c0, c256, p0))
        if rec_p256 == p256:
            wrapped_recovered += 1

        # Control: standard 128-bit AES-CTR does not wrap at block 256
        iv16 = nonce15 + b"\x00"
        enc = Cipher(algorithms.AES(key), modes.CTR(iv16)).encryptor()
        stream_pt = p0 + (b"\x00" * (16 * 255)) + p256
        stream_ct = enc.update(stream_pt) + enc.finalize()
        g_c0 = stream_ct[:16]
        g_c256 = stream_ct[16 * 256 : 16 * 257]
        if bytes(a ^ b ^ c for a, b, c in zip(g_c0, g_c256, p0)) == p256:
            ctr128_ctrl += 1

    print(f"c266_aes_ctr_counter_wrap_reuse: wrapped_recovered={wrapped_recovered}/{trials}, ctr128_ctrl={ctr128_ctrl}/{trials}")
    assert wrapped_recovered == trials
    assert ctr128_ctrl == 0
    return {"wrapped_recovered": wrapped_recovered, "ctr128_ctrl": ctr128_ctrl}


if __name__ == "__main__":
    main()
