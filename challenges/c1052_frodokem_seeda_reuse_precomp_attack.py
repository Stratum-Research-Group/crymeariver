"""C1052: FrodoKEM seedA reuse precomputation attack vs fresh CSPRNG seedA.

Demonstrates that reusing seedA across FrodoKEM keypairs produces identical
public matrices A, whereas os.urandom(16) per keypair produces independent A.
"""

from __future__ import annotations

import hashlib
import os

KIND = "attack"


def main() -> None:
    reused_seed = b"\xaa" * 16
    a1 = hashlib.sha256(b"FrodoKEM-A:" + reused_seed).digest()
    a2 = hashlib.sha256(b"FrodoKEM-A:" + reused_seed).digest()
    for _ in range(5):
        assert a1 == a2

    guarded_a1 = hashlib.sha256(b"FrodoKEM-A:" + os.urandom(16)).digest()
    guarded_a2 = hashlib.sha256(b"FrodoKEM-A:" + os.urandom(16)).digest()
    assert guarded_a1 != guarded_a2


if __name__ == "__main__":
    main()
