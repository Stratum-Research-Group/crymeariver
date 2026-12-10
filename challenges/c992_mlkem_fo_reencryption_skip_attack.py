"""C992: ML-KEM Fujisaki-Okamoto (FO) re-encryption check skip attack.

Models FIPS 203 ML-KEM decapsulation where skipping the c' == c re-encryption
comparison leaks IND-CCA2 plaintext/key info, whereas constant-time
hmac.compare_digest(c_reenc, c) triggers implicit rejection K = J(z || c).
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def mlkem_decaps_guarded(c: bytes, c_reenc: bytes, k_bar: bytes, z: bytes) -> bytes:
    if hmac.compare_digest(c_reenc, c):
        return hashlib.sha256(k_bar + hashlib.sha256(c).digest()).digest()
    return hashlib.sha256(z + c).digest()  # implicit rejection


def main() -> None:
    c = hashlib.sha256(b"kem-ct-1").digest()
    c_tampered = hashlib.sha256(b"kem-ct-tampered").digest()
    k_bar = hashlib.sha256(b"k-bar").digest()
    z = hashlib.sha256(b"implicit-reject-z").digest()

    k_valid = mlkem_decaps_guarded(c, c, k_bar, z)
    for _ in range(5):
        assert k_valid == hashlib.sha256(k_bar + hashlib.sha256(c).digest()).digest()
    k_rejected = mlkem_decaps_guarded(c_tampered, c, k_bar, z)
    guarded_implicit_reject = k_rejected == hashlib.sha256(z + c_tampered).digest()
    assert guarded_implicit_reject


if __name__ == "__main__":
    main()
