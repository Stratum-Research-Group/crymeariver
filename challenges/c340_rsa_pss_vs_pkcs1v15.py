#!/usr/bin/env python3
"""
C340: RSA-PSS Randomized Salt vs PKCS#1 v1.5 Deterministic Signature Comparison.
Demonstrates that PKCS#1 v1.5 produces identical signatures for repeated messages
(deterministic, vulnerable to lax-parser Bleichenbacher e=3 forgery), whereas
RSA-PSS produces distinct, unlinkable randomized signatures per signing call.

Primitive : rsa pss vs pkcs1v15
Technique : C340: RSA-PSS Randomized Salt vs PKCS#1 v1.5 Deterministic Signature Comparison.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c340_rsa_pss_vs_pkcs1v15.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"

import time
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def main():
    t0 = time.perf_counter()
    key = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    pub = key.public_key()
    msg = b"crymeariver-pss-vs-pkcs1v15"
    trials = 20

    # PKCS#1 v1.5 is deterministic (all 20 signatures identical)
    sigs_v15 = {key.sign(msg, padding.PKCS1v15(), hashes.SHA256()) for _ in range(trials)}
    assert len(sigs_v15) == 1

    # RSA-PSS is randomized (all 20 signatures distinct & valid)
    sigs_pss = set()
    for _ in range(trials):
        s = key.sign(
            msg,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256(),
        )
        pub.verify(
            s,
            msg,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256(),
        )
        sigs_pss.add(s)

    assert len(sigs_pss) == trials
    ms = (time.perf_counter() - t0) * 1000
    print(f"C340 RSA-PSS vs PKCS#1 v1.5: pkcs1v15_unique=1/{trials}, rsa_pss_unique={len(sigs_pss)}/{trials} PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
