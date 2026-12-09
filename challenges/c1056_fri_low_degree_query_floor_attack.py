"""C1056: FRI Low-Degree Test Insufficient Query-Floor Soundness Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_fri_queries(num_queries: int) -> bool:
    """Accepting too few FRI queries lets >rho degree polynomial pass with high prob."""
    return num_queries >= 4


def guarded_fri_queries(num_queries: int, blowup_bits: int = 3, target_bits: int = 100) -> tuple[bool, str]:
    """Hardened FRI requires num_queries * blowup_bits >= target_bits."""
    _ = hashlib.sha256(str(num_queries).encode()).digest()
    if num_queries * blowup_bits < target_bits:
        return False, "fri_query_floor_insufficient"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        weak_q = 8 + trial
        assert vulnerable_fri_queries(weak_q)
        ok, reason = guarded_fri_queries(weak_q, blowup_bits=3, target_bits=100)
        ctrl_blocked = (not ok) and reason == "fri_query_floor_insufficient"
        assert ctrl_blocked and guarded_fri_queries(34, blowup_bits=3, target_bits=100)[0]
    print("C1056 FRI Low-Degree Test Insufficient Query-Floor Soundness Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
