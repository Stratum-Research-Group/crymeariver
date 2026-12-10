"""C1055: PlonK custom-gate selector overlap attack.

Enforces mutual exclusion q_arith * q_poseidon == 0 mod P between custom-gate
selectors so a prover cannot activate overlapping gates on the same row.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537


def selectors_mutually_exclusive(q_arith: int, q_poseidon: int) -> bool:
    return (q_arith * q_poseidon) % P == 0


def main() -> None:
    for _ in range(5):
        assert selectors_mutually_exclusive(1, 0)

    guarded_overlap = selectors_mutually_exclusive(1, 1)
    assert not guarded_overlap
    assert hashlib.sha256(b"plonk-selector-mutex").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
