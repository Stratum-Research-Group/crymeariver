#!/usr/bin/env python3
"""
C213: HKDF-Expand `info` Concatenation Ambiguity & Cross-Context Key Confusion
==============================================================================
Vulnerable behavior:
  A key hierarchy derives context-bound keys using HKDF-Expand with
  `info = domain + user_id` (raw concatenation without length prefixes or
  unambiguous delimiters). Two distinct tuples such as
  `("pay", "ment_admin")` and `("payment", "_admin")` serialize to the
  exact same `info` byte string `b"payment_admin"`, causing a low-privilege
  context to derive the identical key as a high-privilege context.

Fix:
  Encode every structured KDF `info` tuple with canonical length-prefixed
  fields (`len(field).to_bytes(4, "big") + field`) so distinct tuples are
  injectively mapped to distinct `info` byte strings.

Primitive : hkdf expand info ambiguity confusion
Technique : C213: HKDF-Expand `info` Concatenation Ambiguity & Cross-Context Key Confusion
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c213_hkdf_expand_info_ambiguity_confusion.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def hkdf_expand(prk: bytes, info: bytes, length: int = 32) -> bytes:
    out = b""
    t = b""
    counter = 1
    while len(out) < length:
        t = hmac.new(prk, t + info + bytes([counter]), hashlib.sha256).digest()
        out += t
        counter += 1
    return out[:length]


def derive_vulnerable(prk: bytes, domain: bytes, user_id: bytes) -> bytes:
    return hkdf_expand(prk, domain + user_id, 32)


def encode_canonical(fields: list[bytes]) -> bytes:
    return b"".join(len(f).to_bytes(4, "big") + f for f in fields)


def derive_fixed(prk: bytes, domain: bytes, user_id: bytes) -> bytes:
    return hkdf_expand(prk, encode_canonical([b"HKDF-v1", domain, user_id]), 32)


def main():
    rng = seeded_rng(402)
    prk = rng.randbytes(32)

    # Distinct logical contexts that collide under raw concatenation
    k_low_vuln = derive_vulnerable(prk, b"pay", b"ment_admin")
    k_high_vuln = derive_vulnerable(prk, b"payment", b"_admin")
    assert k_low_vuln == k_high_vuln, "Expected cross-context key collision"

    # Fix: length-prefixed canonical encoding eliminates ambiguity
    k_low_fix = derive_fixed(prk, b"pay", b"ment_admin")
    k_high_fix = derive_fixed(prk, b"payment", b"_admin")
    assert k_low_fix != k_high_fix, "Canonical KDF info must separate distinct contexts"

    print("c213_hkdf_expand_info_ambiguity_confusion: raw info concatenation collided keys across contexts, length-prefixed fix separates PASS")
    return {"vuln_collision": True, "fixed_separated": True}


if __name__ == "__main__":
    main()
