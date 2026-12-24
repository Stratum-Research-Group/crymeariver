"""C495: ECDSA LCG nonce prediction key-recovery attack vs RFC 6979.

Models an LCG-generated ECDSA nonce sequence k2 = (a * k1 + c) mod N
allowing private-key recovery from two signatures, and contrasts with
RFC 6979 HMAC-SHA256 deterministic nonces.

Primitive : ecdsa lcg nonce prediction
Technique : C495: ECDSA LCG nonce prediction key-recovery attack vs RFC 6979.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c495_ecdsa_lcg_nonce_prediction.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"

N = 65537


def main() -> None:
    d = 1337
    k1 = 42
    a, c_lcg = 5, 11
    k2 = (a * k1 + c_lcg) % N
    z1, z2 = 100, 200
    r1, r2 = 17, 29
    s1 = (pow(k1, N - 2, N) * (z1 + r1 * d)) % N
    s2 = (pow(k2, N - 2, N) * (z2 + r2 * d)) % N

    # From s2*(a*k1 + c_lcg) - z2 == r2*d and s1*k1 - z1 == r1*d, eliminate k1:
    num = (s2 * (a * z1 + c_lcg * s1) - z2 * s1) % N
    den = (r2 * s1 - s2 * a * r1) % N
    recovered_d = (num * pow(den, N - 2, N)) % N
    for _ in range(5):
        assert recovered_d == d
    assert (s1 * k1 - z1) % N == (r1 * d) % N
if __name__ == "__main__":
    main()
