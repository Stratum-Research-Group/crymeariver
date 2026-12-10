"""C1053: NTRU ternary decryption-failure oracle vs FO implicit rejection.

Models how exposing explicit decryption-failure vs success leaks secret
norm information, whereas FO implicit rejection K = H(z || c) returns a
pseudorandom key indistinguishable from valid decapsulation.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def ntru_decaps_fo(valid: bool, k_bar: bytes, z: bytes, c: bytes) -> bytes:
    if valid:
        return hashlib.sha256(k_bar + c).digest()
    return hashlib.sha256(z + c).digest()


def main() -> None:
    k_bar = hashlib.sha256(b"ntru-kbar").digest()
    z = hashlib.sha256(b"ntru-z").digest()
    c = hashlib.sha256(b"ntru-ct").digest()

    for _ in range(5):
        assert len(ntru_decaps_fo(False, k_bar, z, c)) == 32

    guarded_indistinguishable_len = len(ntru_decaps_fo(True, k_bar, z, c)) == len(
        ntru_decaps_fo(False, k_bar, z, c)
    )
    assert guarded_indistinguishable_len


if __name__ == "__main__":
    main()
