"""C227: HKDF-Extract salt omission vs RFC 5869 Test Case 1.

Verifies RFC 5869 Appendix A.1 (HKDF-SHA256) and shows that omitting salt
(salt=None) diverges from salted domain-separated derivation.

Primitive : hkdf extract salt omission attack
Technique : C227: HKDF-Extract salt omission vs RFC 5869 Test Case 1.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c227_hkdf_extract_salt_omission_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hmac

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

KIND = "attack"
SCALE = "library"


def main() -> None:
    # RFC 5869 Appendix A.1 Test Case 1
    ikm = bytes.fromhex("0b" * 22)
    salt = bytes.fromhex("000102030405060708090a0b0c")
    info = bytes.fromhex("f0f1f2f3f4f5f6f7f8f9")
    expected_okm = bytes.fromhex(
        "3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865"
    )
    okm = HKDF(hashes.SHA256(), 42, salt=salt, info=info).derive(ikm)
    assert hmac.compare_digest(okm, expected_okm)

    for i in range(5):
        k_nosalt = HKDF(hashes.SHA256(), 32, salt=None, info=f"ctx-{i}".encode()).derive(ikm)
        k_salted = HKDF(hashes.SHA256(), 32, salt=salt, info=f"ctx-{i}".encode()).derive(ikm)
        assert not hmac.compare_digest(k_nosalt, k_salted)


if __name__ == "__main__":
    main()
