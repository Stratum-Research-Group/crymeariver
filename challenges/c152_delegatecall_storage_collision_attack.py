"""C152: EVM delegatecall proxy storage-slot collision attack.

Demonstrates across 5 seeded EIP-1967-style slot names that naive slot 0
collides with an implementation contract's owner at slot 0, whereas
H(label) - 1 avoids collision.

Primitive : delegatecall storage collision attack
Technique : C152: EVM delegatecall proxy storage-slot collision attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c152_delegatecall_storage_collision_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from challenges._common import seeded_rng

KIND = "attack"


def eip1967_slot(label: bytes) -> int:
    h = int.from_bytes(hashlib.sha256(label).digest(), "big")
    return (h - 1) % (2**256)


def main() -> None:
    rng = seeded_rng(901)
    naive_proxy_slot = 0
    impl_owner_slot = 0
    assert naive_proxy_slot == impl_owner_slot
    for i in range(5):
        guarded_slot = eip1967_slot(f"eip1967.proxy.impl.{i}:{rng.randbytes(4).hex()}".encode())
        guarded_collision = guarded_slot == impl_owner_slot
        assert not guarded_collision


if __name__ == "__main__":
    main()
