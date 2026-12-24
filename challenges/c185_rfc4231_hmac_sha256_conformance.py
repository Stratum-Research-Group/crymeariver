#!/usr/bin/env python3
"""
C185: RFC 4231 HMAC-SHA256 Official Test Case 1 Conformance
===========================================================
Verifies hmac-sha256 against RFC 4231 Section 4.2 Test Case 1 ('Hi There').

Primitive : rfc4231 hmac sha256 conformance
Technique : C185: RFC 4231 HMAC-SHA256 Official Test Case 1 Conformance
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c185_rfc4231_hmac_sha256_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac


def main():
    key = bytes.fromhex("0b" * 20)
    mac = hmac.new(key, b"Hi There", hashlib.sha256).hexdigest()
    assert mac == "b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7"
    assert hmac.new(key, b"Tampered", hashlib.sha256).hexdigest() != mac
    print("c185_rfc4231_hmac_sha256_conformance: HMAC-SHA256 matched RFC 4231 Test Case 1 byte-for-byte PASS")
    return {"challenge": "C116", "status": "PASS"}


if __name__ == "__main__":
    main()
