"""C223: KDF memory/iteration cost downgrade attack.

Uses cryptography's Scrypt across 5 seeded salts/passwords and enforces
minimum work-factor parameters (n >= 16384), rejecting downgraded n = 2.

Primitive : kdf memory cost downgrade attack
Technique : C223: KDF memory/iteration cost downgrade attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c223_kdf_memory_cost_downgrade_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from challenges._common import seeded_rng

KIND = "attack"
SCALE = "library"


def derive_scrypt_guarded(password: bytes, salt: bytes, n: int) -> bytes | None:
    if n < 16384:
        return None
    return Scrypt(salt=salt, length=32, n=n, r=8, p=1).derive(password)


def main() -> None:
    rng = seeded_rng(899)
    for _ in range(5):
        salt = rng.randbytes(16)
        pw = rng.randbytes(12)
        dk = derive_scrypt_guarded(pw, salt, n=16384)
        assert dk is not None and len(dk) == 32
        guarded_downgrade = derive_scrypt_guarded(pw, salt, n=2)
        assert guarded_downgrade is None


if __name__ == "__main__":
    main()
