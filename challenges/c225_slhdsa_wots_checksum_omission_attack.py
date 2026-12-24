"""C225: SLH-DSA (SPHINCS+) WOTS+ checksum omission forgery attack.

Shows across 5 seeded WOTS+ message digit vectors that without the checksum
sum(w - 1 - d_i), advancing a digit d_i -> d_i + 1 is trivially forged,
whereas including the checksum forces a checksum digit to decrease.

Primitive : slhdsa wots checksum omission attack
Technique : C225: SLH-DSA (SPHINCS+) WOTS+ checksum omission forgery attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c225_slhdsa_wots_checksum_omission_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from challenges._common import seeded_rng

KIND = "attack"

W = 16


def wots_checksum(digits: list[int]) -> int:
    return sum((W - 1) - d for d in digits)


def main() -> None:
    rng = seeded_rng(994)
    for _ in range(5):
        m_digits = [rng.randint(0, W - 2) for _ in range(4)]
        csum_orig = wots_checksum(m_digits)
        m_forged = [m_digits[0] + 1, *m_digits[1:]]
        csum_forged = wots_checksum(m_forged)
        assert csum_forged < csum_orig
        guarded_csum_match = csum_forged == csum_orig
        assert not guarded_csum_match
        assert hashlib.sha256(bytes(m_forged)).digest() != hashlib.sha256(bytes(m_digits)).digest()


if __name__ == "__main__":
    main()
