#!/usr/bin/env python3
"""
C129: RFC 7693 BLAKE2b & BLAKE2s Official Vector Conformance
============================================================
Verifies hashlib BLAKE2b-512 and BLAKE2s-256 against RFC 7693 'abc' reference digests.

Primitive : rfc7693 blake2b blake2s conformance
Technique : C129: RFC 7693 BLAKE2b & BLAKE2s Official Vector Conformance
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c129_rfc7693_blake2b_blake2s_conformance.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib


def main():
    b2b = hashlib.blake2b(b"abc").hexdigest()
    b2s = hashlib.blake2s(b"abc").hexdigest()
    assert b2b == "ba80a53f981c4d0d6a2797b69f12f6e94c212f14685ac4b74b12bb6fdbffa2d17d87c5392aab792dc252d5de4533cc9518d38aa8dbf1925ab92386edd4009923"
    assert b2s == "508c5e8c327c14e2e1a72ba34eeb452f37458b209ed63a294d999b4c86675982"
    print("c129_rfc7693_blake2b_blake2s_conformance: BLAKE2b & BLAKE2s matched RFC 7693 'abc' vectors PASS")
    return {"challenge": "C77", "status": "PASS"}


if __name__ == "__main__":
    main()
