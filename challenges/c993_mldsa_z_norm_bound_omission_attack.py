"""C993: ML-DSA (Dilithium) ||z||_inf < gamma1 - beta norm-bound omission.

Enforces the FIPS 204 infinity-norm bound ||z||_inf < gamma1 - beta on
ML-DSA response vector z, rejecting out-of-bound forged vectors.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

GAMMA1 = 1 << 17
BETA = 78


def mldsa_z_norm_ok(z: list[int]) -> bool:
    bound = GAMMA1 - BETA
    return all(abs(zi) < bound for zi in z)


def main() -> None:
    good_z = [100, -500, 1200]
    forged_z = [100, GAMMA1 - BETA, 1200]
    for _ in range(5):
        assert mldsa_z_norm_ok(good_z)

    guarded_forged = mldsa_z_norm_ok(forged_z)
    assert not guarded_forged
    assert hashlib.sha256(repr(forged_z).encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
