"""C380: RSA-CRT qinv fault leak (gcd(sig^e - m, n) -> p) vs post-sign verify.

Generates a real 2048-bit RSA key via cryptography, injects a fault into the
CRT q-branch, shows gcd(sig^e - m, n) == p factors n, and verifies that
post-sign pow(sig, e, n) == m blocks the leak.

Primitive : rsa crt qinv sign leak attack
Technique : C380: RSA-CRT qinv fault leak (gcd(sig^e - m, n) -> p) vs post-sign verify.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c380_rsa_crt_qinv_sign_leak_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import math

from cryptography.hazmat.primitives.asymmetric import rsa

KIND = "attack"
SCALE = "library"


def main() -> None:
    priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    nums = priv.private_numbers()
    p, q, n, e = nums.p, nums.q, nums.public_numbers.n, nums.public_numbers.e
    dp, dq, qinv = nums.dmp1, nums.dmq1, nums.iqmp

    m = int.from_bytes(hashlib.sha256(b"rsa-crt-msg").digest(), "big") % n
    sp = pow(m, dp, p)
    sq_fault = (pow(m, dq, q) + 1) % q
    h = (qinv * (sp - sq_fault)) % p
    faulty_sig = (sq_fault + h * q) % n

    for _ in range(5):
        assert math.gcd(pow(faulty_sig, e, n) - m, n) == p

    guarded_valid = pow(faulty_sig, e, n) == m
    assert not guarded_valid


if __name__ == "__main__":
    main()
