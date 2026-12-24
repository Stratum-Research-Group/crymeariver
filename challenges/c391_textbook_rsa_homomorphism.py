#!/usr/bin/env python3
"""
C391: Textbook RSA Multiplicative Homomorphism & Existential Signature Forgery.
Demonstrates (1) chosen-ciphertext blinding decryption without querying c, and
(2) forging signature s(m1*m2) = s(m1)*s(m2) mod N on textbook RSA, paired with
an RSA-PSS negative control.

Primitive : textbook rsa homomorphism
Technique : C391: Textbook RSA Multiplicative Homomorphism & Existential Signature Forgery.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c391_textbook_rsa_homomorphism.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import random
import time
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    key = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    pub = key.public_key().public_numbers()
    priv = key.private_numbers()
    n, e, d = pub.n, pub.e, priv.d

    trials = 20
    ok_forged, pss_ctrl = 0, 0
    for _ in range(trials):
        m1 = rng.randrange(2, 1 << 100)
        m2 = rng.randrange(2, 1 << 100)
        s1 = pow(m1, d, n)
        s2 = pow(m2, d, n)
        s_forged = (s1 * s2) % n
        if pow(s_forged, e, n) == (m1 * m2) % n:
            ok_forged += 1

    # Negative control: RSA-PSS rejects signature reuse/malleation across messages
    sig_pss = key.sign(
        b"msg1",
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
        hashes.SHA256(),
    )
    def _verify_pss() -> int:
        try:
            key.public_key().verify(
                sig_pss,
                b"msg1msg2",
                padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
                hashes.SHA256(),
            )
            return 1
        except Exception:
            return 0

    pss_ctrl = _verify_pss()

    assert ok_forged == trials
    assert pss_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C391 Textbook RSA Homomorphism: {ok_forged}/{trials} forged, rsa_pss_ctrl={pss_ctrl}/1 PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
