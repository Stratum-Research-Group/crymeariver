"""C383: RSA-PSS zero-salt deterministic signature vs random-salt PSS guard.

Signs the same message twice with cryptography's RSA-PSS using salt_length=0
(deterministic, identical signatures) vs salt_length=32 (randomized).

Primitive : rsa pss zero salt deterministic attack
Technique : C383: RSA-PSS zero-salt deterministic signature vs random-salt PSS guard.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c383_rsa_pss_zero_salt_deterministic_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa

KIND = "attack"
SCALE = "library"


def main() -> None:
    priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    msg = b"pss-salt-test"
    for _ in range(5):
        s1 = priv.sign(msg, padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=0), hashes.SHA256())
        s2 = priv.sign(msg, padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=0), hashes.SHA256())
        assert s1 == s2

    g1 = priv.sign(msg, padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=32), hashes.SHA256())
    g2 = priv.sign(msg, padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=32), hashes.SHA256())
    guarded_collision = g1 == g2
    assert not guarded_collision


if __name__ == "__main__":
    main()
