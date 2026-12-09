"""C1163: WEB3 C2Pa Hard Binding (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_web3_c2pa_hard_binding(token: bytes, check_val: int) -> bool:
    """Naive web3_supply_ai handler skips strict validation, enabling c2pa_hard_binding."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_web3_c2pa_hard_binding(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened web3_supply_ai guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "c2pa_hard_binding_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1163-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_web3_c2pa_hard_binding(tok, 0)
        ok, reason = guarded_web3_c2pa_hard_binding(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "c2pa_hard_binding_rejected"
        assert ctrl_blocked and guarded_web3_c2pa_hard_binding(tok, 1, exp)[0]
    print("C1163 WEB3 C2Pa Hard Binding (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
