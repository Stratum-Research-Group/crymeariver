#!/usr/bin/env python3
"""
C410: RSA e=3 Bleichenbacher'06 Cube-Root Signature Forgery with Trailing Garbage
=================================================================================
Demonstrates Bleichenbacher's (2006) RSA `e = 3` PKCS#1 v1.5 signature forgery
when a verifier fails to check that the ASN.1 DigestInfo is right-aligned:
- Placing `00 01 FF ... FF 00 || DigestInfo` in the high bytes of a 2048-bit
  modulus and taking the integer cube root `s = icbrt(target)` yields `s^3`
  whose high bytes match the exact PKCS#1 v1.5 prefix + DigestInfo (`10/10`
  accepted by a sloppy prefix parser).
- Control: Strict right-aligned PKCS#1 v1.5 verifier rejects `100%` (`0/10`).

Primitive : rsa e3 bleichenbacher suffix
Technique : C410: RSA e=3 Bleichenbacher'06 Cube-Root Signature Forgery with Trailing Garbage
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c410_rsa_e3_bleichenbacher_suffix.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

DIGEST_INFO_PREFIX = bytes.fromhex("3031300d060960864801650304020105000420")


def icbrt_ceil(n: int) -> int:
    lo, hi = 0, 1 << ((n.bit_length() + 2) // 3 + 1)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * mid * mid < n:
            lo = mid + 1
        else:
            hi = mid
    return lo


def verify_sloppy(sig: int, msg: bytes, k_bytes: int = 256) -> bool:
    em = pow(sig, 3).to_bytes(k_bytes, "big")
    want = b"\x00\x01" + b"\xff" * 8 + b"\x00" + DIGEST_INFO_PREFIX + hashlib.sha256(msg).digest()
    return em.startswith(want)


def verify_strict(sig: int, msg: bytes, k_bytes: int = 256) -> bool:
    em = pow(sig, 3).to_bytes(k_bytes, "big")
    digest_info = DIGEST_INFO_PREFIX + hashlib.sha256(msg).digest()
    ps_len = k_bytes - 3 - len(digest_info)
    expected = b"\x00\x01" + b"\xff" * ps_len + b"\x00" + digest_info
    return em == expected


def main():
    rng = seeded_rng(273)
    trials = 10
    k_bytes = 256
    forged_sloppy = 0
    forged_strict = 0

    for i in range(trials):
        msg = f"bleichenbacher-06-msg-{i}-{rng.randrange(10000)}".encode()
        prefix = b"\x00\x01" + b"\xff" * 8 + b"\x00" + DIGEST_INFO_PREFIX + hashlib.sha256(msg).digest()
        target = int.from_bytes(prefix + b"\x00" * (k_bytes - len(prefix)), "big")
        s_forged = icbrt_ceil(target)

        if verify_sloppy(s_forged, msg, k_bytes):
            forged_sloppy += 1
        if verify_strict(s_forged, msg, k_bytes):
            forged_strict += 1

    assert forged_sloppy == trials
    assert forged_strict == 0
    print(f"c410_rsa_e3_bleichenbacher_suffix: forged_sloppy={forged_sloppy}/{trials}, strict_parser_ctrl={forged_strict}/{trials}")


if __name__ == "__main__":
    main()
