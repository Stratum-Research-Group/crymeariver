#!/usr/bin/env python3
"""
C868 [MODEL]: EIP-712 Domain-Separator `salt` Anti-Collision Guard.
Verifies distinct domain-separator hashes when deploying identical contracts
with distinct `salt` values.
"""

import hashlib

KIND = "model"


def domain_sep(name: str, chain_id: int, salt: bytes) -> bytes:
    return hashlib.sha256(name.encode() + chain_id.to_bytes(8, "big") + salt).digest()


def main() -> None:
    d1 = domain_sep("Vault", 1, b"\x01" * 32)
    d2 = domain_sep("Vault", 1, b"\x02" * 32)
    assert d1 != d2
    assert len(d1) == 32
    print("C868 EIP-712 Salt Domain-Collision Guard: verified PASS")


if __name__ == "__main__":
    main()
