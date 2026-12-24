#!/usr/bin/env python3
"""
C507: RFC 7748 X448 (Curve448) 56-Byte ECDH Key Agreement
=========================================================
Verifies X448 key agreement:
- `20/20` Alice-Bob pairs derive identical 56-byte shared secrets.
- `0/20` mismatched third-party peers derive the same shared secret.

Primitive : x448 key agreement
Technique : C507: RFC 7748 X448 (Curve448) 56-Byte ECDH Key Agreement
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c507_x448_key_agreement.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives.asymmetric import x448


def main():
    trials = 20
    matched = 0
    mismatched_eq = 0

    for _ in range(trials):
        a = x448.X448PrivateKey.generate()
        b = x448.X448PrivateKey.generate()
        c = x448.X448PrivateKey.generate()

        ss_ab = a.exchange(b.public_key())
        ss_ba = b.exchange(a.public_key())
        ss_ac = a.exchange(c.public_key())

        assert len(ss_ab) == 56
        if ss_ab == ss_ba:
            matched += 1
        if ss_ab == ss_ac:
            mismatched_eq += 1

    print(
        f"c507_x448_key_agreement: matched={matched}/{trials} (56B), "
        f"wrong_peer_match={mismatched_eq}/{trials}"
    )
    assert matched == trials
    assert mismatched_eq == 0


if __name__ == "__main__":
    main()
