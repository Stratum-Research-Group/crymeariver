#!/usr/bin/env python3
"""
C1236 [MODEL]: Hardware PUF Helper-Data Fuzzy-Extractor MAC Integrity Guard.
Verifies HMAC-SHA256 authentication of PUF helper data before syndrome decoding.

Primitive : puf helper data mac guard
Technique : C1236 [MODEL]: Hardware PUF Helper-Data Fuzzy-Extractor MAC Integrity Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1236_puf_helper_data_mac_guard.py
Control   : see negative-control assertion in main()
"""

import hashlib
import hmac

KIND = "model"


def verify_puf_helper_data(mac_key: bytes, helper_data: bytes, tag: bytes) -> bool:
    expected = hmac.new(mac_key, b"PUF-HELPER|" + helper_data, hashlib.sha256).digest()
    return hmac.compare_digest(tag, expected)


def main() -> None:
    k = b"\x55" * 32
    hd = b"syndrome-helper-01"
    tag = hmac.new(k, b"PUF-HELPER|" + hd, hashlib.sha256).digest()
    assert verify_puf_helper_data(k, hd, tag)
    assert not verify_puf_helper_data(k, b"tampered-helper-01", tag)
    print("C1236 Hardware PUF Helper-Data MAC Guard: verified PASS")


if __name__ == "__main__":
    main()
