#!/usr/bin/env python3
"""
C367: RSA-PKCS#1 v1.5 Missing Minimum Padding-Length Check (`len(PS) >= 8`)
===========================================================================
Demonstrates why RFC 8017 Section 9.2 requires at least 8 bytes of `0xFF`
padding (`PS`) in PKCS#1 v1.5 signatures:
- When a lenient parser accepts `len(PS) == 0` (`00 01 00 || DigestInfo`),
  short-padding encodings pass verification (`20/20` accepted).
- Control: Strict RFC 8017 verification (`len(PS) >= 8` and exact full-width
  right alignment) rejects `100%` of short-`PS` encodings (`0/20`).

Primitive : rsa pkcs1 short ps check
Technique : C367: RSA-PKCS#1 v1.5 Missing Minimum Padding-Length Check (`len(PS) >= 8`)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c367_rsa_pkcs1_short_ps_check.py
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


def parse_pkcs1_lenient(em: bytes, digest: bytes) -> bool:
    if not em.startswith(b"\x00\x01"):
        return False
    idx = em.find(b"\x00", 2)
    return idx >= 2 and all(b == 0xFF for b in em[2:idx]) and em[idx + 1 :].startswith(digest)


def parse_pkcs1_strict(em: bytes, digest: bytes) -> bool:
    if not em.startswith(b"\x00\x01"):
        return False
    idx = em.find(b"\x00", 2)
    ps_len = idx - 2
    return ps_len >= 8 and all(b == 0xFF for b in em[2:idx]) and em[idx + 1 :] == digest


def main():
    rng = seeded_rng(380)
    trials = 20
    accepted_lenient = 0
    accepted_strict = 0

    for i in range(trials):
        digest = hashlib.sha256(f"doc-{i}-{rng.randrange(10000)}".encode()).digest()
        # Zero-length PS (violates RFC 8017 len(PS) >= 8)
        em_short_ps = b"\x00\x01\x00" + digest
        if parse_pkcs1_lenient(em_short_ps, digest):
            accepted_lenient += 1
        if parse_pkcs1_strict(em_short_ps, digest):
            accepted_strict += 1

    assert accepted_lenient == trials
    assert accepted_strict == 0
    print(f"c367_rsa_pkcs1_short_ps_check: accepted_lenient={accepted_lenient}/{trials}, strict_ps8_ctrl={accepted_strict}/{trials}")


if __name__ == "__main__":
    main()
