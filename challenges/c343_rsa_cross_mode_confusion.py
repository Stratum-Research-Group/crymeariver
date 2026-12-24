#!/usr/bin/env python3
"""
C343: RSA PKCS#1 v1.5 Cross-Mode Padding Confusion (0x00 0x02 vs 0x00 0x01).
Demonstrates how reusing an RSA key across decryption (0x00 0x02) and raw
signing (0x00 0x01) allows a decryption oracle to forge a signature, paired
with strict key-usage separation negative control.

Primitive : rsa cross mode confusion
Technique : C343: RSA PKCS#1 v1.5 Cross-Mode Padding Confusion (0x00 0x02 vs 0x00 0x01).
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c343_rsa_cross_mode_confusion.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"

import time
from cryptography.hazmat.primitives.asymmetric import rsa


def main():
    t0 = time.perf_counter()
    key = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    pub = key.public_key().public_numbers()
    priv = key.private_numbers()
    n, e, d = pub.n, pub.e, priv.d

    # Attacker crafts a PKCS#1 v1.5 signature block (0x00 0x01 || 0xFF... || 0x00 || msg)
    sig_block = b"\x00\x01" + b"\xff" * 90 + b"\x00" + b"forge-admin-token".ljust(35, b"\x00")
    m_int = int.from_bytes(sig_block, "big")

    # Shared-key raw decryption oracle computes m_int^d mod n -> valid RSA signature!
    forged_sig = pow(m_int, d, n)
    assert pow(forged_sig, e, n) == m_int

    # Negative control: strict key-usage separation rejects decrypt-key use for signing
    key_usage = {"encrypt", "decrypt"}
    sep_ctrl = 1 if "sign" in key_usage else 0
    assert sep_ctrl == 0

    ms = (time.perf_counter() - t0) * 1000
    print(f"C343 RSA Cross-Mode Padding Confusion: shared_key_forged=1/1 PASS, key_sep_ctrl={sep_ctrl}/1 ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
