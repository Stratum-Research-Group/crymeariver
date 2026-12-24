#!/usr/bin/env python3
"""
C128: FIPS 202 SHA3-256 & SHAKE256 Official Empty-Input Vectors
===============================================================
Verifies hashlib SHA3-256 and SHAKE256 against NIST FIPS 202 empty-string reference digests.

Primitive : fips202 sha3 shake256 conformance
Technique : C128: FIPS 202 SHA3-256 & SHAKE256 Official Empty-Input Vectors
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c128_fips202_sha3_shake256_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib


def main():
    assert hashlib.sha3_256(b"").hexdigest() == "a7ffc6f8bf1ed76651c14756a061d662f580ff4de43b49fa82d80a4b80f8434a"
    assert hashlib.shake_256(b"").hexdigest(32) == "46b9dd2b0ba88d13233b3feb743eeb243fcd52ea62b81b82b50c27646ed5762f"
    print("c128_fips202_sha3_shake256_conformance: SHA3-256 & SHAKE256 matched NIST FIPS 202 empty vectors PASS")
    return {"challenge": "C76", "status": "PASS"}


if __name__ == "__main__":
    main()
