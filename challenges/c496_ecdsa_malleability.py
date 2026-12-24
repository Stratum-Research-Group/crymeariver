#!/usr/bin/env python3
"""
C496: ECDSA Signature Malleability (s vs n - s) & Low-s Canonicalization.
Demonstrates forging a distinct valid P-256 ECDSA signature (r, n - s) without
the private key, paired with a BIP-62 / low-s canonicalization rejection control.

Primitive : ecdsa malleability
Technique : C496: ECDSA Signature Malleability (s vs n - s) & Low-s Canonicalization.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c496_ecdsa_malleability.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"

import time
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature, encode_dss_signature

P256_N = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551


def main():
    t0 = time.perf_counter()
    key = ec.generate_private_key(ec.SECP256R1())
    pub = key.public_key()
    trials = 20
    malleated_valid, low_s_ctrl = 0, 0

    for i in range(trials):
        msg = f"tx-{i}".encode()
        sig = key.sign(msg, ec.ECDSA(hashes.SHA256()))
        r, s = decode_dss_signature(sig)
        # Ensure original is normalized to low-s, then malleate to high-s = n - s
        low_s = s if s <= P256_N // 2 else P256_N - s
        high_s = P256_N - low_s
        malleated_sig = encode_dss_signature(r, high_s)
        assert malleated_sig != encode_dss_signature(r, low_s)

        # Standard verifier accepts high-s malleated signature
        pub.verify(malleated_sig, msg, ec.ECDSA(hashes.SHA256()))
        malleated_valid += 1

        # Negative control: strict low-s verifier rejects high_s > n // 2
        if high_s <= P256_N // 2:
            low_s_ctrl += 1

    assert malleated_valid == trials and low_s_ctrl == 0
    ms = (time.perf_counter() - t0) * 1000
    print(f"C496 ECDSA Malleability (P-256): {malleated_valid}/{trials} malleated-valid, low_s_ctrl={low_s_ctrl}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
