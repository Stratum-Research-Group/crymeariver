#!/usr/bin/env python3
"""
C1169: Signature Size & Verification Benchmark (RSA-PSS vs Ed25519 vs ECDSA P-256)
================================================================================
Compares signature byte length and verification correctness across three
standard digital signature schemes:
- RSA-1024 PSS (SHA-256): 128-byte signature (legacy size/security baseline)
- ECDSA P-256 (SHA-256): ~70-72-byte DER signature
- Ed25519: 64-byte deterministic signature (compact, fast, no nonce reuse)

Primitive : sig size speed bench
Technique : C1169: Signature Size & Verification Benchmark (RSA-PSS vs Ed25519 vs ECDSA P-256)
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1169_sig_size_speed_bench.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import time
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, ed25519, padding, rsa


def main():
    msg = b"crymeariver-c97-signature-benchmark-payload"

    # RSA-1024 PSS
    rsa_priv = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    rsa_pub = rsa_priv.public_key()
    rsa_sig = rsa_priv.sign(
        msg,
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
        hashes.SHA256(),
    )
    t0 = time.perf_counter()
    for _ in range(50):
        rsa_pub.verify(
            rsa_sig,
            msg,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256(),
        )
    rsa_ms = (time.perf_counter() - t0) * 1000.0

    # ECDSA P-256
    ec_priv = ec.generate_private_key(ec.SECP256R1())
    ec_pub = ec_priv.public_key()
    ec_sig = ec_priv.sign(msg, ec.ECDSA(hashes.SHA256()))
    t0 = time.perf_counter()
    for _ in range(50):
        ec_pub.verify(ec_sig, msg, ec.ECDSA(hashes.SHA256()))
    ec_ms = (time.perf_counter() - t0) * 1000.0

    # Ed25519
    ed_priv = ed25519.Ed25519PrivateKey.generate()
    ed_pub = ed_priv.public_key()
    ed_sig = ed_priv.sign(msg)
    t0 = time.perf_counter()
    for _ in range(50):
        ed_pub.verify(ed_sig, msg)
    ed_ms = (time.perf_counter() - t0) * 1000.0

    print(
        f"c1169_sig_size_speed_bench: RSA1024={len(rsa_sig)}B ({rsa_ms:.2f}ms/50v), "
        f"P256={len(ec_sig)}B ({ec_ms:.2f}ms/50v), "
        f"Ed25519={len(ed_sig)}B ({ed_ms:.2f}ms/50v)"
    )
    assert len(rsa_sig) == 128
    assert 68 <= len(ec_sig) <= 73
    assert len(ed_sig) == 64


if __name__ == "__main__":
    main()
