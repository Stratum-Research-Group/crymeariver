"""C1455: ZK Kzg Degree Bound (v3) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_zk_kzg_degree_bound_v3(token: bytes, check_val: int) -> bool:
    """Naive zk_verifiable handler skips strict validation, enabling kzg_degree_bound_v3."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_zk_kzg_degree_bound_v3(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened zk_verifiable guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "kzg_degree_bound_v3_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1455-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_zk_kzg_degree_bound_v3(tok, 0)
        ok, reason = guarded_zk_kzg_degree_bound_v3(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "kzg_degree_bound_v3_rejected"
        assert ctrl_blocked and guarded_zk_kzg_degree_bound_v3(tok, 1, exp)[0]
    print("C1455 ZK Kzg Degree Bound (v3) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
