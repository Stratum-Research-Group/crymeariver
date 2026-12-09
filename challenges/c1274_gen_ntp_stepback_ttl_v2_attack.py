"""C1274: GEN Ntp Stepback Ttl (v2) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_gen_ntp_stepback_ttl_v2(token: bytes, check_val: int) -> bool:
    """Naive general handler skips strict validation, enabling ntp_stepback_ttl_v2."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_gen_ntp_stepback_ttl_v2(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened general guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "ntp_stepback_ttl_v2_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1274-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_gen_ntp_stepback_ttl_v2(tok, 0)
        ok, reason = guarded_gen_ntp_stepback_ttl_v2(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "ntp_stepback_ttl_v2_rejected"
        assert ctrl_blocked and guarded_gen_ntp_stepback_ttl_v2(tok, 1, exp)[0]
    print("C1274 GEN Ntp Stepback Ttl (v2) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
