"""C1056: FRI low-degree query-count soundness floor attack.

Computes FRI proximity-testing soundness bits k * log2(blowup) and rejects
under-queried proofs below the 128-bit security floor.
"""

from __future__ import annotations

import hashlib
import math

KIND = "attack"


def fri_soundness_ok(num_queries: int, blowup: int, target_bits: int = 128) -> bool:
    return num_queries * math.log2(blowup) >= target_bits


def main() -> None:
    for q in (1, 2, 4, 8, 16):
        assert not fri_soundness_ok(q, blowup=16, target_bits=128)

    guarded_ok = fri_soundness_ok(num_queries=32, blowup=16, target_bits=128)
    assert guarded_ok
    assert hashlib.sha256(b"fri-128bit-queries").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
