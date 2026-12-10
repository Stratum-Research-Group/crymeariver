"""C899: KDF memory/iteration cost downgrade attack.

Uses cryptography's Scrypt to derive keys and enforces minimum work-factor
parameters (n >= 16384), rejecting downgraded parameters (n = 2).
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

KIND = "attack"


def derive_scrypt_guarded(password: bytes, salt: bytes, n: int) -> bytes | None:
    if n < 16384:
        return None
    return Scrypt(salt=salt, length=32, n=n, r=8, p=1).derive(password)


def main() -> None:
    salt = hashlib.sha256(b"scrypt-salt").digest()[:16]
    for _ in range(5):
        assert derive_scrypt_guarded(b"hunter2", salt, n=16384) is not None

    guarded_downgrade = derive_scrypt_guarded(b"hunter2", salt, n=2)
    assert guarded_downgrade is None


if __name__ == "__main__":
    main()
