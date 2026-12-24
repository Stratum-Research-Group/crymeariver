#!/usr/bin/env python3
"""
C406: Bleichenbacher '06 RSA e=3 Signature Forgery (Trailing Garbage)
=====================================================================
Demonstrates Bleichenbacher's 2006 e=3 PKCS#1 v1.5 signature forgery against
a naive verifier that checks the prefix `00 01 FF ... FF 00 || DigestInfo`
without verifying that DigestInfo ends at the exact last byte of the block:
- Attack: `20/20` forged e=3 signatures accepted by the naive prefix verifier.
- Control: `0/20` forged signatures accepted by a strict end-of-block verifier.

Primitive : rsa pkcs1v15 bleichenbacher 06 cube
Technique : C406: Bleichenbacher '06 RSA e=3 Signature Forgery (Trailing Garbage)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c406_rsa_pkcs1v15_bleichenbacher_06_cube.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import hashlib
from cryptography.hazmat.primitives.asymmetric import rsa

SHA256_PREFIX = bytes.fromhex("3031300d060960864801650304020105000420")


def ceil_cbrt(n: int) -> int:
    lo, hi = 0, 1 << ((n.bit_length() + 2) // 3) + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * mid * mid >= n:
            hi = mid
        else:
            lo = mid + 1
    return lo


def verify_naive(sig: int, msg: bytes, n: int, k: int) -> bool:
    em = pow(sig, 3, n).to_bytes(k, "big")
    digest = hashlib.sha256(msg).digest()
    target = b"\x00\x01\xff\xff\xff\xff\x00" + SHA256_PREFIX + digest
    return em.startswith(target)


def verify_strict(sig: int, msg: bytes, n: int, k: int) -> bool:
    em = pow(sig, 3, n).to_bytes(k, "big")
    digest = hashlib.sha256(msg).digest()
    body = SHA256_PREFIX + digest
    ps_len = k - 3 - len(body)
    expected = b"\x00\x01" + b"\xff" * ps_len + b"\x00" + body
    return em == expected


def main():
    trials = 20
    naive_forged = 0
    strict_ctrl = 0

    priv = rsa.generate_private_key(public_exponent=3, key_size=2048)
    n = priv.public_key().public_numbers().n
    k = 256

    for i in range(trials):
        msg = f"bleichenbacher-06-forged-cert-{i}".encode()
        digest = hashlib.sha256(msg).digest()
        prefix = b"\x00\x01\xff\xff\xff\xff\x00" + SHA256_PREFIX + digest
        padded_low = prefix + b"\x00" * (k - len(prefix))
        sig_forged = ceil_cbrt(int.from_bytes(padded_low, "big"))

        if verify_naive(sig_forged, msg, n, k):
            naive_forged += 1
        if verify_strict(sig_forged, msg, n, k):
            strict_ctrl += 1

    print(
        f"c406_rsa_pkcs1v15_bleichenbacher_06_cube: naive_forged={naive_forged}/{trials}, "
        f"strict_der_ctrl={strict_ctrl}/{trials}"
    )
    assert naive_forged == trials
    assert strict_ctrl == 0
    return {"naive_forged": naive_forged, "strict_ctrl": strict_ctrl}


if __name__ == "__main__":
    main()
