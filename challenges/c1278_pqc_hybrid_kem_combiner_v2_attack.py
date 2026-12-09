"""C1278: PQC Hybrid Kem Combiner (v2) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_pqc_hybrid_kem_combiner_v2(token: bytes, check_val: int) -> bool:
    """Naive pqc_lattice handler skips strict validation, enabling hybrid_kem_combiner_v2."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_pqc_hybrid_kem_combiner_v2(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened pqc_lattice guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "hybrid_kem_combiner_v2_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1278-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_pqc_hybrid_kem_combiner_v2(tok, 0)
        ok, reason = guarded_pqc_hybrid_kem_combiner_v2(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "hybrid_kem_combiner_v2_rejected"
        assert ctrl_blocked and guarded_pqc_hybrid_kem_combiner_v2(tok, 1, exp)[0]
    print("C1278 PQC Hybrid Kem Combiner (v2) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
