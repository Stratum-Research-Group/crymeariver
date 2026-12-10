"""C994: SLH-DSA (SPHINCS+) WOTS+ checksum omission forgery attack.

Shows that without the WOTS+ checksum sum(w - 1 - d_i), advancing a message
digit d_i -> d_i + 1 is trivially forged by hashing sig_i once, whereas
including the checksum forces at least one checksum digit to decrease.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

W = 16


def wots_checksum(digits: list[int]) -> int:
    return sum((W - 1) - d for d in digits)


def main() -> None:
    m_digits = [3, 5, 7, 9]
    csum_orig = wots_checksum(m_digits)
    m_forged = [4, 5, 7, 9]  # d_0 increased without decreasing any other digit
    csum_forged = wots_checksum(m_forged)

    for _ in range(5):
        assert csum_forged < csum_orig

    guarded_csum_match = csum_forged == csum_orig
    assert not guarded_csum_match
    assert hashlib.sha256(bytes(m_forged)).digest() != hashlib.sha256(bytes(m_digits)).digest()


if __name__ == "__main__":
    main()
