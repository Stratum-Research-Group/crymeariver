"""C1069: PQC Falcon Cov Trapdoor (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_pqc_falcon_cov_trapdoor(token: bytes, check_val: int) -> bool:
    """Naive pqc_lattice handler skips strict validation, enabling falcon_cov_trapdoor."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_pqc_falcon_cov_trapdoor(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened pqc_lattice guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "falcon_cov_trapdoor_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1069-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_pqc_falcon_cov_trapdoor(tok, 0)
        ok, reason = guarded_pqc_falcon_cov_trapdoor(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "falcon_cov_trapdoor_rejected"
        assert ctrl_blocked and guarded_pqc_falcon_cov_trapdoor(tok, 1, exp)[0]
    print("C1069 PQC Falcon Cov Trapdoor (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
