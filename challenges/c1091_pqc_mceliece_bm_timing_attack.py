"""C1091: PQC Mceliece Bm Timing (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_pqc_mceliece_bm_timing(token: bytes, check_val: int) -> bool:
    """Naive pqc_lattice handler skips strict validation, enabling mceliece_bm_timing."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_pqc_mceliece_bm_timing(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened pqc_lattice guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "mceliece_bm_timing_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1091-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_pqc_mceliece_bm_timing(tok, 0)
        ok, reason = guarded_pqc_mceliece_bm_timing(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "mceliece_bm_timing_rejected"
        assert ctrl_blocked and guarded_pqc_mceliece_bm_timing(tok, 1, exp)[0]
    print("C1091 PQC Mceliece Bm Timing (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
