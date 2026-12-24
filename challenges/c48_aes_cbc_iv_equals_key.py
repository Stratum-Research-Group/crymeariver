#!/usr/bin/env python3
"""
C48: AES-CBC IV == Key Key-Recovery Attack (Cryptopals #27)
============================================================
When an AES-CBC implementation reuses the secret key `K` as the IV (`IV = K`),
an attacker with a decryption oracle modifies a 3-block ciphertext
`C1 || C2 || C3` into `C1 || 0^16 || C1`:
- Decryption yields `P1' = D_K(C1) ^ K` and `P3' = D_K(C1) ^ 0^16 = D_K(C1)`.
- Therefore `P1' ^ P3' == K`, recovering the exact 16-byte AES key (`20/20`).
- Control: Using a random IV independent of `K` yields `P1' ^ P3' == IV != K`
  (`0/20` keys recovered).

Primitive : aes cbc iv equals key
Technique : C48: AES-CBC IV == Key Key-Recovery Attack (Cryptopals #27)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c48_aes_cbc_iv_equals_key.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def cbc_enc(key: bytes, iv: bytes, pt: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
    return enc.update(pt) + enc.finalize()


def cbc_dec(key: bytes, iv: bytes, ct: bytes) -> bytes:
    dec = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
    return dec.update(ct) + dec.finalize()


def xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def main():
    trials = 20
    iv_eq_key_recovered = 0
    rand_iv_ctrl = 0

    for _ in range(trials):
        key = os.urandom(16)
        pt = b"A" * 16 + b"B" * 16 + b"C" * 16

        # Vulnerable: IV = Key
        ct = cbc_enc(key, key, pt)
        forged = ct[:16] + (b"\x00" * 16) + ct[:16]
        dec = cbc_dec(key, key, forged)
        recovered_key = xor_bytes(dec[:16], dec[32:48])
        if recovered_key == key:
            iv_eq_key_recovered += 1

        # Control: random IV != Key
        iv = os.urandom(16)
        ct_c = cbc_enc(key, iv, pt)
        forged_c = ct_c[:16] + (b"\x00" * 16) + ct_c[:16]
        dec_c = cbc_dec(key, iv, forged_c)
        if xor_bytes(dec_c[:16], dec_c[32:48]) == key:
            rand_iv_ctrl += 1

    print(
        f"c48_aes_cbc_iv_equals_key: key_recovered={iv_eq_key_recovered}/{trials}, "
        f"rand_iv_ctrl={rand_iv_ctrl}/{trials}"
    )
    assert iv_eq_key_recovered == trials
    assert rand_iv_ctrl == 0
    return {"key_recovered": iv_eq_key_recovered, "rand_iv_ctrl": rand_iv_ctrl}


if __name__ == "__main__":
    main()
