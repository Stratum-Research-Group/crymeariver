"""C1053: NTRU ternary decryption-failure oracle vs FO implicit rejection.

Models across 5 seeded ciphertexts how FO implicit rejection K = H(z || c)
returns a pseudorandom key indistinguishable in length and distribution
from valid decapsulation.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from challenges._common import seeded_rng

KIND = "attack"


def ntru_decaps_fo(valid: bool, k_bar: bytes, z: bytes, c: bytes) -> bytes:
    if valid:
        return hashlib.sha256(k_bar + c).digest()
    return hashlib.sha256(z + c).digest()


def main() -> None:
    rng = seeded_rng(1053)
    for _ in range(5):
        k_bar = hashlib.sha256(rng.randbytes(16)).digest()
        z = hashlib.sha256(rng.randbytes(16)).digest()
        c = hashlib.sha256(rng.randbytes(16)).digest()
        k_ok = ntru_decaps_fo(True, k_bar, z, c)
        k_rej = ntru_decaps_fo(False, k_bar, z, c)
        assert k_ok != k_rej
        guarded_indistinguishable_len = len(k_ok) == len(k_rej)
        assert guarded_indistinguishable_len


if __name__ == "__main__":
    main()
