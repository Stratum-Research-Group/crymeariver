"""C891: LMS/XMSS Stateful OTS Index-Reuse Attack & Monotonic Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ots_sign(index: int, msg_hash: bytes) -> tuple[int, bytes]:
    """Stateless/rollback signing reuses OTS index, exposing Winternitz chains."""
    return index, msg_hash


def guarded_ots_sign(index: int, msg_hash: bytes, used_indices: set[int]) -> tuple[bool, str]:
    """Hardened stateful signer rejects any reused OTS index."""
    if index in used_indices:
        return False, "ots_index_reused"
    used_indices.add(index)
    return True, "ok"


def main() -> None:
    for trial in range(5):
        m1 = hashlib.sha256(f"m1-{trial}".encode()).digest()
        m2 = hashlib.sha256(f"m2-{trial}".encode()).digest()
        s1 = vulnerable_ots_sign(trial, m1)
        s2 = vulnerable_ots_sign(trial, m2)
        assert s1[0] == s2[0] and s1[1] != s2[1]
        used: set[int] = set()
        ok1, _ = guarded_ots_sign(trial, m1, used)
        ok2, reason2 = guarded_ots_sign(trial, m2, used)
        ctrl_blocked = ok1 and not ok2 and reason2 == "ots_index_reused"
        assert ctrl_blocked
    print("C891 LMS/XMSS Stateful OTS Index-Reuse Attack & Monotonic Guard: verified PASS")


if __name__ == "__main__":
    main()
