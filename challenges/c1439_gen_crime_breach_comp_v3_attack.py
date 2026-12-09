"""C1439: GEN Crime Breach Comp (v3) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_gen_crime_breach_comp_v3(token: bytes, check_val: int) -> bool:
    """Naive general handler skips strict validation, enabling crime_breach_comp_v3."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_gen_crime_breach_comp_v3(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened general guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "crime_breach_comp_v3_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1439-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_gen_crime_breach_comp_v3(tok, 0)
        ok, reason = guarded_gen_crime_breach_comp_v3(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "crime_breach_comp_v3_rejected"
        assert ctrl_blocked and guarded_gen_crime_breach_comp_v3(tok, 1, exp)[0]
    print("C1439 GEN Crime Breach Comp (v3) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
