#!/usr/bin/env python3
"""
C187 [MODEL]: SD-JWT-VC (IETF) Selective-Disclosure Salt & `sd_hash` Binding Guard.
Verifies minimum 128-bit disclosure salt length and Key-Binding JWT `sd_hash`
SHA-256 digest binding.

Primitive : sd jwt vc sd hash guard
Technique : C187 [MODEL]: SD-JWT-VC (IETF) Selective-Disclosure Salt & `sd_hash` Binding Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c187_sd_jwt_vc_sd_hash_guard.py
Control   : see negative-control assertion in main()
"""

import base64
import hashlib
import hmac

KIND = "model"


def verify_sd_jwt_kb(presentation_prefix: str, kb_sd_hash: str, salt_bytes: int) -> bool:
    if salt_bytes < 16:
        return False
    expected = base64.urlsafe_b64encode(hashlib.sha256(presentation_prefix.encode("ascii")).digest()).rstrip(b"=").decode("ascii")
    return hmac.compare_digest(kb_sd_hash, expected)


def main() -> None:
    pres = "eyJhbGciOiJFUzI1NiJ9.eyJfc2QiOltdfQ.sig~WyJzYWx0IiwgImFnZSIsIDI1XQ~"
    sd_h = base64.urlsafe_b64encode(hashlib.sha256(pres.encode("ascii")).digest()).rstrip(b"=").decode("ascii")
    assert verify_sd_jwt_kb(pres, sd_h, salt_bytes=16)
    assert not verify_sd_jwt_kb(pres, sd_h, salt_bytes=4)
    assert not verify_sd_jwt_kb(pres, "wrong-hash", salt_bytes=16)
    print("C187 SD-JWT-VC Salt & sd_hash Binding Guard: verified PASS")


if __name__ == "__main__":
    main()
