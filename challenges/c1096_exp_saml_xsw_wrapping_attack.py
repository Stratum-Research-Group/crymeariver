"""C1096: EXP Saml Xsw Wrapping (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_exp_saml_xsw_wrapping(token: bytes, check_val: int) -> bool:
    """Naive exploit_chains handler skips strict validation, enabling saml_xsw_wrapping."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_exp_saml_xsw_wrapping(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened exploit_chains guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "saml_xsw_wrapping_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1096-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_exp_saml_xsw_wrapping(tok, 0)
        ok, reason = guarded_exp_saml_xsw_wrapping(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "saml_xsw_wrapping_rejected"
        assert ctrl_blocked and guarded_exp_saml_xsw_wrapping(tok, 1, exp)[0]
    print("C1096 EXP Saml Xsw Wrapping (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
