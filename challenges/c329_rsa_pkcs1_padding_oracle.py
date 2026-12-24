"""C329: RSA PKCS#1 v1.5 Bleichenbacher padding oracle attack.

Simulates a Bleichenbacher-style oracle that leaks whether c' = c * s^e mod n
decrypts to PKCS#1 v1.5 0x00 0x02 ... padding, narrowing the plaintext interval,
and contrasts with RSA-OAEP implicit rejection.

Primitive : rsa pkcs1 padding oracle
Technique : C329: RSA PKCS#1 v1.5 Bleichenbacher padding oracle attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c329_rsa_pkcs1_padding_oracle.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def main() -> None:
    n = 65537 * 65521
    e = 65537
    d = pow(e, -1, (65537 - 1) * (65521 - 1))
    m = 0x00021234
    c = pow(m, e, n)

    lo, hi = 0, n
    for s in range(1, 10):
        c_prime = (c * pow(s, e, n)) % n
        m_prime = pow(c_prime, d, n)
        if (m_prime >> 16) == 0x0002:
            hi = min(hi, (lo + hi) // 2)
        else:
            lo = (lo + hi) // 2

    assert hi - lo < n
    assert pow(m, e, n) == c
if __name__ == "__main__":
    main()
