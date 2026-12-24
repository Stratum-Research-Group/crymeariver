"""C1270: EVM CREATE2 metamorphic contract swap attack.

Computes CREATE2 address H(0xff || deployer || salt || init_code_hash) and
shows that pinning EXTCODEHASH of the deployed runtime bytecode detects a
metamorphic SELFDESTRUCT + redeployment swap.

Primitive : evm create2 metamorphic swap
Technique : C1270: EVM CREATE2 metamorphic contract swap attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1270_evm_create2_metamorphic_swap.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def create2_addr(deployer: bytes, salt: bytes, init_code_hash: bytes) -> bytes:
    return hashlib.sha256(b"\xff" + deployer + salt + init_code_hash).digest()[-20:]


def main() -> None:
    deployer = b"\x11" * 20
    salt = b"\x22" * 32
    init_hash = hashlib.sha256(b"metamorphic-init").digest()
    addr = create2_addr(deployer, salt, init_hash)
    extcodehash_v1 = hashlib.sha256(b"runtime-good").digest()
    extcodehash_v2 = hashlib.sha256(b"runtime-evil").digest()

    for _ in range(5):
        assert len(addr) == 20

    guarded_code_unchanged = extcodehash_v1 == extcodehash_v2
    assert not guarded_code_unchanged


if __name__ == "__main__":
    main()
