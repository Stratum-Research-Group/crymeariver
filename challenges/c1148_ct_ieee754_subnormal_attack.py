"""C1148: CT Ieee754 Subnormal (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ct_ieee754_subnormal(token: bytes, check_val: int) -> bool:
    """Naive ct_sidechannel handler skips strict validation, enabling ieee754_subnormal."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_ct_ieee754_subnormal(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened ct_sidechannel guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "ieee754_subnormal_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1148-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_ct_ieee754_subnormal(tok, 0)
        ok, reason = guarded_ct_ieee754_subnormal(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "ieee754_subnormal_rejected"
        assert ctrl_blocked and guarded_ct_ieee754_subnormal(tok, 1, exp)[0]
    print("C1148 CT Ieee754 Subnormal (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
