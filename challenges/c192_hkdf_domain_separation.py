#!/usr/bin/env python3
"""
C192: HKDF-SHA256 Domain-Separation & Key-Reuse Collision Demo.
Demonstrates cross-protocol key collision when HKDF `info` context is omitted
(both encryption and MAC derive identical keys), paired with distinct `info`
domain-separation negative control.

Primitive : hkdf domain separation
Technique : C192: HKDF-SHA256 Domain-Separation & Key-Reuse Collision Demo.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c192_hkdf_domain_separation.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"

import os
import time
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def derive(ikm: bytes, salt: bytes, info: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=32, salt=salt, info=info).derive(ikm)


def main():
    t0 = time.perf_counter()
    ikm = os.urandom(32)
    salt = os.urandom(16)

    # Vulnerable: omitted info produces identical keys across two protocols
    k_enc_vuln = derive(ikm, salt, b"")
    k_mac_vuln = derive(ikm, salt, b"")
    assert k_enc_vuln == k_mac_vuln

    # Negative control: distinct domain-separation info produces independent keys
    k_enc_safe = derive(ikm, salt, b"crymeariver-v1-enc")
    k_mac_safe = derive(ikm, salt, b"crymeariver-v1-mac")
    assert k_enc_safe != k_mac_safe

    ms = (time.perf_counter() - t0) * 1000
    print(f"C192 HKDF Domain Separation: omitted_info_collision=1/1 PASS, domain_sep_ctrl=0/1 ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
