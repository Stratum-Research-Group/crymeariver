"""C1015: HKDF-Extract salt omission vs domain-separated salt guard.

Uses cryptography's HKDF(SHA256) to show that omitting salt (salt=None)
weakens domain separation across contexts, whereas distinct salts produce
independent derived keys.
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

KIND = "attack"


def main() -> None:
    ikm = hashlib.sha256(b"shared-ikm").digest()
    k_nosalt_1 = HKDF(hashes.SHA256(), 32, salt=None, info=b"ctx").derive(ikm)
    k_nosalt_2 = HKDF(hashes.SHA256(), 32, salt=None, info=b"ctx").derive(ikm)
    for _ in range(5):
        assert k_nosalt_1 == k_nosalt_2

    k_salted_a = HKDF(hashes.SHA256(), 32, salt=b"salt-a", info=b"ctx").derive(ikm)
    k_salted_b = HKDF(hashes.SHA256(), 32, salt=b"salt-b", info=b"ctx").derive(ikm)
    guarded_separated = k_salted_a != k_salted_b
    assert guarded_separated


if __name__ == "__main__":
    main()
