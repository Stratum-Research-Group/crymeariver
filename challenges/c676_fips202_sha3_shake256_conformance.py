#!/usr/bin/env python3
"""
C676: FIPS 202 SHA3-256 & SHAKE256 Official Empty-Input Vectors
===============================================================
Verifies hashlib SHA3-256 and SHAKE256 against NIST FIPS 202 empty-string reference digests.
"""

KIND = "model"
import hashlib


def main():
    assert hashlib.sha3_256(b"").hexdigest() == "a7ffc6f8bf1ed76651c14756a061d662f580ff4de43b49fa82d80a4b80f8434a"
    assert hashlib.shake_256(b"").hexdigest(32) == "46b9dd2b0ba88d13233b3feb743eeb243fcd52ea62b81b82b50c27646ed5762f"
    print("c676_fips202_sha3_shake256_conformance: SHA3-256 & SHAKE256 matched NIST FIPS 202 empty vectors PASS")
    return {"challenge": "C676", "status": "PASS"}


if __name__ == "__main__":
    main()
