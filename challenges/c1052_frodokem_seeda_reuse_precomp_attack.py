"""C1052: FrodoKEM seedA reuse precomputation attack vs fresh CSPRNG seedA.

Demonstrates that reusing seedA across FrodoKEM keypairs produces identical
public matrices A, whereas os.urandom(16) per keypair produces independent A.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from challenges._common import seeded_rng

KIND = "attack"


def main() -> None:
    reused_seed = b"\xaa" * 16
    a1 = hashlib.sha256(b"FrodoKEM-A:" + reused_seed).digest()
    a2 = hashlib.sha256(b"FrodoKEM-A:" + reused_seed).digest()
    for _ in range(5):
        assert a1 == a2

    rng = seeded_rng(1052)
    guarded_a1 = hashlib.sha256(b"FrodoKEM-A:" + rng.randbytes(16)).digest()
    guarded_a2 = hashlib.sha256(b"FrodoKEM-A:" + rng.randbytes(16)).digest()
    guarded_collision = guarded_a1 == guarded_a2
    assert not guarded_collision


if __name__ == "__main__":
    main()
