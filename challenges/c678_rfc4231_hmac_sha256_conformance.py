#!/usr/bin/env python3
"""
C678: RFC 4231 HMAC-SHA256 Official Test Case 1 Conformance
===========================================================
Verifies hmac-sha256 against RFC 4231 Section 4.2 Test Case 1 ('Hi There').
"""

KIND = "model"
import hashlib
import hmac


def main():
    key = bytes.fromhex("0b" * 20)
    mac = hmac.new(key, b"Hi There", hashlib.sha256).hexdigest()
    assert mac == "b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7"
    assert hmac.new(key, b"Tampered", hashlib.sha256).hexdigest() != mac
    print("c678_rfc4231_hmac_sha256_conformance: HMAC-SHA256 matched RFC 4231 Test Case 1 byte-for-byte PASS")
    return {"challenge": "C678", "status": "PASS"}


if __name__ == "__main__":
    main()
