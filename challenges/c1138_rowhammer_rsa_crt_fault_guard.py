"""C1138: RSA-CRT signing with Bellcore fault-attack verification.

Generates a real 2048-bit RSA key via cryptography, computes CRT signature
s = CRT(s_p, s_q), and verifies pow(s, e, n) == m_pad before releasing s to
prevent Lenstra's Bellcore fault attack (gcd(s^e - m, n) -> p).

Primitive : rowhammer rsa crt fault guard
Technique : C1138: RSA-CRT signing with Bellcore fault-attack verification.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1138_rowhammer_rsa_crt_fault_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric import rsa

KIND = "model"
SCALE = "library"


def rsa_crt_sign_checked(priv: rsa.RSAPrivateKey, msg: bytes, inject_fault: bool = False) -> int | None:
    numbers = priv.private_numbers()
    pub = numbers.public_numbers
    p, q, n, e = numbers.p, numbers.q, pub.n, pub.e
    dp, dq, qinv = numbers.dmp1, numbers.dmq1, numbers.iqmp

    m = int.from_bytes(hashlib.sha256(msg).digest(), "big") % n
    sp = pow(m, dp, p)
    sq = pow(m, dq, q)
    if inject_fault:
        sq = (sq + 1) % q  # simulated Rowhammer fault in mod-q branch

    h = (qinv * (sp - sq)) % p
    sig = (sq + h * q) % n
    # Bellcore countermeasure: verify before output
    if pow(sig, e, n) != m:
        return None
    return sig


def main() -> None:
    priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    sig = rsa_crt_sign_checked(priv, b"firmware-release-v1", inject_fault=False)
    assert sig is not None
    # Negative control: faulted CRT signature must be suppressed
    assert rsa_crt_sign_checked(priv, b"firmware-release-v1", inject_fault=True) is None


if __name__ == "__main__":
    main()
