"""C1338: Optimistic bridge Merkle inclusion proof and challenge-window guard.

Verifies a SHA-256 Merkle inclusion proof for a cross-chain withdrawal leaf
and enforces that finalization is rejected until the challenge window elapses.

Primitive : optimistic bridge challenge window guard
Technique : C1338: Optimistic bridge Merkle inclusion proof and challenge-window guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1338_optimistic_bridge_challenge_window_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def merkle_root_from_proof(leaf: bytes, proof: list[tuple[bytes, bool]]) -> bytes:
    cur = hashlib.sha256(b"\x00" + leaf).digest()
    for sibling, is_left in proof:
        pair = (sibling + cur) if is_left else (cur + sibling)
        cur = hashlib.sha256(b"\x01" + pair).digest()
    return cur


def finalize_withdrawal(
    leaf: bytes,
    proof: list[tuple[bytes, bool]],
    expected_root: bytes,
    submitted_at: int,
    challenge_period: int,
    now: int,
) -> bool:
    if now < submitted_at + challenge_period:
        return False
    return merkle_root_from_proof(leaf, proof) == expected_root


def main() -> None:
    l0 = hashlib.sha256(b"\x00" + b"wd-0").digest()
    l1 = hashlib.sha256(b"\x00" + b"wd-1").digest()
    root = hashlib.sha256(b"\x01" + l0 + l1).digest()
    proof_for_wd0 = [(l1, False)]

    assert finalize_withdrawal(b"wd-0", proof_for_wd0, root, submitted_at=100, challenge_period=600, now=700)
    # Negative controls: premature finalization and tampered leaf
    assert not finalize_withdrawal(b"wd-0", proof_for_wd0, root, submitted_at=100, challenge_period=600, now=699)
    assert not finalize_withdrawal(b"wd-9", proof_for_wd0, root, submitted_at=100, challenge_period=600, now=700)


if __name__ == "__main__":
    main()
