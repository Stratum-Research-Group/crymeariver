#!/usr/bin/env python3
"""
C403: RSA e=3 Unpadded Small-Message Cube-Root Recovery
=======================================================
When textbook RSA uses e=3 without randomized padding and m^3 < N, encryption
never wraps modulo N, so the integer cube root recovers m directly:
- Attack: `20/20` unpadded small messages recovered via exact integer cube root.
- Control: `0/20` RSA-OAEP ciphertexts recovered by cube root.

Primitive : rsa small m cuberoot
Technique : C403: RSA e=3 Unpadded Small-Message Cube-Root Recovery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c403_rsa_small_m_cuberoot.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def integer_cbrt(n: int) -> int:
    lo, hi = 0, 1 << ((n.bit_length() + 2) // 3)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid * mid <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def main():
    trials = 20
    recovered = 0
    oaep_ctrl = 0

    priv = rsa.generate_private_key(public_exponent=3, key_size=2048)
    pub = priv.public_key()
    n = pub.public_numbers().n

    for i in range(trials):
        msg = f"secret-token-{i:02d}-".encode() + os.urandom(16)
        m = int.from_bytes(msg, "big")
        assert m ** 3 < n
        ct = pow(m, 3, n)
        m_rec = integer_cbrt(ct)
        if m_rec == m:
            recovered += 1

        oaep_ct = pub.encrypt(
            msg,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None,
            ),
        )
        c_int = int.from_bytes(oaep_ct, "big")
        if integer_cbrt(c_int) == m:
            oaep_ctrl += 1

    print(f"c403_rsa_small_m_cuberoot: recovered={recovered}/{trials}, oaep_ctrl={oaep_ctrl}/{trials}")
    assert recovered == trials
    assert oaep_ctrl == 0
    return {"recovered": recovered, "oaep_ctrl": oaep_ctrl}


if __name__ == "__main__":
    main()
