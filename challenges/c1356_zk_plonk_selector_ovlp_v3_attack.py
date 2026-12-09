"""C1356: ZK Plonk Selector Ovlp (v3) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_zk_plonk_selector_ovlp_v3(token: bytes, check_val: int) -> bool:
    """Naive zk_verifiable handler skips strict validation, enabling plonk_selector_ovlp_v3."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_zk_plonk_selector_ovlp_v3(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened zk_verifiable guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "plonk_selector_ovlp_v3_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1356-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_zk_plonk_selector_ovlp_v3(tok, 0)
        ok, reason = guarded_zk_plonk_selector_ovlp_v3(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "plonk_selector_ovlp_v3_rejected"
        assert ctrl_blocked and guarded_zk_plonk_selector_ovlp_v3(tok, 1, exp)[0]
    print("C1356 ZK Plonk Selector Ovlp (v3) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
