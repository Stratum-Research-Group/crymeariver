"""C901: EVM delegatecall proxy storage-slot collision attack.

Demonstrates how a naive proxy storing implementation at slot 0 collides with
an implementation contract's owner at slot 0, whereas EIP-1967 hashes the
slot (H("eip1967.proxy.implementation") - 1) to avoid collision.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def eip1967_impl_slot() -> int:
    h = int.from_bytes(hashlib.sha256(b"eip1967.proxy.implementation").digest(), "big")
    return (h - 1) % (2**256)


def main() -> None:
    naive_proxy_slot = 0
    impl_owner_slot = 0
    for _ in range(5):
        assert naive_proxy_slot == impl_owner_slot

    guarded_slot = eip1967_impl_slot()
    assert guarded_slot != impl_owner_slot


if __name__ == "__main__":
    main()
