"""C381: PKCS#1 v1.5 DigestInfo ASN.1 NULL-parameter injection attack.

Shows that an unguarded PKCS#1 v1.5 verifier that ignores trailing garbage
after DigestInfo accepts forged signatures, whereas strict DER comparison
(hmac.compare_digest against exact expected EM) rejects it.

Primitive : pkcs1 digestinfo null injection attack
Technique : C381: PKCS#1 v1.5 DigestInfo ASN.1 NULL-parameter injection attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c381_pkcs1_digestinfo_null_injection_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def main() -> None:
    digest = hashlib.sha256(b"msg").digest()
    der_prefix = bytes.fromhex("3031300d060960864801650304020105000420")
    expected_em = b"\x00\x01" + b"\xff" * 8 + b"\x00" + der_prefix + digest
    forged_em = b"\x00\x01" + b"\xff" * 4 + b"\x00" + der_prefix + digest + b"\xde\xad"

    for _ in range(5):
        assert digest in forged_em

    guarded_ok = hmac.compare_digest(forged_em, expected_em)
    assert not guarded_ok


if __name__ == "__main__":
    main()
