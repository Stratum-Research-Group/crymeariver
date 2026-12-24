#!/usr/bin/env python3
"""
C345: RSA-PSS Salt Length (salt_length=0 Deterministic vs MAX_LENGTH)
=====================================================================
Compares RSA-PSS signatures with `salt_length=0` (deterministic) vs
`padding.PSS.MAX_LENGTH` (probabilistic):
- `salt_length=0` produces `1/20` unique signatures for the same message.
- `PSS.MAX_LENGTH` produces `20/20` unique, valid signatures.

Primitive : rsa pss salt length
Technique : C345: RSA-PSS Salt Length (salt_length=0 Deterministic vs MAX_LENGTH)
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c345_rsa_pss_salt_length.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def main():
    priv = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    pub = priv.public_key()
    msg = b"rsa-pss-salt-length-comparison"

    det_sigs = set()
    rand_sigs = set()
    for _ in range(20):
        s0 = priv.sign(
            msg,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=0),
            hashes.SHA256(),
        )
        pub.verify(
            s0,
            msg,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=0),
            hashes.SHA256(),
        )
        det_sigs.add(s0)

        sm = priv.sign(
            msg,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256(),
        )
        pub.verify(
            sm,
            msg,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256(),
        )
        rand_sigs.add(sm)

    print(
        f"c345_rsa_pss_salt_length: salt0_unique={len(det_sigs)}/20, "
        f"max_salt_unique={len(rand_sigs)}/20"
    )
    assert len(det_sigs) == 1
    assert len(rand_sigs) == 20


if __name__ == "__main__":
    main()
